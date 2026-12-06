from tokens import *
from glyphs import glyph, page
from faces import face, V
from pip import pip, POSES
from ui import cap, eyebrow, stage
FONTS = "Sora:wght@400;600;700"
D = FONT_DISPLAY

def wm(size, fg=FOAM, os=KELP):
    return f'<div style="{D}; font-weight: 700; font-size: {size}px; letter-spacing: -0.02em; color: {fg}; white-space: nowrap; line-height: 1">Pinniped <span style="font-weight: 400; color: {os}">OS</span></div>'

def lockup(size, light=False):
    fg, os, ac = (KELP_NIGHT, DEEP_KELP, DEEP_AMBER) if light else (FOAM, KELP, LANTERN)
    return f'<div style="display: flex; align-items: flex-end; gap: {round(size * 0.25)}px">{glyph("A", size, fg=fg, ac=ac)}<div style="padding-bottom: {round(size * 0.16)}px">{wm(round(size * 0.56), fg, os)}</div></div>'

tile = lambda inner, l, bg=ABYSS, bd=f"1px solid {HAIR}": f'<div style="display: flex; flex-direction: column; gap: 8px"><div style="background: {bg}; border: {bd}; border-radius: 14px; height: 132px; display: flex; align-items: center; justify-content: center; gap: 12px">{inner}</div><div style="font-size: 13px; color: {MIST}">{l}</div></div>'
icon = lambda bg, s=88, **kw: f'<div style="width: {s}px; height: {s}px; border-radius: {int(s * 0.24)}px; background: {bg}; display: flex; align-items: center; justify-content: center">{glyph("A", int(s * 0.78), **kw)}</div>'
vl = lambda v: f'<div style="display: flex; align-items: center; gap: 12px; background: {ABYSS}; border: 1px solid {HAIR}; border-radius: 14px; padding: 14px 18px">{glyph("A", 36)}{wm(20)}<span style="width: 1px; height: 28px; background: {LINE}"></span>{face(v, 36)}<div style="{D}; font-weight: 700; font-size: 20px; color: {vtext(v)}">{V[v][0]}</div></div>'
rule = lambda b, t: f'<div style="font-size: 15px; line-height: 1.45"><span style="font-weight: 600">{b}</span> <span style="color: {MIST}">{t}</span></div>'

def dont(inner, label):
    return (f'<div style="display: flex; flex-direction: column; gap: 6px"><div style="position: relative; height: 96px; border-radius: 10px; background: {ABYSS}; border: 1px solid {HAIR}; display: flex; align-items: center; justify-content: center; overflow: hidden">{inner}'
            f'<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" style="position: absolute; top: 6px; right: 6px"><circle cx="12" cy="12" r="11" fill="{KELP_NIGHT}" stroke="{SPRAY}" stroke-width="1.5"/><path d="M8 8l8 8M16 8l-8 8" stroke="{SPRAY}" stroke-width="2" stroke-linecap="round"/></svg></div>'
            f'<div style="font-size: 13px; color: {MIST}">Don\'t {label}</div></div>')
misuse = "".join((
    dont(f'<div style="transform: rotate(-18deg)">{glyph("A", 64)}</div>', "rotate it"),
    dont(glyph("A", 64, ac="#E8645A"), "recolour the eye"),
    dont(f'<div style="transform: scaleX(1.5)">{glyph("A", 64)}</div>', "stretch it"),
    dont(f'<div style="background: repeating-linear-gradient(60deg, {SEA_GREEN} 0 10px, {SHOAL} 10px 20px); padding: 10px; border-radius: 8px">{glyph("A", 56)}</div>', "set it on a busy ground"),
))
space = (f'<div style="position: relative; width: 132px; height: 132px; display: flex; align-items: center; justify-content: center; border: 1.5px dashed {CONTROL}; border-radius: 6px">'
         f'<div style="border: 1px solid {HAIR}">{glyph("A", 88)}</div>'
         f'<span style="position: absolute; top: 2px; left: 50%; transform: translateX(-50%); {FONT_MONO}; font-size: 11px; color: {HAZE}">&frac14;</span></div>')
family = (f'<div style="display: flex; align-items: flex-end; gap: 14px">{glyph("A", 72)}<span style="width: 1px; height: 64px; background: {LINE}"></span>'
          f'{pip("hello", 120, label="Pip, a harbor seal")}{face("harbor", 64)}{face("hooded", 48)}{face("harp", 48)}</div>')

ident = f'''<div style="width: 1280px; min-height: 1340px; box-sizing: border-box; padding: 52px 60px; background: {KELP_NIGHT}; color: {FOAM}; {FONT_UI}; display: flex; flex-direction: column; gap: 28px">
<div style="display: flex; justify-content: space-between; align-items: flex-end; gap: 40px"><div style="display: flex; flex-direction: column; gap: 8px">{eyebrow("CHOSEN DIRECTION")}<h1 style="margin: 0; {D}; font-weight: 700; font-size: 44px; letter-spacing: -0.02em">The Spyhop mark</h1></div><p style="margin: 0; font-size: 16px; line-height: 1.5; color: {MIST}; max-width: 600px">A seal spyhopping: the head up out of the swell, looking around. It is also a P. The glyph is the system's signature (boot, terminal, favicon); Pip is the community's voice (website, first boot, empty states).</p></div>
<div style="display: grid; grid-template-columns: 1.5fr 1.5fr 1fr; gap: 20px">
<div style="background: {ABYSS}; border: 1px solid {HAIR}; border-radius: 14px; height: 200px; display: flex; align-items: center; justify-content: center">{lockup(92)}</div>
<div style="background: {FOAM}; border-radius: 14px; height: 200px; display: flex; align-items: center; justify-content: center">{lockup(92, True)}</div>
<div style="background: {ABYSS}; border: 1px solid {HAIR}; border-radius: 14px; height: 200px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 22px">{glyph("A", 88)}{wm(26)}</div>
</div>
<div style="display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 16px">
{tile(icon(ABYSS), "App icon, Abyss", bg=TIDEPOOL, bd="0")}
{tile(icon(SEA_GREEN, fg=FOAM, ac=ABYSS, wave=ABYSS), "App icon, Sea Green", bg=TIDEPOOL, bd="0")}
{tile(icon(LANTERN, fg=ABYSS, ac=ABYSS, wave=ABYSS), "App icon, Lantern", bg=TIDEPOOL, bd="0")}
{tile(glyph("A", 84, fg=FOAM, ac=FOAM, wave=FOAM), "One colour, Foam")}
{tile(glyph("A", 84, fg=ABYSS, ac=ABYSS, wave=ABYSS), "One colour, Abyss", bg=FOAM, bd="0")}
{tile(glyph("A", 48) + glyph("A", 32) + glyph("S", 24) + glyph("S", 16), "48 and 32 full; 24 and 16 small cut")}
</div>
<div style="display: grid; grid-template-columns: 0.7fr 2fr 1.5fr; gap: 28px; align-items: start">
<div style="display: flex; flex-direction: column; gap: 12px">{cap("CLEAR SPACE")}{space}<div style="font-size: 13px; line-height: 1.45; color: {MIST}">A quarter of the mark's height on every side. The lockups keep the same gap between mark and wordmark.</div></div>
<div style="display: flex; flex-direction: column; gap: 12px">{cap("MISUSE")}<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px">{misuse}</div></div>
<div style="display: flex; flex-direction: column; gap: 12px">{cap("ONE FAMILY")}{family}<div style="font-size: 13px; line-height: 1.45; color: {MIST}">Pip is a harbor seal, so Harbor's badge is Pip's own face. The other badges are Pip's relatives, drawn with Pip's eyes and muzzle and seen through a porthole. The mark never gets a face, and Pip never goes inside the P.</div></div>
</div>
<div style="display: grid; grid-template-columns: 1.3fr 1fr; gap: 32px">
<div style="display: flex; flex-direction: column; gap: 12px">{cap("VARIANT LOCKUPS")}<div style="display: flex; flex-wrap: wrap; gap: 12px">{vl("harbor")}{vl("hooded")}{vl("monk")}{vl("leopard")}</div><div style="font-size: 14px; line-height: 1.5; color: {MIST}">Mark and wordmark, a hairline, then the variant's badge and its name in its colour. Badges are never smaller than 32px and never appear without their name.</div></div>
<div style="display: flex; flex-direction: column; gap: 10px">{cap("RULES")}
{rule("Minimum size.", "32px for the full mark. Below 32px use the small cut, which drops the eye, down to 16px. 96px wide for the lockup.")}
{rule("The eye.", "Lantern on dark grounds, deep amber #B5680A on light ones, Abyss on colour tiles. Lantern is kept for the eye, primary actions and focus; Pip's lantern and the Lantern app icon are the only other uses.")}
{rule("The swell.", "Two and a half waves, centred under the P. The stem stops short of the water.")}
{rule("Type.", "The wordmark is Sora Bold with OS in Sora Regular. Sora also sets headings; Inter sets everything else; JetBrains Mono sets tags and commands.")}
{rule("Use.", "The artwork is meant to share the code's MIT licence; branding/ needs its own LICENSE file before that is true. Not affiliated with other projects called Pinniped or Harbor.")}</div>
</div></div>'''
open("project/Identity.dc.html", "w").write(page("Spyhop mark identity sheet", 1280, 1340, ident, fonts=FONTS))

cards = "".join(f'<div style="background: {TIDEPOOL}; border-radius: 14px; padding: 18px 12px 16px; display: flex; flex-direction: column; align-items: center; gap: 8px">{pip(p, 208)}<div style="{D}; font-weight: 700; font-size: 20px">{POSES[p][0]}</div><div style="font-size: 14px; line-height: 1.4; color: {MIST}; text-align: center">{POSES[p][1]}</div></div>' for p in POSES)
note = lambda pose, t, s, b: f'<div style="background: {ABYSS}; border: 1px solid {HAIR}; border-radius: 14px; padding: 18px 20px; display: flex; align-items: center; gap: 16px">{pip(pose, 120)}<div style="display: flex; flex-direction: column; gap: 6px; min-width: 0"><div style="font-weight: 600; font-size: 16px">{t}</div><div style="font-size: 14px; line-height: 1.4; color: {MIST}">{s}</div><button style="align-self: flex-start; height: 44px; padding: 0 18px; border-radius: 999px; border: 0; background: #2190A4; color: #FFFFFF; font: inherit; font-size: 14px; font-weight: 700">{b}</button></div></div>'
light = f'<div style="background: {FOAM}; color: {ABYSS}; border-radius: 14px; padding: 18px 20px; display: flex; align-items: center; gap: 16px">{pip("snooze", 120)}<div style="display: flex; flex-direction: column; gap: 6px"><div style="font-weight: 600; font-size: 16px">On light grounds too</div><div style="font-size: 14px; line-height: 1.4; color: {KELP_NIGHT}">No drop shadow, no outline: the swell is Pip&rsquo;s ground on any background.</div></div></div>'
pipb = f'''<div style="width: 1280px; min-height: 860px; box-sizing: border-box; padding: 52px 60px; background: {KELP_NIGHT}; color: {FOAM}; {FONT_UI}; display: flex; flex-direction: column; gap: 28px">
<div style="display: flex; justify-content: space-between; align-items: flex-end; gap: 40px"><div style="display: flex; flex-direction: column; gap: 8px">{eyebrow("MASCOT")}<h1 style="margin: 0; {D}; font-weight: 700; font-size: 44px; letter-spacing: -0.02em">Pip, in five moods</h1></div><p style="margin: 0; font-size: 16px; line-height: 1.5; color: {MIST}; max-width: 600px">Pip is a harbor seal surfacing from the same swell the mark stands in. Flat shapes, round caps, no outlines. Each mood has one job, and the face changes with it.</p></div>
<div style="display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 16px">{cards}</div>
<div style="display: flex; flex-direction: column; gap: 12px"><div style="display: flex; justify-content: space-between; align-items: center; gap: 12px">{cap("PIP IN THE OS: THE SYSTEM IMAGE APP, IN THE SHELL'S OWN ACCENT")}{stage("proposed", "no tracking issue yet")}</div><div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px">{note("lantern", "An update is waiting", "harbor:45 finishes installing the next time you restart.", "Restart now")}{note("snooze", "All caught up", "Nothing new since the last build.", "Check again")}{note("oops", "You rolled back", "You&rsquo;re on the image you had before. Your files are untouched.", "See what changed")}{light}</div></div>
</div>'''
open("project/Pip.dc.html", "w").write(page("Pip mascot moods", 1280, 860, pipb, fonts=FONTS))
