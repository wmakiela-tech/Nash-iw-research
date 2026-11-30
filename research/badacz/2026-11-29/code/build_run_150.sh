#!/usr/bin/env bash
# PREREG_150: build PYTHIA 8.318 (BASE and PATCH_B) from the PyPI sdist and run 4 cells x 2 variants.
# Usage: build_run_150.sh <sdist.tar.gz> <workdir> <code_dir> <out_dir>
set -euo pipefail
SDIST=$1; WORK=$2; CODE=$3; OUT=$4
mkdir -p "$WORK" "$OUT"
for V in BASE PATCH_B; do
  if [ ! -d "$WORK/$V" ]; then
    mkdir -p "$WORK/$V" && tar -xzf "$SDIST" -C "$WORK/$V"
  fi
done
P=pythia8mc-8.318.3/pythia8318
python3 "$CODE/patch_basics_150.py" "$WORK/PATCH_B/$P/src/Basics.cc"
INC="$WORK/BASE/$P/plugins/python/include"
XMLD="$WORK/BASE/$P/share/Pythia8/xmldoc"
FLAGS="-O2 -std=c++17 -fPIC -w"
# BASE: compile all sources once
mkdir -p "$WORK/obj_base"
g++ $FLAGS -DXMLDIR="\"$XMLD\"" -I"$INC" -c "$WORK/BASE/$P/src/Pythia.cc" -o "$WORK/obj_base/Pythia.o"
ls "$WORK/BASE/$P/src/"*.cc | xargs -P "$(nproc)" -I{} sh -c 'f={}; o='"$WORK"'/obj_base/$(basename ${f%.cc}).o; [ -f $o ] || g++ '"$FLAGS"' -I'"$INC"' -c $f -o $o'
# PATCH_B: same objects except Basics.o
mkdir -p "$WORK/obj_patch"
for o in "$WORK"/obj_base/*.o; do [ "$(basename $o)" = Basics.o ] || ln -sf "$o" "$WORK/obj_patch/$(basename $o)"; done
g++ $FLAGS -I"$INC" -c "$WORK/PATCH_B/$P/src/Basics.cc" -o "$WORK/obj_patch/Basics.o"
for V in base patch; do
  g++ $FLAGS -I"$INC" "$CODE/stopa_precision_150.cc" "$WORK"/obj_$V/*.o -o "$WORK/run_$V" -ldl -lpthread
done
XML="$WORK/BASE/$P/share/Pythia8/xmldoc"
for cell in "up 0 4" "up 0 5" "gluon 0 4" "gluon 0 5"; do
  set -- $cell
  for V in base patch; do
    "$WORK/run_$V" "$XML" "$1" "$2" "$3" "$OUT/${V}_${1}_w${2}_e${3}.csv" | tee -a "$OUT/run_log_${V}.txt"
  done
done
sha256sum "$WORK/obj_base/Basics.o" "$WORK/obj_patch/Basics.o" "$WORK/run_base" "$WORK/run_patch" > "$OUT/binaries_sha256.txt"
g++ --version | head -1 > "$OUT/toolchain.txt"
