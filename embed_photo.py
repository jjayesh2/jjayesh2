"""Embed your photo into assets/header.svg.

Usage:  python embed_photo.py my_photo.jpg

Why base64? GitHub loads README SVGs as images, and images inside them can't
be fetched from other files. Embedding is the only way the photo shows up.
Tip: use a square-ish photo, ideally under 300 KB (resize if it's big).
"""
import base64, mimetypes, re, sys, pathlib

if len(sys.argv) != 2:
    sys.exit("Usage: python embed_photo.py <photo.jpg|png>")

photo = pathlib.Path(sys.argv[1])
mime = mimetypes.guess_type(photo.name)[0] or "image/jpeg"
b64 = base64.b64encode(photo.read_bytes()).decode()

svg_path = pathlib.Path(__file__).parent / "assets" / "header.svg"
svg = svg_path.read_text(encoding="utf-8")

block = (
    "<!--PHOTO_START-->\n"
    '  <g clip-path="url(#circ)">\n'
    f'    <image x="125" y="120" width="210" height="210" preserveAspectRatio="xMidYMid slice" href="data:{mime};base64,{b64}"/>\n'
    "  </g>\n"
    "  <!--PHOTO_END-->"
)
svg = re.sub(r"<!--PHOTO_START-->.*?<!--PHOTO_END-->", block, svg, flags=re.S)
svg_path.write_text(svg, encoding="utf-8")
print("Done. Photo embedded in assets/header.svg")
