from tokens import *
from glyphs import page
from faces import face, V, SHIPPED, WHY, TAGS, EXPERIMENTAL, FOSSIL, NUM
from ui import tag, eyebrow, cap
D = FONT_DISPLAY

def tile(v):
    name, col, shell, ff = V[v]
    shipped = v in SHIPPED
    st = "published" if shipped else ff.split(",")[0]
    border = f"1px solid {HAIR}" if shipped else f"1.5px {'dotted' if st == 'reserved' else STATUS['planned'][4]} {CONTROL}"
    t = TAGS.get(v, "no tag yet")
    state = ff + ("; experimental" if v in EXPERIMENTAL else "") if shipped else st.capitalize()
    return (f'<div style="background: {ABYSS}; border: {border}; border-radius: 14px; padding: 18px 20px; display: flex; gap: 16px; align-items: flex-start"><span style="flex: none; display: flex">{face(v, 88)}</span>'
            f'<div style="display: flex; flex-direction: column; gap: 4px; min-width: 0"><div style="{D}; font-weight: 700; font-size: 24px; color: {vtext(v)}">{name}</div>'
            f'<div style="font-size: 15px; color: {SPRAY}">{shell}</div><div style="font-size: 13px; color: {HAZE}">{state} &middot; <span style="{FONT_MONO}; font-size: 12px">{t}</span></div>'
            f'<div style="font-size: 13px; line-height: 1.4; color: {MIST}; margin-top: 4px">{WHY[v]}</div></div></div>')

chip = lambda t, on, sty="solid": f'<span style="{FONT_MONO}; font-size: 13px; color: {ABYSS if on else MIST}; background: {KELP if on else "transparent"}; border: 1.5px {sty} {KELP if on else CONTROL}; border-radius: 999px; padding: 4px 12px; white-space: nowrap">{t}</span>'
tiles = "".join(tile(v) for v in V)
live = "".join(chip(t, True) for t in ("-droidc", "-sdm845"))
road = chip("-rpi", False, "dashed") + chip("-surface", False, "dashed") + "".join(chip(t, False) for t in ("-sm8450", "-asahi", "-t2", "-librem5", "-pinephone", "-sc7280", "-msm8916", "-omni"))
bases = chip("45 / Fedora", True) + chip("forky / Debian", True) + chip("Alpine / Nura, later", False)
col = lambda h, b: f'<div style="display: flex; flex-direction: column; gap: 14px">{cap(h)}{b}</div>'
p = lambda t: f'<div style="font-size: 15px; line-height: 1.5; color: {MIST}">{t}</div>'
body = f'''<div style="width: 1840px; min-height: 1260px; box-sizing: border-box; padding: 56px 64px; background: {KELP_NIGHT}; color: {FOAM}; {FONT_UI}; display: flex; flex-direction: column; gap: 32px">
<div style="display: flex; justify-content: space-between; align-items: flex-end; gap: 48px">
<div style="display: flex; flex-direction: column; gap: 10px">{eyebrow("VARIANT FAMILY")}
<h1 style="margin: 0; {D}; font-weight: 700; font-size: 48px; letter-spacing: -0.02em">One seal per shell.</h1></div>
<p style="margin: 0; font-size: 17px; line-height: 1.5; color: {MIST}; max-width: 820px">{NUM[len(SHIPPED)].capitalize()} seals are published today. {NUM[len(FOSSIL)].capitalize()} more are planned for retro desktops (outlined), and Bearded is a reserved name (dotted). Each face borrows its species' look: Pip's eyes and muzzle, a different head. The retro desktops take fossil pinnipeds, drawn against beds of rock. The base and the device never change the seal: they live in the tag.</p>
</div>
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px">{tiles}</div>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 40px">
{col("TAG ANATOMY", f'<div style="font-size: 30px; background: {ABYSS}; border-radius: 12px; padding: 18px 20px">{tag("hooded", suffix="-sdm845")}</div>' + p(f'<span style="color: {vtext("hooded")}; font-weight: 600">Seal</span> in its name colour, <span style="color: {KELP}; font-weight: 600">release word</span> in kelp, <span style="color: {FOAM}; font-weight: 600">platform suffix</span> in foam. On light grounds the whole tag is Abyss. Use it wherever a tag is set large: site, catalog, fastfetch.'))}
{col("PLATFORMS AND BASES", f'<div style="display: flex; flex-wrap: wrap; gap: 8px">{live}{road}</div>' + p("Platform suffixes stay typographic chips: filled once published, outlined until then (-rpi and -surface build but aren't published yet, so their outlines are dashed). With 25 or more device tags planned, no per-device artwork.") + f'<div style="display: flex; flex-wrap: wrap; gap: 8px">{bases}</div>')}
{col("COLOUR AND BADGE RULES", p('Variant colours mark a seal and nothing else: never a status, a warning or a button. Sea Green and Lantern belong to the brand, so no seal uses them.') + p(f'{NUM[len(V)].capitalize()} colours can\'t all be told apart by everyone, so colour is never the only cue: each badge has its own outline and always comes with its name. Badges are never drawn below 32px.') + p(f'<span style="color: {FOAM}; font-weight: 600">Renamed:</span> the immersive XR image is Bearded (it was Steller, a sea lion, then briefly Grey). The LuneOS shell is Caspian (it was Ross). Older tracker issues still use the old names.'))}
</div>
</div>'''
open("project/Variants.dc.html", "w").write(page("Pinniped OS variant family", 1840, 1260, body))
