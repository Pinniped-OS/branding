# Using the Pinniped OS brand

These are the rules for using the mark, Pip, the seal badges, colour and type.
They apply to Pinniped's own surfaces: the website, the READMEs, the boot
splash, first boot and the project's own apps. Inside GNOME, Phosh and Plasma,
the shells keep their own controls and accent colours.

The files are in this repo. The values come from [`tokens/`](tokens/), and the
mock-ups in [`design/`](design/) show these rules applied.

## The mark

<img src="logo/mark.svg" width="96" alt="The Spyhop mark">

A seal spyhopping: the head up out of the swell, looking around. It is also a
P. The mark is the system's signature, used for boot, the terminal and the
favicon.

- **Clear space:** a quarter of the mark's height on every side. The lockups
  keep the same gap between the mark and the wordmark.
- **Minimum size:** 32px for the full mark. Below 32px, down to 16px, use the
  small cut (`logo/mark-small.svg`), which drops the eye. The lockup is at least
  96px wide.
- **The eye:**
  - Lantern `#F2A541` on dark grounds.
  - Deep Amber `#B5680A` on light grounds.
  - Abyss on colour tiles.
- **The swell:** two and a half waves, centred under the P. The stem stops
  short of the water.
- **Grounds:** use `mark.svg` on dark grounds and `mark-on-light.svg` on light
  ones. Where only one colour is available, use one of the `mark-mono-*` files.

**Don't:**
- Rotate it.
- Stretch it.
- Recolour the eye.
- Set it on a busy ground.
- Add a drop shadow or an outline.
- Put a face on the mark.

## The lockup

<img src="logo/lockup-on-light.svg" width="270" alt="Pinniped OS lockup">

- **Wordmark:** "Pinniped" in Sora Bold, then "OS" in Sora Regular in Kelp (Deep Kelp on light grounds).
- **Spacing:** tracking is −0.02em.
- **Outlines:** the lockup files draw the wordmark as outlines. Use the files rather than typing the name in Sora.

**Seal lockups** put the mark and wordmark, a hairline, then the seal's badge
and its name in its colour.

## Seals

Each image is a seal, with a badge in [`variants/`](variants/) and a colour.

- **Size:** a badge is never smaller than 32px.
- **Name:** a badge never appears without its seal's name.
- **What colour means:** colour marks a seal and nothing else. It never shows status, and it's never the only cue.
- **Colour on dark grounds:** use the seal's `text` colour from the tokens for its name. It passes 4.5:1 on Tidepool.
- **Colour on light grounds:** set seal names and tags in Abyss.
- **One family:** Harbor's badge is Pip's own face. The other badges are Pip's relatives, drawn with Pip's eyes and muzzle and seen through a porthole.
- **Fossil seals:** the seals for retro desktops (Nanophoca, Acrophoca, Enaliarctos and Kawas) are named for fossil pinnipeds. Their badges have two beds of rock behind the head, and a stone colour. No other seal uses the rock.
- **Retro, not a copy:** a fossil seal's badge, colour and artwork are Pinniped's own. Don't add the logos, icons, startup screens or colours of the system its desktop recalls, and don't name that system in the product.

## Pip

<img src="mascot/pip-hello.svg" width="160" alt="Pip the seal">

Pip is a harbor seal surfacing from the same swell the mark stands in. Pip is
the community's voice: the website, first boot and empty states. Pip never goes
inside the P.

| Mood | Use it for |
| --- | --- |
| Hello | The default: the website, about screens, docs |
| Wave | First boot and onboarding |
| Lantern | An update is downloaded and waiting |
| Snooze | Empty states: nothing to do, all up to date |
| Oops | Something went wrong, with one next step offered |

Flat shapes, round caps, no outlines and no drop shadow. The swell is Pip's
ground on any background.

On light grounds (Foam, white, print), use the `pip-*-on-light.svg` files. Their fur
and accents are darker, so Pip keeps 3:1 contrast against the background.

## Colour

All values are in [`tokens/tokens.json`](tokens/tokens.json) and
[`tokens/tokens.css`](tokens/tokens.css).

| Role | Colours | Rule |
| --- | --- | --- |
| Grounds | Abyss, Kelp Night, Tidepool, Shoal | Text sits on Tidepool or darker. Shoal is for selected controls |
| Text | Foam, Spray, Mist, Haze | All pass 4.5:1 on Tidepool |
| Lines | Hair, Line | Decoration only |
| Controls | Control | The border of anything you can press or type into: 3:1 or better. On Shoal, use Kelp |
| Sea Green | `#2F8F83` | The swell, kelp and fills. Never text |
| Kelp | `#6FC3B5` | Links, release words, selection: the text-safe green |
| Lantern | `#F2A541` | Primary actions, the focus ring and the mark's eye. The only other uses are Pip's lantern and the Lantern app icon |
| Deep Kelp, Deep Amber | `#1F6B62`, `#B5680A` | Kelp's role and the eye's colour on light grounds |

**Status** shows how far along a device or image is: booted, published,
untested, built, planned, researching. It's drawn with the neutrals and Kelp
only, never with a seal's colour, and always with its words beside it. The
badges in [`badges/`](badges/) follow this.

**Interaction** works the same on every Pinniped page:
- **Selected:** a 2px Kelp border on Shoal, with `aria-pressed`.
- **Focus:** a 3px Lantern outline, 2px off the edge.
- **Primary:** a Lantern fill with Abyss text.
- **Secondary:** a Control outline with Foam text.

## Type

| Face | For |
| --- | --- |
| Sora | Headings and the wordmark |
| Inter | Interface and body copy |
| JetBrains Mono | Tags, commands and the terminal |

## Voice

- **Calm.** "Pinniped OS never restarts on its own."
- **Plain.** "Harbor is the GNOME desktop." Use "restart" in the interface and "reboot" only inside commands.
- **Honest.** "Booted on a OnePlus 6; the 6T is untested." Give the status, not hype.

## The name and the licences

- **Artwork:** CC BY-SA 4.0. See [LICENSE.md](LICENSE.md).
- **The name and the mark:** [TRADEMARKS.md](TRADEMARKS.md) also applies. Modified or derived systems use their own name and artwork.
- **Other projects:** Pinniped OS isn't affiliated with other projects called Pinniped or Harbor.
