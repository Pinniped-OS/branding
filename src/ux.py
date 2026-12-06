from tokens import *
from glyphs import glyph, page
from faces import face, V, SHIPPED
from pip import pip
from wall import wallpaper
from ui import eyebrow, cap, stage
from shell import *
D, M = FONT_DISPLAY, FONT_MONO

def screen(w, h, inner, bg=ABYSS, extra=""):
    return f'<div style="width: {w}px; height: {h}px; flex: none; position: relative; overflow: hidden; border-radius: 14px; background: {bg}; color: {FOAM}; {FONT_UI}; {extra}">{inner}</div>'

# ---------- Boot and first run
def splash(status, progress, note=""):
    # progress None = indeterminate: a short lit stretch travels along the swell.
    a, b = (0, round(160 * progress)) if progress is not None else (60, 108)
    cid = f"pc{a}-{b}"
    swell = (f'<svg aria-hidden="true" width="168" height="20" viewBox="0 0 168 20"><path d="M4 12q10-9 20 0t20 0 20 0 20 0 20 0 20 0 20 0 20 0" fill="none" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
             f'<clipPath id="{cid}"><rect x="{a}" width="{b - a + 4}" height="20"/></clipPath><path clip-path="url(#{cid})" d="M4 12q10-9 20 0t20 0 20 0 20 0 20 0 20 0 20 0 20 0" fill="none" stroke="{KELP}" stroke-width="5" stroke-linecap="round"/></svg>')
    n = f'<div style="font-size: 14px; color: {SPRAY}">{note}</div>' if note else ""
    return screen(560, 350, f'<div style="position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 22px">{glyph("A", 104)}{swell}<div style="{M}; font-size: 13px; color: {HAZE}">{status}</div>{n}</div>')

def adw_field(i, l, v="", t="text"):
    return (f'<div style="display: flex; flex-direction: column; gap: 6px"><label for="{i}" style="font-size: 13px; color: {ADW["dim"]}">{l}</label>'
            f'<input id="{i}" type="{t}" value="{v}" style="height: 42px; box-sizing: border-box; border-radius: 8px; border: 1px solid {ADW["line"]}; background: rgba(255,255,255,0.08); color: {ADW["fg"]}; padding: 0 12px; font: inherit; font-size: 15px"></div>')
avatar = f'<span aria-hidden="true" style="width: 96px; height: 96px; border-radius: 48px; background: #3584E4; color: #FFF; display: inline-flex; align-items: center; justify-content: center; font-size: 38px; font-weight: 700">AR</span>'
setup_win = f'''<div style="width: 600px; height: 560px; flex: none; border-radius: 14px; overflow: hidden; background: {ADW["win"]}; color: {ADW["fg"]}; display: flex; flex-direction: column">
{headerbar("About You", "", btn_adw("Previous"), btn_adw("Next", "suggested"), close=False)}
<div style="flex: 1; padding: 30px 90px 28px; display: flex; flex-direction: column; align-items: center; gap: 16px; text-align: center">
{avatar}
<div style="font-weight: 800; font-size: 24px">About You</div>
<div style="font-size: 14px; color: {ADW["dim"]}">We need a few details to complete setup.</div>
<div style="align-self: stretch; display: flex; flex-direction: column; gap: 14px; text-align: left">{adw_field("fb-name", "Full Name", "Alex Rivera")}{adw_field("fb-user", "Username", "alex")}</div>
</div></div>'''
boot = f'''<div style="width: 1280px; min-height: 980px; box-sizing: border-box; padding: 48px 56px; background: {KELP_NIGHT}; color: {FOAM}; {FONT_UI}; display: flex; flex-direction: column; gap: 24px">
<div style="display: flex; justify-content: space-between; align-items: flex-end; gap: 40px"><div style="display: flex; flex-direction: column; gap: 10px">{eyebrow("HARBOR / BOOT AND FIRST RUN")}<h1 style="margin: 0; {D}; font-weight: 700; font-size: 40px; letter-spacing: -0.02em">Boot and first run</h1></div>{stage("proposed", "splash: factory#13")}</div>
<div style="display: flex; gap: 32px; align-items: flex-start">
<div style="display: flex; flex-direction: column; gap: 12px">{cap("STARTING UP")}{splash("harbor:45 / starting", 0.55)}
{cap("SHUTTING DOWN WITH AN UPDATE WAITING")}{splash("harbor:45 / finishing the update", None, "Keep the power on. This can take a few minutes.")}</div>
<div style="display: flex; flex-direction: column; gap: 12px">{cap("FIRST RUN: GNOME INITIAL SETUP, UNCHANGED")}{setup_win}</div>
</div></div>'''
open("project/Boot.dc.html", "w").write(page("Harbor boot and first run", 1280, 980, boot))

# ---------- Phone lock (Phosh): the clock, then the keypad after a swipe up
def phone(inner, wp=True, tint=None):
    bg = wallpaper(tint or vfill("hooded"), portrait=True) if wp else ""
    return screen(390, 844, f'{bg}<div style="position: absolute; inset: 0; display: flex; flex-direction: column">{inner}</div>', bg=ADW["win"], extra="border-radius: 28px")
lock1 = phone(f'''{phosh_bar()}
<div style="flex: 1; display: flex; flex-direction: column; align-items: center; padding: 64px 20px 0; gap: 6px">
<div style="font-size: 84px; font-weight: 300; letter-spacing: -0.02em; line-height: 1">10:24</div>
<div style="font-size: 18px">Saturday 5 December</div>
<div style="margin-top: 36px; width: 100%">{notify("Update ready", "hooded:45 finishes installing when you restart.", action="Restart")}</div>
<div style="margin-top: auto; padding-bottom: 18px; display: flex; flex-direction: column; align-items: center; gap: 8px; font-size: 15px">{ic('<path d="M6 15l6-6 6 6"/>', 22)}Swipe up to unlock</div>
</div>{home_bar()}''')
key = lambda k, sub="": f'<button style="height: 64px; border-radius: 32px; border: 0; background: rgba(255,255,255,0.14); color: #FFF; font: inherit; font-size: 26px; display: flex; flex-direction: column; align-items: center; justify-content: center; line-height: 1">{k}<span style="font-size: 10px; letter-spacing: 0.1em; color: {ADW["dim"]}; height: 10px">{sub}</span></button>'
pad = "".join(key(k, s) for k, s in (("1", ""), ("2", "ABC"), ("3", "DEF"), ("4", "GHI"), ("5", "JKL"), ("6", "MNO"), ("7", "PQRS"), ("8", "TUV"), ("9", "WXYZ")))
lock2 = phone(f'''{phosh_bar()}
<div style="flex: 1; display: flex; flex-direction: column; align-items: center; padding: 40px 36px 12px; gap: 18px; background: rgba(0,0,0,0.45)">
{ic(ICON["lock"], 28)}<div style="font-size: 17px; font-weight: 600">Enter passcode</div>
<label for="lock-pw" style="position: absolute; width: 1px; height: 1px; overflow: hidden">Passcode</label>
<div style="width: 100%; display: flex; gap: 10px"><input id="lock-pw" type="password" value="2580" style="flex: 1; min-width: 0; height: 46px; box-sizing: border-box; border-radius: 10px; border: 1px solid rgba(255,255,255,0.5); background: rgba(255,255,255,0.12); color: #FFF; padding: 0 14px; font: inherit; font-size: 18px; letter-spacing: 0.2em; text-align: center">
<button style="height: 46px; padding: 0 18px; border-radius: 10px; border: 0; background: {ADW["accent_bg"]}; color: #FFF; font: inherit; font-size: 15px; font-weight: 700">Unlock</button></div>
<div style="margin-top: auto; width: 100%; display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px 22px">{pad}
<button style="height: 64px; border: 0; background: transparent; color: #FFF; font: inherit; font-size: 15px">Emergency</button>{key("0", "+")}<button aria-label="Delete" style="height: 64px; border: 0; background: transparent; color: #FFF; display: flex; align-items: center; justify-content: center">{ic(ICON["del"], 26)}</button></div>
</div>{home_bar()}''')
plock = framed(f'<div style="display: flex; gap: 40px">{lock1}{lock2}</div>', 820, "The update notice comes from the System Image app: no tracking issue yet")
open("project/PhoneLock.dc.html", "w").write(page("Hooded lock screen and keypad", 820, 884, plock))

# ---------- Phone home (Phosh): the app overview, and quick settings pulled down
favs = ("phone", "chat", "contact", "folder")
grid = [("phone", "Calls"), ("chat", "Chats"), ("contact", "Contacts"), ("clock", "Clocks"), ("cloud", "Weather"), ("term", "Console"),
        ("text", "Text Editor"), ("folder", "Files"), ("gear", "Settings"), ("bag", "Bazaar"), ("pkg", "System Image")]
def tile(i, l):
    ico = appicon(i, 56) if i != "pkg" else f'<span style="width: 56px; height: 56px; border-radius: 13px; background: {ABYSS}; display: inline-flex; align-items: center; justify-content: center">{glyph("A", 44)}</span>'
    return f'<button style="border: 0; background: transparent; color: #FFF; font: inherit; font-size: 12px; display: flex; flex-direction: column; align-items: center; gap: 6px; padding: 0">{ico}{l}</button>'
overview = phone(f'''{phosh_bar()}
<div style="flex: 1; display: flex; flex-direction: column; gap: 18px; padding: 14px 16px 0; background: rgba(0,0,0,0.55)">
<div style="display: flex; align-items: center; gap: 10px; height: 44px; border-radius: 22px; background: rgba(255,255,255,0.14); padding: 0 16px">{ic(ICON["search"], 18)}<label for="app-search" style="position: absolute; width: 1px; height: 1px; overflow: hidden">Search apps</label><input id="app-search" placeholder="Search apps" style="flex: 1; border: 0; background: transparent; color: #FFF; font: inherit; font-size: 15px; outline-offset: 6px"></div>
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 20px 6px">{"".join(tile(i, l) for i, l in grid)}</div>
<div style="margin-top: auto; display: flex; justify-content: space-around; padding: 12px 0 8px; border-top: 1px solid rgba(255,255,255,0.18)">{"".join(f'<button aria-label="{dict(grid)[i]}" style="border: 0; background: transparent; padding: 0">{appicon(i, 48)}</button>' for i in favs)}</div>
</div>{home_bar()}''')
qs = [("wifi", "Wi-Fi", "Home", 1), ("cell", "Mobile data", "4G", 1), ("bt", "Bluetooth", "Off", 0), ("torch", "Torch", "Off", 0), ("rotate", "Auto-rotate", "On", 1), ("bell", "Notifications", "On", 1)]
qsb = "".join(f'<button aria-pressed="{"true" if on else "false"}" style="height: 60px; border-radius: 30px; border: 0; background: {ADW["accent_bg"] if on else "rgba(255,255,255,0.12)"}; color: #FFF; display: flex; align-items: center; gap: 10px; padding: 0 14px; font: inherit; text-align: left">{ic(ICON[i], 20)}<span style="display: flex; flex-direction: column; line-height: 1.25"><span style="font-size: 14px; font-weight: 700">{l}</span><span style="font-size: 12px; opacity: 0.85">{s}</span></span></button>' for i, l, s, on in qs)
slider = lambda i, l, v: f'<div style="display: flex; align-items: center; gap: 12px">{ic(ICON[i], 20)}<div role="slider" aria-label="{l}" aria-valuenow="{v}" aria-valuemin="0" aria-valuemax="100" tabindex="0" style="flex: 1; height: 6px; border-radius: 3px; background: rgba(255,255,255,0.2); position: relative"><span style="position: absolute; left: 0; top: 0; bottom: 0; width: {v}%; border-radius: 3px; background: {ADW["accent_bg"]}"></span><span style="position: absolute; left: calc({v}% - 10px); top: -7px; width: 20px; height: 20px; border-radius: 10px; background: #FFF"></span></div></div>'
quick = phone(f'''{phosh_bar(dark=True)}
<div style="background: {ADW["win"]}; padding: 16px 16px 18px; display: flex; flex-direction: column; gap: 16px; border-radius: 0 0 24px 24px">
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px">{qsb}</div>
{slider("sun", "Brightness", 70)}{slider("vol", "Volume", 45)}
<div style="display: flex; justify-content: space-between; align-items: center; font-size: 13px; color: {ADW["dim"]}"><span>Saturday 5 December</span><button aria-label="Power" style="width: 40px; height: 40px; border-radius: 20px; border: 0; background: rgba(255,255,255,0.12); color: #FFF; display: flex; align-items: center; justify-content: center">{ic(ICON["power"], 18)}</button></div>
</div>
<div style="padding: 14px 12px; display: flex; flex-direction: column; gap: 10px">{notify("Update ready", "hooded:45 finishes installing when you restart.", action="Restart")}{notify("Gran", "Are you still coming Sunday?", "Chats", appicon("chat", 36, 9))}</div>
<div style="margin-top: auto">{home_bar()}</div>''')
phome = framed(f'<div style="display: flex; gap: 40px">{overview}{quick}</div>', 820, "Phosh with Hooded's apps; System Image and the wallpaper are proposals")
open("project/PhoneHome.dc.html", "w").write(page("Hooded app overview and quick settings", 820, 884, phome))

# ---------- Desktop (GNOME) with Ptyxis and fastfetch
k = lambda key, val: f'<span style="color: {KELP}; font-weight: 600">{key}</span>: {val}'
info = "\n".join([f'<span style="color: {KELP}; font-weight: 600">alex</span>@<span style="color: {KELP}; font-weight: 600">harbor</span>', "-----------",
    k("OS", "Pinniped OS Harbor 45 x86_64"), k("Image", "ghcr.io/pinniped-os/harbor:45"), k("Build", "45-20261128"), k("Kernel", "Linux 7.3.6"),
    k("Uptime", "2 hours, 14 mins"), k("Packages", "1873 (rpm), 21 (flatpak)"), k("Shell", "bash 5.3"), k("DE", "GNOME"), k("Terminal", "ptyxis"), "",
    "".join(f'<span style="color: {vfill(v)}">███</span>' for v in SHIPPED)])
logo = ff_logo()
term = f'''<div style="position: absolute; left: 150px; top: 92px; width: 860px; height: 560px; border-radius: 14px; overflow: hidden; background: #1D1D20; color: #FFF; box-shadow: 0 10px 40px rgba(0,0,0,0.5); display: flex; flex-direction: column">
<div style="height: 46px; flex: none; background: {ADW["head"]}; display: flex; align-items: center; gap: 6px; padding: 0 8px">
<button aria-label="New tab" style="width: 34px; height: 34px; border-radius: 8px; border: 0; background: transparent; color: #FFF; display: flex; align-items: center; justify-content: center">{ic(ICON["plus"], 16)}</button>
<div style="flex: 1; text-align: center; font-size: 14px; font-weight: 700">alex@harbor:~</div>
<button aria-label="Main menu" style="width: 34px; height: 34px; border-radius: 8px; border: 0; background: transparent; color: #FFF; display: flex; align-items: center; justify-content: center">{ic(ICON["menu"], 16)}</button>
<button aria-label="Close" style="width: 24px; height: 24px; border-radius: 12px; border: 0; background: rgba(255,255,255,0.1); color: #FFF; display: flex; align-items: center; justify-content: center; padding: 0">{ic(ICON["close"], 14, 2.4)}</button></div>
<div style="flex: 1; padding: 16px 20px; {M}; font-size: 14px; line-height: 1.55; white-space: pre; overflow: hidden">[alex@harbor ~]$ fastfetch
<span style="display: inline-flex; gap: 28px; vertical-align: top"><span style="display: inline-block; padding-top: 22px; line-height: 1.35">{logo}</span><span style="display: inline-block">{info}</span></span>
[alex@harbor ~]$ <span style="display: inline-block; width: 9px; height: 17px; background: #FFF; vertical-align: text-bottom"></span></div></div>'''
desk = framed(f'''<div style="width: 1280px; height: 800px; position: relative; overflow: hidden; background: {KELP_NIGHT}; color: #FFF; {FONT_UI}">{wallpaper()}
<div style="position: absolute; inset: 0; display: flex; flex-direction: column">{gnome_bar()}</div>{term}</div>''', 1280, "fastfetch, its logo and the wallpaper aren't in the image yet; no tracking issue")
open("project/Desktop.dc.html", "w").write(page("Harbor desktop and terminal", 1280, 840, desk))
