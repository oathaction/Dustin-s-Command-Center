#!/bin/bash
# C1's measure and proof (DR-331, Phase 4 board 1 item 3), kept in the repository (chat 12b's scratch died with its chat).
#
#   bash work/build/scripts/phase-4/weight/run.sh [--proof] [--label NAME] [--out DIR] [--lock FILE] [--gate SCRIPT]
#
# 1. Copies the project folder, at one moment, to OUT/LABEL/tree, so other owners' edits cannot reach one page and not the other.
# 2. Builds the copy twice with the strict build, C1 off (--no-c1) and on, to OUT/LABEL/off/ and OUT/LABEL/on/ (under the lock
#    file, if one is given), and prints the measure (measure.py): the page, each chapter and part, the projection, the forecast.
# 3. With --proof: 3b's decoded pixels (png_proof.py); 3d's document identity in Chromium with scripts off, the page with C1 off
#    beside the same page with 3d alone (domeq.cjs); and every plate 3a or 3c touches captured both ways at 1440 and 390 px in
#    tiles of the viewport, one tab at a time, then compared (proof.cjs, compare.py). Before each browser it reads the gate
#    script, if one is given, and waits for its words "OK to open one".
# Writes OUT/LABEL/results.md. OUT defaults to $TMPDIR/c1-weight.
set -uo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
PROJ=$(cd "$HERE/../../../../.." && pwd)
PROOF=0; LABEL=run; OUT=${TMPDIR:-/tmp}/c1-weight; LOCK=""; GATE=""
while [ $# -gt 0 ]; do
  case "$1" in
    --proof) PROOF=1 ;;
    --label) LABEL=$2; shift ;;
    --out) OUT=$2; shift ;;
    --lock) LOCK=$2; shift ;;
    --gate) GATE=$2; shift ;;
    *) echo "unknown argument $1"; exit 2 ;;
  esac
  shift
done
D="$OUT/$LABEL"
mkdir -p "$D"
R="$D/results.md"
say() { echo "$*" | tee -a "$R"; }
locked() { if [ -n "$LOCK" ]; then flock "$LOCK" "$@"; else "$@"; fi; }
gate() {
  [ -z "$GATE" ] && return 0
  for i in $(seq 1 120); do
    w=$(bash "$GATE")
    case "$w" in "OK to open one"*) say "- gate: $w"; return 0 ;; esac
    echo "gate: $w"; sleep 30
  done
  say "- gate: no browser opened in an hour of waiting"; return 1
}

: > "$R"
say "# C1 measure and proof, $LABEL"
say ""
say "- copy of the project folder taken $(date -u +%H:%M:%S) UTC"
rm -rf "$D/tree"
cp -a "$PROJ" "$D/tree"
say "- copied by $(date -u +%H:%M:%S) UTC to $D/tree"
B="$D/tree/work/build/scripts/phase-2/guide_build.py"
mkdir -p "$D/off" "$D/on"
for mode in off on; do
  flag=""; [ "$mode" = off ] && flag="--no-c1"
  t0=$(date -u +%H:%M:%S)
  locked python3 -I "$B" --strict $flag --out "$D/$mode/guide.html" > "$D/$mode/build.log" 2>&1
  code=$?
  say "- build, C1 $mode: exit $code, $(grep -c '  warning' "$D/$mode/build.log") warning line(s), $t0 to $(date -u +%H:%M:%S) UTC; $(head -1 "$D/$mode/build.log" | sed 's/^wrote [^ ]* //')"
done
say ""
python3 -I "$HERE/measure.py" "$D/off/guide-Build-Report.json" "$D/on/guide-Build-Report.json" | tee -a "$R"
[ "$PROOF" = 1 ] || exit 0

say "## Proof"
say ""
python3 -I "$HERE/png_proof.py" "$D/off/guide.html" "$D/on/guide.html" > "$D/png-proof.txt" 2>&1
say "- 3b, decoded pixels: exit $?; $(tail -1 "$D/png-proof.txt")"
python3 -I -c "
import sys; sys.path.insert(0, '$HERE')
from pathlib import Path
import c1
p = Path('$D/off/guide.html').read_text(encoding='utf-8')
Path('$D/off/guide-3d.html').write_text(c1.step_3d(p)[0], encoding='utf-8')
"
python3 -I -c "
import json
r = json.load(open('$D/on/guide-Build-Report.json'))['weight']['c1']
ids = sorted(set(r['3a']['touched']) | set(r['3c']['plates']))
json.dump(ids, open('$D/ids.json', 'w'))
print(len(ids))
" > "$D/ids.count"
cd "$PROJ/work/build" || exit 2
gate || exit 3
t0=$(date -u +%H:%M:%S)
node "$HERE/domeq.cjs" "$D/off/guide.html" "$D/off/guide-3d.html" "$D/domeq.json" > "$D/domeq.txt" 2>&1
code=$?
say "- 3d, the same document in Chromium with scripts off (C1 off beside C1 off with 3d alone): exit $code, $t0 to $(date -u +%H:%M:%S) UTC; $(python3 -c "import json; r=json.load(open('$D/domeq.json')); print('same' if r['same'] else 'DIFFERENT', [(v['characters'], v['sha256'][:16]) for v in r['pages'].values()])" 2>/dev/null)"
gate || exit 3
t0=$(date -u +%H:%M:%S)
node "$HERE/proof.cjs" "$D/off/guide.html" "$D/on/guide.html" "$D/ids.json" "$D/proof" > "$D/proof.txt" 2>&1
say "- captures: exit $?, $(cat "$D/ids.count") plates, $t0 to $(date -u +%H:%M:%S) UTC"
sed 's/^/  - /' "$D/proof.txt" | tee -a "$R"
python3 -I "$HERE/compare.py" "$D/proof" --json "$D/compare.json" > "$D/compare.txt" 2>&1
say "- compare: exit $?"
sed 's/^/  - /' "$D/compare.txt" | tee -a "$R"
