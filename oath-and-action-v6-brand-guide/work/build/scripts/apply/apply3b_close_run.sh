#!/bin/bash
# Stage closing run by the main session: every chapter's order, each press PDF alone, then the checks.
# usage: run.sh <label dir under scratch>   (logs and results go there)
S=/tmp/claude-0/s/CHANGE-ME/scratchpad   # set this to the chat's own scratch folder first
D=$S/$1; OUT=$S/closeout; mkdir -p $D/log $D/tmp $OUT   # one fixed --out for every closing run: a press PDF's identifiers follow the working folder (A2-EW-8)
P=/home/user/Dustin-s-Command-Center/oath-and-action-v6-brand-guide
cd $P
export TMPDIR=$D/tmp
L=$D/log/run.log
gate() { for i in $(seq 1 600); do w=$(bash $S/browsers.sh); case "$w" in OK*) return 0;; esac; sleep 3; done; echo "gate never opened: $w" >> $L; return 1; }
gen() { flock $S/build.lock python3 -I work/build/scripts/phase-4/phase4_ch$1_build.py > $D/log/gen$1-$2.log 2>&1; echo "gen$1-$2 exit $? $(date -u +%H:%M:%S)" >> $L; }
kit() { n=$1; shift; gate || return 9; flock $S/build.lock node work/build/app-kit/oa-app.mjs build "$@" --out $OUT > $D/log/kit-$n.log 2>&1; echo "kit-$n ($*) exit $? $(date -u +%H:%M:%S) $(grep -i -E 'fault|atlas test' $D/log/kit-$n.log | tail -2 | tr '\n' ' ' | cut -c1-240)" >> $L; }
hashes() { (cd work/build && find exports app-kit/plates -type f | sort | xargs sha256sum) > $D/hash-$1.txt; }
date -u +"start %H:%M:%S" > $L
hashes before
gen 16 a; kit 16 A21; gen 16 b
gen 20 a; kit 20 A04 A05 A06 A07 A08 A09 A10 A50; gen 20 b
gen 21 a; kit 21 A11 A12 A13 A14 A15 A16 A17 A18 A19 A20; gen 21 b
gen 22 a; kit 22 A22 A23 A25 A26 A27 A28 A29; gen 22 b
gen 23 a
rm -rf $TMPDIR/oa-chart-s95 $TMPDIR/oa-chart-s95-placed; mkdir -p $TMPDIR/oa-chart-s95-placed
flock $S/build.lock python3 -I work/build/scripts/apply/apply2_dv_s95_placed.py work/build/chart-kit/specs/s95.json $TMPDIR/oa-chart-s95-placed/s95.json > $D/log/s95-placed.log 2>&1; echo "s95 placed exit $?" >> $L
gate; flock $S/build.lock node work/build/chart-kit/oa-chart.mjs build $TMPDIR/oa-chart-s95-placed/s95.json --grounds newsprint --no-sweep --out $TMPDIR/oa-chart-s95 > $D/log/s95-chart.log 2>&1; echo "s95 chart exit $? $(date -u +%H:%M:%S)" >> $L
kit 23a A30 A31 A32 A33 A34 A35 A36 A37; kit 23b A38 A39 A40 A41 A43; gen 23 b
gen 24 a; kit 24a A44; kit 24b A03; gen 24 b
gen 25 a; for a in A45 A46 A47 A48 A49; do kit 25-$a $a; done
# the two studio samples of chat 10 (A01, A02): no chapter's order builds them. Built into OUT as Engineer K built them, then moved out, since export_checks reads OUT and the sample page fails its Newsprint share there, as it did at the start
kit samples-A01 A01; kit samples-A02 A02
mkdir -p $D/closeout-samples; rm -rf $D/closeout-samples/a01 $D/closeout-samples/a02; mv $OUT/a01 $OUT/a02 $D/closeout-samples/ 2>> $L
flock $S/build.lock python3 -I work/build/app-kit/color/preflight_summary.py --write > $D/log/preflight.log 2>&1; echo "preflight exit $?" >> $L
gen 25 b
gen 22 c; gen 23 c; gen 20 c; gen 24 c; gen 25 c
hashes after
flock $S/build.lock python3 -I work/build/scripts/phase-2/guide_build.py --strict --quiet --out $D/guide.html > $D/log/build.log 2>&1; echo "strict build exit $? $(date -u +%H:%M:%S)" >> $L
python3 -c "import json;r=json.load(open('$D/guide-Build-Report.json'));print('page',r['bytes'],'warnings',r['warnings'] if isinstance(r['warnings'],int) else len(r['warnings']),'rules',r['rules'],'specimens',r['specimens_placed'])" >> $L 2>&1
python3 -I work/build/app-kit/tools/export_checks.py $OUT work/build/exports/phase-4 --json $D/export-checks.json > $D/log/export-checks.log 2>&1; echo "export_checks exit $? $(tail -1 $D/log/export-checks.log | cut -c1-200)" >> $L
python3 -I work/build/app-kit/check-dimensions.py > $D/log/check-dimensions.log 2>&1; echo "check-dimensions exit $? $(tail -1 $D/log/check-dimensions.log | cut -c1-200)" >> $L
node work/build/scripts/apply/apply3_dv_tracker_names.mjs > $D/log/tracker.log 2>&1; echo "tracker guard exit $? $(tail -1 $D/log/tracker.log | cut -c1-160)" >> $L
for f in work/build/exports/phase-4/*Reading*.pdf work/build/exports/phase-4/*Briefing.pdf work/build/exports/phase-4/*LinkedIn-Document*.pdf; do r=$(/opt/verapdf/verapdf -f ua1 "$f" 2>/dev/null | grep -o 'isCompliant="[a-z]*"' | head -1); echo "verapdf $(basename $f) $r" >> $L; done
python3 -I work/build/scripts/apply/apply_export_compare.py $S/start/oath-and-action-v6-brand-guide/work/build/exports --json $D/compare-start.json > $D/log/compare-start.log 2>&1; echo "compare vs start: $(tail -1 $D/log/compare-start.log)" >> $L
gate; (cd work/build && node ../build/scripts/phase-4/closing_checks.cjs --guide $D/guide.html --out $D/closing-checks.json > $D/log/closing-checks.log 2>&1; echo "closing_checks exit $? $(tail -2 $D/log/closing-checks.log | tr '\n' ' ' | cut -c1-300)" >> $L)
date -u +"done %H:%M:%S" >> $L
