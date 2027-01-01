from faces import SHIPPED as ALL, FEDORA, TAGS  # every published seal; the ones on Fedora's generic image
FF = [("phone", "Phone or foldable"), ("tablet", "Tablet"), ("desktop", "Laptop or desktop"), ("tv", "TV"), ("watch", "Watch"), ("xr", "XR headset"), ("car", "Car"), ("handheld", "Handheld"), ("server", "Server or VM"), ("board", "Single-board computer"), ("android", "Inside Android")]
SEAL_FF = {"monk": ["phone", "tablet", "desktop", "tv", "handheld", "server", "board", "android"], "harbor": ["desktop", "tablet", "board", "android", "xr", "car"], "ribbon": ["phone", "tablet", "android"], "ringed": ["desktop", "android"], "hooded": ["phone", "android"], "harp": ["phone", "tablet", "android"], "elephant": ["tv", "android"], "leopard": ["handheld", "tv", "desktop", "android"],
           "caspian": ["phone", "tablet", "android"], "weddell": ["phone", "tablet", "desktop", "android"], "baikal": ["watch", "android"]}
from tokens import STATUS
ST = {k: v[:4] for k, v in STATUS.items()}
STY = {k: v[4] for k, v in STATUS.items()}
def d(id, name, sub, ff, suffix, seals, status, ref, method, rel="45"):
    return dict(id=id, name=name, sub=sub, ff=ff, suffix=suffix, seals=seals, status=status, ref=ref, method=method, rel=rel)
DEV = [
 d("x86", "Any x86_64 PC", "Generic UEFI: laptops, desktops, tablets, mini PCs. Only Monk boots in CI so far; the others are untested", ["desktop", "tablet", "tv", "server"], "", FEDORA, "published", "factory#183", "bootc"),
 d("arm", "Any aarch64 UEFI machine", "ARM laptops, tablets, servers, VMs, UEFI boards", ["desktop", "tablet", "server", "board"], "", FEDORA, "untested", "factory#87", "bootc"),
 d("debian", "Any UEFI machine, on Debian", "Weddell, x86_64 and aarch64, experimental. Boots in a VM in CI, no hardware yet", ["desktop", "tablet"], "", ["weddell"], "published", "docs/debian", "debian", "forky"),
 d("droidc", "Android phone, tablet or TV", "Runs inside Android through Selkie, no root", ["android", "phone", "tablet", "tv"], "-droidc", FEDORA, "untested", "docs/droidc", "selkie"),
 d("droidcdeb", "Android phone or tablet, on Debian", "Weddell, and Monk on Debian, through Selkie. Experimental", ["android", "phone", "tablet"], "-droidc", ["weddell", "monk"], "untested", "docs/debian", "selkie", "forky"),
 d("watch", "Wear OS watches", "AsteroidOS's shell in Selkie's watch app. No bootable image yet", ["watch"], "-droidc", ["baikal"], "untested", "factory#399", "watch", "forky"),
 d("op6", "OnePlus 6", "Snapdragon 845, native boot", ["phone"], "-sdm845", ["hooded"], "booted", "factory#12", "sdm845"),
 d("op6t", "OnePlus 6T", "Snapdragon 845, same image as the OnePlus 6", ["phone"], "-sdm845", ["hooded"], "untested", "factory#12", "sdm845"),
 d("pocof1", "Poco F1", "Snapdragon 845, same image as the OnePlus 6", ["phone"], "-sdm845", ["hooded"], "untested", "factory#12", "sdm845"),
 d("deck", "Steam Deck and x86 handhelds", "Leopard has never booted on hardware. Handheld packages are in, untested; GDM comes before Steam", ["handheld"], "", ["leopard", "monk"], "untested", "factory#112", "deck"),
 d("armhf", "32-bit ARM, generic", "Debian line, experimental. Boots in a VM, no hardware yet", ["server", "board"], "", ["monk"], "untested", "factory#147", "armhf", "forky"),
 d("rpi", "Raspberry Pi 4 and 5", "Waiting on a boot test on both boards", ["board", "desktop"], "-rpi", ["monk", "harbor"], "built", "factory#88", "rpi"),
]
def p(id, name, sub, ff, suffix, ref, status="planned"): return d(id, name, sub, ff, suffix, [], status, ref, "planned")
DEV += [
 p("razr", "Motorola razr+ 2023", "Snapdragon 8+ Gen 1", ["phone"], "-sm8450", "factory#131"),
 p("fp5", "Fairphone 5, SHIFTphone 8, Nothing Phone (1), Motorola edge 30", "SC7280 family", ["phone"], "-sc7280", "factory#96"),
 p("fp4", "Fairphone 4", "Snapdragon 750G", ["phone"], "-sm6350", "factory#105"),
 p("fp6", "Fairphone 6", "", ["phone"], "-milos", "factory#104"),
 p("px3a", "Pixel 3a", "Snapdragon 670", ["phone"], "-sdm670", "factory#106"),
 p("px4a", "Pixel 4a and Snapdragon 730 phones", "", ["phone"], "-sm7150", "factory#102"),
 p("l5", "Purism Librem 5", "", ["phone"], "-librem5", "factory#125"),
 p("ppp", "PinePhone Pro", "", ["phone"], "-pinephone-pro", "factory#91"),
 d("pp", "PinePhone", "Waiting on its kernel and U-Boot packages (packages#4)", ["phone"], "-pinephone", ["hooded", "harp"], "planned", "factory#90", "planned"),
 p("s625", "Snapdragon 625, 450 and 632 phones", "", ["phone"], "-msm8953", "factory#103"),
 p("s410", "Snapdragon 410 phones and tablets", "", ["phone", "tablet"], "-msm8916", "factory#97"),
 p("pad5", "Xiaomi Pad 5", "", ["tablet"], "-sm8150", "factory#99"),
 p("pad6", "Xiaomi Pad 6", "", ["tablet"], "-sm8250", "factory#100"),
 d("pt2", "PineTab2", "Generic images first, a -pinetab2 tag only if needed", ["tablet"], "", ["harbor", "hooded"], "planned", "factory#98", "planned"),
 d("tp", "HP TouchPad", "32-bit ARM, Debian line", ["tablet"], "-tenderloin", ["monk"], "planned", "factory#143", "planned", "forky"),
 d("surface", "Microsoft Surface", "Waiting on a boot test. Many models run the generic images instead", ["tablet", "desktop"], "-surface", ["harbor", "ringed"], "built", "docs/surface", "surface"),
 p("asahi", "Apple Silicon Macs", "", ["desktop"], "-asahi", "factory#89"),
 p("t2", "Intel Macs with the T2 chip", "", ["desktop"], "-t2", "factory#123"),
 p("xelite", "Snapdragon X laptops", "On the generic aarch64 images", ["desktop"], "", "factory#94"),
 p("cros", "x86_64 Chromebooks", "On the generic images", ["desktop"], "", "factory#124"),
 p("qhh", "Snapdragon gaming handhelds", "", ["handheld"], "-qcom-handheld", "factory#107"),
 p("q6a", "Radxa Dragon Q6A and QCS6490 boards", "", ["board"], "", "factory#109"),
 p("rv", "RISC-V boards", "Fedora RISC-V Omni kernel", ["board", "server"], "-omni", "factory#121"),
 d("ppc", "POWER9 and newer", "ppc64le, on the generic images", ["server", "desktop"], "", ["monk", "harbor", "ringed"], "planned", "factory#118", "planned"),
 p("z", "IBM Z and LinuxONE", "s390x, Monk only", ["server"], "", "factory#119"),
 p("pixel", "Google Tensor Pixels", "", ["phone"], "-gs101", "factory#126", "research"),
 p("idev", "iPhone, iPad and Apple TV", "On Nura's apple-idevice port", ["phone", "tablet", "tv"], "-idevice", "factory#93", "research"),
 p("switch", "Nintendo Switch", "Tegra X1 on mainline", ["handheld"], "-tegra210", "factory#115", "research"),
 p("retro", "Retro handhelds", "Rockchip and Amlogic", ["handheld"], "", "factory#113", "research"),
 d("tvbox", "Android TV boxes", "Amlogic, Rockchip, Allwinner", ["tv"], "", ["elephant"], "research", "factory#129", "planned"),
 p("xr", "XR headsets", "Harbor in flat panels through Selkie first, then an opt-in XR layer on Harbor", ["xr"], "", "factory#352", "planned"),
 p("car", "Cars, while parked", "Harbor through Selkie on Android Automotive. Nothing interactive while driving", ["car"], "", "not filed yet", "research"),
 p("jetson", "NVIDIA Jetson Orin and Thor", "", ["board"], "", "factory#128", "research"),
]

MAKER = {"watch": "Wear OS watches", "xr": "XR headsets", "car": "Android Automotive", "op6": "OnePlus", "op6t": "OnePlus", "pocof1": "Xiaomi", "deck": "Valve and x86 handhelds", "rpi": "Raspberry Pi", "razr": "Motorola", "fp5": "Fairphone", "fp4": "Fairphone", "fp6": "Fairphone", "px3a": "Google", "px4a": "Google", "pixel": "Google", "l5": "Purism", "ppp": "Pine64", "pp": "Pine64", "pt2": "Pine64", "s625": "Qualcomm families", "s410": "Qualcomm families", "qhh": "Qualcomm families", "xelite": "Qualcomm families", "q6a": "Radxa", "pad5": "Xiaomi", "pad6": "Xiaomi", "tp": "HP", "surface": "Microsoft", "asahi": "Apple", "t2": "Apple", "idev": "Apple", "cros": "Chromebooks", "rv": "RISC-V boards", "ppc": "IBM", "z": "IBM", "switch": "Nintendo", "retro": "Retro handhelds", "tvbox": "TV boxes", "jetson": "NVIDIA"}
for x in DEV:
    x["maker"] = MAKER.get(x["id"], ""); x["pseal"] = {"xr": "Harbor", "car": "Harbor"}.get(x["id"], "To be decided"); x["generic"] = x["id"] in ("x86", "arm", "debian", "droidc", "droidcdeb", "armhf")
SHORT = {"watch": "Baikal, in Selkie", "xr": "Harbor, in panels first", "car": "parked only", "op6": "6", "op6t": "6T", "pocof1": "Poco F1", "pad5": "Pad 5", "pad6": "Pad 6", "razr": "razr+ 2023", "fp5": "5 and SC7280 siblings", "fp4": "4", "fp6": "6", "px3a": "Pixel 3a", "px4a": "Pixel 4a", "pixel": "Tensor Pixels", "l5": "Librem 5", "ppp": "PinePhone Pro", "pp": "PinePhone", "pt2": "PineTab2", "s625": "Snapdragon 625 family", "s410": "Snapdragon 410 family", "qhh": "Snapdragon handhelds", "xelite": "Snapdragon X laptops", "q6a": "Dragon Q6A", "tp": "TouchPad", "surface": "Surface", "asahi": "Apple Silicon Macs", "t2": "T2 Intel Macs", "idev": "iPhone, iPad, Apple TV", "cros": "x86_64 models", "rv": "Omni kernel boards", "ppc": "POWER9 and newer", "z": "Z and LinuxONE", "switch": "Switch", "retro": "Rockchip, Amlogic", "tvbox": "Amlogic, Rockchip, Allwinner", "jetson": "Jetson Orin, Thor", "deck": "Steam Deck", "rpi": "Pi 4, Pi 5"}
GEN_SHORT = {"x86": "Any x86_64 PC", "arm": "Any aarch64 UEFI machine", "debian": "Any UEFI machine, on Debian", "droidc": "Any Android device, via Selkie", "droidcdeb": "Android, on Debian", "armhf": "32-bit ARM, generic"}
MAKERS = sorted(set(x["maker"] for x in DEV if not x["generic"]))
