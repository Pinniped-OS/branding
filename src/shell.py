"""Stock-looking shell chrome. Inside GNOME, Phosh and Plasma the shells keep
their own look and accent; Pinniped shows up only in the mark, the wallpaper,
the seal badges and its own System Image app."""
from tokens import *
from glyphs import glyph
from faces import face, V

# libadwaita dark, and GNOME's teal accent, which Pinniped sets as the default.
ADW = {"win": "#242428", "head": "#2E2E32", "card": "#36363A", "side": "#2A2A2E", "fg": "#FFFFFF", "dim": "#C0C0C4", "line": "#46464A",
       "accent_bg": "#2190A4", "accent": "#5BC4D6", "shade": "rgba(0,0,0,0.55)"}
# Breeze Dark and Breeze's highlight blue.
BRZ = {"win": "#202326", "view": "#141618", "panel": "#1B1E20", "fg": "#FCFCFC", "dim": "#BDC3C7", "line": "#3B4045",
       "accent": "#3DAEE9", "sel": "#2C5A75"}

ic = lambda d, s=24, sw=2: f'<svg aria-hidden="true" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
ICON = {
 "wifi": '<path d="M2 9a15 15 0 0 1 20 0M5.5 12.5a10 10 0 0 1 13 0M9 16a5 5 0 0 1 6 0"/><circle cx="12" cy="19" r="1"/>',
 "cell": '<path d="M4 20v-3M9 20v-7M14 20V9M19 20V4"/>',
 "bt": '<path d="M7 7l10 10-5 4V3l5 4L7 17"/>',
 "torch": '<path d="M8 3h8v4l-2 3v11h-4V10L8 7z"/>',
 "rotate": '<path d="M4 12a8 8 0 0 1 14-5l2 2M20 4v5h-5M20 12a8 8 0 0 1-14 5l-2-2M4 20v-5h5"/>',
 "moon": '<path d="M20 14A8 8 0 1 1 10 4a6 6 0 0 0 10 10z"/>',
 "bell": '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4zM10 20a2 2 0 0 0 4 0"/>',
 "phone": '<path d="M5 4h4l2 5-3 2a12 12 0 0 0 5 5l2-3 5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
 "chat": '<path d="M4 5h16v11H9l-5 4z"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
 "camera": '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
 "term": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9l3 3-3 3M13 15h4"/>',
 "folder": '<path d="M3 6h7l2 3h9v10H3z"/>',
 "bag": '<path d="M5 8h14l-1 12H6zM9 8V6a3 3 0 0 1 6 0v2"/>',
 "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/>',
 "map": '<path d="M12 21s-6-6-6-11a6 6 0 0 1 12 0c0 5-6 11-6 11z"/><circle cx="12" cy="10" r="2"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "music": '<path d="M9 18V5l11-2v13"/><circle cx="6.5" cy="18" r="2.5"/><circle cx="17.5" cy="16" r="2.5"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "video": '<rect x="3" y="6" width="13" height="12" rx="2"/><path d="M16 10l5-3v10l-5-3"/>',
 "image": '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="M21 17l-6-6-9 9"/>',
 "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.5 1.5M17.5 17.5L19 19M5 19l1.5-1.5M17.5 6.5L19 5"/>',
 "vol": '<path d="M4 9h4l5-4v14l-5-4H4zM16 9a4 4 0 0 1 0 6"/>',
 "bat": '<rect x="2" y="7" width="18" height="10" rx="2"/><path d="M22 11v2"/><rect x="4" y="9" width="11" height="6" rx="1" fill="currentColor" stroke="none"/>',
 "power": '<path d="M12 3v9M6.3 6.3a8 8 0 1 0 11.4 0"/>',
 "back": '<path d="M15 5l-7 7 7 7"/>',
 "close": '<path d="M6 6l12 12M18 6L6 18"/>',
 "plus": '<path d="M12 5v14M5 12h14"/>',
 "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
 "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
 "del": '<path d="M9 5h11v14H9l-6-7zM12 9l6 6M18 9l-6 6"/>',
 "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
 "home": '<path d="M4 11l8-7 8 7v9H4z"/>',
 "tasks": '<rect x="4" y="6" width="12" height="12" rx="2"/><path d="M8 3h10a2 2 0 0 1 2 2v10"/>',
 "check": '<path d="M5 12l5 5 9-10"/>',
 "pkg": '<path d="M3 7l9-4 9 4v10l-9 4-9-4zM3 7l9 4 9-4M12 11v10"/>',
 "contact": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
 "cloud": '<path d="M7 18h10a4 4 0 0 0 0-8 6 6 0 0 0-11.3 2A3 3 0 0 0 7 18z"/>',
 "text": '<path d="M6 3h9l4 4v14H6zM9 12h7M9 16h7"/>',
 "calc": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h2M14 12h2M8 16h2M14 16h2"/>',
 "steam": '<circle cx="12" cy="12" r="9"/><circle cx="15" cy="10" r="2.5"/><path d="M4 14l6 2.5"/>',
}
# Stand-ins for each app's own icon, in the Adwaita palette, not the brand's.
APPC = {"phone": "#2EC27E", "chat": "#3584E4", "globe": "#1C71D8", "camera": "#5E5C64", "mail": "#62A0EA", "map": "#33D17A", "clock": "#3D3846",
        "music": "#E66100", "folder": "#62A0EA", "term": "#241F31", "bag": "#9141AC", "gear": "#77767B", "video": "#C01C28", "image": "#F6D32D", "pkg": "#1C71D8", "wifi": "#3584E4", "contact": "#9A9996", "cloud": "#62A0EA", "text": "#C0BFBC", "calc": "#5E5C64"}
def appicon(i, s=56, r=None):
    c = APPC[i]
    fg = "#241F31" if i in ("image", "text") else "#FFFFFF"
    return f'<span style="width: {s}px; height: {s}px; border-radius: {r if r is not None else round(s * 0.24)}px; background: {c}; color: {fg}; display: inline-flex; align-items: center; justify-content: center; flex: none">{ic(ICON[i], round(s * 0.48))}</span>'

def btn_adw(t, kind="", h=36):
    """libadwaita buttons: suggested (accent), destructive, or flat grey."""
    bg, fg = {"suggested": (ADW["accent_bg"], "#FFFFFF"), "destructive": ("#C01C28", "#FFFFFF")}.get(kind, ("rgba(255,255,255,0.1)", ADW["fg"]))
    return f'<button style="height: {h}px; padding: 0 16px; border-radius: 8px; border: 0; background: {bg}; color: {fg}; font: inherit; font-size: 14px; font-weight: 700; white-space: nowrap">{t}</button>'

def headerbar(title, sub="", left="", right="", close=True):
    """A libadwaita header bar with a real close button."""
    s = f'<div style="font-size: 12px; color: {ADW["dim"]}; font-weight: 400">{sub}</div>' if sub else ""
    return (f'<div style="height: 46px; flex: none; background: {ADW["head"]}; display: flex; align-items: center; padding: 0 8px; gap: 6px; position: relative">{left}'
            f'<div style="position: absolute; left: 50%; transform: translateX(-50%); text-align: center; font-size: 14px; font-weight: 700; line-height: 1.2">{title}{s}</div>'
            f'<span style="margin-left: auto; display: inline-flex; gap: 6px; align-items: center">{right}</span>' + (f'<button aria-label="Close" style="margin-left: 6px; width: 24px; height: 24px; border-radius: 12px; border: 0; background: rgba(255,255,255,0.1); color: {ADW["fg"]}; display: flex; align-items: center; justify-content: center; padding: 0">{ic(ICON["close"], 14, 2.4)}</button>' if close else '') + '</div>')

def gnome_bar(clock="Sat 5 Dec  10:24"):
    """GNOME's top bar: workspace pill on the left, clock in the middle, system status on the right."""
    ws = (f'<span aria-label="Workspace 1 of 2" style="display: inline-flex; align-items: center; gap: 5px; padding: 0 10px; height: 24px; border-radius: 12px">'
          f'<span style="width: 26px; height: 7px; border-radius: 4px; background: #FFFFFF"></span><span style="width: 7px; height: 7px; border-radius: 4px; background: rgba(255,255,255,0.5)"></span></span>')
    stat = "".join(ic(ICON[i], 16) for i in ("wifi", "vol", "bat"))
    return (f'<div style="height: 32px; flex: none; background: #000; color: #FFF; display: flex; align-items: center; justify-content: space-between; padding: 0 8px; font-size: 14px; font-weight: 700">'
            f'{ws}<span style="white-space: pre">{clock}</span><span style="display: inline-flex; gap: 10px; padding: 0 10px">{stat}</span></div>')

def phosh_bar(time="10:24", dark=False):
    """Phosh's top bar: indicators on the left, the clock in the middle, battery on the right."""
    c = "#FFFFFF"
    return (f'<div style="height: 32px; flex: none; display: flex; align-items: center; justify-content: space-between; padding: 0 14px; color: {c}; font-size: 14px; font-weight: 700; {"background: #000;" if dark else ""}">'
            f'<span style="display: inline-flex; gap: 8px">{ic(ICON["cell"], 16)}{ic(ICON["wifi"], 16)}</span><span>{time}</span><span style="display: inline-flex; gap: 6px; align-items: center; font-weight: 600; font-size: 13px">82%{ic(ICON["bat"], 18)}</span></div>')

def home_bar():
    return '<div style="height: 22px; flex: none; display: flex; align-items: center; justify-content: center"><span style="width: 110px; height: 5px; border-radius: 3px; background: rgba(255,255,255,0.85)"></span></div>'

def notify(title, body, app="System Image", icon=None, bg="rgba(36,36,40,0.92)", action=""):
    ico = icon or f'<span style="width: 36px; height: 36px; border-radius: 9px; background: {ABYSS}; display: inline-flex; align-items: center; justify-content: center; flex: none">{glyph("A", 28)}</span>'
    return (f'<div style="background: {bg}; border-radius: 14px; padding: 12px 14px; display: flex; gap: 12px; align-items: flex-start; text-align: left">{ico}'
            f'<div style="min-width: 0"><div style="font-size: 12px; color: {ADW["dim"]}">{app}</div><div style="font-weight: 700; font-size: 15px">{title}</div><div style="font-size: 14px; line-height: 1.4; color: {ADW["dim"]}">{body}</div>' + (f'<button style="margin-top: 8px; height: 34px; padding: 0 14px; border-radius: 8px; border: 0; background: rgba(255,255,255,0.12); color: #FFF; font: inherit; font-size: 14px; font-weight: 700">{action}</button>' if action else '') + '</div></div>')

# The fastfetch logo: the Spyhop mark in block characters, eye in Lantern, swell in Sea Green.
def ff_logo():
    F, E, W = FOAM, LANTERN, SEA_GREEN
    rows = [(" ▄██████▄ ", F), ("██▀    ▀██", F), ("██   ", F, "●", E, "  ██", F), ("██▄    ▄██", F), ("███████▀  ", F), ("██        ", F), ("██        ", F), ("", F, "∿∿∿∿∿∿∿∿∿∿", W)]
    out = []
    for r in rows:
        parts = [f'<span style="color: {r[i + 1]}">{r[i]}</span>' for i in range(0, len(r), 2)]
        out.append("".join(parts))
    return "\n".join(out)

def framed(inner, w, note, kind="proposed"):
    """A board with its stage on top: the pill, then a plain note. Narrow boards get two lines (60px), wide ones one (30px)."""
    from ui import stage
    h = 30 if w >= 800 else 60
    return (f'<div style="width: {w}px; display: flex; flex-direction: column; gap: 10px; background: {KELP_NIGHT}; {FONT_UI}">'
            f'<div style="height: {h}px; display: flex; flex-wrap: wrap; align-items: center; align-content: center; gap: 4px 12px">{stage(kind)}<span style="font-size: 13px; color: {MIST}">{note}</span></div>{inner}</div>')