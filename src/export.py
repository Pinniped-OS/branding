import os, re, xml.dom.minidom as X
from glyphs import *
from faces import *
from pip import *
from tokens import vfill
from wall import wallpaper
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the repo root
def save(path, svg, title):
    svg = svg.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
    svg = re.sub(r' style="[^"]*"', "", svg, 1) if "position: absolute" in svg else svg
    svg = re.sub(r' (role|aria-label|aria-hidden)="[^"]*"', "", svg)
    svg = re.sub(r"(<svg[^>]*>)", rf"\1<title>{title}</title>", svg, count=1)
    X.parseString(svg)
    p = os.path.join(OUT, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(svg + "\n"); print(path)
save("logo/mark.svg", glyph("A", 256), "Pinniped OS mark")
save("logo/mark-on-light.svg", glyph("A", 256, fg="#0C2A30", ac="#B5680A"), "Pinniped OS mark, for light backgrounds")
save("logo/mark-small.svg", glyph("S", 256), "Pinniped OS mark, small-size cut for 24px and below")
save("logo/mark-small-on-light.svg", glyph("S", 256, fg="#0C2A30"), "Pinniped OS mark, small-size cut, for light backgrounds")
save("logo/favicon.svg", '<svg width="64" height="64" viewBox="0 0 96 96"><rect width="96" height="96" rx="22" fill="#071C21"/><g transform="translate(9.6 9.6) scale(0.8)">' + re.search(r"<svg[^>]*>(.*)</svg>", glyph("S", 96)).group(1) + "</g></svg>", "Pinniped OS favicon")
save("logo/mark-mono-foam.svg", glyph("A", 256, ac="#EAF4F1", wave="#EAF4F1"), "Pinniped OS mark, one colour")
save("logo/mark-mono-abyss.svg", glyph("A", 256, fg="#071C21", ac="#071C21", wave="#071C21"), "Pinniped OS mark, one colour")
inner = lambda **kw: re.search(r"<svg[^>]*>(.*)</svg>", glyph("A", 96, **kw)).group(1)
def app(bg, **kw): return f'<svg width="256" height="256" viewBox="0 0 256 256"><rect width="256" height="256" rx="60" fill="{bg}"/><g transform="translate(28 28) scale(2.0833)">{inner(**kw)}</g></svg>'
save("logo/app-icon.svg", app("#071C21"), "Pinniped OS app icon")
save("logo/app-icon-sea-green.svg", app("#2F8F83", ac="#071C21", wave="#071C21"), "Pinniped OS app icon, Sea Green")
save("logo/app-icon-lantern.svg", app("#F2A541", fg="#071C21", ac="#071C21", wave="#071C21"), "Pinniped OS app icon, Lantern")
from ttf import Font, path as glyph_path
SORA = Font(os.path.join(OUT, "fonts", "Sora[wght].ttf"))
KERN = {(700, "P", "i"): 5}  # the only GPOS pair in the wordmark, measured in a browser
def outline(text, weight, x, y, size=56, track=-1.1):
    """Sora text as path data, so the lockup needs no font installed."""
    d, s, prev = "", size / SORA.upem, None
    for ch in text:
        x += KERN.get((weight, prev, ch), 0) * s
        pts, ends, adv = SORA.instance(SORA.cmap[ord(ch)], [(weight - 400) / 400])
        d += glyph_path(pts, ends, x, y, s); x += adv * s + track; prev = ch
    return d, x
def lockup(fg, os_, **kw):
    a, x = outline("Pinniped ", 700, 128, 86); b, _ = outline("OS", 400, x, 86)
    return f'<svg width="540" height="120" viewBox="0 0 540 120"><g transform="translate(8 12)">{inner(fg=fg, **kw)}</g><path d="{a}" fill="{fg}"/><path d="{b}" fill="{os_}"/></svg>'
save("logo/lockup.svg", lockup("#EAF4F1", "#6FC3B5"), "Pinniped OS")
save("logo/lockup-on-light.svg", lockup("#0C2A30", "#1F6B62", ac="#B5680A"), "Pinniped OS")
for p in POSES: save(f"mascot/pip-{p}.svg", pip(p, 480), f"Pip, {POSES[p][0].lower()}")
for v in V: save(f"variants/{v}.svg", face(v, 256), f"Pinniped OS {V[v][0]}")
L = lambda svg, w, h: svg.replace("<svg ", f'<svg width="{w}" height="{h}" ', 1)
save("wallpapers/kelp-forest-day.svg", L(wallpaper(mode="day", fill=False), 2880, 1800), "Kelp forest, day")
save("wallpapers/kelp-forest-night.svg", L(wallpaper(fill=False), 2880, 1800), "Kelp forest, night")
save("wallpapers/kelp-forest-day-portrait.svg", L(wallpaper(mode="day", portrait=True, fill=False), 1080, 2340), "Kelp forest, day, for phones")
save("wallpapers/kelp-forest-night-portrait.svg", L(wallpaper(portrait=True, fill=False), 1080, 2340), "Kelp forest, night, for phones")
for v in ("ringed", "hooded", "leopard"): save(f"wallpapers/kelp-forest-{v}.svg", L(wallpaper(vfill(v), fill=False), 2880, 1800), f"Kelp forest, {V[v][0]} tint")

# preview.html: every exported file on one page, plus links to the design boards.
SECTIONS = (("Logo", "logo"), ("Pip", "mascot"), ("Seals", "variants"), ("Wallpapers", "wallpapers"))
def fig(path):
    light = "on-light" in path or "abyss" in path
    return f'<figure{' class="l"' if light else ""}><img src="{path}" alt=""><figcaption>{path}</figcaption></figure>'
body = ""
for h, d in SECTIONS:
    files = sorted(f for f in os.listdir(os.path.join(OUT, d)) if f.endswith(".svg"))
    body += f'<h2>{h}</h2><div class="g">' + "".join(fig(f"{d}/{f}") for f in files) + "</div>\n"
boards = sorted(f for f in os.listdir(os.path.join(OUT, "design")) if f.endswith(".html")) if os.path.isdir(os.path.join(OUT, "design")) else []
if boards:
    body += "<h2>Design boards</h2><ul>" + "".join(f'<li><a href="design/{b}">{b[:-5]}</a></li>' for b in boards) + "</ul>\n"
CSS = ("body{margin:0;background:#0C2A30;color:#EAF4F1;font:15px Inter,system-ui,sans-serif;padding:32px}h1,h2{font-family:Sora,sans-serif}h2{margin-top:36px}"
       "a{color:#6FC3B5}.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:14px}"
       "figure{margin:0;background:#071C21;border:1px solid #1F4A52;border-radius:14px;padding:14px;display:flex;flex-direction:column;gap:8px}"
       "figure.l{background:#EAF4F1}figure img{width:100%;height:150px;object-fit:contain}"
       'figcaption{font:12px "JetBrains Mono",monospace;color:#B7D2CD}figure.l figcaption{color:#0C2A30}')
open(os.path.join(OUT, "preview.html"), "w").write(
    '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
    f'<title>Pinniped OS branding assets</title><style>{CSS}</style></head><body><main><h1>Pinniped OS branding assets</h1>\n{body}</main></body></html>\n')
print("preview.html")
