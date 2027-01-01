from tokens import *
from glyphs import page
from faces import face, V, SHIPPED
from ui import eyebrow, cap, tag
from col_util import cr
D = FONT_DISPLAY

def sw(hexv, name, role, dark_text=False, w=1):
    # The label sits under the chip on Kelp Night, so it passes 4.5:1 whatever the colour.
    return (f'<div style="grid-column: span {w}; display: flex; flex-direction: column; gap: 6px">'
            f'<div style="background: {hexv}; border: 1px solid {HAIR}; border-radius: 14px; height: 52px"></div>'
            f'<div style="font-weight: 600; font-size: 14px; color: {FOAM}">{name}</div><div style="{FONT_MONO}; font-size: 11px; color: {MIST}">{hexv} / {role}</div></div>')
group = lambda title, inner, cols=6: f'<div style="display: flex; flex-direction: column; gap: 10px">{cap(title)}<div style="display: grid; grid-template-columns: repeat({cols}, minmax(0, 1fr)); gap: 10px">{inner}</div></div>'
grounds = sw(ABYSS, "Abyss", "deepest ground") + sw(KELP_NIGHT, "Kelp Night", "page ground") + sw(TIDEPOOL, "Tidepool", "cards") + sw(SHOAL, "Shoal", "selected, raised")
texts = "".join(f'<div style="background: {TIDEPOOL}; border-radius: 14px; padding: 12px 14px; height: 96px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: flex-end; gap: 2px"><div style="font-weight: 600; font-size: 14px; color: {c}">{n}</div><div style="{FONT_MONO}; font-size: 11px; color: {c}">{c} / {r} {cr(c, TIDEPOOL):.1f}:1</div></div>' for c, n, r in ((FOAM, "Foam", "text"), (SPRAY, "Spray", "strong"), (MIST, "Mist", "secondary"), (HAZE, "Haze", "quiet")))
lines = "".join(f'<div style="background: {ABYSS}; border: 2px solid {c}; border-radius: 14px; padding: 12px 14px; height: 96px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: flex-end; gap: 2px"><div style="font-weight: 600; font-size: 14px">{n}</div><div style="{FONT_MONO}; font-size: 11px; color: {MIST}">{c} / {r}</div></div>' for c, n, r in ((HAIR, "Hair", "decoration"), (LINE, "Line", "dividers"), (CONTROL, "Control", "inputs, 3:1+")))
brand = (sw(SEA_GREEN, "Sea Green", "swell, kelp, fills; never text", w=2) + sw(KELP, "Kelp", "links, release words, selected", True, w=2)
         + sw(LANTERN, "Lantern", "primary action, focus, the eye (and Pip's lantern, the Lantern app icon)", True, w=2) + sw(DEEP_KELP, "Deep Kelp", "Kelp on light grounds") + sw(DEEP_AMBER, "Deep Amber", "the eye on light"))
stat = "".join(f'<span style="display: inline-flex; align-items: center; font-size: 13px; font-weight: 600; white-space: nowrap; background: {bg}; color: {fg}; border: 1.5px {sty} {bd}; border-radius: 999px; padding: 4px 12px">{l}</span>' for l, bg, fg, bd, sty in STATUS.values())
var = "".join(f'<div style="display: flex; align-items: center; gap: 10px; background: {ABYSS}; border: 1px solid {HAIR}; border-radius: 14px; padding: 8px 12px">{face(v, 40)}<div><div style="{D}; font-weight: 700; font-size: 15px; color: {vtext(v)}">{V[v][0]}</div><div style="{FONT_MONO}; font-size: 11px; color: {HAZE}">{vfill(v)}</div></div></div>' for v in V)
states = (f'<button style="height: 44px; padding: 0 20px; border-radius: 999px; border: 0; background: {LANTERN}; color: {ABYSS}; font: inherit; font-weight: 600">Primary</button>'
          f'<button style="height: 44px; padding: 0 20px; border-radius: 999px; border: 1px solid {CONTROL}; background: transparent; color: {FOAM}; font: inherit; font-weight: 600">Secondary</button>'
          f'<button aria-pressed="true" style="height: 44px; padding: 0 18px; border-radius: 10px; border: 2px solid {KELP}; background: {SHOAL}; color: {FOAM}; font: inherit; font-weight: 600">Selected</button>'
          f'<button style="height: 44px; padding: 0 18px; border-radius: 10px; border: 2px solid {CONTROL}; background: {ABYSS}; color: {FOAM}; font: inherit; font-weight: 600; outline: 3px solid {LANTERN}; outline-offset: 2px">Focused</button>')
radii = "".join(f'<div style="display: flex; flex-direction: column; align-items: center; gap: 6px"><div style="width: 56px; height: 40px; border: 2px solid {KELP}; border-radius: {r}px"></div><span style="{FONT_MONO}; font-size: 11px; color: {MIST}">{n} {r if r < 999 else "pill"}</span></div>' for n, r in RADII.items())

body = f'''<div style="width: 1280px; min-height: 1420px; box-sizing: border-box; padding: 52px 60px; background: {KELP_NIGHT}; color: {FOAM}; {FONT_UI}; display: flex; flex-direction: column; gap: 26px">
<div style="display: flex; justify-content: space-between; align-items: flex-end; gap: 48px">
<div style="display: flex; flex-direction: column; gap: 10px; max-width: 760px">{eyebrow("FOUNDATION / DEEP KELP / THE TOKEN SHEET")}
<h1 style="margin: 0; {D}; font-weight: 700; font-size: 56px; line-height: 1.05; letter-spacing: -0.02em">At home on every shore.</h1>
<p style="margin: 0; font-size: 17px; line-height: 1.5; color: {MIST}">Pinnipeds live in two worlds: fast in the water, relaxed on land. Pinniped OS is one cloud native image family meant to be as comfortable on a phone, a desk, a TV, a handheld or inside Android. Every Pinniped-made surface on this canvas takes its colours and type from this sheet; the shells keep their own.</p></div>
<div style="display: flex; flex-direction: column; gap: 6px; {FONT_MONO}; font-size: 13px; color: {HAZE}; text-align: right"><div>ghcr.io/pinniped-os</div><div>{len(SHIPPED)} seals published, {len(V) - len(SHIPPED)} more named</div><div>2 platform overlays published</div><div>Fedora and Debian, x86_64 + aarch64</div></div>
</div>
{group("GROUNDS", grounds, 4)}
<div style="display: grid; grid-template-columns: 4fr 3fr; gap: 20px">{group("TEXT, WITH CONTRAST ON TIDEPOOL", texts, 4)}{group("LINES", lines, 3)}</div>
{group("BRAND ROLES", brand, 8)}
<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 28px">
<div style="display: flex; flex-direction: column; gap: 10px">{cap("STATUS: NEUTRALS AND KELP ONLY, ALWAYS WITH WORDS")}<div style="display: flex; flex-wrap: wrap; gap: 8px">{stat}</div></div>
<div style="display: flex; flex-direction: column; gap: 10px">{cap("INTERACTION ON PINNIPED'S OWN PAGES")}<div style="display: flex; flex-wrap: wrap; gap: 14px; align-items: center">{states}</div><div style="font-size: 13px; line-height: 1.45; color: {HAZE}">Inside GNOME, Phosh and Plasma, the shells keep their own controls and accent. Proposed: Pinniped would set GNOME's teal accent and the kelp forest wallpaper; today only Caspian uses the wallpaper, and no image sets the accent.</div></div></div>
{group("SEALS: COLOUR MARKS A SEAL AND NOTHING ELSE", var, 6)}
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 32px">
<div style="display: flex; flex-direction: column; gap: 10px">{cap("TYPE")}<div style="{D}; font-weight: 700; font-size: 30px; line-height: 1.1">Sora for headings and the wordmark</div><div style="font-size: 15px; line-height: 1.5; color: {MIST}">Inter for interface and body copy. JetBrains Mono for tags, commands and the terminal: <span style="font-size: 14px">{tag("harbor")}</span></div></div>
<div style="display: flex; flex-direction: column; gap: 10px">{cap("VOICE")}
<div style="font-size: 15px; line-height: 1.45"><span style="font-weight: 600">Calm.</span> <span style="color: {MIST}">"Pinniped OS never restarts on its own."</span></div>
<div style="font-size: 15px; line-height: 1.45"><span style="font-weight: 600">Plain.</span> <span style="color: {MIST}">"Harbor is the GNOME desktop." Restart in the interface, reboot only in commands.</span></div>
<div style="font-size: 15px; line-height: 1.45"><span style="font-weight: 600">Honest.</span> <span style="color: {MIST}">"Booted on a OnePlus 6; the 6T is untested." Status over hype.</span></div></div>
<div style="display: flex; flex-direction: column; gap: 10px">{cap("SHAPE")}<div style="display: flex; gap: 16px; align-items: flex-end">{radii}</div><div style="font-size: 15px; line-height: 1.5; color: {MIST}">Porthole rings, one swell line, thick round-capped strokes. Corner radii come from this set only. Sea Green sits close to Selkie's teal on purpose: they are sibling projects, and Pinniped is the darker, kelp-toned one.</div></div>
</div></div>'''
open("project/Main.dc.html", "w").write(page("Pinniped OS foundation", 1280, 1420, body))
