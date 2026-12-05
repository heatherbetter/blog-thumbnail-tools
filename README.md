# blog-thumbnail-tools

PIL tools I use to finish blog images. Text and tables are always
rendered with code, never generated, so numbers and wording stay exact.

## contact_sheet.py
Combines a folder of article images into one review sheet
(`*_check.png`). I check logos, broken text, and people counts on the
sheet before delivering a set.

## thumbnail_text.py
Draws the title onto a 1600x1600 thumbnail photo: one uniform title
size, left margin 10%, top 20% kept empty, designated words highlighted
with a #3BB2F5 box, thin sky-blue line at the bottom.

```bash
python contact_sheet.py ./images out_check.png
python thumbnail_text.py photo.jpg "First line|Second line" out.png 핵심
```

Requires Pillow (`pip install pillow`) and a bold Korean font for the
thumbnail renderer.
