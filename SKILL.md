# Poteto-Style PPT

## Know the style

- Read the full style breakdown in [the style notes](references/style-notes.md) before building, and follow the checklist at its end when the deck is for Krypton.

- Copy the look of poteto (Lauren Tan) from her talk All Code Is Slop (Except Mine), with a warm cream paper background, handwritten rounded type, black text and pink as the one accent color.

- This skill is an unofficial style study of poteto's talk slides. It is not her work, and it is not affiliated with or endorsed by her.

- Use low saturation pastel blue, green, orange and purple only as thin outlines on boxes and charts, at most two colors on one slide.

- Write every slide title as a full conclusion sentence rather than a topic label, and keep one point per slide with generous white space.

- Put sources, links, honest caveats and parenthetical asides in a small grey footnote at the bottom of the slide, never in the main body.

- Show bad numbers alongside good ones when data appears, and close the slide with one candid footnote line instead of hiding the weakness.

- Keep a fixed personal watermark in pink at the bottom right of every slide. The helpers default to the placeholder @yourname, so always pass the deck owner's own handle, which is @krypton for Krypton's decks.

## Set up the fonts and tools

- Use Patrick Hand for Latin text and ZCOOL KuaiLe for Chinese text, both free fonts, and set both typefaces on every run because python-pptx only sets the Latin face by default.

- Check the fonts with `fc-list` and install any missing one into ~/.fonts from the Google Fonts sources at https://github.com/google/fonts/raw/main/ofl/patrickhand/PatrickHand-Regular.ttf and https://github.com/google/fonts/raw/main/ofl/zcoolkuaile/ZCOOLKuaiLe-Regular.ttf, then run `fc-cache -f`.

- Install python-pptx into a Python venv when it is missing, and reuse the helpers in [the helper module](scripts/pptx_helpers.py) instead of rewriting layout code.

- Pass latin=EA to the text helpers for any run where digits sit next to Chinese, because Patrick Hand draws the digit 7 like a tau and ZCOOL KuaiLe digits read cleanly.

## Build the deck

- Lay out the cover slide with text on the left and the visual on the right: the big title and a pink subtitle under it, left-aligned on the left half, and one diagram, illustration or mascot-style graphic occupying roughly the right 40 percent of the slide. Never center the cover title, place text over the image, or use a full-bleed picture on the cover.

- Start from the source material the user gave and extract the claims first, then turn each claim into one slide with its title written as the conclusion.

- Draw diagrams with rounded rectangles, thin pastel outlines and simple arrows, and redraw charts in the same hand style with no gridlines, no filled bars and numbers labeled directly beside the marks. Use the bar_chart and line_chart helpers for bar and line data instead of python-pptx's built-in chart types, which cannot match the hand style.

- Order the deck as a hook cover, one framework slide, evidence and data slides, one honest status slide that pairs done with not yet done, and a short next steps close.

- Keep body text minimal because the speaker carries the detail, and let one large number or one diagram be the visual anchor of a data slide.

- Save the deck as PPTX into the working folder for the task, keeping the build script beside it so later edits can rerun it.

## Render, check and deliver

- Convert the PPTX to PDF with LibreOffice headless mode and rasterize pages with `pdftoppm` so the result can be inspected as images.

- Inspect every slide image before delivering, and fix digit rendering, overflow, crowding and any slide that carries more than one point.

- Deliver the PPTX together with the rendered PDF, because the PDF shows the true look even on a machine that lacks the two fonts.

- Tell the user which fonts the deck uses and that both are free to install, so the PPTX also renders correctly when opened elsewhere.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
