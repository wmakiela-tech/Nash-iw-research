#!/usr/bin/env bash
# PREREG_152: build PYTHIA 8.318 from the PyPI sdist with x87 extended intermediates
# (-mfpmath=387 -fexcess-precision=standard) and run the 4 PREREG_150 cells.
# The measurement program (stopa_precision_150.cc) is compiled WITHOUT x87 flags (SSE), as in 150.
# Logs, binary hashes and toolchain go to <workdir>/logs152 (not to the public data dir).
# Usage: build_run_152.sh <sdist.tar.gz> <workdir> <program.cc> <out_dir>
set -euo pipefail
SDIST=$1; WORK=$2; PROG=$3; OUT=$4
P=pythia8mc-8.318.3/pythia8318
mkdir -p "$WORK/X87" "$WORK/obj_x87" "$WORK/logs152" "$OUT"
[ -d "$WORK/X87/$P" ] || tar -xzf "$SDIST" -C "$WORK/X87"
SRC="$WORK/X87/$P"
INC="$SRC/plugins/python/include"
XMLD="$SRC/share/Pythia8/xmldoc"
FLAGS="-O2 -std=c++17 -fPIC -w"
X87="-mfpmath=387 -fexcess-precision=standard"
g++ $FLAGS $X87 -DXMLDIR="\"$XMLD\"" -I"$INC" -c "$SRC/src/Pythia.cc" -o "$WORK/obj_x87/Pythia.o"
ls "$SRC/src/"*.cc | xargs -P "$(nproc)" -I{} sh -c 'f={}; o='"$WORK"'/obj_x87/$(basename ${f%.cc}).o; [ -f $o ] || g++ '"$FLAGS $X87"' -I'"$INC"' -c $f -o $o'
g++ $FLAGS -I"$INC" "$PROG" "$WORK"/obj_x87/*.o -o "$WORK/run_x87" -ldl -lpthread
for cell in "up 0 4" "up 0 5" "gluon 0 4" "gluon 0 5"; do
  set -- $cell
  "$WORK/run_x87" "$XMLD" "$1" "$2" "$3" "$OUT/x87_${1}_w${2}_e${3}.csv" | tee -a "$WORK/logs152/run_log_x87.txt"
done
sha256sum "$WORK/obj_x87/Basics.o" "$WORK/run_x87" > "$WORK/logs152/binaries_sha256.txt"
g++ --version | head -1 > "$WORK/logs152/toolchain.txt"
echo "$FLAGS $X87" >> "$WORK/logs152/toolchain.txt"
