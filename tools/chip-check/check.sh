#!/bin/bash
# tools/chip-check/check.sh [--plain] <formula key> ...
#
# Does a formula of mandelbulb-raytracer.html draw the same solid on a graphics chip as it does here?
# Pictures taken here are drawn on the processor, which does the arithmetic exactly as it is written. A graphics
# chip's compiler may rearrange it (fold two divisions into one, multiply by 1 ÷ s), and where a number is tiny the
# rearranged form can be 0 ÷ 0 where the written form is a plain number. Such a path counts as having left, and the
# solid is a ghost on that chip and whole here (steps 15 and 18 to 21 of the symmetrical entry, found on 1 January
# 2027 from the user's screen). This check puts the formula's own shader text through clang and gcc with that kind
# of rearranging switched on, and compares the paths of a grid of places with the text compiled strictly: the
# Mandelbrot picture, the Basilica, the Rabbit and San Marco. A line that ends in OK had the same fate at every
# place under every compiler; one that ends in DIFFERS is a formula that a chip may draw wrongly.
#   --plain   divisions as the page wrote them before it had dv( ): shows what the check is for.
# Needs node with playwright, python3, clang++ and g++. A formula whose text uses more of the shader language than
# tr.py knows (points multiplied, dot, setMag) says BUILD FAIL and is not checked.
here=$(cd "$(dirname "$0")" && pwd); plain=""; [ "$1" = "--plain" ] && { plain="-DPLAIN"; shift; }
w=$(mktemp -d); trap 'rm -rf "$w"' EXIT
node "$here/dump.js" "$w" "$@" || exit 1
g++ -O2 -c "$here/drv.cpp" -o "$w/drv.o" || exit 1
R="-fassociative-math -freciprocal-math -fno-signed-zeros -fno-trapping-math"
fates(){ # compiler and switches, flush
  $1 -std=c++17 -c "$w/$f.cpp" -o "$w/$f.o" 2>"$w/err" || { echo "BUILD FAIL: $(grep -m1 error "$w/err" | cut -c1-90)"; return 1; }
  g++ "$w/drv.o" "$w/$f.o" -o "$w/t" -lm
  echo "$("$w/t" 0 0 0 0 36 24 $2 "$w/$f.up") $("$w/t" 1 -1 0 0 36 24 $2 "$w/$f.up") $("$w/t" 1 -0.1226 0.7449 0 36 24 $2 "$w/$f.up") $("$w/t" 1 -0.75 0 0 36 24 $2 "$w/$f.up")"
}
echo "stay/broke/hash for: Mandelbrot  Basilica  Rabbit  San Marco"
for f in "$@"; do
  python3 "$here/tr.py" "$w/$f.glsl" || { echo "$f: not translated"; continue; }
  strict=$(fates "clang++ -O2" 0) || { echo "$f: $strict"; continue; }
  verdict=OK; worst=""
  for c in "clang++ -O2 $R $plain" "g++ -O2 $R $plain" "clang++ -O2 -ffast-math $plain" "g++ -O2 -ffast-math $plain"; do
    got=$(fates "$c" 1); [ "$got" = "$strict" ] || { verdict=DIFFERS; worst="  [$c]  $got"; }
  done
  echo "$f: $strict  $verdict$worst"
done
