import json
from glyphs import *
from faces import *
from pip import *
from data import *
from wall import wallpaper
from shell import ic, ICON
from tokens import *
MONO = "font-family: 'JetBrains Mono', monospace"
SORA = "font-family: Sora, sans-serif"
SG = SORA
FONTS = "Sora:wght@400;600;700"
FFICON = {"xr": '<path d="M3 9a3 3 0 0 1 3-3h12a3 3 0 0 1 3 3v5a3 3 0 0 1-3 3h-2.5l-2-2.5h-3l-2 2.5H6a3 3 0 0 1-3-3z"/>', "car": '<path d="M5 11l1.6-4.2A2 2 0 0 1 8.5 5.5h7a2 2 0 0 1 1.9 1.3L19 11M4 11h16v6H4zM7 17v2M17 17v2M7.5 14h.01M16.5 14h.01"/>', "watch": '<rect x="7" y="7" width="10" height="10" rx="3"/><path d="M9 7l1-4h4l1 4M9 17l1 4h4l1-4M12 10v2l1.5 1"/>', "phone": '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>', "tablet": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M11 17h2"/>', "desktop": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>', "tv": '<rect x="2" y="5" width="20" height="13" rx="2"/><path d="M7 21h10"/>', "handheld": '<rect x="2" y="7" width="20" height="10" rx="5"/><path d="M6 12h3M7.5 10.5v3"/><circle cx="16.5" cy="12" r="1"/>', "server": '<rect x="3" y="4" width="18" height="7" rx="2"/><rect x="3" y="13" width="18" height="7" rx="2"/><path d="M7 7.5h.01M7 16.5h.01"/>', "board": '<rect x="3" y="5" width="18" height="14" rx="2"/><rect x="8" y="9" width="6" height="6"/><path d="M17 9v6"/>', "android": '<rect x="5" y="9" width="14" height="10" rx="2"/><path d="M8 9a4 4 0 0 1 8 0M9 4l1.5 2.5M15 4l-1.5 2.5"/>'}
def nav(active):
    items = [("Install", "Install.dc.html"), ("Devices", "Devices.dc.html"), ("Docs", "Docs.dc.html")]
    links = "".join(f'<a href="{h}" {'aria-current="page" ' if l == active else ''}style="text-decoration: none; padding: 12px 4px; color: {"#EAF4F1" if l == active else "#6FC3B5"}; border-bottom: 2px solid {"#6FC3B5" if l == active else "transparent"}">{l}</a>' for l, h in items)
    return f'<header style="display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px 24px"><a href="Web.dc.html" aria-label="Pinniped OS home" style="display: flex; align-items: center; gap: 12px; text-decoration: none">{glyph("A", 40)}<span style="{SG}; font-weight: 700; font-size: 22px; letter-spacing: -0.02em; color: #EAF4F1">Pinniped <span style="font-weight: 400; color: #6FC3B5">OS</span></span></a><nav aria-label="Main" style="display: flex; flex-wrap: wrap; gap: 8px 24px; font-size: 15px; font-weight: 500">{links}<a href="https://github.com/Pinniped-OS" style="text-decoration: none; padding: 12px 4px">GitHub</a></nav></header>'
def shell(inner, maxw=1120):
    head, rest = inner.split("</header>", 1)
    foot = ""
    if "<footer" in rest: rest, foot = rest.split("<footer", 1); foot = "<footer" + foot
    return f'<div style="min-height: 100vh; background: #0C2A30; color: #EAF4F1; font-family: Inter, system-ui, sans-serif"><div style="max-width: {maxw}px; margin: 0 auto; padding: 20px 24px 72px; display: flex; flex-direction: column; gap: 44px">{head}</header><main id="main" tabindex="-1" style="display: flex; flex-direction: column; gap: 44px; min-width: 0">{rest}</main>{foot}</div></div>'
def pill(st, small=False):
    l, bg, fg, bd = ST[st]
    return f'<span style="font-size: {12 if small else 13}px; font-weight: 600; white-space: nowrap; background: {bg}; color: {fg}; border: 1.5px {STY[st]} {bd}; border-radius: 999px; padding: 3px 10px">{l}</span>'
def chip(x):
    l, bg, fg, bd = ST[x["status"]]
    short = x["name"].split(",")[0]
    return f'<span style="font-size: 13px; font-weight: 500; background: {bg}; color: {fg}; border: 1.5px {STY[x["status"]]} {bd}; border-radius: 999px; padding: 4px 11px; white-space: nowrap">{short}</span>'
order = list(ST)
def dot(st):
    l, bg, fg, bd = ST[st]
    return f'<span role="img" aria-label="{l}:" title="{l}" style="display: inline-block; box-sizing: border-box; width: 10px; height: 10px; border-radius: 5px; margin-right: 6px; background: {bg}; border: 2px {STY[st]} {bd}"></span>'
legend = '<div style="display: flex; flex-wrap: wrap; gap: 6px 16px; font-size: 13px; color: #B7D2CD">' + "".join(f'<span style="white-space: nowrap">{dot(s)}{ST[s][0]}</span>' for s in ST) + '</div>'
def coverage():
    rows = ""
    for k, l in FF:
        xs = [x for x in DEV if k in x["ff"]]
        gens = "".join(f'<span style="font-size: 13px; font-weight: 600; background: #123840; color: #EAF4F1; border-radius: 999px; padding: 5px 12px; white-space: nowrap">{dot(x["status"])}{GEN_SHORT[x["id"]]}</span>' for x in xs if x["generic"])
        mk = ""
        for m in MAKERS:
            ds = [f'<span style="white-space: nowrap">{dot(x["status"])}{SHORT[x["id"]]}</span>' for x in xs if x["maker"] == m]
            if ds: mk += f'<span style="font-size: 13px; background: #123840; border-radius: 999px; padding: 5px 12px"><span style="font-weight: 600; color: #EAF4F1">{m}</span> <span style="color: #B7D2CD">{", ".join(ds)}</span></span>'
        rows += f'<div style="display: flex; flex-wrap: wrap; gap: 10px 20px; align-items: flex-start; padding: 14px 0; border-top: 1px solid #1F4A52"><div style="flex: 0 0 210px; display: flex; align-items: center; gap: 10px; font-weight: 600; font-size: 15px; color: #EAF4F1">{ic(FFICON[k])}{l}</div><div style="flex: 1 1 420px; display: flex; flex-wrap: wrap; gap: 8px">{gens}{mk}</div></div>'
    return rows
stat = lambda v, l: f'<div style="flex: 1 1 150px; background: #071C21; border: 1px solid #1F4A52; border-radius: 14px; padding: 16px 18px"><div style="{SORA}; font-weight: 700; font-size: 34px">{v}</div><div style="font-size: 14px; color: #B7D2CD">{l}</div></div>'
from collections import Counter
CNT = Counter(x["status"] for x in DEV)
stats = f'<div style="display: flex; flex-wrap: wrap; gap: 12px">{stat(CNT["booted"], "booted on real hardware")}{stat(CNT["published"] + CNT["untested"], "more with a published image")}{stat(CNT["built"], "built, not published yet")}{stat(CNT["planned"], "planned")}{stat(CNT["research"], "being researched")}</div><div style="font-size: 14px; color: #9DBDB8; margin-top: -28px">{len(DEV)} devices and platforms across {len(FF)} kinds of device, {sum(1 for x in DEV if x["generic"])} generic images, {len(MAKERS)} makers and platform families, and {len(ALL)} seals.</div>'

# ------------------------------------------------ Install
DATA = json.dumps({"dev": DEV, "ff": FF, "sealff": SEAL_FF, "st": {k: list(v) + [STY[k]] for k, v in ST.items()}, "names": {k: V[k][0] for k in V}, "shell": {k: V[k][2] for k in V}, "col": {k: vtext(k) for k in V}})
INSTALL_JS = r'''state = (() => { let p; try { p = new URLSearchParams(window.location.search); } catch (e) { p = new URLSearchParams(''); } return { ff: p.get('ff') || 'desktop', dev: p.get('dev') || (p.get('ff') ? null : 'x86'), seal: p.get('seal') || (p.get('ff') ? null : 'harbor'), q: '', maker: null }; })();
renderVals() {
const D = __DATA__;
const s = this.state;
const sel = (on) => on ? '#6FC3B5' : '#5E8C93';
const selBg = (on) => on ? '#1B4A54' : '#071C21';
const ord = Object.keys(D.st);
const ql = s.q.trim().toLowerCase();
const pool = D.dev.filter((d) => ql || d.ff.includes(s.ff)).sort((a, b) => ord.indexOf(a.status) - ord.indexOf(b.status));
const devs = ql ? pool.filter((d) => (d.name + ' ' + d.sub + ' ' + d.suffix + ' ' + d.maker).toLowerCase().includes(ql)) : pool;
const gens = devs.filter((d) => d.generic), spec = devs.filter((d) => !d.generic);
const dev0 = pool.find((d) => d.id === s.dev) || (!ql && !s.maker ? pool[0] : null);
const maker = s.maker || (dev0 && !dev0.generic ? dev0.maker : null);
const names = Array.from(new Set(spec.map((d) => d.maker))).sort();
const shown = ql ? spec : spec.filter((d) => d.maker === maker);
const vis = gens.concat(shown);
const dev = dev0 && vis.includes(dev0) ? dev0 : (vis.length === 1 ? vis[0] : null);
const isSel = (d) => !!dev && d.id === dev.id;
const card = (d) => ({ name: d.name, sub: d.sub, status: D.st[d.status][0], sbg: D.st[d.status][1], sfg: D.st[d.status][2], sbd: D.st[d.status][3], sbs: D.st[d.status][4], bd: sel(isSel(d)), bg: selBg(isSel(d)), pressed: isSel(d), pick: () => this.setState({ dev: d.id, seal: null, maker: d.generic ? s.maker : d.maker, ff: d.ff.includes(s.ff) ? s.ff : d.ff[0] }) });
const ffx = dev && !dev.ff.includes(s.ff) ? dev.ff[0] : s.ff;
const ready = !!dev && ['booted', 'published', 'untested', 'built'].includes(dev.status);
const named = dev ? dev.seals.map((k) => D.names[k]).join(' and ') : '';
const seals = ready ? dev.seals.filter((k) => D.sealff[k].includes(ffx)).sort((x, y) => (x === 'monk') - (y === 'monk')) : [];
const seal = seals.includes(s.seal) ? s.seal : seals[0];
const dv = dev || { name: '', ref: '', status: 'planned' };
const out = { live: '',
ffs: D.ff.map(([k, l]) => ({ label: l, bd: sel(k === ffx), bg: selBg(k === ffx), pressed: k === ffx, pick: () => this.setState({ ff: k, dev: null, seal: null, q: '', maker: null }) })),
gens: gens.map(card), devs: shown.map(card),
makers: ql ? [] : names.map((m) => ({ label: m, count: spec.filter((d) => d.maker === m).length, aria: m + ', ' + spec.filter((d) => d.maker === m).length + (spec.filter((d) => d.maker === m).length === 1 ? ' device' : ' devices'), bd: sel(m === maker), bg: selBg(m === maker), pressed: m === maker, pick: () => { const f = spec.find((d) => d.maker === m); this.setState({ maker: m, dev: f ? f.id : null, seal: null }); } })),
q: s.q, onQ: (e) => this.setState({ q: e.target.value }),
hasGens: gens.length > 0, hasMakers: !ql && names.length > 0, noMatch: devs.length === 0, picked: dev ? dev.name : 'nothing yet',
noDev: !dev && devs.length > 0, devName: dv.name, hasSeals: !!dev && seals.length > 0, noSeals: !!dev && !ready,
notYet: (dv.status === 'research' ? 'Being researched: no port has started.' : 'Planned: no image is built for it yet.') + (named ? ' The plan is ' + named + '.' : ''),
ref: dv.ref, refUrl: dv.ref.includes('#') ? 'https://github.com/Pinniped-OS/factory/issues/' + dv.ref.split('#')[1] : 'https://github.com/Pinniped-OS/factory/issues', refLabel: dv.ref.includes('#') ? 'Follow ' + dv.ref : 'No issue filed yet. Open one',
};
Object.keys(D.names).forEach((k) => { out['show_' + k] = seals.includes(k); out['bd_' + k] = sel(k === seal); out['pr_' + k] = k === seal; out['bg_' + k] = selBg(k === seal); out['pick_' + k] = () => this.setState({ seal: k }); });
if (dev && seal) {
const tag = seal + ':' + dev.rel + dev.suffix;
const full = 'ghcr.io/pinniped-os/' + tag;
const built = dev.status === 'built';
out.live = 'Your image: ' + full + '.'; out.tagSeal = seal; out.tagRel = dev.rel; out.tagSuffix = dev.suffix; out.sealCol = D.col[seal];
out.resultLabel = built ? 'NOT PUBLISHED YET' : 'YOUR IMAGE';
out.resultTitle = D.names[seal] + ' on ' + dev.name; out.resultSub = D.shell[seal] + '. ' + (dev.id === 'x86' && seal !== 'monk' ? D.st.untested[0] + ': only Monk boots in CI so far (factory#183)' : D.st[dev.status][0]) + '.';
out.signNote = dev.method === 'selkie' || dev.method === 'watch' ? 'Signed with cosign. Selkie checks the signature before it installs the image.' : built ? 'This tag is not on ghcr.io yet. It will be signed with cosign when it is published.' : 'Signed with cosign.' + (dev.method === 'bootc' && !dev.suffix && dev.rel === '45' ? ' One tag covers x86_64 and aarch64.' : '');
const T = (t) => ({ text: t, isText: true, isCmd: false, isWarn: false }), C = (t) => ({ text: t, isText: false, isCmd: true, isWarn: false }), W = (t) => ({ text: t, isText: false, isCmd: false, isWarn: true });
const M = {
bootc: [T('Already running an image-based Fedora, such as Silverblue, Kinoite or Bluefin? Switch in place, and your files stay:'), C('sudo bootc switch ' + full), T('Restart your computer. From then on, updates download in the background and finish installing the next time you restart.'), T('If an update won’t start, pick the previous entry in the boot menu, or run sudo bootc rollback. Nothing rolls back on its own after a failed boot yet.'), W('Starting from a blank disk? There are no installer downloads yet (factory#40). For now, install Fedora Silverblue or Kinoite first, then switch. A fresh install erases the whole disk, so back up first.')],
selkie: [T('Install Selkie on your Android device. No root needed. It runs beside Android and erases nothing.'), T('Create a container and pick the image from Pinniped OS\u2019s list, or type its address:'), C(full), T('Start the container: Monk opens a terminal, and the other seals open their own shell.'), T('Not yet tried on a real phone: reports are welcome.')],
watch: [T('Install Selkie on the phone, and its watch app on the paired watch. It runs beside Wear OS and erases nothing.'), T('On the watch, make a new container and pick Baikal. This is its image:'), C(full), T('Nobody has reported it running on a real watch yet (factory#399).')],
debian: [W('Experimental. It has not run on a real device yet, and there is no installer.'), T('CI installs it from the image itself, which erases the target disk:'), C('bootc install to-disk --composefs-backend --bootloader systemd'), T('The image:'), C(full)],
surface: [T('Not published yet. It builds in CI and is waiting on a boot test on a Surface.'), T('Many Surface models run the generic image and do not need this one. When it is published, this will be the image:'), C(full)],
sdm845: [W('This replaces Android and erases the phone. Back up first, and expect to use fastboot, the phone’s USB flashing tool.'), T('There is no one-step installer yet. Flashable images and a flash script are tracked in factory#80.'), T('The route that has worked on a OnePlus 6: unlock the bootloader, install Pocketblue (Fedora Atomic for these phones), then switch it to Pinniped OS:'), C('sudo bootc switch ' + full), T(dev.id === 'op6' ? 'Booted this way on a OnePlus 6 on 5 December 2026.' : 'Same image as the OnePlus 6, but nobody has reported booting it on this phone yet.')],
rpi: [T('Not published yet. It builds in CI and is waiting on a boot test on both boards (factory#88).'), T('When it is published, this will be the image:'), C(full), W('Installing it will erase the SD card or disk you write it to.')],
armhf: [W('Experimental. There is no tested way to install it on real hardware yet.'), T('It boots only in a virtual machine in CI (factory#147). CI runs this from the image itself, which erases the target disk:'), C('bootc install to-disk --composefs-backend --bootloader systemd'), T('The image:'), C(full), T('Homebrew, Flatpak and distrobox are left out on 32-bit ARM.')],
deck: [W('This replaces SteamOS and erases the whole disk. Back up your games and saves first.'), T(seal === 'leopard' ? 'Leopard has never booted on a Steam Deck or any other hardware yet (factory#42).' : 'Nobody has booted Pinniped OS on a Steam Deck yet (factory#42).'), T('There is no installer yet (factory#40). Install Fedora Kinoite first, then switch:'), C('sudo bootc switch ' + full), T(seal === 'leopard' ? 'After the restart, sign in at the GNOME login screen and Steam starts. Booting straight into Steam is not done yet.' : 'After the restart, Monk starts at a text console.')],
};
out.steps = M[dev.method].map((x, i) => Object.assign(x, { n: i + 1 }));
}
return out;
}'''.replace("__DATA__", DATA)
def sealbtn(k):
    return f'<sc-if value="{{{{ show_{k} }}}}" hint-placeholder-val="{{{{ {"true" if k == "hooded" else "false"} }}}}"><button onClick="{{{{ pick_{k} }}}}" aria-pressed="{{{{ pr_{k} }}}}" style="flex: 1 1 200px; min-height: 76px; text-align: left; border-radius: 14px; border: 2px solid {{{{ bd_{k} }}}}; background: {{{{ bg_{k} }}}}; color: #EAF4F1; padding: 10px 14px; display: flex; gap: 12px; align-items: center; font: inherit; cursor: pointer">{face(k, 52)}<span style="display: flex; flex-direction: column; gap: 2px"><span style="{SORA}; font-weight: 700; font-size: 18px">{V[k][0]}</span><span style="font-size: 13px; color: #B7D2CD">{V[k][2]}</span></span></button></sc-if>'
step = lambda nn, t, sub: f'<div style="display: flex; align-items: baseline; gap: 12px"><span style="{MONO}; font-size: 14px; font-weight: 600; color: #071C21; background: #6FC3B5; border-radius: 999px; width: 28px; height: 28px; display: inline-flex; align-items: center; justify-content: center; flex: none">{nn}</span><h2 style="margin: 0; {SORA}; font-weight: 700; font-size: 24px">{t}</h2><span style="font-size: 14px; color: #9DBDB8">{sub}</span></div>'
install = shell(f'''{nav("Install")}
<div style="display: flex; flex-direction: column; gap: 10px"><h1 style="margin: 0; {SORA}; font-weight: 700; font-size: clamp(34px, 5vw, 52px); letter-spacing: -0.02em; line-height: 1.05">Install Pinniped OS</h1><p style="margin: 0; font-size: 18px; line-height: 1.5; color: #B7D2CD; max-width: 680px">Three questions, one tag. Tell us what it will live on and we'll show the image, how ready it is, and how to get it there today.</p></div>
<div style="display: flex; flex-direction: column; gap: 16px">{step(1, "Where will it live?", "")}
<div role="group" aria-label="Kind of device" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(190px, 1fr)); gap: 10px"><sc-for list="{{{{ ffs }}}}" as="f" hint-placeholder-count="11"><button onClick="{{{{ f.pick }}}}" aria-pressed="{{{{ f.pressed }}}}" style="min-height: 56px; border-radius: 14px; border: 2px solid {{{{ f.bd }}}}; background: {{{{ f.bg }}}}; color: #EAF4F1; padding: 0 16px; font: inherit; font-size: 15px; font-weight: 600; text-align: left; cursor: pointer">{{{{ f.label }}}}</button></sc-for></div></div>
<div style="display: flex; flex-direction: column; gap: 16px">{step(2, "Which device or platform?", "A generic image, or your exact device")}
<div style="display: flex; flex-wrap: wrap; gap: 12px 20px; align-items: flex-end"><div style="flex: 1 1 280px; max-width: 420px"><label for="inst-q" style="display: block; font-size: 13px; color: #B7D2CD; margin-bottom: 6px">Type a name to jump straight to it</label><input id="inst-q" value="{{{{ q }}}}" onChange="{{{{ onQ }}}}" placeholder="OnePlus, Fairphone, sdm845" aria-describedby="inst-picked" style="width: 100%; height: 48px; box-sizing: border-box; border-radius: 24px; border: 1px solid #5E8C93; background: #071C21; color: #EAF4F1; padding: 0 18px; font: inherit; font-size: 15px"></div><div style="font-size: 14px; color: #B7D2CD; padding-bottom: 14px" id="inst-picked" aria-live="polite">Selected: <span style="font-weight: 600; color: #EAF4F1">{{{{ picked }}}}</span> <sc-if value="{{{{ hasSeals }}}}" hint-placeholder-val="{{{{ true }}}}"><a href="#your-image" style="margin-left: 8px">Jump to your image</a></sc-if></div><div aria-live="polite" style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0)">{{{{ live }}}}</div></div>
<sc-if value="{{{{ hasGens }}}}" hint-placeholder-val="{{{{ false }}}}"><div style="display: flex; flex-direction: column; gap: 10px"><div style="font-size: 14px; font-weight: 600; color: #D5E6E2">One image for a whole class of machine</div><div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(min(300px, 100%), 1fr)); gap: 10px"><sc-for list="{{{{ gens }}}}" as="d" hint-placeholder-count="2"><button onClick="{{{{ d.pick }}}}" aria-pressed="{{{{ d.pressed }}}}" style="min-height: 84px; border-radius: 14px; border: 2px solid {{{{ d.bd }}}}; background: {{{{ d.bg }}}}; color: #EAF4F1; padding: 12px 16px; font: inherit; text-align: left; cursor: pointer; display: flex; flex-direction: column; gap: 6px; align-items: flex-start"><span style="font-size: 16px; font-weight: 600">{{{{ d.name }}}}</span><span style="font-size: 13px; color: #B7D2CD">{{{{ d.sub }}}}</span><span style="font-size: 12px; font-weight: 600; background: {{{{ d.sbg }}}}; color: {{{{ d.sfg }}}}; border: 1.5px {{{{ d.sbs }}}} {{{{ d.sbd }}}}; border-radius: 999px; padding: 2px 10px">{{{{ d.status }}}}</span></button></sc-for></div></div></sc-if>
<sc-if value="{{{{ hasMakers }}}}" hint-placeholder-val="{{{{ true }}}}"><div style="display: flex; flex-direction: column; gap: 10px"><div style="font-size: 14px; font-weight: 600; color: #D5E6E2">Or a specific device, by maker</div><div style="display: flex; flex-wrap: wrap; gap: 8px"><sc-for list="{{{{ makers }}}}" as="m" hint-placeholder-count="8"><button onClick="{{{{ m.pick }}}}" aria-pressed="{{{{ m.pressed }}}}" aria-label="{{{{ m.aria }}}}" style="min-height: 44px; border-radius: 999px; border: 2px solid {{{{ m.bd }}}}; background: {{{{ m.bg }}}}; color: #EAF4F1; padding: 0 16px; font: inherit; font-size: 14px; font-weight: 600; cursor: pointer">{{{{ m.label }}}} <span style="font-weight: 400; color: #9DBDB8">{{{{ m.count }}}}</span></button></sc-for></div></div></sc-if>
<div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(min(300px, 100%), 1fr)); gap: 10px"><sc-for list="{{{{ devs }}}}" as="d" hint-placeholder-count="2"><button onClick="{{{{ d.pick }}}}" aria-pressed="{{{{ d.pressed }}}}" style="min-height: 84px; border-radius: 14px; border: 2px solid {{{{ d.bd }}}}; background: {{{{ d.bg }}}}; color: #EAF4F1; padding: 12px 16px; font: inherit; text-align: left; cursor: pointer; display: flex; flex-direction: column; gap: 6px; align-items: flex-start"><span style="font-size: 16px; font-weight: 600">{{{{ d.name }}}}</span><span style="font-size: 13px; color: #B7D2CD">{{{{ d.sub }}}}</span><span style="font-size: 12px; font-weight: 600; background: {{{{ d.sbg }}}}; color: {{{{ d.sfg }}}}; border: 1.5px {{{{ d.sbs }}}} {{{{ d.sbd }}}}; border-radius: 999px; padding: 2px 10px">{{{{ d.status }}}}</span></button></sc-for></div>
<sc-if value="{{{{ noMatch }}}}" hint-placeholder-val="{{{{ false }}}}"><div style="font-size: 15px; color: #B7D2CD">No match in this category. Try another kind of device above, or browse the full list.</div></sc-if>
<div style="font-size: 14px; color: #9DBDB8">Don't see yours? <a href="Devices.dc.html">Browse every device and platform</a>.</div></div>
<sc-if value="{{{{ hasSeals }}}}" hint-placeholder-val="{{{{ true }}}}"><div style="display: flex; flex-direction: column; gap: 44px">
<div style="display: flex; flex-direction: column; gap: 16px">{step(3, "Pick your seal", "Only the ones that suit this device")}<div role="group" aria-label="Seals" style="display: flex; flex-wrap: wrap; gap: 10px">{"".join(sealbtn(k) for k in ALL[1:] + ALL[:1])}</div></div>
<div id="your-image" tabindex="-1" style="display: flex; flex-wrap: wrap; gap: 24px; background: #123840; border-radius: 14px; padding: 28px">
<div style="flex: 1 1 320px; min-width: 0; display: flex; flex-direction: column; gap: 14px"><div style="{MONO}; font-size: 12px; letter-spacing: 0.08em; color: #6FC3B5">{{{{ resultLabel }}}}</div><h2 style="margin: 0; {SORA}; font-weight: 700; font-size: 26px; line-height: 1.2">{{{{ resultTitle }}}}</h2><div style="font-size: 15px; color: #B7D2CD">{{{{ resultSub }}}}</div><div style="{MONO}; font-weight: 600; font-size: clamp(20px, 3vw, 30px); background: #071C21; border-radius: 12px; padding: 16px 18px; overflow-x: auto; white-space: nowrap"><span style="color: {{{{ sealCol }}}}">{{{{ tagSeal }}}}</span><span style="color: #9DBDB8">:</span><span style="color: #6FC3B5">{{{{ tagRel }}}}</span><span style="color: #EAF4F1">{{{{ tagSuffix }}}}</span></div><div style="font-size: 13px; line-height: 1.5; color: #9DBDB8">{{{{ signNote }}}}</div></div>
<div style="flex: 2 1 420px; min-width: 0; display: flex; flex-direction: column; gap: 12px"><div style="{MONO}; font-size: 12px; letter-spacing: 0.08em; color: #6FC3B5">HOW TO GET IT THERE</div><sc-for list="{{{{ steps }}}}" as="s" hint-placeholder-count="4"><div><sc-if value="{{{{ s.isText }}}}" hint-placeholder-val="{{{{ true }}}}"><div style="font-size: 15px; line-height: 1.5; color: #EAF4F1">{{{{ s.text }}}}</div></sc-if><sc-if value="{{{{ s.isCmd }}}}" hint-placeholder-val="{{{{ false }}}}"><div style="{MONO}; font-size: 14px; background: #071C21; border: 1px solid #1F4A52; border-radius: 10px; padding: 12px 14px; overflow-x: auto; white-space: nowrap; color: #EAF4F1">{{{{ s.text }}}}</div></sc-if><sc-if value="{{{{ s.isWarn }}}}" hint-placeholder-val="{{{{ false }}}}"><div role="note" style="font-size: 15px; line-height: 1.5; color: #EAF4F1; border: 1.5px solid #D5E6E2; border-radius: 10px; padding: 12px 14px"><span style="font-weight: 600">Heads up. </span>{{{{ s.text }}}}</div></sc-if></div></sc-for></div>
</div></div></sc-if>
<sc-if value="{{{{ noDev }}}}" hint-placeholder-val="{{{{ false }}}}"><div style="background: #123840; border-radius: 14px; padding: 24px 28px; display: flex; flex-direction: column; gap: 6px"><h2 style="margin: 0; {SORA}; font-weight: 700; font-size: 22px">Choose a device above</h2><div style="font-size: 15px; line-height: 1.5; color: #B7D2CD">Nothing is selected, so there is no image to show yet. Pick one of the matches and the tag and steps appear here.</div></div></sc-if>
<sc-if value="{{{{ noSeals }}}}" hint-placeholder-val="{{{{ false }}}}"><div style="display: flex; flex-wrap: wrap; gap: 20px; align-items: center; background: #123840; border-radius: 14px; padding: 24px 28px">{pip("snooze", 180)}<div style="flex: 1 1 320px; display: flex; flex-direction: column; gap: 8px"><h2 style="margin: 0; {SORA}; font-weight: 700; font-size: 24px">Not installable yet</h2><div style="font-size: 15px; line-height: 1.5; color: #B7D2CD"><span style="font-weight: 600; color: #EAF4F1">{{{{ devName }}}}.</span> {{{{ notYet }}}} Missing hardware never blocks a port, so if you own one, testers are welcome.</div><a href="{{{{ refUrl }}}}" style="font-size: 15px; font-weight: 600">{{{{ refLabel }}}}</a></div></div></sc-if>
''')
open("project/Install.dc.html", "w").write(page("Install Pinniped OS", 1280, 1990, install, fonts=FONTS, script=INSTALL_JS))

# ------------------------------------------------ Devices
DEV_JS = '''state = { ff: 'all', maker: 'all', st: 'all', q: '' };
renderVals() {
const D = __DATA__;
const s = this.state;
const on = (x) => x ? ['#1B4A54', '#EAF4F1', '#6FC3B5'] : ['#071C21', '#EAF4F1', '#5E8C93'];
const q = s.q.trim().toLowerCase();
const G = 'Generic images';
const grp = (d) => d.generic ? G : d.maker;
const inKind = D.dev.filter((d) => s.ff === 'all' || d.ff.includes(s.ff));
const makers = Array.from(new Set(inKind.map(grp))).sort((a, b) => (b === G) - (a === G) || a.localeCompare(b));
const mk = makers.includes(s.maker) ? s.maker : 'all';
const rows = inKind.filter((d) => (mk === 'all' || grp(d) === mk) && (s.st === 'all' || d.status === s.st) && (!q || (d.name + ' ' + d.sub + ' ' + d.suffix + ' ' + d.maker).toLowerCase().includes(q))).sort((a, b) => makers.indexOf(grp(a)) - makers.indexOf(grp(b)) || a.name.localeCompare(b.name));
const ffl = Object.fromEntries(D.ff);
return {
q: s.q, onQ: (e) => this.setState({ q: e.target.value }),
ffs: [['all', 'All kinds']].concat(D.ff).map(([k, l]) => ({ label: l, bg: on(k === s.ff)[0], fg: on(k === s.ff)[1], bd: on(k === s.ff)[2], pressed: k === s.ff, pick: () => this.setState({ ff: k, maker: 'all' }) })),
stf: ['all'].concat(Object.keys(D.st)).map((k) => ({ label: k === 'all' ? 'Any status' : D.st[k][0] + ' ' + inKind.filter((d) => d.status === k).length, bg: on(k === s.st)[0], fg: on(k === s.st)[1], bd: on(k === s.st)[2], pressed: k === s.st, pick: () => this.setState({ st: k }) })),
sts: ['all'].concat(makers).map((k) => ({ label: k === 'all' ? 'All makers' : k, bg: on(k === mk)[0], fg: on(k === mk)[1], bd: on(k === mk)[2], pressed: k === mk, pick: () => this.setState({ maker: k }) })),
rows: rows.map((d, i) => ({ head: grp(d), isHead: i === 0 || grp(rows[i - 1]) !== grp(d), name: d.name, sub: d.sub, kinds: d.ff.map((k) => ffl[k]).join(', '), tag: ['booted', 'published', 'untested', 'built'].includes(d.status) ? '<seal>:' + d.rel + d.suffix : (d.suffix ? d.suffix + ', not built yet' : 'no tag yet'), seals: d.seals.length ? d.seals.map((k) => D.names[k]).join(', ') : d.pseal, status: D.st[d.status][0], sbg: D.st[d.status][1], sfg: D.st[d.status][2], sbd: D.st[d.status][3], sbs: D.st[d.status][4], ref: d.ref, refUrl: d.ref.includes('#') ? 'https://github.com/Pinniped-OS/factory/issues/' + d.ref.split('#')[1] : (d.ref.startsWith('docs') ? 'https://github.com/Pinniped-OS/factory/blob/main/' + d.ref + '.md' : 'https://github.com/Pinniped-OS/factory/issues') })),
count: rows.length, none: rows.length === 0,
};
}'''.replace("__DATA__", DATA)
fbtn = lambda lst: f'<sc-for list="{{{{ {lst} }}}}" as="f" hint-placeholder-count="6"><button onClick="{{{{ f.pick }}}}" aria-pressed="{{{{ f.pressed }}}}" style="min-height: 44px; border-radius: 999px; border: 2px solid {{{{ f.bd }}}}; background: {{{{ f.bg }}}}; color: {{{{ f.fg }}}}; padding: 0 16px; font: inherit; font-size: 14px; font-weight: 600; cursor: pointer">{{{{ f.label }}}}</button></sc-for>'
DT_CSS = ".dt-row{display:grid;grid-template-columns:minmax(220px,2.2fr) minmax(130px,1.1fr) minmax(170px,1.2fr) minmax(150px,1.3fr) minmax(150px,1fr) minmax(100px,.8fr);gap:16px;align-items:center;min-width:980px}.dt-group{min-width:980px}@media (max-width:760px){.dt-row,.dt-group{min-width:0}.dt-row{display:flex;flex-direction:column;align-items:flex-start;gap:6px}.dt-head{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}}"
GRID = "display: grid; grid-template-columns: minmax(220px, 2.2fr) minmax(130px, 1.1fr) minmax(170px, 1.2fr) minmax(150px, 1.3fr) minmax(150px, 1fr) minmax(100px, 0.8fr); gap: 16px; align-items: center; min-width: 980px"
devices = shell(f'''{nav("Devices")}
<div style="display: flex; flex-direction: column; gap: 10px"><h1 style="margin: 0; {SORA}; font-weight: 700; font-size: clamp(34px, 5vw, 52px); letter-spacing: -0.02em; line-height: 1.05">Devices and platforms</h1><p style="margin: 0; font-size: 18px; line-height: 1.5; color: #B7D2CD; max-width: 720px">Pinniped OS aims to be at home on whatever you have. Start from the kind of device, then a generic image or your exact model. Most of this list is still ahead of us: each entry states plainly how far along it is.</p></div>
{stats}
<div style="display: flex; flex-direction: column; gap: 16px"><h2 style="margin: 0; {SORA}; font-weight: 700; font-size: 26px">Find a device</h2>
<div><label for="dev-q" style="display: block; font-size: 13px; color: #B7D2CD; margin-bottom: 6px">Search by name, maker, chip or tag suffix</label><input id="dev-q" value="{{{{ q }}}}" onChange="{{{{ onQ }}}}" placeholder="Fairphone, sdm845, Pi" style="width: 100%; max-width: 420px; height: 48px; box-sizing: border-box; border-radius: 24px; border: 1px solid #5E8C93; background: #071C21; color: #EAF4F1; padding: 0 18px; font: inherit; font-size: 15px"></div>
<div style="display: flex; flex-wrap: wrap; gap: 8px" role="group" aria-label="Kind of device">{fbtn("ffs")}</div><div style="display: flex; flex-wrap: wrap; gap: 8px" role="group" aria-label="Status">{fbtn("stf")}</div><div style="display: flex; flex-wrap: wrap; gap: 8px" role="group" aria-label="Maker">{fbtn("sts")}</div>
<div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px"><span style="font-size: 14px; color: #9DBDB8" aria-live="polite">{{{{ count }}}} shown</span>{legend}</div>
<div role="table" aria-label="Devices and platforms" class="dt" style="overflow-x: auto; border: 1px solid #1F4A52; border-radius: 14px; background: #071C21"><div role="row" class="dt-row dt-head" style="padding: 12px 20px; {MONO}; font-size: 12px; letter-spacing: 0.06em; color: #6FC3B5; border-bottom: 1px solid #1F4A52"><span role="columnheader">DEVICE OR PLATFORM</span><span role="columnheader">KIND</span><span role="columnheader">TAG</span><span role="columnheader">SEALS</span><span role="columnheader">STATUS</span><span role="columnheader">TRACKING</span></div>
<sc-for list="{{{{ rows }}}}" as="r" hint-placeholder-count="8"><div><sc-if value="{{{{ r.isHead }}}}" hint-placeholder-val="{{{{ false }}}}"><div role="row" class="dt-group" style="padding: 10px 20px; background: #0C2A30; {SORA}; font-weight: 700; font-size: 16px"><span role="rowheader">{{{{ r.head }}}}</span></div></sc-if><div role="row" class="dt-row" style="padding: 14px 20px; border-bottom: 1px solid #123840; font-size: 14px"><span role="cell" style="display: flex; flex-direction: column; gap: 2px"><span style="font-weight: 600; font-size: 15px">{{{{ r.name }}}}</span><span style="color: #9DBDB8; font-size: 13px">{{{{ r.sub }}}}</span></span><span role="cell" style="color: #B7D2CD">{{{{ r.kinds }}}}</span><span role="cell" style="{MONO}; font-size: 13px; color: #D5E6E2">{{{{ r.tag }}}}</span><span role="cell" style="color: #D5E6E2">{{{{ r.seals }}}}</span><span role="cell"><span style="font-size: 12px; font-weight: 600; white-space: nowrap; background: {{{{ r.sbg }}}}; color: {{{{ r.sfg }}}}; border: 1.5px {{{{ r.sbs }}}} {{{{ r.sbd }}}}; border-radius: 999px; padding: 3px 10px">{{{{ r.status }}}}</span></span><span role="cell"><a href="{{{{ r.refUrl }}}}" style="{MONO}; font-size: 13px">{{{{ r.ref }}}}</a></span></div></div></sc-for>
<sc-if value="{{{{ none }}}}" hint-placeholder-val="{{{{ false }}}}"><div style="padding: 28px 20px; font-size: 15px; color: #B7D2CD">Nothing matches. If your device isn't listed, open an issue: ports follow Nura's device packages where they exist.</div></sc-if></div>
<div style="display: flex; flex-wrap: wrap; gap: 12px; align-items: center"><a href="Install.dc.html" style="height: 48px; padding: 0 26px; border-radius: 999px; background: #F2A541; color: #071C21; font-weight: 600; text-decoration: none; display: inline-flex; align-items: center">Start the install flow</a><span style="font-size: 14px; color: #9DBDB8">Not listed? Missing hardware never blocks a port. Open an issue and help bring it ashore.</span></div></div>
''', 1200)
open("project/Devices.dc.html", "w").write(page("Pinniped OS devices and platforms", 1280, 5240, devices, fonts=FONTS, script=DEV_JS, extra_css=DT_CSS))

# ------------------------------------------------ Home
READY = ("booted", "published", "untested")
def ffsub(k):
    xs = [x for x in DEV if k in x["ff"]]
    r = sum(1 for x in xs if x["status"] in READY); b = sum(1 for x in xs if x["status"] == "built"); o = len(xs) - r - b
    return (f"{r} with an image today" if r else "No image yet") + (f", {b} built" if b else "") + (f", {o} planned or researched" if o else "")
summary = '<div style="display: flex; flex-wrap: wrap; gap: 6px 18px; font-size: 14px; color: #D5E6E2">' + "".join(f'<span style="white-space: nowrap">{dot(st)}<span style="font-weight: 600">{CNT[st]}</span> {ST[st][0].lower()}</span>' for st in ST) + '</div>'
fft = "".join(f'<a href="Install.dc.html?ff={k}" style="flex: 1 1 200px; min-width: 0; min-height: 64px; text-decoration: none; background: #071C21; border: 1px solid #5E8C93; border-radius: 14px; padding: 0 16px; display: flex; gap: 12px; align-items: center; color: #EAF4F1; font-weight: 600; font-size: 15px"><span style="color: #6FC3B5; display: flex">{ic(FFICON[k])}</span><span style="display: flex; flex-direction: column"><span>{l}</span><span style="font-size: 12px; font-weight: 400; color: #9DBDB8">{ffsub(k)}</span></span></a>' for k, l in FF)
SEAL_LINK = {"monk": "server&amp;dev=x86", "harbor": "desktop&amp;dev=x86", "ringed": "desktop&amp;dev=x86", "hooded": "phone&amp;dev=op6", "ribbon": "tablet&amp;dev=x86", "harp": "tablet&amp;dev=x86", "elephant": "tv&amp;dev=x86", "leopard": "handheld&amp;dev=deck", "caspian": "tablet&amp;dev=x86", "weddell": "tablet&amp;dev=debian", "baikal": "watch&amp;dev=watch"}
vt = "".join(f'<a href="Install.dc.html?ff={SEAL_LINK[v]}&amp;seal={v}" style="flex: 1 1 200px; min-width: 0; text-decoration: none; background: #071C21; border: 1px solid #5E8C93; border-radius: 14px; padding: 16px; display: flex; gap: 14px; align-items: center; color: #EAF4F1">{face(v, 56)}<span style="display: flex; flex-direction: column; gap: 2px"><span style="{SORA}; font-weight: 700; font-size: 18px">{V[v][0]}</span><span style="font-size: 13px; color: #B7D2CD">{V[v][2]}</span><span style="{MONO}; font-size: 12px; color: #9DBDB8">{TAGS[v]}</span></span></a>' for v in ALL)
how = lambda p_, t, s: f'<div style="flex: 1 1 240px; min-width: 0; background: #123840; border-radius: 14px; padding: 18px 18px 20px; display: flex; flex-direction: column; align-items: center; gap: 6px; text-align: center">{pip(p_, 168)}<div style="{SORA}; font-weight: 700; font-size: 19px">{t}</div><div style="font-size: 14px; line-height: 1.5; color: #B7D2CD">{s}</div></div>'
home = shell(f'''{nav("")}
<div style="display: flex; flex-wrap: wrap; gap: 40px; align-items: center">
<div style="flex: 999 1 280px; min-width: 0; display: flex; flex-direction: column; gap: 20px"><h1 style="margin: 0; {SORA}; font-weight: 700; font-size: clamp(40px, 6vw, 68px); line-height: 1.03; letter-spacing: -0.02em">At home on every shore.</h1><p style="margin: 0; font-size: 19px; line-height: 1.5; color: #B7D2CD; max-width: 560px">One family of cloud native bootc images for phones, desks, TVs, handhelds and Android. It is early: one phone has booted, {NUM[len(ALL)]} seals are published, and the rest is planned in the open.</p>
<div style="{MONO}; font-size: 15px; background: #071C21; border: 1px solid #1F4A52; border-radius: 12px; padding: 16px 18px; overflow-x: auto; white-space: nowrap">$ sudo bootc switch ghcr.io/pinniped-os/<span style="color: #6FC3B5">harbor</span>:<span style="color: #6FC3B5">45</span></div>
<div style="display: flex; flex-wrap: wrap; gap: 12px"><a href="Install.dc.html" style="height: 48px; padding: 0 26px; border-radius: 999px; background: #F2A541; color: #071C21; font-weight: 600; text-decoration: none; display: inline-flex; align-items: center">Install</a><a href="Devices.dc.html" style="height: 48px; padding: 0 26px; border-radius: 999px; border: 1px solid #5E8C93; color: #EAF4F1; font-weight: 600; text-decoration: none; display: inline-flex; align-items: center">See supported devices</a></div></div>
<div style="flex: 1 1 260px; min-width: 0; display: flex; justify-content: center; background: #123840; border-radius: 14px; padding: 28px 16px"><div style="width: 340px; max-width: 100%">{pip("hello", 340).replace('width="340" height="255"', 'width="100%" height="auto"', 1)}</div></div></div>
<div style="display: flex; flex-direction: column; gap: 16px"><div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: 8px"><h2 style="margin: 0; {SORA}; font-weight: 700; font-size: 30px">Where will it live?</h2><a href="Devices.dc.html" style="font-size: 15px; font-weight: 600">All {len(DEV)} devices and platforms</a></div>{summary}<div style="display: flex; flex-wrap: wrap; gap: 12px">{fft}</div></div>
<div style="display: flex; flex-direction: column; gap: 16px"><h2 style="margin: 0; {SORA}; font-weight: 700; font-size: 30px">Pick your seal</h2><div style="display: flex; flex-wrap: wrap; gap: 12px">{vt}</div></div>
<div style="display: flex; flex-direction: column; gap: 16px"><h2 style="margin: 0; {SORA}; font-weight: 700; font-size: 30px">Calm by design</h2><div style="display: flex; flex-wrap: wrap; gap: 12px">{how("snooze", "Updates wait for you", "They download in the background and finish installing the next time you restart. Pinniped OS never restarts on its own.")}{how("oops", "Bad update? Roll back", "The previous image stays on disk, and sudo bootc rollback takes you back to it. Rolling back on its own after a failed boot isn&rsquo;t built yet.")}{how("wave", "Your tools are already here", "Homebrew, Flathub, distrobox and the usual dev tools ship in the Fedora images.")}</div></div>
<footer style="border-top: 1px solid #1F4A52; padding-top: 24px; display: flex; flex-wrap: wrap; justify-content: space-between; gap: 12px; font-size: 14px; color: #9DBDB8"><span>MIT licensed. Images on ghcr.io, signed with cosign.</span><span>Built to run on Android through droidc and Selkie; not yet tried on a phone.</span></footer>
''')
open("project/Web.dc.html", "w").write(page("Pinniped OS website", 1280, 1790, home, fonts=FONTS))

# ------------------------------------------------ Docs
side = [("Start here", ["What is Pinniped OS", "Pick your seal", "Install"]), ("Day to day", ["Updates and rollback", "Tags and releases", "Homebrew and Flatpak", "Verify signatures"]), ("Devices", ["SDM845 phones", "Raspberry Pi", "Android with droidc", "Generic UEFI"]), ("Contribute", ["Port a device", "Build locally", "The merge queue"])]
LINKS = {"SDM845 phones": "#top", "Install": "Install.dc.html?ff=phone&amp;dev=op6&amp;seal=hooded", "Pick your seal": "Web.dc.html", "Android with droidc": "https://github.com/Pinniped-OS/factory/blob/main/docs/droidc.md"}
def sideitem(i):
    if i == "SDM845 phones": return f'<a href="#top" aria-current="page" style="text-decoration: none; padding: 9px 12px; border-radius: 10px; font-size: 15px; color: #EAF4F1; background: #123840; font-weight: 600">{i}</a>'
    if i in LINKS: return f'<a href="{LINKS[i]}" style="text-decoration: none; padding: 9px 12px; border-radius: 10px; font-size: 15px; color: #6FC3B5">{i}</a>'
    return f'<span style="padding: 9px 12px; font-size: 15px; color: #9DBDB8; display: flex; justify-content: space-between; gap: 8px">{i}<span style="{MONO}; font-size: 11px; border: 1px solid #5E8C93; border-radius: 999px; padding: 1px 8px">soon</span></span>'
sidebar = "".join(f'<div style="display: flex; flex-direction: column; gap: 2px"><div style="{MONO}; font-size: 12px; letter-spacing: 0.08em; color: #6FC3B5; padding: 6px 12px">{h.upper()}</div>' + "".join(sideitem(i) for i in its) + '</div>' for h, its in side)
li = lambda t, r="": f'<li style="margin: 0 0 6px">{t}' + (f' <span style="{MONO}; font-size: 13px; color: #9DBDB8">{r}</span>' if r else "") + '</li>'
callout = lambda c, t, b: f'<div style="border: 1.5px solid {c}; border-radius: 14px; padding: 14px 18px; display: flex; flex-direction: column; gap: 4px"><div style="font-weight: 600; color: {c}">{t}</div><div style="font-size: 15px; line-height: 1.5; color: #D5E6E2">{b}</div></div>'
code = lambda t: f'<div style="{MONO}; font-size: 14px; background: #071C21; border: 1px solid #1F4A52; border-radius: 10px; padding: 14px 16px; overflow-x: auto; white-space: nowrap">{t}</div>'
h2 = lambda t: f'<h2 style="margin: 12px 0 0; {SORA}; font-weight: 700; font-size: 24px">{t}</h2>'
para = lambda t: f'<p style="margin: 0; font-size: 16px; line-height: 1.6; color: #D5E6E2">{t}</p>'
docs = shell(f'''{nav("Docs")}
<div id="top" style="display: flex; flex-wrap: wrap; gap: 40px; align-items: flex-start">
<nav aria-label="Docs" style="flex: 1 1 220px; max-width: 280px; display: flex; flex-direction: column; gap: 18px">{sidebar}</nav>
<div style="flex: 999 1 560px; min-width: 0; display: flex; flex-direction: column; gap: 16px">
<div style="font-size: 14px; color: #9DBDB8">Docs / Devices / SDM845 phones</div>
<h1 style="margin: 0; {SORA}; font-weight: 700; font-size: clamp(32px, 4.5vw, 44px); letter-spacing: -0.02em; line-height: 1.1">OnePlus 6, 6T and Poco F1</h1>
<div style="display: flex; flex-wrap: wrap; gap: 10px; align-items: center">{face("hooded", 40)}<span style="{MONO}; font-weight: 600; font-size: 18px"><span style="color: {vtext("hooded")}">hooded</span><span style="color: #9DBDB8">:</span><span style="color: #6FC3B5">45</span><span style="color: #EAF4F1">-sdm845</span></span>{pill("booted")}<span style="font-size: 14px; color: #9DBDB8">OnePlus 6, 5 December 2026</span></div>
{para("Hooded, the Phosh mobile shell, booting natively on Snapdragon 845 phones. One image covers all three: U-Boot picks the device tree.")}
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 12px">
<div style="background: #071C21; border: 1px solid #1F4A52; border-radius: 14px; padding: 16px 18px"><div style="font-weight: 600; margin-bottom: 8px">OnePlus 6</div>{pill("booted", True)}</div>
<div style="background: #071C21; border: 1px solid #1F4A52; border-radius: 14px; padding: 16px 18px"><div style="font-weight: 600; margin-bottom: 8px">OnePlus 6T</div>{pill("untested", True)}</div>
<div style="background: #071C21; border: 1px solid #1F4A52; border-radius: 14px; padding: 16px 18px"><div style="font-weight: 600; margin-bottom: 8px">Poco F1</div>{pill("untested", True)}</div></div>
{h2("Install")}
{callout("#D5E6E2", "This erases the phone", "Installing replaces Android and everything stored on the phone. Back up first.")}
{para("There is no one-step installer yet: flashable fastboot images and a flash script are tracked in factory#80. The route that has worked on a OnePlus 6 is to unlock the bootloader, install Pocketblue (Fedora Atomic for these phones), then switch it to Pinniped OS:")}
{code("sudo bootc switch ghcr.io/pinniped-os/hooded:45-sdm845")}
{para("The phone's own bootloader loads U-Boot, flashed once to both boot slots. From there it boots like any aarch64 UEFI machine.")}
{h2("What works on the OnePlus 6")}
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 20px; font-size: 15px; line-height: 1.5; color: #D5E6E2">
<div><div style="font-weight: 600; color: #6FC3B5; margin-bottom: 6px">Works</div><ul style="margin: 0; padding-left: 20px">{li("Boots to Phosh")}{li("Wi-Fi")}{li("Sound, sensors and the clock")}{li("bootc switch to a new image")}</ul></div>
<div><div style="font-weight: 600; color: #EAF4F1; margin-bottom: 6px">Known issues</div><ul style="margin: 0; padding-left: 20px">{li("Updates and rollback not yet proven on the phone", "factory#77")}{li("Sound card sometimes missing at boot", "factory#201")}{li("Battery drains on a charger without USB PD", "factory#205")}{li("No GNSS without a SIM", "factory#208")}{li("Top microphone records silence", "factory#210")}{li("Hall sensor (case cover)", "factory#206, packages#48")}</ul></div>
<div><div style="font-weight: 600; color: #B7D2CD; margin-bottom: 6px">Not yet</div><ul style="margin: 0; padding-left: 20px">{li("Fingerprint, works in test builds only", "packages#47")}{li("Camera", "packages#45")}{li("Haptics", "packages#41")}{li("USB host mode", "packages#43")}{li("Calls, SMS and mobile data: not tested yet")}{li("VoLTE", "factory#209")}{li("NFC", "factory#207")}</ul></div></div>
{h2("After install")}
{para("Updates download in the background and finish installing the next time you restart. The previous image stays on disk, and this command starts back into it:")}
{code("sudo bootc rollback")}
{callout("#D5E6E2", "Rollback today", "Nothing rolls back on its own after a failed boot yet. After you roll back, automatic updates pause until a newer build arrives or you update by hand. Rollback on the phone itself is unproven (factory#77).")}
{callout("#6FC3B5", "No vendor blobs in the image", "Firmware is copied from the phone's own partitions on first boot, so nothing proprietary ships in the image.")}
<div style="border-top: 1px solid #1F4A52; margin-top: 12px; padding-top: 18px; display: flex; flex-wrap: wrap; justify-content: space-between; gap: 12px; font-size: 15px; font-weight: 600"><a href="Devices.dc.html" style="text-decoration: none">&larr; All devices</a><a href="Install.dc.html?ff=phone&amp;dev=op6&amp;seal=hooded" style="text-decoration: none">Install Pinniped OS &rarr;</a></div>
</div></div>''', 1200)
open("project/Docs.dc.html", "w").write(page("Pinniped OS docs: SDM845 phones", 1280, 1720, docs, fonts=FONTS))
for f in ("Install", "Devices", "Web", "Docs"): print(f, len(open(f"project/{f}.dc.html").read()))
