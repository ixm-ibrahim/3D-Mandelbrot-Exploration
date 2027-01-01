#!/bin/bash
# tools/period-map/map.sh <formula key> <out dir> [rounds, default 400]
#
# Maps of a formula's Mandelbrot solid, drawn on the processor in about a minute: which cycle the run of 0 settles
# on at every place of a cut (colours: the head of pm.cpp). Four pictures go to the out dir, as PPM:
#   <key>-round.ppm    unrolled at the bulb of period 3 (x = -0.1226): across, the angle round the x axis from the
#                      flat page (left) to the diagonal (right); up, the distance from the x axis, 0.5 to 0.9.
#                      The heart is the blue below, a bulb of period 3 stands at either end. Pink between the two
#                      ends is a band that joins them round the heart.
#   <key>-page0.ppm, -page45.ppm, -page90.ppm
#                      the half plane through the x axis on the flat page, on the diagonal and on the upright page.
# Made on 1 January 2027, when step 23 drew a band round the heart that no whole view of step 22 had prepared for.
# Needs node with playwright, python3, clang++ and g++ (as tools/chip-check does, whose dump.js and tr.py it uses).
here=$(cd "$(dirname "$0")" && pwd); chip="$here/../chip-check"; f=$1; out=$2; it=${3:-400}
[ -n "$f" ] && [ -n "$out" ] || { echo "usage: map.sh <formula key> <out dir> [rounds]"; exit 1; }
mkdir -p "$out"; w=$(mktemp -d); trap 'rm -rf "$w"' EXIT
node "$chip/dump.js" "$w" "$f" || exit 1
python3 "$chip/tr.py" "$w/$f.glsl" || { echo "$f: not translated"; exit 1; }
clang++ -O2 -std=c++17 -c "$w/$f.cpp" -o "$w/f.o" && g++ -O2 "$here/pm.cpp" "$w/f.o" -o "$w/pm" -lm || exit 1
"$w/pm" "$it" "$w/$f.up" round -0.1226 0.5 0.9 0 45 360 200 "$out/$f-round.ppm" &
for t in 0 45 90; do "$w/pm" "$it" "$w/$f.up" page $t -2.1 0.6 1.2 540 240 "$out/$f-page$t.ppm" & done
wait; echo "$f: $out/$f-round.ppm and $out/$f-page0.ppm, -page45.ppm, -page90.ppm"
