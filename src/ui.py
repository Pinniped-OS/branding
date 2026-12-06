from tokens import *
from faces import V

def tag(v, rel="45", suffix="", light=False):
    """A tag set large: seal in its text colour, release in KELP, suffix in FOAM."""
    if light:
        return f'<span style="{FONT_MONO}; font-weight: 600; color: {ABYSS}">{v}:{rel}{suffix}</span>'
    return (f'<span style="{FONT_MONO}; font-weight: 600"><span style="color: {vtext(v)}">{v}</span><span style="color: {HAZE}">:</span>'
            f'<span style="color: {KELP}">{rel}</span><span style="color: {FOAM}">{suffix}</span></span>')

def btn(t, primary=False, h=44, extra=""):
    return (f'<button style="height: {h}px; padding: 0 20px; border-radius: 999px; border: {"0" if primary else f"1px solid {CONTROL}"}; '
            f'background: {LANTERN if primary else "transparent"}; color: {ABYSS if primary else FOAM}; font: inherit; font-size: 14px; font-weight: 600; white-space: nowrap{extra}">{t}</button>')

def sel_style(on):
    """The one selected style: KELP border on SHOAL; unselected: CONTROL border on ABYSS."""
    return f'border: 2px solid {KELP if on else CONTROL}; background: {SHOAL if on else ABYSS}'

cap = lambda t: f'<div style="{FONT_MONO}; font-size: 12px; letter-spacing: 0.08em; color: {KELP}">{t}</div>'
eyebrow = lambda t: f'<div style="{FONT_MONO}; font-size: 13px; letter-spacing: 0.08em; color: {KELP}">{t}</div>'
STAGE = {"shipping": ("In the images today", KELP), "proposed": ("Proposed design, not in the images yet", SPRAY)}
def stage(k, note=""):
    l, c = STAGE[k]
    return f'<span style="display: inline-flex; align-items: center; gap: 8px; font-size: 13px; font-weight: 600; color: {c}; border: 1.5px {"solid" if k == "shipping" else "dashed"} {c}; border-radius: 999px; padding: 3px 12px">{l}{(" &middot; " + note) if note else ""}</span>'

# Stand-ins for each app's own icon, in the Adwaita palette rather than the
# brand's, so the shells look like themselves.
APPC = {"phone": "#2EC27E", "chat": "#3584E4", "globe": "#1C71D8", "camera": "#5E5C64", "mail": "#62A0EA", "map": "#33D17A",
        "clock": "#3D3846", "music": "#E66100", "folder": "#62A0EA", "term": "#241F31", "bag": "#9141AC", "gear": "#77767B"}
