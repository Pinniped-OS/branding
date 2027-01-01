<picture>
  <source media="(prefers-color-scheme: dark)" srcset="logo/lockup.svg">
  <img alt="Pinniped OS" src="logo/lockup-on-light.svg" width="360">
</picture>

# Pinniped OS branding

The mark, mascot, seal badges, wallpapers and type for Pinniped OS. Every file
is generated from the scripts in [`src/`](src/), so colours and shapes change in
one place. To see every asset on one page, open [`preview.html`](preview.html).

| Folder | What's in it |
| --- | --- |
| [`logo/`](logo/) | The Spyhop mark, the small-size cut for 24px and below, on-light and one-colour versions, app icons, the favicon, the lockups, and a 16px symbolic icon |
| [`mascot/`](mascot/) | Pip, a harbor seal, in five moods |
| [`variants/`](variants/) | One badge per seal: eleven published, four planned and one reserved |
| [`wallpapers/`](wallpapers/) | The kelp forest: day and night, landscape and portrait for phones, in Sea Green and the Ringed, Hooded and Leopard tints. Releases carry them as PNG too |
| [`terminal/`](terminal/) | The mark as terminal art: [`fastfetch.txt`](terminal/fastfetch.txt) for fastfetch, with `$1` for Foam and `$2` for Sea Green, and plain [`pinniped.txt`](terminal/pinniped.txt) |
| [`badges/`](badges/) | README badges: one per seal, device status, and cosign signing |
| [`social/`](social/) | The 1200×630 social card for link previews |
| [`tokens/`](tokens/) | Design tokens as [JSON](tokens/tokens.json) (W3C design tokens format) and [CSS custom properties](tokens/tokens.css) |
| [`plymouth/`](plymouth/) | The Plymouth boot theme: the mark over an indeterminate swell, and a passphrase prompt. Releases carry it with its rendered images |
| [`fonts/`](fonts/) | Sora, the wordmark and heading face (SIL Open Font License) |
| [`design/`](design/) | Mock-up boards: the token sheet, the mark, the seals, and boot, desktop, phone, update and website screens |
| [`src/`](src/) | The generators: plain Python 3.12+, standard library only |

## The mark

A seal spyhopping: the head up out of the swell, looking around. It is also a P.
The mark is the system's signature (boot, terminal, favicon); Pip is the
community's voice (website, first boot, empty states).

- **Clear space:** a quarter of the mark's height on every side.
- **Minimum size:** 32px for the full mark. From 24px down to 16px, use `mark-small`, which drops the eye.
- **Wordmark:** Sora Bold with "OS" in Sora Regular. The lockups are drawn as outlines, so they need no font installed.
- **Don't:** rotate it, stretch it, recolour the eye, or set it on a busy ground.

The full rules for the mark, seals, Pip, colour, type and voice are in
[GUIDELINES.md](GUIDELINES.md).

## Seals

| Badge | Seal | Image |
| --- | --- | --- |
| <img src="variants/monk.svg" width="40" alt=""> | Monk | Terminal only |
| <img src="variants/harbor.svg" width="40" alt=""> | Harbor | GNOME |
| <img src="variants/ribbon.svg" width="40" alt=""> | Ribbon | GNOME Mobile |
| <img src="variants/ringed.svg" width="40" alt=""> | Ringed | KDE Plasma |
| <img src="variants/hooded.svg" width="40" alt=""> | Hooded | Phosh |
| <img src="variants/harp.svg" width="40" alt=""> | Harp | Plasma Mobile |
| <img src="variants/elephant.svg" width="40" alt=""> | Elephant | Plasma Bigscreen |
| <img src="variants/leopard.svg" width="40" alt=""> | Leopard | Steam game mode |
| <img src="variants/caspian.svg" width="40" alt=""> | Caspian | LuneOS card shell (experimental) |
| <img src="variants/weddell.svg" width="40" alt=""> | Weddell | Lomiri, on Debian (experimental) |
| <img src="variants/baikal.svg" width="40" alt=""> | Baikal | AsteroidOS watch shell, on Debian, inside Selkie (experimental) |
| <img src="variants/nanophoca.svg" width="40" alt=""> | Nanophoca | Planned: classic desktop, on NugDesk |
| <img src="variants/acrophoca.svg" width="40" alt=""> | Acrophoca | Planned: mid-90s style, on Xfce |
| <img src="variants/enaliarctos.svg" width="40" alt=""> | Enaliarctos | Planned: workstation style, on wlmaker |
| <img src="variants/kawas.svg" width="40" alt=""> | Kawas | Planned: early-2000s style, on KDE Plasma |
| <img src="variants/bearded.svg" width="40" alt=""> | Bearded | Reserved: XR runs on Harbor for now |

The retro desktops take fossil pinnipeds. Their badges have beds of rock behind
the head, and stone colours.

A badge is never smaller than 32px and never appears without its seal's name.
Colour marks a seal and nothing else.

## Pip

| Mood | Use it for |
| --- | --- |
| Hello | The default: the website, about screens, docs |
| Wave | First boot and onboarding |
| Lantern | An update is downloaded and waiting |
| Snooze | Empty states: nothing to do, all up to date |
| Oops | Something went wrong, with one next step offered |

## Building

```sh
python3 src/export.py   # the SVGs, tokens/ and preview.html
python3 src/design.py   # design/
python3 src/raster.py   # dist/: PNG icons, favicon.ico, the social card, Pip, and the Plymouth theme (needs rsvg-convert)
```

CI runs the first two and fails if the committed files differ from what the
scripts produce, so commit the generated files along with the script change.

The PNG and ICO files aren't committed. CI builds them on every push, and each
`v*` tag publishes a release with a source tarball and a zip of `dist/`. Packages
and other repos should take files from a release rather than from `main`.

## Badges

```markdown
![pinniped: harbor](https://raw.githubusercontent.com/Pinniped-OS/branding/main/badges/harbor.svg)
```

## Licences

The artwork is under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The code is under MIT, and Sora is under the SIL Open Font License 1.1. The
name and the mark also come with a [trademark note](TRADEMARKS.md). See
[LICENSE.md](LICENSE.md) for which licence covers which file.
