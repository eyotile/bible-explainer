#!/bin/bash
# retry one Gemini job until it succeeds (failures are free); usage: tts_retry.sh name
P=/home/user/bible-explainer/video-studio/projects/x36-bartimaeus; n=$1
cd /home/user/bible-explainer
for i in $(seq 1 12); do
  python3 tools/kie.py $P $n google/gemini-3-8-flash-tts $P/work/kie/$n.json --ext wav >> $P/work/job_$n.log 2>&1
  if tail -1 $P/work/job_$n.log | grep -q '"success"'; then
    d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $P/assets/gen/$n.wav); echo "$n ok $d"
    awk -v d="$d" 'BEGIN{exit !(d<1.0)}' && { echo "$n too short, redo"; continue; }
    exit 0; fi
  sleep $((40 + RANDOM % 40))
done; echo "$n GAVE UP"
