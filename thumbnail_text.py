"""Render title text on a square blog thumbnail with PIL.

Thumbnail text is never left to an image generator: the title is drawn
with code so the wording, size, and highlight boxes are exact.

- Canvas: 1600x1600, photo full-bleed with a dark overlay
- Title: one uniform font size, left-aligned, 10% left margin
- Only the designated words get a sky-blue (#3BB2F5) highlight box
- One small white sub line, thin sky-blue line at the bottom

Usage:
    python thumbnail_text.py photo.jpg "Title line one|Title line two" out.png
"""

import sys
from PIL import Image, ImageDraw, ImageFont

HIGHLIGHT = (59, 178, 245)  # #3BB2F5
FONT = "NanumSquareNeo_eHv.ttf"  # path to a bold Korean font


def draw_highlighted(draw, xy, text, font, highlight_words):
    x, y = xy
    for word in text.split(" "):
        w = draw.textlength(word + " ", font=font)
        if word in highlight_words:
            draw.rectangle([x - 6, y + 6, x + w - 14, y + font.size + 16], fill=HIGHLIGHT)
            draw.text((x, y), word, font=font, fill="black")
        else:
            draw.text((x, y), word, font=font, fill="white")
        x += w
    return y + font.size + 30


def main():
    photo_path, title, out = sys.argv[1], sys.argv[2], sys.argv[3]
    highlight = sys.argv[4].split(",") if len(sys.argv) > 4 else []
    im = Image.open(photo_path).convert("RGB").resize((1600, 1600))
    overlay = Image.new("RGB", (1600, 1600), "black")
    im = Image.blend(im, overlay, 0.20)
    draw = ImageDraw.Draw(im)
    font = ImageFont.truetype(FONT, 185)
    y = 320  # top 20% stays empty
    for line in title.split("|"):
        y = draw_highlighted(draw, (160, y), line, font, highlight)
    draw.rectangle([0, 1600 - 18, 1600, 1600], fill=HIGHLIGHT)
    im.save(out)
    print(f"saved {out}")


if __name__ == "__main__":
    main()
