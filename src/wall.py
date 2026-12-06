from tokens import *

# Kelp forest wallpaper. Night: dark water, a pale moon. Day: shallow water,
# light shafts from the surface. Portrait for phones. Kelp strands use control
# points that scale with their height, so short strands never fold back.
DAY = {"sky": ("#3E9C92", "#1B5E63"), "bands": ("#1E6A6C", "#185A5E", "#124A50"), "floor": "#0E3B40", "bubble": FOAM}
NIGHT = {"sky": (KELP_NIGHT, "#0A2328"), "bands": ("#103940", "#0E3138", "#0B2A30"), "floor": ABYSS, "bubble": KELP}

def strand(x, base, h, w, tint, o):
    a, b = h * 0.55, h - h * 0.55
    return (f'<path d="M{x} {base}c-{w * 1.2:.0f} -{a * 0.35:.0f} {w * 1.2:.0f} -{a * 0.65:.0f} 0 -{a:.0f}'
            f's{w * 1.2:.0f} -{b * 0.65:.0f} 0 -{b:.0f}" fill="none" stroke="{tint}" stroke-width="{w}" stroke-linecap="round" opacity="{o}"/>')

def band(y, amp, W, H, fill):
    seg = W / 4
    return f'<path d="M0 {y}q{seg / 2:.0f}-{amp} {seg:.0f} 0t{seg:.0f} 0 {seg:.0f} 0 {seg:.0f} 0V{H}H0z" fill="{fill}"/>'

def wallpaper(tint=SEA_GREEN, mode="night", portrait=False, fill=True):
    W, H = (900, 1950) if portrait else (1440, 900)
    P = DAY if mode == "day" else NIGHT
    sx, sy = W / 1440, H / 900
    g = f'<defs><linearGradient id="sky-{mode}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{P["sky"][0]}"/><stop offset="1" stop-color="{P["sky"][1]}"/></linearGradient></defs>'
    top = ""
    if mode == "day":
        top = "".join(f'<path d="M{x * sx:.0f} 0l{60 * sx:.0f} 0 {160 * sx:.0f} {H * 0.7:.0f}h-{90 * sx:.0f}z" fill="{FOAM}" opacity="{o}"/>' for x, o in ((260, .10), (620, .07), (980, .09)))
    elif not portrait:
        top = f'<circle cx="{W * 0.75:.0f}" cy="{H * 0.22:.0f}" r="{70 * min(sx, sy) if not portrait else 80:.0f}" fill="{SPRAY}" opacity="0.85"/>'
    b1, b2, b3 = P["bands"]
    kelp = "".join(strand(x * W, H, h * H, w, tint, o) for x, h, w, o in ((.08, .62, 26, .55), (.18, .45, 18, .4), (.82, .68, 30, .55), (.93, .5, 20, .4), (.49, .3, 14, .3)))
    bubbles = "".join(f'<circle cx="{x * W:.0f}" cy="{y * H:.0f}" r="{r}" fill="{P["bubble"]}" opacity="0.45"/>' for x, y, r in ((.29, .42, 7), (.31, .38, 4), (.65, .62, 6), (.66, .57, 3)))
    style = ' style="position: absolute; inset: 0; width: 100%; height: 100%"' if fill else ""
    return (f'<svg aria-hidden="true" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice"{style}>{g}<rect width="{W}" height="{H}" fill="url(#sky-{mode})"/>{top}'
            f'{band(H * .33, 70 * sy, W, H, b1)}{band(H * .52, 60 * sy, W, H, b2)}{kelp}{band(H * .78, 50 * sy, W, H, P["floor"])}{bubbles}</svg>')
