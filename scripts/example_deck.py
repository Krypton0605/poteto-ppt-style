"""Smoke-build a two-slide poteto-style deck with the local helpers.

python-pptx is required and is not declared in this repo (no requirements.txt).
Install it yourself before running, for example: pip install python-pptx

Fonts and LibreOffice are not required. This script only writes a PPTX; the
typeface names are stored in the file and render when Patrick Hand and
ZCOOL KuaiLe are installed on the machine that opens the deck.

Output (overwritten on each run, not part of the repo):
    scripts/example-deck.pptx
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pptx_helpers import new_deck, title  # noqa: E402

# Saved next to this script.
OUT = Path(__file__).resolve().parent / "example-deck.pptx"


def main():
    # Placeholder watermark: replace "@yourname" with your own handle.
    prs, new_slide = new_deck(watermark="@yourname")

    slide = new_slide(footer="smoke check: cream background, footnote, watermark")
    title(slide, "the helpers write a deck without a local font install")

    slide = new_slide(footer="(one honest aside is enough)")
    title(slide, "a second slide still carries the same watermark")

    prs.save(str(OUT))
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
