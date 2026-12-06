from tokens import *
from glyphs import glyph, page
from faces import face, V
from wall import wallpaper
from ui import eyebrow, cap, stage
from shell import *
from ux import phone, screen, splash
D, M = FONT_DISPLAY, FONT_MONO
B = BRZ

# ---------- Ringed: KDE Plasma, Breeze Dark, Breeze blue. Pinniped shows up in the
# launcher icon (the distro logo), the wallpaper and About this System.
kv = lambda k, v: f'<div style="display: grid; grid-template-columns: 140px 1fr; gap: 16px; padding: 6px 0; font-size: 14px"><span style="color: {B["dim"]}; text-align: right">{k}:</span><span>{v}</span></div>'
about = f'''<div style="position: absolute; left: 620px; top: 60px; width: 600px; background: {B["win"]}; border: 1px solid {B["line"]}; border-radius: 8px; overflow: hidden; box-shadow: 0 10px 40px rgba(0,0,0,0.5); color: {B["fg"]}">
<div style="height: 36px; background: {B["panel"]}; display: flex; align-items: center; padding: 0 8px 0 14px; font-size: 13px"><span style="flex: 1; text-align: center">About this System — Info Center</span><button aria-label="Close" style="width: 22px; height: 22px; border-radius: 11px; border: 0; background: transparent; color: {B["fg"]}; display: flex; align-items: center; justify-content: center; padding: 0">{ic(ICON["close"], 14)}</button></div>
<div style="padding: 26px 30px 22px; display: flex; flex-direction: column; align-items: center; gap: 6px">{face("ringed", 96)}
<div style="font-size: 22px; font-weight: 600; margin-top: 8px">Pinniped OS Ringed 45</div><a href="#" style="color: {B["accent"]}; font-size: 14px">github.com/Pinniped-OS</a>
<div style="width: 100%; margin-top: 14px; border-top: 1px solid {B["line"]}; padding-top: 12px">{kv("Image", f'<span style="{M}; font-size: 13px">ghcr.io/pinniped-os/ringed:45</span>')}{kv("Build", f'<span style="{M}; font-size: 13px">45-20261128</span>')}{kv("KDE Plasma Version", "6")}{kv("Kernel Version", "7.3.6 (64-bit)")}{kv("Graphics Platform", "Wayland")}</div>
</div></div>'''
cats = "".join(f'<div style="padding: 9px 12px; border-radius: 4px; font-size: 14px; background: {B["sel"] if a else "transparent"}; display: flex; align-items: center; gap: 10px">{ic(ICON[i], 18)}{l}</div>' for l, i, a in (("Favorites", "check", 1), ("All Applications", "menu", 0), ("Internet", "globe", 0), ("Multimedia", "music", 0), ("Office", "mail", 0), ("System", "gear", 0)))
kapps = [("folder", "Dolphin"), ("term", "Konsole"), ("bag", "Discover"), ("gear", "System Settings"), ("pkg", "System Image")]
simg = lambda s, r: f'<span style="width: {s}px; height: {s}px; border-radius: {r}px; background: {ABYSS}; display: inline-flex; align-items: center; justify-content: center">{glyph("A", round(s * 0.78))}</span>'
kgrid = "".join(f'<button style="border: 0; background: transparent; color: {B["fg"]}; font: inherit; font-size: 12px; display: flex; flex-direction: column; align-items: center; gap: 6px; padding: 8px 2px">{appicon(i, 44, 10) if i != "pkg" else simg(44, 10)}{l}</button>' for i, l in kapps)
launcher = f'''<div style="position: absolute; left: 8px; bottom: 56px; width: 560px; height: 440px; background: {B["win"]}; border: 1px solid {B["line"]}; border-radius: 8px; box-sizing: border-box; display: flex; flex-direction: column; color: {B["fg"]}; box-shadow: 0 10px 40px rgba(0,0,0,0.5)">
<div style="display: flex; align-items: center; gap: 12px; padding: 12px 14px; border-bottom: 1px solid {B["line"]}">{face("ringed", 36)}<span style="font-size: 15px; font-weight: 600; flex: 1">alex</span><label for="kq" style="position: absolute; width: 1px; height: 1px; overflow: hidden">Search</label><input id="kq" placeholder="Search…" style="width: 260px; height: 34px; box-sizing: border-box; border-radius: 4px; border: 1px solid {B["accent"]}; background: {B["view"]}; color: {B["fg"]}; padding: 0 10px; font: inherit; font-size: 14px"></div>
<div style="flex: 1; display: flex; gap: 10px; padding: 10px"><div style="width: 180px; display: flex; flex-direction: column; gap: 2px">{cats}</div><div style="flex: 1; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); align-content: start; gap: 4px">{kgrid}</div></div>
<div style="display: flex; justify-content: flex-end; gap: 4px; padding: 8px 12px; border-top: 1px solid {B["line"]}; font-size: 13px">{"".join(f'<button style="height: 30px; padding: 0 10px; border: 0; border-radius: 4px; background: transparent; color: {B["fg"]}; font: inherit; display: inline-flex; align-items: center; gap: 6px">{ic(ICON[i], 16)}{l}</button>' for i, l in (("moon", "Sleep"), ("rotate", "Restart"), ("power", "Shut Down")))}</div></div>'''
task = lambda i, on=False: f'<button aria-label="{i}" style="width: 44px; height: 44px; border: 0; background: {"rgba(255,255,255,0.08)" if on else "transparent"}; display: flex; align-items: center; justify-content: center; border-bottom: 2px solid {B["accent"] if on else "transparent"}; border-radius: 4px 4px 0 0">{appicon(i, 30, 7)}</button>'
ringed = f'''<div style="width: 1280px; height: 800px; position: relative; overflow: hidden; background: {KELP_NIGHT}; {FONT_UI}">{wallpaper(vfill("ringed"))}{about}{launcher}
<div style="position: absolute; left: 0; right: 0; bottom: 0; height: 48px; background: rgba(27,30,32,0.96); display: flex; align-items: center; gap: 4px; padding: 0 6px; color: {B["fg"]}">
<button aria-label="Application Launcher" aria-expanded="true" style="width: 44px; height: 44px; border-radius: 4px; border: 0; background: rgba(61,174,233,0.25); display: flex; align-items: center; justify-content: center">{glyph("A", 32)}</button>{task("folder")}{task("term")}{task("bag")}{task("gear", True)}
<span style="margin-left: auto; display: flex; align-items: center; gap: 14px; font-size: 13px; padding-right: 8px">{ic(ICON["wifi"], 18)}{ic(ICON["vol"], 18)}<span style="text-align: center; line-height: 1.3"><span style="display: block">10:24</span><span style="display: block; font-size: 12px; color: {B["dim"]}">05/12/2026</span></span></span></div>
<div style="position: absolute; right: 12px; bottom: 60px; width: 380px">{notify("Update ready", "ringed:45 finishes installing when you restart.", bg="rgba(32,35,38,0.97)", action="Restart")}</div></div>'''
ringed = framed(ringed, 1280, "Plasma as Ringed ships it; System Image, its notice and the wallpaper are proposals, no tracking issue yet")
open("project/Ringed.dc.html", "w").write(page("Ringed Plasma desktop", 1280, 840, ringed))

# ---------- Harp: Plasma Mobile's Folio home, Breeze blue.
pm_apps = [("phone", "Phone"), ("chat", "Spacebar"), ("globe", "Angelfish"), ("term", "QMLKonsole"), ("clock", "Clock"), ("cloud", "Weather"), ("calc", "Calculator"), ("image", "Photos"),
           ("bag", "Discover"), ("gear", "Settings"), ("pkg", "System Image")]
hb = lambda i, l, lab=True: f'<button aria-label="{l}" style="border: 0; background: transparent; color: #FFF; font: inherit; font-size: 12px; display: flex; flex-direction: column; align-items: center; gap: 6px; padding: 0; text-shadow: 0 1px 3px rgba(0,0,0,0.6)">{appicon(i, 56, 14) if i != "pkg" else simg(56, 14)}{l if lab else ""}</button>'
navb = lambda l, i: f'<button aria-label="{l}" style="width: 72px; height: 44px; border: 0; background: transparent; color: #FFF; display: flex; align-items: center; justify-content: center">{ic(ICON[i], 22)}</button>'
harp = phone(f'''<div style="height: 30px; flex: none; display: flex; align-items: center; justify-content: space-between; padding: 0 14px; font-size: 13px; color: #FFF; background: rgba(0,0,0,0.35)"><span>10:24</span><span style="display: inline-flex; gap: 8px; align-items: center">{ic(ICON["cell"], 15)}{ic(ICON["wifi"], 15)}{ic(ICON["bat"], 17)}</span></div>
<div style="flex: 1; padding: 32px 20px 0; display: flex; flex-direction: column; gap: 22px">
<div style="text-shadow: 0 1px 4px rgba(0,0,0,0.6)"><div style="font-size: 64px; font-weight: 300; line-height: 1">10:24</div><div style="font-size: 16px; margin-top: 6px">Saturday, 5 December</div></div>
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 20px 6px">{"".join(hb(*a) for a in pm_apps[4:])}</div>
<div style="margin-top: auto">{notify("Update ready", "harp:45 finishes installing when you restart.", bg="rgba(32,35,38,0.92)", action="Restart")}</div>
<div style=" display: flex; justify-content: space-around; background: rgba(32,35,38,0.75); border-radius: 22px; padding: 12px 8px; margin-bottom: 12px">{"".join(hb(*a, lab=False) for a in pm_apps[:4])}</div></div>
<div style="height: 48px; flex: none; background: rgba(0,0,0,0.6); display: flex; justify-content: space-around; align-items: center">{navb("Task switcher", "tasks")}{navb("Home", "home")}{navb("Close app", "close")}</div>''', tint=vfill("harp"))
open("project/Harp.dc.html", "w").write(page("Harp Plasma Mobile home", 390, 914, framed(harp, 390, "System Image app and notice: no tracking issue yet")))

# ---------- Elephant: Plasma Bigscreen at 1080p, scaled. Breeze blue focus, as stock.
def tvt(i, l, focus=False):
    return (f'<button style="height: 168px; border-radius: 12px; border: 4px solid {B["accent"] if focus else "transparent"}; background: {"#2F3A42" if focus else "#232A2F"}; color: #FFF; font: inherit; font-size: 22px; font-weight: 600; '
            f'display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px; {"transform: scale(1.04);" if focus else ""}">{appicon(i, 72, 18) if i != "pkg" else simg(72, 18)}{l}</button>')
row = lambda title, items: f'<div style="display: flex; flex-direction: column; gap: 14px"><div style="font-size: 24px; font-weight: 600">{title}</div><div style="display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 22px">{items}</div></div>'
elephant = f'''<div style="width: 1280px; height: 720px; position: relative; overflow: hidden; background: #16191C; color: #FFF; {FONT_UI}">{wallpaper(vfill("elephant"))}
<div style="position: absolute; inset: 0; background: rgba(10,12,14,0.55); box-sizing: border-box; padding: 36px 64px; display: flex; flex-direction: column; gap: 30px">
<div style="display: flex; justify-content: space-between; align-items: center"><div style="display: flex; align-items: center; gap: 16px">{glyph("A", 48)}<span style="font-size: 26px; font-weight: 600">Home</span></div>
<div style="display: flex; align-items: center; gap: 22px; font-size: 24px">{ic(ICON["wifi"], 26)}<span style="font-weight: 600">20:24</span></div></div>
{row("Applications", tvt("bag", "Discover", True) + f'<div style="grid-column: span 4; height: 168px; box-sizing: border-box; border: 2px dashed rgba(255,255,255,0.35); border-radius: 12px; display: flex; align-items: center; justify-content: center; font-size: 20px; color: #D0D4D8">Apps you add from Flathub show up here</div>')}
{row("Settings", tvt("wifi", "Network") + tvt("gear", "Display and audio") + tvt("pkg", "System Image") + "<div></div><div></div>")}
</div>
<div style="position: absolute; right: 64px; bottom: 36px; width: 440px">{notify("Update ready", "elephant:45 finishes installing the next time the TV restarts.", bg="rgba(32,35,38,0.95)", action="Restart")}</div></div>'''
elephant = framed(elephant, 1280, "Bigscreen's browser and media player wait on packages#7; System Image has no issue yet")
open("project/Elephant.dc.html", "w").write(page("Elephant Bigscreen home", 1280, 760, elephant))

# ---------- Leopard: boots straight into Steam. Pinniped only owns the splash.
deck = lambda inner: screen(600, 375, inner, bg="#000")
steam = deck(f'<div style="position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px; color: #C7D5E0; background: linear-gradient(160deg, #1B2838, #0E141B)">{ic(ICON["steam"], 56, 1.6)}<div style="font-size: 20px; font-weight: 600">Steam (gamescope session)</div></div>')
gdm = deck(f'''<div style="position: absolute; inset: 0; background: #1E1E22; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 12px; color: #FFF">
<div style="position: absolute; top: 0; left: 0; right: 0; height: 26px; display: flex; align-items: center; justify-content: center; font-size: 12px; font-weight: 700">Sat 5 Dec  10:24</div>
<span aria-hidden="true" style="width: 72px; height: 72px; border-radius: 36px; background: #3584E4; display: inline-flex; align-items: center; justify-content: center; font-size: 28px; font-weight: 700">AR</span>
<div style="font-size: 18px; font-weight: 700">Alex Rivera</div>
<label for="gdm-pw" style="position: absolute; width: 1px; height: 1px; overflow: hidden">Password</label><input id="gdm-pw" type="password" placeholder="Password" style="width: 240px; height: 36px; box-sizing: border-box; border-radius: 8px; border: 1px solid #5E5E64; background: rgba(255,255,255,0.08); color: #FFF; padding: 0 12px; font: inherit; font-size: 14px">
<div style="font-size: 12px; color: #C0C0C4">Session: Steam</div></div>''')
step = lambda c, inner: f'<div style="display: flex; flex-direction: column; gap: 12px">{cap(c)}{inner}</div>'
leopard = f'''<div style="width: 1280px; min-height: 1040px; box-sizing: border-box; padding: 48px 56px; background: {KELP_NIGHT}; color: {FOAM}; {FONT_UI}; display: flex; flex-direction: column; gap: 24px">
<div style="display: flex; justify-content: space-between; align-items: flex-end; gap: 40px"><div style="display: flex; flex-direction: column; gap: 10px">{eyebrow("LEOPARD / GAME MODE")}<h1 style="margin: 0; {D}; font-weight: 700; font-size: 40px; letter-spacing: -0.02em">From power button to Steam</h1></div>{stage("proposed", "never booted on hardware: factory#42")}</div>
<div style="display: grid; grid-template-columns: 560px 600px; gap: 32px 40px; align-items: start">
{step("1. THE PINNIPED SPLASH (PROPOSED)", splash("leopard:45 / starting", 0.7))}
{step("2. GDM SIGN-IN: THERE IS NO AUTOLOGIN YET", gdm)}
<div style="font-size: 15px; line-height: 1.5; color: {MIST}; padding-top: 34px">Today GDM asks for a password before Steam starts; there is no autologin. Leopard has not booted on a Steam Deck or any other hardware yet (factory#42). Pinniped would own only the splash.</div>
{step("3. STEAM&#39;S GAMESCOPE SESSION", steam)}
</div></div>'''
open("project/Leopard.dc.html", "w").write(page("Leopard, boot to Steam", 1280, 1040, leopard))
