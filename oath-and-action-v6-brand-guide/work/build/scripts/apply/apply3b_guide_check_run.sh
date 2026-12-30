#!/bin/bash
# guide_check_run.sh <label> [--quick]: the guide check on the clean copy's page, --no-captures, log beside it.
S=/tmp/claude-0/s/430769914178/scratchpad; D=$S/$1; shift
cd $D/oath-and-action-v6-brand-guide/work/build && date -u +"start %H:%M:%S" > $D/check.log && node scripts/phase-2/guide_check.js $D/out/guide.html "$@" --no-captures >> $D/check.log 2>&1; echo "exit $? $(date -u +%H:%M:%S)" >> $D/check.log
