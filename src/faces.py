from tokens import VARIANT, INK, FOAM, PIP_FUR, PIP_SPOT, NIGHT_FUR
from col_util import mix
DK = NIGHT_FUR
# id: (name, colour, shell, form factors or status). A status starts with "planned" or "reserved".
V = {
 "monk": ("Monk", VARIANT["monk"][0], "Terminal only", "servers, VMs, droidc"),
 "harbor": ("Harbor", VARIANT["harbor"][0], "GNOME desktop", "desktop, laptop, tablet"),
 "ringed": ("Ringed", VARIANT["ringed"][0], "KDE Plasma desktop", "desktop, laptop"),
 "hooded": ("Hooded", VARIANT["hooded"][0], "Phosh mobile shell", "phone, foldable"),
 "ribbon": ("Ribbon", VARIANT["ribbon"][0], "GNOME Mobile", "phone, tablet"),
 "harp": ("Harp", VARIANT["harp"][0], "Plasma Mobile", "phone, tablet"),
 "elephant": ("Elephant", VARIANT["elephant"][0], "Plasma Bigscreen", "TV"),
 "leopard": ("Leopard", VARIANT["leopard"][0], "Steam game mode", "handheld, TV"),
 "weddell": ("Weddell", VARIANT["weddell"][0], "Lomiri, on Debian", "phone, tablet, desktop"),
 "caspian": ("Caspian", VARIANT["caspian"][0], "LuneOS card shell", "phone, tablet"),
 "baikal": ("Baikal", VARIANT["baikal"][0], "AsteroidOS watch shell, on Debian", "watch, inside Selkie"),
 "bearded": ("Bearded", VARIANT["bearded"][0], "Immersive XR", "reserved, XR runs on Harbor for now: factory#352"),
 # Retro desktops take fossil pinnipeds. Renaming one means its key and name here, in WHY and FOSSIL,
 # in face() and in tokens.py, then the README table.
 "nanophoca": ("Nanophoca", VARIANT["nanophoca"][0], "Classic desktop, on NugDesk", "planned, factory#442"),
 "acrophoca": ("Acrophoca", VARIANT["acrophoca"][0], "Mid-90s style, on Xfce", "planned"),
 "enaliarctos": ("Enaliarctos", VARIANT["enaliarctos"][0], "Workstation style, on wlmaker", "planned"),
 "kawas": ("Kawas", VARIANT["kawas"][0], "Early-2000s style, on KDE Plasma", "planned"),
}
# The tag each published seal is offered under. A seal without one isn't published.
TAGS = {v: f"{v}:45" for v in ("monk", "harbor", "ringed", "hooded", "ribbon", "harp", "elephant", "leopard", "caspian")}
TAGS |= {"weddell": "weddell:forky", "baikal": "baikal:forky-droidc"}
SHIPPED = list(TAGS)
FEDORA = [v for v, t in TAGS.items() if t.endswith(":45")]  # one generic image for x86_64 and aarch64
EXPERIMENTAL = {"caspian", "weddell", "baikal"}             # marked experimental in factory's images.toml
FOSSIL = ("nanophoca", "acrophoca", "enaliarctos", "kawas")
NUM = "none one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty".split()
# Why each seal carries its shell. Shown on the Variants board.
WHY = {
 "monk": "A plain, solitary seal for the image with nothing but a terminal.",
 "harbor": "Pip's own species, so the flagship desktop gets the family face.",
 "ringed": "The Arctic ice seals carry the phone and Plasma shells; ringed is the most widespread of them.",
 "hooded": "An Arctic ice seal, like Ringed, Ribbon and Harp. Hooded took the first phone shell.",
 "ribbon": "An Arctic ice seal, for GNOME's own mobile shell.",
 "harp": "An Arctic ice seal, for Plasma Mobile.",
 "elephant": "The largest seal, for the largest screen.",
 "leopard": "The fast hunter, for game mode.",
 "weddell": "It keeps its breathing holes in the ice open, as Lomiri's community kept that shell alive. A separate line, on Debian.",
 "caspian": "A seal that lives on in a sea of its own, like webOS lives on through LuneOS.",
 "baikal": "Among the smallest seals, and the only one in fresh water, for the smallest screen.",
 "bearded": "It finds its way through dark water by touch, with its whiskers, sensing a world it can't see. Kept for an immersive XR image, if there is ever one.",
 "nanophoca": "A dwarf seal about a metre long, for a desktop from when computers were small.",
 "acrophoca": "The swan-necked seal, for a desktop from the years of tall beige towers.",
 "enaliarctos": "One of the earliest pinnipeds, its name Greek for sea bear, for a desktop many later ones descend from.",
 "kawas": "Found in Patagonia with its last meal of fish still inside: an old look, kept whole.",
}

# Every badge is one of Pip's relatives: Pip's eyes (dark, with a highlight),
# Pip's muzzle (two whisker pads, the nose sitting between them, short
# whiskers), seen through a porthole above the swell. The species shows in
# the outline first, so the faces stay apart in one colour and at 32px.
import math
_x0 = 48 - math.sqrt(44 ** 2 - 26 ** 2); _st = (96 - 2 * _x0) / 6
SWELL = f"M{_x0:.2f} 74q{_st/2:.2f}-5 {_st:.2f} 0" + "".join(f"t{_st:.2f} 0" for _ in range(5)) + f"A44 44 0 0 1 {_x0:.2f} 74z"
# Two beds of rock behind a fossil seal's head, from rim to rim of the porthole.
def strata(col):
    out = ""
    for y, h in ((27, 7), (50, 9)):
        a, b = (math.sqrt(44 ** 2 - (48 - t) ** 2) for t in (y, y + h))
        out += f'<path d="M{48 - a:.1f} {y}q{a / 2:.1f}-6 {a:.1f} 0t{a:.1f} 0A44 44 0 0 1 {48 + b:.1f} {y + h}q{-b / 2:.1f}6 {-b:.1f} 0t{-b:.1f} 0A44 44 0 0 1 {48 - a:.1f} {y}z" fill="{col}"/>'
    return out
DOME = "M27 74C27 46 36 30 48 30s21 16 21 44z"

def eyes(xl=40, xr=56, y=47, r=4.2, col=INK, ring=None):
    out = ""
    for x in (xl, xr):
        if ring: out += f'<circle cx="{x}" cy="{y}" r="{r + 1.4}" fill="{ring}"/>'
        out += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/><circle cx="{x + r * 0.35:.1f}" cy="{y - r * 0.35:.1f}" r="{r * 0.34:.1f}" fill="{FOAM}"/>'
    return out

def muzzle(y=58, pad=FOAM, nose=INK, w=1.0, whisk=INK):
    dx = 5.2 * w
    return (f'<ellipse cx="{48 - dx:.1f}" cy="{y}" rx="{5.6 * w:.1f}" ry="4.4" fill="{pad}"/><ellipse cx="{48 + dx:.1f}" cy="{y}" rx="{5.6 * w:.1f}" ry="4.4" fill="{pad}"/>'
            f'<path d="M44.6 {y - 4.6}q3.4-1.6 6.8 0q-0.8 3.6-3.4 4.2q-2.6-0.6-3.4-4.2z" fill="{nose}"/>'
            f'<path d="M{42 - dx:.1f} {y - 0.5}l-7-1.6M{42 - dx:.1f} {y + 2}l-6.6 1.6M{54 + dx:.1f} {y - 0.5}l7-1.6M{54 + dx:.1f} {y + 2}l6.6 1.6" stroke="{whisk}" stroke-width="1.1" stroke-linecap="round"/>')

def face(v, size):
    name, disc = V[v][0], V[v][1]
    head, fur, art, top, over = DOME, "#DCE6E3", "", "", ""
    back = strata(mix(disc, 0.2, INK)) if v in FOSSIL else ""
    em, mz = eyes(), muzzle()
    if v == "harbor":   # Pip's own head: grey with a scatter of spots
        fur = PIP_FUR
        art = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PIP_SPOT}"/>' for x, y, r in ((42, 37, 1.8), (51, 35, 2.2), (47, 40, 1.4), (58, 40, 1.6)))
    elif v == "monk":   # round and heavy, with the skin folds at the neck it is named for
        head, fur = "M22 74C22 48 33 32 48 32s26 16 26 42z", "#C9D0DC"
        art = '<path d="M30 70q18 6 36 0M33 66q15 5 30 0" fill="none" stroke="#8E97AE" stroke-width="2" stroke-linecap="round"/>'
    elif v == "ringed": # small, ringed with pale circles
        head, fur = "M31 74C31 50 38 36 48 36s17 14 17 38z", "#76838D"
        art = "".join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="none" stroke="#D5DDE2" stroke-width="1.3"/>' for x, y in ((39, 40.5), (48, 38.5), (57, 40.5), (35, 62), (61, 62), (37, 69), (59, 69)))
        em, mz = eyes(42, 54, 49, 3.6, ring="#D5DDE2"), muzzle(59, w=0.85, pad="#B9C4CB")
    elif v == "hooded": # the inflatable hood rises over the brow
        head, fur = "M27 74C27 50 33 38 40 35c2-9 14-9 16 0 7 3 13 15 13 39z", "#D3DADB"
        top = '<path d="M40 35c2-9 14-9 16 0 1 6-2 14-4 18h-8c-2-4-5-12-4-18z" fill="#59656A"/>'
        art = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#7C878C"/>' for x, y, r in ((33, 56, 2.2), (64, 58, 2.6), (60, 66, 1.8)))
    elif v == "ribbon": # dark fur with the pale ribbon round the neck
        fur = "#5A463F"
        art = f'<path d="M29 68q19 7 38 0" fill="none" stroke="{FOAM}" stroke-width="4" stroke-linecap="round"/>'
        em, mz = eyes(ring="#8A746B"), muzzle(pad="#8A746B", whisk=FOAM)
    elif v == "harp":   # the white, fluffy pup
        fur = "#F7FBFA"
        head = "M27 74c-2-4 1-8 0-12-2-4 1-9 2-12-1-4 2-8 5-10 1-4 5-6 8-6 2-3 10-3 12 0 3 0 7 2 8 6 3 2 6 6 5 10 1 3 4 8 2 12-1 4 2 8 0 12z"
        em, mz = eyes(r=5.2), muzzle(pad="#E2ECEA")
    elif v == "elephant": # the trunk droops over the mouth
        head, fur = "M23 74C23 46 34 30 48 30s25 16 25 44z", "#D8CBBE"
        mz = muzzle(60, pad="#EFE6DD")
        over = '<path d="M41 49c0-4 14-4 14 0 0 6-1 10-1 15 0 6-3 9-6 9s-6-3-6-9c0-5-1-9-1-15z" fill="#A28A76"/><path d="M43.5 55h9M44 59.5h8M44.5 64h7" stroke="#7E6A59" stroke-width="1.3" stroke-linecap="round"/><circle cx="46.3" cy="70" r="1.3" fill="#4E4036"/><circle cx="49.7" cy="70" r="1.3" fill="#4E4036"/>'
    elif v == "leopard": # a long head and a wide grin, spots on the throat
        head, fur = "M30 74C30 42 38 24 48 24s18 18 18 50z", "#C9D3D5"
        em = eyes(41, 55, 42, 3.8)
        mz = muzzle(52, w=0.9) + f'<path d="M35 61q13 9 26 0" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>'
        art = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#3E4E54"/>' for x, y, r in ((34, 67, 2), (39, 71, 1.6), (62, 67, 2), (57, 71, 1.6), (48, 72, 1.4)))
    elif v == "weddell": # dark, mottled, with a little smile
        head, fur = "M29 74C29 50 37 36 48 36s19 14 19 38z", "#6F7F86"
        art = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#B9C9C6"/>' for x, y, rx, ry in ((33, 62, 3, 2), (63, 61, 3.4, 2.2), (60, 70, 2.4, 1.6), (36, 70, 2, 1.4)))
        em = eyes(41, 55, 49, 4, ring="#AFC0BE")
        mz = muzzle(59, pad="#B9C9C6") + f'<path d="M44 66q4 2.6 8 0" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>'
    elif v == "caspian": # small and round, grey with dark spots
        head, fur = "M28 74c0-22 8-36 20-36s20 14 20 36z", "#B4BEC1"
        em, mz = eyes(41, 55, 51, 4.4), muzzle(61, pad="#DCE3E4")
        art = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#4F5B60"/>' for x, y, r in ((37, 44, 1.8), (58, 42, 2.1), (48, 41, 1.4), (33, 63, 2), (63, 64, 1.8), (36, 70, 1.5), (60, 70, 1.5)))
    elif v == "baikal": # round as a ball, silver, big bright eyes
        head, fur = "M26 74c0-24 9-38 22-38s22 14 22 38z", "#8E9CA3"
        em, mz = eyes(40, 56, 50, 5.4), muzzle(61, pad="#C4CED2")
    elif v == "bearded": # a square head and a great fan of curling whiskers
        head, fur = "M25 74C25 47 33 33 48 33s23 14 23 41z", "#9C8572"
        em = eyes(41, 55, 47, 3.4)
        mz = muzzle(57, pad="#C9B8A6", whisk="#9C8572") + "".join(f'<path d="{d}" fill="none" stroke="{FOAM}" stroke-width="1.6" stroke-linecap="round"/>' for d in ("M38 56q-9-2-14 3", "M38 59q-8 1-12 7", "M38 62q-6 4-8 10", "M58 56q9-2 14 3", "M58 59q8 1 12 7", "M58 62q6 4 8 10"))
    elif v == "nanophoca": # the dwarf: a small head low in the porthole, all eyes
        head, fur = "M31 74C31 57 38 46 48 46s17 11 17 28z", "#8C6E5C"
        em, mz = eyes(41.5, 54.5, 58, 4.6, ring="#B59A88"), muzzle(67.5, w=0.75, pad="#D9C6B8")
        art = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#B59A88"/>' for x, y, r in ((45, 50, 1.3), (51, 50, 1.3), (48, 52.5, 1.1)))
    elif v == "acrophoca": # the swan neck: a small head held high on it
        head, fur = "M26 74C34 68 39.5 62 39.5 53C34.5 50 32 44.5 32 37C32 25 39 17 48 17s16 8 16 20c0 7.5-2.5 13-7.5 16C56.5 62 62 68 70 74z", "#C4CFCB"
        em, mz = eyes(41.5, 54.5, 33, 3.9), muzzle(43, w=0.85)
        art = '<path d="M42.5 58q5.5 2.4 11 0M41.5 64q6.5 2.8 13 0" fill="none" stroke="#8D9C98" stroke-width="1.8" stroke-linecap="round"/>'
    elif v == "enaliarctos": # the sea bear: small round ears and a long, dog-like snout
        head, fur = "M25 74C25 62 28 52 31 45 35 36 41 33 48 33s13 3 17 12c3 7 6 17 6 29z", "#C99F74"
        back += "".join(f'<circle cx="{x}" cy="43" r="5.6" fill="#94704E" stroke="{INK}" stroke-width="2.4"/>' for x in (30.5, 65.5))
        em = eyes(40.5, 55.5, 46, 3.8)
        mz = '<path d="M41 54c1-7 13-7 14 0l3 11c0 6-20 6-20 0z" fill="#F1E2CF"/>' + muzzle(64, w=1.05, pad="#F1E2CF")
    elif v == "kawas": # found with its supper: a fish across the mouth
        head, fur = "M28 74C28 46 36 29 48 29s20 17 20 45z", "#5E7480"
        em, mz = eyes(40.5, 55.5, 44, 4.1, ring="#93A8B2"), muzzle(54.5, pad="#C3D0D6")
        over = (f'<path d="M30 64.5C35 58.5 49 57.5 58 63l7-4.5c-1.2 4-1.2 7.5 0 11.5l-7-4.5c-9 5.5-23 4.5-28-1z" fill="#F3F7F5" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'
                f'<circle cx="36" cy="63.6" r="1.3" fill="{INK}"/><path d="M41.5 61q2 3.4 0 7" fill="none" stroke="#7F949C" stroke-width="1.4" stroke-linecap="round"/>')
    return (f'<svg role="img" aria-label="{name} seal badge" width="{size}" height="{size}" viewBox="0 0 96 96"><circle cx="48" cy="48" r="44" fill="{disc}"/>{back}'
            f'<path d="{head}" fill="{fur}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>{top}{art}{em}{mz}{over}'
            f'<path d="{SWELL}" fill="{INK}" fill-opacity="0.55"/></svg>')
