from tokens import *
from glyphs import glyph, page
from faces import face, V, SHIPPED
from pip import pip
from wall import wallpaper
from ui import eyebrow, cap, stage, tag
from shell import *
from ux import phone, screen
D, M = FONT_DISPLAY, FONT_MONO

# The System Image app is Pinniped's own, built with libadwaita, so it uses
# libadwaita's widgets and the system accent; Pip is the only brand illustration.
def group(title, rows, desc=""):
    d = f'<div style="font-size: 13px; color: {ADW["dim"]}">{desc}</div>' if desc else ""
    return (f'<div style="display: flex; flex-direction: column; gap: 8px"><div style="font-size: 14px; font-weight: 700">{title}</div>{d}'
            f'<div style="background: {ADW["card"]}; border-radius: 12px; overflow: hidden">{"".join(rows)}</div></div>')
def row(title, sub="", suffix="", first=False):
    s = f'<div style="font-size: 13px; color: {ADW["dim"]}">{sub}</div>' if sub else ""
    return (f'<div style="min-height: 56px; display: flex; align-items: center; gap: 12px; padding: 8px 14px; box-sizing: border-box; {"" if first else "border-top: 1px solid " + ADW["line"]}">'
            f'<div style="flex: 1; min-width: 0"><div style="font-size: 15px">{title}</div>{s}</div>{suffix}</div>')
mono = lambda t: f'<span style="{M}; font-size: 13px">{t}</span>'
plain = lambda v: f'<span style="{M}; font-weight: 600">{v}:45</span>'

banner = (f'<div style="background: {ADW["card"]}; border-radius: 12px; padding: 14px 18px; display: flex; align-items: center; gap: 16px">{pip("lantern", 120)}'
          f'<div style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 4px"><div style="font-weight: 700; font-size: 17px">An update is ready</div>'
          f'<div style="font-size: 14px; line-height: 1.45; color: {ADW["dim"]}">Build {mono("45-20261205")} is downloaded and checked. It finishes installing when you restart. Nothing restarts on its own.</div></div>'
          f'<div style="display: flex; flex-direction: column; gap: 8px">{btn_adw("Restart and update", "suggested")}{btn_adw("What changed")}</div></div>')
main = f'''<div style="flex: 1; overflow: hidden; padding: 22px 0; display: flex; justify-content: center"><div style="width: 640px; display: flex; flex-direction: column; gap: 22px">
{banner}
{group("Running now", [row(f'<span style="display: inline-flex; align-items: center; gap: 10px">{face("harbor", 32)}Harbor, the GNOME desktop</span>', first=True, suffix=plain("harbor")), row("Build", suffix=mono("45-20261128")), row("Signature", suffix='<span style="font-size: 14px">Verified</span>')])}
{group("Previous image", [row(f'Build {mono("45-20261121")}', "Kept on disk as your way back.", btn_adw("Roll back…"), first=True)])}
{group("Seal", [row("Change seal", "Switch to another shell. Your files and Flatpak apps stay.", btn_adw("Change…"), first=True)])}
</div></div>'''

opts = [("harbor", "GNOME desktop", 0), ("ringed", "KDE Plasma desktop", 1), ("elephant", "Plasma Bigscreen, for TVs", 0)]
radio = lambda on: (f'<span style="width: 20px; height: 20px; border-radius: 10px; box-sizing: border-box; border: 2px solid {ADW["accent_bg"] if on else ADW["dim"]}; display: inline-flex; align-items: center; justify-content: center; flex: none">'
                    + (f'<span style="width: 10px; height: 10px; border-radius: 5px; background: {ADW["accent_bg"]}"></span>' if on else "") + '</span>')
optrows = "".join(f'<label style="display: flex; align-items: center; gap: 12px; padding: 10px 14px; {"" if i == 0 else "border-top: 1px solid " + ADW["line"]}; cursor: pointer">'
                  f'<input type="radio" name="seal" {"checked" if on else ""} style="position: absolute; opacity: 0; width: 1px; height: 1px">{radio(on)}{face(v, 36)}'
                  f'<span style="flex: 1"><span style="display: block; font-size: 15px; font-weight: 600">{V[v][0]}{" (current)" if v == "harbor" else ""}</span><span style="display: block; font-size: 13px; color: {ADW["dim"]}">{d}</span></span>{plain(v)}</label>'
                  for i, (v, d, on) in enumerate(opts))
dialog = f'''<div style="position: absolute; inset: 46px 0 0; background: {ADW["shade"]}; display: flex; align-items: center; justify-content: center">
<div role="dialog" aria-modal="true" aria-labelledby="sw-t" style="width: 480px; background: {ADW["head"]}; border-radius: 14px; padding: 22px 22px 18px; display: flex; flex-direction: column; gap: 14px; box-shadow: 0 12px 40px rgba(0,0,0,0.5)">
<div id="sw-t" style="font-size: 20px; font-weight: 700; text-align: center">Change seal</div>
<div style="font-size: 14px; line-height: 1.45; color: {ADW["dim"]}; text-align: center">Pick the shell you want. Your files and Flatpak apps stay; desktop settings don't carry over between shells. The new seal downloads now and starts after you restart.</div>
<div role="radiogroup" aria-label="Seals" style="background: {ADW["card"]}; border-radius: 12px; overflow: hidden">{optrows}</div>
<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 10px">{btn_adw("Cancel", h=40)}{btn_adw("Download Ringed", "suggested", 40)}</div>
<div style="font-size: 13px; line-height: 1.4; color: {ADW["dim"]}; text-align: center">Harbor stays on disk as your way back until Ringed's first update.</div>
</div></div>'''
win = f'''<div style="position: absolute; left: 120px; top: 64px; width: 1040px; height: 704px; border-radius: 14px; overflow: hidden; background: {ADW["win"]}; color: {ADW["fg"]}; box-shadow: 0 10px 40px rgba(0,0,0,0.5); display: flex; flex-direction: column">
{headerbar("System Image")}{main}{dialog}</div>'''
upd = framed(f'''<div style="width: 1280px; height: 800px; position: relative; overflow: hidden; background: {KELP_NIGHT}; color: #FFF; {FONT_UI}">{wallpaper()}
<div style="position: absolute; inset: 0; display: flex; flex-direction: column">{gnome_bar()}</div>{win}</div>''', 1280, "System Image app, no tracking issue yet")
open("project/Updates.dc.html", "w").write(page("System Image app on Harbor", 1280, 840, upd))

# ---------- Phone first run: step 1 of 5
langs = [("English (United Kingdom)", 1), ("English (United States)", 0), ("Español", 0), ("Français", 0), ("Deutsch", 0)]
lrows = "".join(f'<label style="height: 52px; display: flex; align-items: center; gap: 12px; padding: 0 14px; {"" if i == 0 else "border-top: 1px solid " + ADW["line"]}"><input type="radio" name="lang" {"checked" if on else ""} style="position: absolute; opacity: 0; width: 1px; height: 1px">{radio(on)}<span style="font-size: 15px; font-weight: {700 if on else 400}">{l}</span></label>' for i, (l, on) in enumerate(langs))
pdots = "".join(f'<span style="width: {22 if i == 0 else 8}px; height: 8px; border-radius: 4px; background: {ADW["accent_bg"] if i == 0 else ADW["line"]}"></span>' for i in range(5))
setup = phone(f'''{phosh_bar(dark=True)}
<div style="flex: 1; background: {ADW["win"]}; padding: 18px 20px 20px; display: flex; flex-direction: column; gap: 16px">
<div style="display: flex; justify-content: center">{pip("wave", 200)}</div>
<div style="display: flex; flex-direction: column; gap: 6px; text-align: center"><h1 style="margin: 0; {D}; font-weight: 700; font-size: 28px; letter-spacing: -0.02em">Welcome ashore</h1><div style="font-size: 15px; line-height: 1.45; color: {ADW["dim"]}">This phone runs Hooded, the Phosh shell. First, pick a language.</div></div>
<div role="radiogroup" aria-label="Language" style="background: {ADW["card"]}; border-radius: 12px; overflow: hidden">{lrows}</div>
<div style="margin-top: auto; display: flex; flex-direction: column; gap: 12px; align-items: center"><div aria-label="Step 1 of 5: language, Wi-Fi, time zone, your name, a passcode" style="display: flex; gap: 6px">{pdots}</div>
<button style="width: 100%; height: 48px; border-radius: 24px; border: 0; background: {ADW["accent_bg"]}; color: #FFF; font: inherit; font-size: 16px; font-weight: 700">Next</button></div>
</div>{home_bar()}''', wp=False)
open("project/PhoneSetup.dc.html", "w").write(page("Hooded first run, step 1", 390, 914, framed(setup, 390, "First run: factory#13")))

# ---------- Phone after a rollback
pupd = phone(f'''{phosh_bar(dark=True)}
<div style="flex: 1; background: {ADW["win"]}; display: flex; flex-direction: column">
<div style="height: 46px; flex: none; background: {ADW["head"]}; display: flex; align-items: center; justify-content: center; font-size: 15px; font-weight: 700">System Image</div>
<div style="flex: 1; padding: 16px; display: flex; flex-direction: column; gap: 18px">
<div style="background: {ADW["card"]}; border-radius: 12px; padding: 12px 16px 16px; display: flex; flex-direction: column; align-items: center; gap: 6px; text-align: center">{pip("oops", 168)}<div style="font-weight: 700; font-size: 17px">You rolled back</div><div style="font-size: 14px; line-height: 1.45; color: {ADW["dim"]}">You're on the image you had before. Your files and apps are untouched. Automatic updates are paused until you try again or a newer build arrives.</div><div style="display: flex; gap: 8px; margin-top: 8px">{btn_adw("What changed")}{btn_adw("Try the update again", "suggested")}</div></div>
{group("Running now", [row(f'Build {mono("45-20261121")}', first=True, suffix=f'<span style="{M}; font-weight: 600; font-size: 13px">hooded:45-sdm845</span>'), row("Signature", suffix='<span style="font-size: 14px">Verified</span>')])}
{group("The update you left", [row(f'Build {mono("45-20261205")}', "Stays on disk. It won't install again unless you ask.", first=True)])}
</div></div>{home_bar()}''', wp=False)
open("project/PhoneUpdate.dc.html", "w").write(page("Hooded after a rollback", 390, 914, framed(pupd, 390, "System Image app: no tracking issue yet")))

# ---------- README badges and the social card
def badge(l, r, bg, fg=ABYSS, bd=None, sty="solid"):
    b = f"; border: 1.5px {sty} {bd}" if bd else ""
    return f'<span style="display: inline-flex; {M}; font-size: 12px; border-radius: 6px; overflow: hidden"><span style="background: {SHOAL}; color: {FOAM}; padding: 5px 9px">{l}</span><span style="background: {bg}; color: {fg}; padding: 5px 9px; font-weight: 600{b}; border-radius: 0 6px 6px 0">{r}</span></span>'
seal_b = "".join(badge("pinniped", t, ABYSS, vtext(v), CONTROL) for v, t in (("harbor", "harbor:45"), ("hooded", "hooded:45-sdm845"), ("leopard", "leopard:45")))
stat_b = "".join(badge("device", STATUS[s][0].lower(), STATUS[s][1] if STATUS[s][1] != "transparent" else ABYSS, STATUS[s][2], None if STATUS[s][1] != "transparent" else STATUS[s][3], STATUS[s][4]) for s in ("booted", "published", "untested", "planned"))
card = f'''<div style="position: relative; width: 600px; height: 315px; border-radius: 14px; overflow: hidden; border: 1px solid {HAIR}; background: linear-gradient(160deg, {KELP_NIGHT}, {ABYSS})">
<svg aria-hidden="true" viewBox="0 0 600 315" style="position: absolute; inset: 0"><path d="M0 262q37-14 75 0t75 0 75 0 75 0 75 0 75 0 75 0 75 0V315H0z" fill="{SEA_GREEN}" opacity="0.35"/><path d="M0 286q37-12 75 0t75 0 75 0 75 0 75 0 75 0 75 0 75 0V315H0z" fill="{SEA_GREEN}" opacity="0.6"/></svg>
<div style="position: absolute; left: 48px; top: 54px; display: flex; flex-direction: column; gap: 14px">{glyph("A", 72)}<div style="{D}; font-weight: 700; font-size: 38px; letter-spacing: -0.02em; line-height: 1">Pinniped <span style="font-weight: 400; color: {KELP}">OS</span></div><div style="font-size: 18px; color: {SPRAY}">At home on every shore.</div></div>
<div style="position: absolute; right: 18px; bottom: 6px">{pip("hello", 230)}</div></div>'''
assets = f'''<div style="width: 1280px; min-height: 460px; box-sizing: border-box; padding: 44px 52px; background: {KELP_NIGHT}; color: {FOAM}; {FONT_UI}; display: flex; gap: 48px">
<div style="flex: 1; display: flex; flex-direction: column; gap: 16px">{eyebrow("README AND SHARING")}<h1 style="margin: 0; {D}; font-weight: 700; font-size: 30px">Badges and the social card</h1>
{cap("IMAGE BADGES")}<div style="display: flex; flex-wrap: wrap; gap: 10px">{seal_b}</div>
{cap("DEVICE STATUS BADGES")}<div style="display: flex; flex-wrap: wrap; gap: 10px">{stat_b}</div>
{cap("SIGNING")}<div style="display: flex; flex-wrap: wrap; gap: 10px">{badge("signed", "cosign", KELP)}</div></div>
<div style="display: flex; flex-direction: column; gap: 10px">{cap("SOCIAL CARD, 1200 × 630")}{card}</div>
</div>'''
open("project/WebAssets.dc.html", "w").write(page("Pinniped OS badges and social card", 1280, 460, assets))
