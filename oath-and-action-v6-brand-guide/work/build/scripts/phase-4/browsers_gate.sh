#!/bin/bash
# Copied to the repository at chat 14b's close (work/build/scripts/phase-4/browsers_gate.sh); copy it into a chat's scratch and point the briefs there.
# Chat 14b's browser gate. Always exits 0: read the words, never the status.
# Says WAIT at two browsers open, under 4 GB of free memory, or at load 4 or more.
b=$(ps -eo args | grep -E "(chrome|chromium|headless)" | grep -E -- "--remote-debugging-(pipe|port)" | grep -v -E -- "--type=|grep" | wc -l)
free_gb=$(awk '/MemAvailable/ {printf "%.1f", $2/1048576}' /proc/meminfo)
load=$(awk '{print $1}' /proc/loadavg)
if [ "$b" -ge 2 ]; then echo "WAIT: $b browsers open (free ${free_gb} GB, load $load)";
elif awk "BEGIN{exit !($free_gb < 4)}"; then echo "WAIT: ${free_gb} GB free (browsers $b, load $load)";
elif awk "BEGIN{exit !($load >= 4)}"; then echo "WAIT: load $load (browsers $b, free ${free_gb} GB)";
else echo "OK to open one ($b open, free ${free_gb} GB, load $load)"; fi
exit 0
