"""Rasterise the SVG sources into dist/: PNG app icons, favicon.ico, the social card, Pip, the wallpapers and the Plymouth theme.

Needs rsvg-convert (librsvg). CI runs this and publishes dist/ with each release;
the PNGs aren't committed, because their bytes depend on the librsvg version.
"""
import os, shutil, struct, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")

def png(src, out, w, h=None):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cmd = ["rsvg-convert", "-w", str(w)] + (["-h", str(h)] if h else []) + ["-o", out, os.path.join(ROOT, src)]
    subprocess.run(cmd, check=True)
    print(os.path.relpath(out, ROOT))

def ico(pngs, out):
    """An ICO that stores each size as PNG, which every current browser and OS reads."""
    data = [open(p, "rb").read() for p in pngs]
    sizes = [struct.unpack(">II", d[16:24]) for d in data]
    head = struct.pack("<HHH", 0, 1, len(data))
    off = 6 + 16 * len(data)
    entries = b""
    for (w, h), d in zip(sizes, data):
        entries += struct.pack("<BBBBHHII", w % 256, h % 256, 0, 0, 1, 32, len(d), off)
        off += len(d)
    open(out, "wb").write(head + entries + b"".join(data))
    print(os.path.relpath(out, ROOT))

if not shutil.which("rsvg-convert"):
    sys.exit("rsvg-convert not found: install librsvg2-tools (Fedora) or librsvg2-bin (Debian, Ubuntu)")
shutil.rmtree(DIST, ignore_errors=True)
for s in (16, 24, 32, 48, 64, 128, 256, 512):
    src = "logo/app-icon-small.svg" if s <= 24 else "logo/app-icon.svg"
    png(src, f"{DIST}/icons/pinniped-os-{s}.png", s)
fav = []
for s in (16, 32, 48):
    p = f"{DIST}/favicon/favicon-{s}.png"; png("logo/favicon.svg", p, s); fav.append(p)
ico(fav, f"{DIST}/favicon.ico")
png("social/card.svg", f"{DIST}/social/card.png", 1200, 630)
for mood in ("hello", "wave", "lantern", "oops", "snooze"):
    for s in (256, 512):
        png(f"mascot/pip-{mood}.svg", f"{DIST}/mascot/pip-{mood}-{s}.png", s)
        png(f"mascot/pip-{mood}-on-light.svg", f"{DIST}/mascot/pip-{mood}-on-light-{s}.png", s)

import re
for f in sorted(os.listdir(os.path.join(ROOT, "wallpapers"))):
    if f.endswith(".svg"):
        w, h = re.search(r'width="(\d+)" height="(\d+)"', open(os.path.join(ROOT, "wallpapers", f)).read()).groups()
        png(f"wallpapers/{f}", f"{DIST}/wallpapers/{f[:-4]}.png", w, h)

# The licence files, so the zip is complete on its own.
for f in ("LICENSE.md", "TRADEMARKS.md", "LICENSES"):
    src = os.path.join(ROOT, f)
    (shutil.copytree if os.path.isdir(src) else shutil.copy)(src, os.path.join(DIST, f))
    print(f"dist/{f}")

# The Plymouth theme: the script and .plymouth file from plymouth/pinniped/,
# with its images rendered at 3x so the script can scale them down for any screen.
import tempfile
from glyphs import glyph
from tokens import ABYSS, CONTROL, FOAM, KELP, LANTERN, LINE

PLY = f"{DIST}/plymouth/pinniped"
os.makedirs(PLY, exist_ok=True)
for f in ("pinniped.plymouth", "pinniped.script"):
    shutil.copy(os.path.join(ROOT, "plymouth", "pinniped", f), PLY)

def svg_png(svg, out, w):
    with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False) as t:
        t.write(svg.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1))
    try:
        png(t.name, out, w)
    finally:
        os.unlink(t.name)

svg_png(glyph("A", 512, bg=ABYSS), f"{PLY}/mark.png", 512)
WAVE = "M4 12q10-9 20 0t20 0 20 0 20 0 20 0 20 0 20 0 20 0"
FRAMES, LIT = 32, 48
for i in range(FRAMES):
    a = -LIT + i * (168 + LIT) / FRAMES
    svg_png(f'<svg width="168" height="20" viewBox="0 0 168 20"><path d="{WAVE}" fill="none" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
            f'<clipPath id="c"><rect x="{a:.2f}" width="{LIT + 4}" height="20"/></clipPath>'
            f'<path clip-path="url(#c)" d="{WAVE}" fill="none" stroke="{KELP}" stroke-width="5" stroke-linecap="round"/></svg>',
            f"{PLY}/swell-{i}.png", 504)
svg_png(f'<svg width="334" height="62" viewBox="0 0 334 62"><rect x="1.5" y="1.5" width="331" height="59" rx="14.5" fill="none" stroke="{LANTERN}" stroke-width="3"/>'
        f'<rect x="6" y="6" width="322" height="50" rx="10" fill="{ABYSS}" stroke="{CONTROL}" stroke-width="2"/></svg>', f"{PLY}/entry.png", 1002)
svg_png(f'<svg width="14" height="14" viewBox="0 0 14 14"><circle cx="7" cy="7" r="5" fill="{FOAM}"/></svg>', f"{PLY}/bullet.png", 42)
