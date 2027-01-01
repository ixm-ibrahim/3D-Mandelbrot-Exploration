#!/bin/bash
# tools/bulb-measure/measure.sh <formula key> [rounds, default 300]
#
# Is a bulb of the Mandelbrot solid a ball? For four bulbs of the heart (period 3, period 4, and the two of period
# 5) and three tilts about the x axis (0: the flat page, 45: the diagonal, 90: the upright page) it prints the bulb's
# half widths through its centre: along the x axis (both ways), outward from the heart, and round the heart (both
# ways). A ball has the same number five times; the flat bulb of period 3 has 0.094. "in=0" means no bulb stands
# there. Found with it on 1 January 2027: from step 7 to step 21 every bulb was 1.5 to 2.2 times as long round the
# heart as along the x axis.
# Needs node with playwright, python3, clang++ and g++ (as tools/chip-check does, whose dump.js and tr.py it uses).
here=$(cd "$(dirname "$0")" && pwd); chip="$here/../chip-check"; f=$1; it=${2:-300}
[ -n "$f" ] || { echo "usage: measure.sh <formula key> [rounds]"; exit 1; }
w=$(mktemp -d); trap 'rm -rf "$w"' EXIT
node "$chip/dump.js" "$w" "$f" || exit 1
python3 "$chip/tr.py" "$w/$f.glsl" || { echo "$f: not translated"; exit 1; }
clang++ -O2 -std=c++17 -c "$w/$f.cpp" -o "$w/f.o" && g++ -O2 "$here/meas.cpp" "$w/f.o" -o "$w/m" -lm || exit 1
echo "$f, $it rounds: ax = along the x axis, rad = outward, az = round the heart"
while read -r name cx cy; do
  for t in 0 45 90; do echo "  $name tilt=$t: $("$w/m" "$it" "$w/$f.up" ext "$cx" "$cy" "$t")"; done
done <<'BULBS'
period-3 -0.122561 0.744862
period-4 0.282271 0.530061
period-5(2/5) -0.504340 0.562766
period-5(1/5) 0.379514 0.334932
BULBS
