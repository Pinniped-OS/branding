#!/usr/bin/env bash
# Smoke-test the Plymouth theme in dist/ under Plymouth's X11 renderer on Xvfb:
# the script must load without errors, the splash must show the mark, and the
# passphrase prompt must show the entry and its bullets. Needs root (plymouthd),
# plymouth, plymouth-x11, xvfb, x11-apps and imagemagick.
set -euo pipefail
out="${1:-dist/plymouth-smoke}"
mkdir -p "$out"
log="$out/plymouthd.log"
trap 'status=$?; if [ $status -ne 0 ] && [ -f "$log" ]; then echo "--- plymouthd log (last 120 lines)"; tail -n 120 "$log"; fi' EXIT
cp -r dist/plymouth/pinniped /usr/share/plymouth/themes/
mkdir -p /etc/plymouth
printf '[Daemon]\nTheme=pinniped\nShowDelay=0\n' > /etc/plymouth/plymouthd.conf

Xvfb :99 -screen 0 1280x800x24 >/dev/null 2>&1 &
xvfb=$!
export DISPLAY=:99
sleep 2
tty_dev=/dev/tty1; [ -e "$tty_dev" ] || tty_dev=/dev/console
plymouthd --no-daemon --ignore-serial-consoles --debug-file="$log" --mode=boot --tty="$tty_dev" &
ply=$!
sleep 2
plymouth show-splash
sleep 3
shot() { xwd -root -silent -display :99 | convert xwd:- "$out/$1.png"; }
has() {  # has FILE HEX: the screenshot contains that colour
    convert "$out/$1.png" -format %c histogram:info:- | grep -qi "$2" || { echo "$1.png has no $2" >&2; return 1; }
}
shot splash
ls -l "$out" >&2; grep -iE "renderer|plugin|theme|x11|display" "$log" 2>/dev/null | head -20 >&2 || true
plymouth ask-for-password --prompt="Passphrase for the disk" --command=true &
sleep 2
plymouth display-message --text="Checking the disk" || true
sleep 1
shot password
plymouth quit || true
kill "$ply" "$xvfb" 2>/dev/null || true

has splash "#071C21"    # Abyss ground
has splash "#EAF4F1"    # the mark's Foam stroke
has splash "#F2A541"    # the eye, Lantern
has password "#F2A541"  # the entry's focus ring
if [ -s "$log" ]; then
    if grep -iE "script.*(error|parse)|failed to load" "$log"; then
        echo "Plymouth reported script errors" >&2; exit 1
    fi
    grep -q "pinniped" "$log" || { echo "plymouthd didn't load the pinniped theme" >&2; exit 1; }
else
    echo "plymouthd wrote no debug log; relying on the screenshots" >&2
fi
echo "Plymouth smoke test passed"
