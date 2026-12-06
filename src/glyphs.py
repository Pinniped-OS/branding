BG, FG, BRAND, AC, KELP = "#0C2A30", "#EAF4F1", "#2F8F83", "#F2A541", "#6FC3B5"

def glyph(k, size, fg=FG, bg=BG, label="Pinniped OS mark", ac=None, wave=None):
    AC_, BR_ = ac or AC, wave or BRAND
    if k == "A" and size < 32: k = "S"  # below 32px, the small cut
    if k == "A":
        # The head tapers to a snout on the right; the eye sits up and forward. The stem stops
        # short of the swell, which is 2.5 whole periods centred on x=48, inside the artboard.
        inner = f'''<path d="M31 68V30a10 10 0 0 1 10-10h5c12 0 22 6 24 16 1 6-3 10-9 13-5 3-10 5-15 5h-5a10 10 0 0 1-10-10" fill="none" stroke="{fg}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/><circle cx="52" cy="33" r="3.8" fill="{AC_}"/><path d="M8 85q8 7 16 0t16 0 16 0 16 0 16 0" fill="none" stroke="{BR_}" stroke-width="6" stroke-linecap="round"/>'''
    elif k == "S":
        # Small-size cut for 24px and below: no eye, heavier strokes, a two-crest swell.
        inner = f'''<path d="M30 64V32a10 10 0 0 1 10-10h8a16 16 0 0 1 0 32h-8a10 10 0 0 1-10-10" fill="none" stroke="{fg}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/><path d="M10 85q12.7-9 25.3 0t25.3 0 25.4 0" fill="none" stroke="{BR_}" stroke-width="9" stroke-linecap="round"/>'''
    elif k == "B":
        inner = f'''<path d="M10 88h76" stroke="{BRAND}" stroke-width="6" stroke-linecap="round"/><path d="M22 40C26 68 62 76 78 46" fill="none" stroke="{fg}" stroke-width="20" stroke-linecap="round"/><circle cx="22" cy="37" r="13" fill="{fg}"/><path d="M78 46l9-13M78 46l15-3M44 68l-5 11" stroke="{fg}" stroke-width="8" stroke-linecap="round"/><circle cx="19" cy="33" r="2.8" fill="{bg}"/><circle cx="10.5" cy="40" r="2.4" fill="{AC}"/>'''
    else:
        inner = f'''<circle cx="48" cy="48" r="42" fill="{BRAND}"/><path d="M27 66C27 42 36 28 48 28s21 14 21 38z" fill="{FG}"/><circle cx="40" cy="47" r="3.8" fill="{BG}"/><circle cx="56" cy="47" r="3.8" fill="{BG}"/><ellipse cx="48" cy="56" rx="4.2" ry="3.2" fill="{AC}"/><path d="M9.2 64q6.5-6 12.9 0t12.9 0 12.9 0 12.9 0 12.9 0 12.9 0A42 42 0 0 1 9.2 64z" fill="#14534D"/>'''
    return f'<svg role="img" aria-label="{label}" width="{size}" height="{size}" viewBox="0 0 96 96">{inner}</svg>'

def mascot(k, w=300):
    h = int(w * 0.75)
    eyes = lambda pts, r: "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#071C21"/><circle cx="{x+r*0.3:.1f}" cy="{y-r*0.3:.1f}" r="{r*0.32:.1f}" fill="#EAF4F1"/>' for x, y in pts)
    if k == "A":
        inner = f'''<ellipse cx="120" cy="152" rx="88" ry="11" fill="#123840"/><path d="M156 114c14-8 24-20 26-34" stroke="#9DBDB8" stroke-width="13" stroke-linecap="round" fill="none"/><path d="M86 114c-12 5-18 14-19 24" stroke="#9DBDB8" stroke-width="13" stroke-linecap="round" fill="none"/><path d="M86 152V92c0-34 14-58 36-58s34 24 34 58v60z" fill="#9DBDB8"/><path d="M102 152v-36c0-14 8-22 20-22s18 8 18 22v36z" fill="#EAF4F1"/>{eyes([(109,66),(135,66)],5.5)}<ellipse cx="122" cy="79" rx="6" ry="4.5" fill="#071C21"/><path d="M108 82l-20-4M108 86l-19 4M136 82l20-4M136 86l19 4" stroke="#071C21" stroke-width="1.8" stroke-linecap="round"/><circle cx="104" cy="46" r="2.5" fill="#7FA39E"/><circle cx="140" cy="44" r="3" fill="#7FA39E"/><circle cx="122" cy="40" r="2" fill="#7FA39E"/><path d="M38 152q10-9 20 0t20 0 20 0 20 0 20 0 20 0 20 0 20 0" stroke="{BRAND}" stroke-width="7" fill="none" stroke-linecap="round"/>'''
    elif k == "B":
        inner = f'''<rect x="22" y="150" width="196" height="16" rx="8" fill="#BFE6F2"/><path d="M186 92l18-26M186 92l30-8" stroke="#9DBDB8" stroke-width="14" stroke-linecap="round"/><path d="M62 84C70 132 150 146 186 92" fill="none" stroke="#9DBDB8" stroke-width="44" stroke-linecap="round"/><path d="M72 112C92 140 146 142 172 114" fill="none" stroke="#EAF4F1" stroke-width="14" stroke-linecap="round"/><circle cx="60" cy="76" r="29" fill="#9DBDB8"/><path d="M106 136l-10 16" stroke="#7FA39E" stroke-width="14" stroke-linecap="round"/>{eyes([(54,68)],5.5)}<circle cx="33" cy="80" r="4.5" fill="#071C21"/><path d="M42 86l-16 8M44 90l-12 12" stroke="#071C21" stroke-width="1.8" stroke-linecap="round"/><circle cx="150" cy="98" r="3.5" fill="#7FA39E"/><circle cx="166" cy="88" r="2.5" fill="#7FA39E"/><circle cx="132" cy="104" r="2.5" fill="#7FA39E"/><circle cx="196" cy="34" r="12" fill="{AC}"/>'''
    else:
        inner = f'''<ellipse cx="120" cy="146" rx="100" ry="14" fill="#123840"/><path d="M64 146C64 84 86 46 120 46s56 38 56 100z" fill="#9DBDB8"/><ellipse cx="105" cy="114" rx="17" ry="13" fill="#EAF4F1"/><ellipse cx="135" cy="114" rx="17" ry="13" fill="#EAF4F1"/><ellipse cx="120" cy="103" rx="8.5" ry="6.5" fill="#071C21"/>{eyes([(97,84),(143,84)],7)}<path d="M94 112l-28-7M94 118l-28 4M146 112l28-7M146 118l28 4" stroke="#071C21" stroke-width="1.8" stroke-linecap="round"/><circle cx="108" cy="62" r="3" fill="#7FA39E"/><circle cx="130" cy="58" r="3.5" fill="#7FA39E"/><circle cx="120" cy="70" r="2.2" fill="#7FA39E"/><path d="M28 146q10-9 20 0t20 0 20 0 20 0 20 0 20 0 20 0 20 0 20 0" stroke="{BRAND}" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M60 162q10-7 20 0t20 0 20 0 20 0 20 0 20 0" stroke="{BRAND}" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.6"/>'''
    return f'<svg role="img" aria-label="Pip the seal mascot" width="{w}" height="{h}" viewBox="0 0 240 180">{inner}</svg>'

FONTS = {"A": ("Space Grotesk", "Space+Grotesk:wght@500;700"), "B": ("Sora", "Sora:wght@400;700"), "C": ("Bricolage Grotesque", "Bricolage+Grotesque:wght@500;700")}

def page(title, w, h, body, fonts="Sora:wght@400;600;700", extra_css="", props="", script="renderVals() { return {}; }"):
    p = '{' + (props + ',' if props else '') + f'"$preview":{{"width":{w},"height":{h}}}' + '}'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={fonts}&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;600&display=swap">
<style>
body{{margin:0}}
a{{color:#6FC3B5}}a:hover{{color:#EAF4F1}}
:focus-visible{{outline:3px solid #F2A541;outline-offset:2px}}button{{cursor:pointer}}
{extra_css}</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{p}'>
class Component extends DCLogic {{
{script}
}}
</script>
</body>
</html>
'''
