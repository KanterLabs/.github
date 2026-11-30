#!/usr/bin/env python3
"""Build the KanterLabs brand files from Zeus, the KanterLabs lop.

    python3 scripts/build-brand.py

Sources (assets/brand/source/):
    zeus-idle.png   Zeus's front-facing idle frame, cropped from his ChatGPT
                    pet sprite sheet (row 0, frame 0 of the 8 x 11 grid of
                    192 x 208 cells). The full sheet is not committed.
    wordmark.svg    The "Kanter" and "Labs" outlines.

Writes the SVG marks, icons, lockups, and avatar in assets/brand/, then
renders the 1024 px PNGs with rsvg-convert. Needs Pillow and rsvg-convert.
"""
import base64
import io
import re
import subprocess
from pathlib import Path

from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
BRAND = ROOT / 'assets' / 'brand'
SOURCE = BRAND / 'source'

CREAM = '#F6F1E7'
INK = '#141416'
WORD = {
    'light': ('#1B1B1D', '#6E8450'),
    'dark': (CREAM, '#A9BE86'),
}
UPSCALE = 3      # embedded art resolution relative to the source frame
OUTLINE = 2.2    # sticker outline width, in source pixels, for dark themes


def despill(im: Image.Image) -> Image.Image:
    """Pull the magenta chroma-key fringe out of the fur edges."""
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a and r > g + 6 and b > g + 6:
                px[x, y] = (g + 4, g, g + 2, a)
    return im


def zeus(outline: bool) -> Image.Image:
    src = despill(Image.open(SOURCE / 'zeus-idle.png').convert('RGBA'))
    w, h = src.width * UPSCALE, src.height * UPSCALE
    art = src.resize((w, h), Image.LANCZOS)
    art = art.filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=2))
    pad = round(OUTLINE * UPSCALE) + 2
    canvas = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    if outline:
        alpha = Image.new('L', canvas.size, 0)
        alpha.paste(art.getchannel('A'), (pad, pad))
        grow = round(OUTLINE * UPSCALE) * 2 + 1
        ring = alpha.filter(ImageFilter.MaxFilter(grow)).filter(ImageFilter.GaussianBlur(1))
        ring = ring.point(lambda a: 255 if a > 90 else a * 2)
        sticker = Image.new('RGBA', canvas.size, CREAM)
        sticker.putalpha(ring)
        canvas.alpha_composite(sticker)
    canvas.alpha_composite(art, (pad, pad))
    return canvas


def data_uri(im: Image.Image) -> str:
    buf = io.BytesIO()
    im.save(buf, 'PNG', optimize=True)
    return 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()


def image_tag(im: Image.Image, cx: float, bottom: float, height: float) -> str:
    width = height * im.width / im.height
    x, y = cx - width / 2, bottom - height
    return (f'<image x="{x:.1f}" y="{y:.1f}" width="{width:.1f}" height="{height:.1f}" '
            f'preserveAspectRatio="xMidYMid meet" href="{data_uri(im)}"/>')


def svg(view_w: int, body: str, label: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {view_w} 512" '
            f'width="{view_w}" height="512" role="img" aria-label="{label}">\n'
            f'  <title>{label}</title>\n  {body}\n</svg>\n')


def wordmark(theme: str) -> str:
    text = (SOURCE / 'wordmark.svg').read_text()
    kanter, labs = (re.search(rf'id="{i}" d="([^"]+)"', text).group(1) for i in ('kanter', 'labs'))
    a, b = WORD[theme]
    return f'<path fill="{a}" d="{kanter}"/>\n  <path fill="{b}" d="{labs}"/>'


def main() -> None:
    plain, sticker = zeus(False), zeus(True)
    art = {'light': plain, 'dark': sticker}
    rabbit = 'Zeus, the KanterLabs black English lop rabbit'
    files = {}
    for theme in ('light', 'dark'):
        z = art[theme]
        files[f'kanterlabs-mark-{theme}.svg'] = svg(512, image_tag(z, 256, 476, 440), rabbit)
        bg = CREAM if theme == 'light' else INK
        files[f'kanterlabs-icon-{theme}.svg'] = svg(
            512, f'<rect width="512" height="512" rx="112" fill="{bg}"/>\n  '
            + image_tag(z, 256, 462, 404), rabbit)
        files[f'kanterlabs-lockup-{theme}.svg'] = svg(
            1389, image_tag(z, 292, 446, 380) + '\n  ' + wordmark(theme),
            f'KanterLabs: {rabbit}, beside the KanterLabs wordmark')
    files['kanterlabs-avatar.svg'] = svg(
        512, f'<rect width="512" height="512" fill="{CREAM}"/>\n  '
        + image_tag(plain, 256, 470, 400), rabbit)

    for name, text in files.items():
        (BRAND / name).write_text(text)
        print(f'{name}: {len(text) // 1024} KiB')
    for name in ('kanterlabs-avatar', 'kanterlabs-icon-light', 'kanterlabs-icon-dark'):
        subprocess.run(['rsvg-convert', '-w', '1024', '-h', '1024',
                        BRAND / f'{name}.svg', '-o', BRAND / f'{name}.png'], check=True)
        print(f'{name}.png: 1024x1024')


if __name__ == '__main__':
    main()
