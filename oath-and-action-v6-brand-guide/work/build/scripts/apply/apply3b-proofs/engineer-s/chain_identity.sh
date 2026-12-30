#!/bin/bash
# Engineer S: the identity chain inside one lock. usage: flock <lock> bash chain_identity.sh TAG
# Hashes before, copies of D4-222's five, the run, hashes after, what moved. Putting files back is done by hand after reading the list.
set -e
P=/home/user/Dustin-s-Command-Center/oath-and-action-v6-brand-guide
E=/tmp/claude-0/s/430769914178/scratchpad/a3b/ES
T=$1
cd $P
mkdir -p $E/keep-$T
python3 -I $E/hashes.py snap $T-before
for f in s-04-1-correct s-09-3-correct s-09-3-failure s-17-hinge-failure; do cp work/build/guide/specimens/$f.html $E/keep-$T/; done
cp work/boards/phase-2/stage-a/proofs/20261110_Letterhead-Proof.html $E/keep-$T/
python3 -I work/build/scripts/phase-2/stage_a_identity_build.py --preview $E/preview-$T 2>&1 | tail -30
python3 -I $E/hashes.py snap $T-after
python3 -I $E/hashes.py diff $T-before $T-after
