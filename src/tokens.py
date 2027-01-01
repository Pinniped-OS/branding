# One source of truth for the Pinniped OS brand. Every board generator imports
# from here, and the Main board is drawn from it, so the boards cannot disagree.

# Grounds, darkest first.
ABYSS, KELP_NIGHT, TIDEPOOL, SHOAL = "#071C21", "#0C2A30", "#123840", "#1B4A54"
# Text on dark grounds. All pass 4.5:1 on Tidepool, the lightest ground for text (Shoal is for selected controls).
FOAM, SPRAY, MIST, HAZE = "#EAF4F1", "#D5E6E2", "#B7D2CD", "#9DBDB8"
# Lines. HAIR and LINE are decoration only; CONTROL outlines anything you can
# press or type into (3:1 or better on Abyss, Kelp Night and Tidepool; on Shoal, use KELP).
HAIR, LINE, CONTROL = "#1F4A52", "#2B5A63", "#5E8C93"
# Brand.
SEA_GREEN = "#2F8F83"   # graphics and fills only: the swell, kelp, tiles. Never text.
KELP = "#6FC3B5"        # the text-safe green: links, release words, selection.
DEEP_KELP = "#1F6B62"   # KELP's role on light grounds.
LANTERN = "#F2A541"     # primary actions, the focus ring, the mark's eye. Two named exceptions: Pip's lantern prop and the Lantern app icon.
DEEP_AMBER = "#B5680A"  # the eye on light grounds.
# Illustration neutrals for Pip and the badge faces.
PIP_FUR, PIP_SPOT, INK, NIGHT_FUR = "#9DBDB8", "#7FA39E", "#071C21", "#24363B"

RADII = {"chip": 6, "control": 10, "card": 14, "pill": 999}
FONT_DISPLAY = "font-family: Sora, sans-serif"            # headings and the wordmark
FONT_UI = "font-family: Inter, system-ui, sans-serif"     # interface and body copy
FONT_MONO = "font-family: 'JetBrains Mono', monospace"    # tags, commands, the terminal

# How far along a device or image is. Status is drawn with the neutrals and
# KELP only, never with a variant colour, and always with words beside it.
# (label, fill, text, border, border style)
STATUS = {
    "booted": ("Booted on hardware", FOAM, ABYSS, FOAM, "solid"),
    "published": ("Published, boots in CI", KELP, ABYSS, KELP, "solid"),
    "untested": ("Published, untested here", "transparent", KELP, KELP, "solid"),
    "built": ("Built, not published", "transparent", SPRAY, SPRAY, "dashed"),
    "planned": ("Planned", "transparent", MIST, CONTROL, "solid"),
    "research": ("Researching", "transparent", HAZE, CONTROL, "dotted"),
}

# Variant colours: decoration for a seal's badge and name, never a status and
# never the only cue (the face and the name always come with it).
# fill = the badge disc; text = the name or tag on dark grounds (4.5:1 on
# Tidepool); on light grounds tags are set in ABYSS.
VARIANT = {
    "monk": ("#98A0C0", "#98A0C0"),
    "harbor": ("#62B56A", "#62B56A"),
    "ringed": ("#4C7FE0", "#739BE7"),
    "hooded": ("#E8645A", "#EB7A71"),
    "ribbon": ("#A07CE8", "#AB8CEB"),
    "harp": ("#A6DCF2", "#A6DCF2"),
    "elephant": ("#B08968", "#B89577"),
    "leopard": ("#E3CF4E", "#E3CF4E"),
    "weddell": ("#D660A6", "#DD7DB6"),
    "caspian": ("#9CC94A", "#9CC94A"),
    "baikal": ("#D1E085", "#D1E085"),  # pale ice-lime; was #3FB2E8, too close to KDE Breeze blue
    "bearded": ("#E59AB8", "#E59AB8"),
    # The fossil seals, for the retro desktops: stone colours.
    "nanophoca": ("#E8CCBC", "#E8CCBC"),    # sandstone
    "acrophoca": ("#827832", "#ACA576"),    # shale
    "enaliarctos": ("#B45A6E", "#D29FAB"),  # garnet
    "kawas": ("#BEA0E6", "#BEA0E6"),        # amethyst
}
vfill = lambda v: VARIANT[v][0]
vtext = lambda v: VARIANT[v][1]

# Interaction, the same everywhere: selected = 2px KELP border on SHOAL with
# aria-pressed; focus = 3px LANTERN outline, 2px off the edge; primary = LANTERN
# fill with ABYSS text; secondary = CONTROL outline with FOAM text.
FOCUS_CSS = ":focus-visible{outline:3px solid #F2A541;outline-offset:2px}button{cursor:pointer}"

# Copy: "restart" in the interface, "reboot" only inside commands.
