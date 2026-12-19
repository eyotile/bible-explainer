#!/bin/bash
# free retry loop: Gemini fails cost 0 credits; stop at success or after ~30 min
cd /home/user/bible-explainer; P=video-studio/projects/x23-gideon
for i in $(seq 1 10); do
  for w in gideon angel; do
    [ -f $P/assets/gen/vo_$w.wav ] && continue
    python3 tools/kie.py $P vo_$w google/gemini-3-8-flash-tts $P/work/kie/vo_$w.json --ext wav >> $P/work/job_vo_$w.log 2>&1
  done
  [ -f $P/assets/gen/vo_gideon.wav ] && [ -f $P/assets/gen/vo_angel.wav ] && exit 0
  sleep 170
done
