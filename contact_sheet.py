"""Build one contact-sheet image from a folder of article images.

Every image set I deliver gets a single combined sheet (filename ending
in _check.png) so the whole set can be reviewed at a glance: logos,
broken text, and people counts are checked on the sheet first.

Usage:
    python contact_sheet.py ./images out_check.png
"""

import sys
from pathlib import Path
from PIL import Image

COLS = 3
CELL_W = 640


def main():
    src = Path(sys.argv[1])
    out = sys.argv[2] if len(sys.argv) > 2 else "contact_check.png"
    files = sorted(p for p in src.iterdir()
                   if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"})
    if not files:
        print("no images found")
        return
    thumbs = []
    for f in files:
        im = Image.open(f).convert("RGB")
        h = int(im.height * CELL_W / im.width)
        thumbs.append(im.resize((CELL_W, h)))
    cell_h = max(t.height for t in thumbs)
    rows = (len(thumbs) + COLS - 1) // COLS
    sheet = Image.new("RGB", (COLS * CELL_W, rows * cell_h), "white")
    for i, t in enumerate(thumbs):
        x = (i % COLS) * CELL_W
        y = (i // COLS) * cell_h
        sheet.paste(t, (x, y))
    sheet.save(out)
    print(f"{len(files)} images -> {out} ({sheet.width}x{sheet.height})")


if __name__ == "__main__":
    main()
