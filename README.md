# poteto-ppt-style

An AI-agent skill by Krypton for building presentation decks in the style of poteto (Lauren Tan)'s talk slides: cream paper background, handwritten rounded fonts, conclusion-sentence titles, one point per slide, hand-drawn style charts and honest footnote asides.

> Unofficial style study. This repository is not the work of Lauren Tan, and it is not affiliated with or endorsed by her.

## Contents

- `SKILL.md` — the method: style rules, font setup, build steps, render and delivery checks
- `skill.yaml` — skill descriptor
- `scripts/pptx_helpers.py` — python-pptx helpers with the palette, fonts and layout primitives baked in, including hand-style bar and line charts
- `scripts/example_deck.py` — a two-slide smoke example that exercises the helpers
- `references/style-notes.md` — the full style breakdown of the original talk slides
- `LICENSE` — MIT license for this repository's code and text

## Fonts

Both fonts are free, referenced by name, and not bundled. Patrick Hand and ZCOOL KuaiLe are each under the SIL Open Font License 1.1:

- ZCOOL KuaiLe （站酷快乐体） for Chinese text
- Patrick Hand for Latin text

See `SKILL.md` for download sources and install steps.

## Credit

The slide style comes from poteto (Lauren Tan, @poteto) and her AI Engineer Code Summit talk "All Code Is Slop (Except Mine)" (2026-11-14). Thank you, poteto, for a style worth studying.

This repository is an independent style study and tooling built from that public talk. It is not her work, it is not affiliated with or endorsed by her, and none of her slide images are included.

## Watermark

Every slide carries a small pink watermark at the bottom right. The helpers default to the placeholder `@yourname`; pass your own handle, for example `new_deck(watermark="@you")`, so decks you publish carry your name, not someone else's.

## License

MIT, see `LICENSE`. The license covers this repository's code and text only. The talk and its slides belong to Lauren Tan and are not part of this repository. Patrick Hand and ZCOOL KuaiLe are not bundled; each remains under the SIL Open Font License 1.1.
