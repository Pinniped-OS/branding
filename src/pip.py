from tokens import SEA_GREEN, LANTERN, KELP, DEEP_KELP, INK, FOAM, PIP_FUR, PIP_SPOT
from col_util import mix
BRAND, AC = SEA_GREEN, LANTERN
POSES = {"hello": ("Hello", "Default. Website, about screens, docs."), "wave": ("Wave", "First boot and onboarding."), "lantern": ("Lantern", "An update is downloaded and waiting."), "snooze": ("Snooze", "Empty states: nothing to do, all up to date."), "oops": ("Oops", "Something went wrong, with one next step offered.")}
FUR_SHADE = "#86A8A2"

# Pip is a harbor seal: the same head as the Harbor badge. No ground shadow,
# so Pip works on dark and light grounds alike; the swell is the ground.
def pip(pose, w=240, label=None, light=False):
    """light=True darkens the fur and accents so Pip holds 3:1 on Foam and white grounds."""
    h = int(w * 0.75)
    D = INK
    FUR, SPOT, SHADE, KELP_ = (mix(PIP_FUR, 0.3, INK), mix(PIP_FUR, 0.5, INK), mix(PIP_FUR, 0.42, INK), DEEP_KELP) if light else (PIP_FUR, PIP_SPOT, FUR_SHADE, KELP)
    def eye(x, y, r=7, dx=2.1, dy=-2.1):
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{D}"/><circle cx="{x + dx}" cy="{y + dy}" r="2.3" fill="{FOAM}"/>'
    eyes = eye(100, 84) + eye(140, 84)
    brows = ""
    mouth = f'<path d="M113 131q7 5 14 0" fill="none" stroke="{D}" stroke-width="2.6" stroke-linecap="round"/>'
    front, back, extra = "", "", ""
    flipper = lambda d: f'<path d="{d}" fill="{FUR}"/><path d="{d}" fill="none" stroke="{SHADE}" stroke-width="2"/>'
    if pose == "snooze":
        eyes = f'<path d="M93 86q7 6 14 0M133 86q7 6 14 0" fill="none" stroke="{D}" stroke-width="2.8" stroke-linecap="round"/>'
        mouth = f'<path d="M115 132q5 2 10 0" fill="none" stroke="{D}" stroke-width="2.4" stroke-linecap="round"/>'
        extra = f'<circle cx="182" cy="76" r="3.5" fill="none" stroke="{KELP_}" stroke-width="2"/><circle cx="194" cy="58" r="5.5" fill="none" stroke="{KELP_}" stroke-width="2"/><circle cx="210" cy="36" r="8" fill="none" stroke="{KELP_}" stroke-width="2"/>'
    elif pose == "wave":
        mouth = f'<path d="M111 128q9 10 18 0z" fill="{D}"/><path d="M115 131q5 4 10 0" fill="#E58C8C"/>'
        front = flipper("M162 128c8-10 16-26 22-42 2-6 10-6 11 1 1 14-6 34-18 50z")
        extra = f'<path d="M204 76l9-7M207 92l11-2M200 62l5-9" stroke="{KELP_}" stroke-width="2.6" stroke-linecap="round"/>'
    elif pose == "lantern":
        eyes = eye(100, 82, dx=2.6, dy=-2.6) + eye(140, 82, dx=2.6, dy=-2.6)
        front = flipper("M160 132c10-8 20-20 26-34 3-6 10-4 10 2 0 12-10 28-24 40z")
        ly = 58
        extra = (f'<circle cx="196" cy="{ly + 22}" r="26" fill="{AC}" opacity="0.16"/>'
                 f'<path d="M188 {ly}q8-14 16 0" fill="none" stroke="{D}" stroke-width="2.6" stroke-linecap="round"/>'
                 f'<rect x="185" y="{ly}" width="22" height="6" rx="2" fill="{D}"/>'
                 f'<rect x="187" y="{ly + 6}" width="18" height="26" rx="5" fill="{AC}"/>'
                 f'<rect x="192" y="{ly + 11}" width="8" height="15" rx="4" fill="#FBD9A4"/>'
                 f'<rect x="185" y="{ly + 32}" width="22" height="6" rx="2" fill="{D}"/>'
                 f'<path d="M196 {ly + 6}v26" stroke="{D}" stroke-width="1.4" opacity="0.35"/>')
    elif pose == "oops":
        eyes = eye(100, 86, 6.4, 0, -2) + eye(140, 86, 6.4, 0, -2)
        brows = f'<path d="M90 73l16-6M150 73l-16-6" stroke="{D}" stroke-width="3" stroke-linecap="round"/>'
        mouth = f'<ellipse cx="120" cy="133" rx="4" ry="5" fill="{D}"/>'
        extra = f'<path d="M170 52c5 7 7 10 7 14a7 7 0 0 1-14 0c0-4 2-7 7-14z" fill="{KELP_}"/>'
    lab = label or f"Pip the seal, {POSES[pose][0].lower()} pose"
    return (f'<svg role="img" aria-label="{lab}" width="{w}" height="{h}" viewBox="0 0 240 180">{back}'
            f'<path d="M64 150C64 84 86 46 120 46s56 38 56 104z" fill="{FUR}"/>'
            f'<circle cx="106" cy="60" r="3" fill="{SPOT}"/><circle cx="130" cy="56" r="3.5" fill="{SPOT}"/><circle cx="119" cy="68" r="2.2" fill="{SPOT}"/><circle cx="142" cy="66" r="2.4" fill="{SPOT}"/>'
            f'{brows}{eyes}'
            f'<ellipse cx="108" cy="113" rx="13" ry="10.5" fill="{FOAM}"/><ellipse cx="132" cy="113" rx="13" ry="10.5" fill="{FOAM}"/>'
            f'<path d="M110 101q10-5 20 0q-2 10-10 12q-8-2-10-12z" fill="{D}"/>{mouth}'
            f'<path d="M96 112l-26-6M96 118l-26 3M144 112l26-6M144 118l26 3" stroke="{D}" stroke-width="1.8" stroke-linecap="round"/>{front}'
            f'<path d="M28 150q10-9 20 0t20 0 20 0 20 0 20 0 20 0 20 0 20 0 20 0" stroke="{BRAND}" stroke-width="8" fill="none" stroke-linecap="round"/>'
            f'<path d="M60 166q10-7 20 0t20 0 20 0 20 0 20 0 20 0" stroke="{BRAND}" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.6"/>{extra}</svg>')
