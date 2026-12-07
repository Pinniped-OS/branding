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
for p in POSES: save(f"mascot/pip-{p}-on-light.svg", pip(p, 480, light=True), f"Pip, {POSES[p][0].lower()}, for light backgrounds")
for v in V: save(f"variants/{v}.svg", face(v, 256), f"Pinniped OS {V[v][0]}")
L = lambda svg, w, h: svg.replace("<svg ", f'<svg width="{w}" height="{h}" ', 1)
save("wallpapers/kelp-forest-day.svg", L(wallpaper(mode="day", fill=False), 2880, 1800), "Kelp forest, day")
save("wallpapers/kelp-forest-night.svg", L(wallpaper(fill=False), 2880, 1800), "Kelp forest, night")
save("wallpapers/kelp-forest-day-portrait.svg", L(wallpaper(mode="day", portrait=True, fill=False), 1080, 2340), "Kelp forest, day, for phones")
save("wallpapers/kelp-forest-night-portrait.svg", L(wallpaper(portrait=True, fill=False), 1080, 2340), "Kelp forest, night, for phones")
for v in ("ringed", "hooded", "leopard"):
    n = V[v][0]
    save(f"wallpapers/kelp-forest-{v}.svg", L(wallpaper(vfill(v), fill=False), 2880, 1800), f"Kelp forest, {n} tint")
    save(f"wallpapers/kelp-forest-{v}-day.svg", L(wallpaper(vfill(v), mode="day", fill=False), 2880, 1800), f"Kelp forest, day, {n} tint")
    save(f"wallpapers/kelp-forest-{v}-portrait.svg", L(wallpaper(vfill(v), portrait=True, fill=False), 1080, 2340), f"Kelp forest, {n} tint, for phones")
    save(f"wallpapers/kelp-forest-{v}-day-portrait.svg", L(wallpaper(vfill(v), mode="day", portrait=True, fill=False), 1080, 2340), f"Kelp forest, day, {n} tint, for phones")

# The app icon with the small cut, for 24px and below.
save("logo/app-icon-small.svg", f'<svg width="256" height="256" viewBox="0 0 256 256"><rect width="256" height="256" rx="60" fill="#071C21"/><g transform="translate(28 28) scale(2.0833)">' + re.search(r"<svg[^>]*>(.*)</svg>", glyph("S", 96)).group(1) + "</g></svg>", "Pinniped OS app icon, small-size cut")

# The symbolic icon (hicolor/symbolic/apps) and the fastfetch logo, both from the small cut.
from smallcut import symbolic, ART
save("logo/pinniped-os-symbolic.svg", symbolic(), "Pinniped OS")
os.makedirs(os.path.join(OUT, "terminal"), exist_ok=True)
open(os.path.join(OUT, "terminal", "fastfetch.txt"), "w").write(ART); print("terminal/fastfetch.txt")
open(os.path.join(OUT, "terminal", "pinniped.txt"), "w").write(ART.replace("$1", "").replace("$2", "")); print("terminal/pinniped.txt")

import tokens as TK
from tokens_out import write as write_tokens
write_tokens(OUT)

# README badges. Live text in a monospace stack, like shields.io badges, so they stay editable;
# JetBrains Mono and most fallbacks advance 0.6em per character.
def badge(left, right, bg, fg, border=None, style="solid"):
    cw, pad, h = 7.2, 9, 24
    lw, rw = pad * 2 + len(left) * cw, pad * 2 + len(right) * cw
    w = lw + rw
    dash = {"dashed": ' stroke-dasharray="4 3"', "dotted": ' stroke-dasharray="1.5 2.5" stroke-linecap="round"'}.get(style, "")
    edge = (f'<path d="M{lw:.1f} 0.75H{w - 6:.1f}a5.25 5.25 0 0 1 5.25 5.25v12a5.25 5.25 0 0 1-5.25 5.25H{lw:.1f}" fill="none" stroke="{border}" stroke-width="1.5"{dash}/>' if border else "")
    font = "font-family=\"'JetBrains Mono', ui-monospace, 'DejaVu Sans Mono', monospace\" font-size=\"12\""
    return (f'<svg width="{w:.0f}" height="{h}" viewBox="0 0 {w:.1f} {h}"><clipPath id="r"><rect width="{w:.1f}" height="{h}" rx="6"/></clipPath>'
            f'<g clip-path="url(#r)"><rect width="{lw:.1f}" height="{h}" fill="{TK.SHOAL}"/><rect x="{lw:.1f}" width="{rw:.1f}" height="{h}" fill="{bg}"/></g>{edge}'
            f'<g {font}><text x="{pad}" y="16" fill="{TK.FOAM}">{left}</text><text x="{lw + pad:.1f}" y="16" fill="{fg}" font-weight="600">{right}</text></g></svg>')
for v in V:
    save(f"badges/{v}.svg", badge("pinniped", v, TK.ABYSS, TK.vtext(v), TK.CONTROL), f"pinniped: {v}")
for k, (label, fill, text, bd, sty) in TK.STATUS.items():
    clear = fill == "transparent"
    save(f"badges/status-{k}.svg", badge("device", label[0].lower() + label[1:], TK.ABYSS if clear else fill, text, bd if clear else None, sty), f"device: {label[0].lower() + label[1:]}")
save("badges/signed-cosign.svg", badge("signed", "cosign", TK.KELP, TK.ABYSS), "signed: cosign")

# The social card, 1200 x 630, for link previews. All text is outlined so it rasterises the same anywhere.
def nest(svg, x, y, w):
    vb = re.search(r'viewBox="([^"]+)"', svg).group(1); vw, vh = (float(n) for n in vb.split()[2:])
    body = re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S).group(1)
    return f'<svg x="{x}" y="{y}" width="{w}" height="{w * vh / vw:.1f}" viewBox="{vb}">{body}</svg>'
wm_a, wm_x = outline("Pinniped ", 700, 96, 340, size=76, track=-1.52)
wm_b, _ = outline("OS", 400, wm_x, 340, size=76, track=-1.52)
tag, _ = outline("At home on every shore.", 400, 98, 410, size=36, track=0)
waves = "".join(f'<path d="M0 {y}q75-{a} 150 0t150 0 150 0 150 0 150 0 150 0 150 0 150 0V630H0z" fill="{TK.SEA_GREEN}" opacity="{o}"/>' for y, a, o in ((524, 28, .35), (572, 24, .6)))
save("social/card.svg",
     f'<svg width="1200" height="630" viewBox="0 0 1200 630"><defs><linearGradient id="g" x1="0" y1="0" x2="0.34" y2="1"><stop offset="0" stop-color="{TK.KELP_NIGHT}"/><stop offset="1" stop-color="{TK.ABYSS}"/></linearGradient></defs>'
     f'<rect width="1200" height="630" fill="url(#g)"/>{waves}{nest(glyph("A", 144), 96, 108, 144)}'
     f'<path d="{wm_a}" fill="{TK.FOAM}"/><path d="{wm_b}" fill="{TK.KELP}"/><path d="{tag}" fill="{TK.SPRAY}"/>'
     f'{nest(pip("hello", 460), 704, 273, 460)}</svg>', "Pinniped OS: at home on every shore")

# preview.html: every exported file on one page, plus links to the design boards.
SECTIONS = (("Logo", "logo"), ("Pip", "mascot"), ("Seals", "variants"), ("Badges", "badges"), ("Social card", "social"), ("Wallpapers", "wallpapers"))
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
