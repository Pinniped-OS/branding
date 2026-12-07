"""The small-size cut of the mark as filled outlines: the symbolic icon and the terminal art.

The small cut (glyphs.py, k="S") is two stroked paths on a 96-unit artboard: the P,
14 units wide, and a two-crest swell, 9 units wide. Symbolic icons are recoloured
by setting their fill, so strokes have to become filled shapes. The P is a stem
capsule and a ring; with the default nonzero fill rule their overlap stays filled
and the ring's inner contour, wound the other way, stays a hole.
"""
import math

P_HALF, WAVE_HALF = 7, 4.5
STEM = "M23 32a7 7 0 0 1 14 0V64a7 7 0 0 1-14 0z"
RING = ("M23 44V32A17 17 0 0 1 40 15H48A23 23 0 0 1 48 61H40A17 17 0 0 1 23 44z"
        "M37 44A3 3 0 0 0 40 47H48A9 9 0 0 0 48 29H40A3 3 0 0 0 37 32z")

def wave_points(n=24):
    """The swell's centre line, M10 85 q12.7-9 25.3 0 t25.3 0 25.4 0, as points with unit normals."""
    segs, x, sign = ((25.3,), (25.3,), (25.4,)), 10.0, -1
    pts = []
    for (w,) in segs:
        cx, cy = x + w / 2, 85 + 9 * sign  # each smooth "t" reflects the last control point
        for i in range(n + (1 if w == 25.4 else 0)):
            t = i / n
            px = (1 - t) ** 2 * x + 2 * (1 - t) * t * cx + t * t * (x + w)
            py = (1 - t) ** 2 * 85 + 2 * (1 - t) * t * cy + t * t * 85
            dx = 2 * (1 - t) * (cx - x) + 2 * t * (x + w - cx)
            dy = 2 * (1 - t) * (cy - 85) + 2 * t * (85 - cy)
            m = math.hypot(dx, dy)
            pts.append((px, py, -dy / m, dx / m))
        x, sign = x + w, -sign
    return pts

def wave_outline():
    pts = wave_points()
    h = WAVE_HALF
    top = [(x + nx * h, y + ny * h) for x, y, nx, ny in pts]
    bot = [(x - nx * h, y - ny * h) for x, y, nx, ny in reversed(pts)]
    f = lambda p: f"{p[0]:.2f} {p[1]:.2f}"
    # Round caps: a half circle from one side to the other at each end.
    return ("M" + f(top[0]) + "L" + "L".join(f(p) for p in top[1:]) +
            f"A{h} {h} 0 0 0 " + f(bot[0]) + "L" + "L".join(f(p) for p in bot[1:]) +
            f"A{h} {h} 0 0 0 " + f(top[0]) + "z")

def symbolic(colour="#2e3436"):
    """A 16px symbolic icon for the hicolor theme: one colour, fills only."""
    return (f'<svg width="16" height="16" viewBox="0 0 96 96">'
            f'<path d="{STEM}{RING}{wave_outline()}" fill="{colour}"/></svg>')

# Terminal art for fastfetch: drawn by hand on the small cut, in half blocks so each
# character is two square-ish pixels. $1 is the P (Foam), $2 the swell (Sea Green).
ART = """\
$1       ▄▄████▄▄
$1      ███████████
$1     ████▀   ▀████
$1     ████     ████
$1     ████▄▄▄▄████▀
$1     ███████████▀
$1     ████▀▀▀▀▀
$1     ▀██▀
$2   ▄▄▄▄          ▄▄▄▄
$2 ▄██▀▀██▄      ▄██▀▀██▄
$2 ▀▀     ▀██▄▄██▀     ▀▀
"""

if __name__ == "__main__":
    print(ART.replace("$1", "").replace("$2", ""))
