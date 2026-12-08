"""Helpers for building poteto-style decks with python-pptx.

Style: cream paper background, handwritten rounded fonts (Patrick Hand for
Latin, ZCOOL KuaiLe for East Asian text), black text, pink accent, pastel
outline boxes, one point per slide, conclusion titles, footnote asides and a
fixed watermark in the bottom right corner.

Usage (portable; this file lives at <repo>/scripts/pptx_helpers.py):

    import sys
    from pathlib import Path

    # Caller sits next to this file (see scripts/example_deck.py).
    # From another directory under the repo root, point at scripts/ instead:
    #   sys.path.insert(0, str(Path(__file__).resolve().parents[N] / "scripts"))
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from pptx_helpers import *

    prs, S = new_deck(watermark="@yourname")
    s = S(footer="an honest aside goes here")
    title(s, "write the conclusion as the title")
    ...
    prs.save("deck.pptx")

Watermark: new_deck(watermark=...) prints a small pink handle at the
bottom right of every slide. It defaults to the placeholder "@yourname";
pass your own handle, e.g. new_deck(watermark="@you").

Digit rule: Patrick Hand draws the digit 7 like a tau. Pass latin=EA to
text(), title() or box_text() for any run where digits sit next to Chinese,
so digits render in ZCOOL KuaiLe instead.
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.ns import qn

CREAM = RGBColor(0xFE, 0xFC, 0xF4)
BLACK = RGBColor(0x22, 0x22, 0x22)
PINK = RGBColor(0xE5, 0x7C, 0xA8)
PINK_SOFT = RGBColor(0xFB, 0xE9, 0xF1)
BLUE = RGBColor(0x7F, 0xA8, 0xC9)
GREEN = RGBColor(0x8F, 0xBF, 0x9F)
ORANGE = RGBColor(0xE0, 0xA4, 0x58)
PURPLE = RGBColor(0xA5, 0x8F, 0xD6)
GRAY = RGBColor(0x8A, 0x85, 0x7D)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
PASTELS = [BLUE, GREEN, ORANGE, PURPLE, PINK]

LATIN = "Patrick Hand"
EA = "ZCOOL KuaiLe"


def set_font(run, size, color=BLACK, bold=False, latin=LATIN):
    f = run.font
    f.size = Pt(size)
    f.bold = bold
    f.color.rgb = color
    f.name = latin
    rPr = run._r.get_or_add_rPr()
    ea = rPr.find(qn('a:ea'))
    if ea is None:
        ea = rPr.makeelement(qn('a:ea'), {})
        rPr.append(ea)
    ea.set('typeface', EA)


def new_deck(watermark="@yourname"):
    """Return (prs, slide_factory). slide_factory(footer=None) adds a slide.

    The watermark defaults to the placeholder "@yourname"; pass your own
    handle so published decks carry the right name.
    """
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    def slide_new(footer=None):
        s = prs.slides.add_slide(blank)
        s.background.fill.solid()
        s.background.fill.fore_color.rgb = CREAM
        tb = s.shapes.add_textbox(Inches(11.55), Inches(7.02), Inches(1.5), Inches(0.4))
        p = tb.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.RIGHT
        r = p.add_run(); r.text = watermark
        set_font(r, 13, PINK)
        if footer:
            tb = s.shapes.add_textbox(Inches(0.75), Inches(6.95), Inches(10.5), Inches(0.4))
            p = tb.text_frame.paragraphs[0]
            r = p.add_run(); r.text = footer
            set_font(r, 13, GRAY)
        return s

    return prs, slide_new


def text(s, x, y, w, h, txt, size, color=BLACK, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, latin=LATIN):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for i, line in enumerate(txt.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run(); r.text = line
        set_font(r, size, color, latin=latin)
    return tb


def title(s, txt, y=0.55, size=43, latin=LATIN):
    return text(s, 0.75, y, 11.8, 1.1, txt, size, BLACK, latin=latin)


def rrect(s, x, y, w, h, line, fill=WHITE, lw=2.0, radius=0.12):
    sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                            Inches(x), Inches(y), Inches(w), Inches(h))
    try:
        sh.adjustments[0] = radius
    except Exception:
        pass
    if fill is None:
        sh.fill.background()
    else:
        sh.fill.solid(); sh.fill.fore_color.rgb = fill
    sh.line.color.rgb = line; sh.line.width = Pt(lw)
    sh.shadow.inherit = False
    return sh


def box_text(sh, txt, size, color=BLACK, align=PP_ALIGN.CENTER, latin=LATIN):
    tf = sh.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    for i, line in enumerate(txt.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run(); r.text = line
        set_font(r, size, color, latin=latin)


def arrow_down(s, cx, y, color=BLACK):
    text(s, cx - 0.3, y, 0.6, 0.5, "↓", 26, color, PP_ALIGN.CENTER)


def _baseline(s, x, y, w, color=GRAY):
    ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x), Inches(y),
                                Inches(x + w), Inches(y))
    ln.line.color.rgb = color
    ln.line.width = Pt(1.25)
    ln.shadow.inherit = False
    return ln


def bar_chart(s, data, x, y, w, h, color=BLUE, max_v=None, value_fmt="{:g}",
              label_size=17, value_size=19):
    """Hand-style bar chart: outline-only bars, no gridlines, direct labels.

    data is a list of (label, value). Non-negative values only; a negative
    value raises ValueError. All-zero data draws the baseline and labels and
    skips the bar body. (x, y, w, h) is the whole chart box in inches,
    including room for the value labels above the bars and the category
    labels under the baseline. Values render in the EA face so digits avoid
    the Patrick Hand tau-shaped 7.
    """
    if not data:
        return
    for _, v in data:
        if v < 0:
            raise ValueError(
                f"bar_chart accepts non-negative values only, got {v}"
            )
    top = y + 0.5            # room for value labels
    base = y + h - 0.5       # baseline; category labels go below it
    plot_h = base - top
    if max_v is None:
        max_v = max(v for _, v in data)
    if max_v < 0 or (max_v == 0 and any(v > 0 for _, v in data)):
        raise ValueError(
            f"bar_chart max_v must be positive to scale these values, got {max_v}"
        )
    slot = w / len(data)
    bar_w = min(0.95, slot * 0.52)
    _baseline(s, x, base, w)
    for i, (label, v) in enumerate(data):
        cx = x + slot * i + slot / 2
        bh = plot_h * (v / max_v) if max_v else 0
        if bh:
            sh = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(cx - bar_w / 2),
                                    Inches(base - bh), Inches(bar_w), Inches(bh))
            sh.fill.background()
            sh.line.color.rgb = color
            sh.line.width = Pt(2.0)
            sh.shadow.inherit = False
        text(s, cx - slot / 2, base - bh - 0.48, slot, 0.4,
             value_fmt.format(v), value_size, BLACK, PP_ALIGN.CENTER,
             latin=EA)
        text(s, cx - slot / 2, base + 0.08, slot, 0.4, str(label),
             label_size, BLACK, PP_ALIGN.CENTER)


def line_chart(s, data, x, y, w, h, color=PINK, max_v=None, min_v=0,
               value_fmt="{:g}", label_size=17, value_size=19):
    """Hand-style line chart: thin line, dot markers, values labelled.

    data is a list of (label, value), drawn left to right. Non-negative
    values only; a negative value raises ValueError, as with bar_chart.
    min_v defaults to 0 and must be non-negative. No gridlines and no axis
    box, just a thin baseline. Values render in the EA face so digits avoid
    the Patrick Hand tau-shaped 7.
    """
    if not data:
        return
    for _, v in data:
        if v < 0:
            raise ValueError(
                f"line_chart accepts non-negative values only, got {v}"
            )
    if min_v < 0:
        raise ValueError(
            f"line_chart min_v must be non-negative, got {min_v}"
        )
    top = y + 0.5
    base = y + h - 0.5
    plot_h = base - top
    if max_v is None:
        max_v = max(v for _, v in data)
    if max_v < 0 or (max_v <= min_v and any(v > min_v for _, v in data)):
        raise ValueError(
            "line_chart max_v must be greater than min_v to scale these values, "
            f"got max_v={max_v}, min_v={min_v}"
        )
    span = (max_v - min_v) or 1
    step = w / len(data)
    pts = []
    for i, (label, v) in enumerate(data):
        cx = x + step * i + step / 2
        cy = base - plot_h * ((v - min_v) / span)
        pts.append((cx, cy))
    _baseline(s, x, base, w)
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1),
                                    Inches(y1), Inches(x2), Inches(y2))
        ln.line.color.rgb = color
        ln.line.width = Pt(2.25)
        ln.shadow.inherit = False
    for (cx, cy), (label, v) in zip(pts, data):
        d = 0.1
        dot = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx - d / 2),
                                 Inches(cy - d / 2), Inches(d), Inches(d))
        dot.fill.solid()
        dot.fill.fore_color.rgb = color
        dot.line.fill.background()
        dot.shadow.inherit = False
        text(s, cx - step / 2, cy - 0.52, step, 0.4, value_fmt.format(v),
             value_size, BLACK, PP_ALIGN.CENTER, latin=EA)
        text(s, cx - step / 2, base + 0.08, step, 0.4, str(label),
             label_size, BLACK, PP_ALIGN.CENTER)
