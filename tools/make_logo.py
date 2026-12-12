"""Draws the Union Room logo, wordmark logo and favicons.

A doorway (the room) with three people gathered in it. The wordmark is set in
Archivo ExtraBold (SIL Open Font License) and turned into outlines, so the SVG
needs no font. Run with fontTools installed:

    python tools/make_logo.py /path/to/Archivo[wdth,wght].ttf

Writes static/src/img/ (logo.svg, logo.png, mark.svg) and the favicons; the
PNGs come from rsvg-convert, the .ico from Pillow.
"""
import io
import subprocess
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image

EVERGREEN = "#1F3D36"
MARIGOLD = "#E8A33D"
PAPER = "#F7F3EA"

HERE = Path(__file__).resolve().parent.parent
IMG = HERE / "static" / "src" / "img"


def mark(x=0, y=0, s=1.0, door=EVERGREEN, people=PAPER):
    """The mark in a 100x100 box, moved to x, y and scaled by s. On a dark
    background: a light door with dark people (door=PAPER, people=EVERGREEN)."""
    return f"""<g transform="translate({x} {y}) scale({s})">
    <clipPath id="ur-door"><path d="M12 94V46a38 38 0 0 1 76 0v48z"/></clipPath>
    <path d="M12 94V46a38 38 0 0 1 76 0v48z" fill="{door}"/>
    <g clip-path="url(#ur-door)">
    <circle cx="29" cy="61" r="7.5" fill="{people}"/>
    <path d="M16 96c0-17 6-23 13-23s13 6 13 23z" fill="{people}"/>
    <circle cx="71" cy="61" r="7.5" fill="{people}"/>
    <path d="M58 96c0-17 6-23 13-23s13 6 13 23z" fill="{people}"/>
    <g fill="{MARIGOLD}" stroke="{door}" stroke-width="3.5" paint-order="stroke">
      <circle cx="50" cy="50" r="10"/>
      <path d="M32 96c0-22 8-30 18-30s18 8 18 30z"/>
    </g>
    </g>
  </g>"""


def text_path(font, text, x, baseline, size):
    """Outlines of `text`, left edge x, on `baseline`, `size` px tall em."""
    glyphs = font.getGlyphSet()
    cmap = font.getBestCmap()
    scale = size / font["head"].unitsPerEm
    pen = SVGPathPen(glyphs)
    cursor = 0
    for ch in text:
        name = cmap[ord(ch)]
        glyphs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, x + cursor * scale, baseline)))
        cursor += font["hmtx"][name][0]
    return pen.getCommands(), cursor * scale


def main(font_path):
    font = instantiateVariableFont(TTFont(font_path), {"wght": 800, "wdth": 100})
    IMG.mkdir(parents=True, exist_ok=True)

    (IMG / "mark.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{mark()}</svg>\n')

    words, width = text_path(font, "Union Room", 118, 70, 54)
    total = int(118 + width + 8)
    logo = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total} 100" '
            f'role="img" aria-label="Union Room">{mark()}'
            f'<path d="{words}" fill="{EVERGREEN}"/></svg>\n')
    (IMG / "logo.svg").write_text(logo)
    # The same logo for dark backgrounds (the footer): light wordmark.
    (IMG / "logo_light.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total} 100" '
        f'role="img" aria-label="Union Room">{mark(door=PAPER, people=EVERGREEN)}'
        f'<path d="{words}" fill="{PAPER}"/></svg>\n')

    def png(svg, out, height=None, width=None):
        args = ["rsvg-convert", str(svg), "-o", str(out)]
        if height:
            args += ["-h", str(height)]
        if width:
            args += ["-w", str(width)]
        subprocess.run(args, check=True)

    png(IMG / "logo.svg", IMG / "logo.png", height=200)
    png(IMG / "mark.svg", IMG / "favicon.png", width=512)
    png(IMG / "mark.svg", HERE / "static" / "description" / "icon.png", width=256)
    big = Image.open(IMG / "favicon.png").convert("RGBA")
    big.save(IMG / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
    print("wrote", ", ".join(sorted(p.name for p in IMG.iterdir())))


if __name__ == "__main__":
    main(sys.argv[1])
