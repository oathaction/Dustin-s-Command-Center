#!/bin/bash
# chapter 22's order after a change to email.mjs, then chapter 23's generator (PR-S5). Gate, lock, the fixed --out.
S=/tmp/claude-0/s/430769914178/scratchpad; D=$S/ms/o22-$1; mkdir -p $D; OUT=$S/closeout
cd /home/user/Dustin-s-Command-Center/oath-and-action-v6-brand-guide
L=$D/run.log; date -u +"start %H:%M:%S" > $L
gate() { for i in $(seq 1 600); do w=$(bash $S/browsers.sh); case "$w" in OK*) return 0;; esac; sleep 5; done; return 1; }
flock $S/build.lock python3 -I work/build/scripts/phase-4/phase4_ch22_build.py > $D/gen22a.log 2>&1; echo "gen22-a exit $?" >> $L
gate; flock $S/build.lock node work/build/app-kit/oa-app.mjs build A22 A23 A25 A26 A27 A28 A29 --out $OUT > $D/kit22.log 2>&1; echo "kit-22 exit $? $(date -u +%H:%M:%S) $(grep -c '0 fault' $D/kit22.log) lines with 0 fault(s); other fault lines: $(grep -i 'fault' $D/kit22.log | grep -vc '0 fault')" >> $L
flock $S/build.lock python3 -I work/build/scripts/phase-4/phase4_ch22_build.py > $D/gen22b.log 2>&1; echo "gen22-b exit $?" >> $L
flock $S/build.lock python3 -I work/build/scripts/phase-4/phase4_ch23_build.py > $D/gen23.log 2>&1; echo "gen23 exit $?" >> $L
date -u +"done %H:%M:%S" >> $L
