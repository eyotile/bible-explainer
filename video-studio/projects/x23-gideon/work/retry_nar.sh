#!/bin/bash
# free retry loop for Gemini narrator (failed tasks cost 0 credits)
cd /home/user/bible-explainer; P=video-studio/projects/x23-gideon
for i in $(seq 1 12); do
  for n in n1 n2 n3 n4; do
    [ -f $P/assets/gen/vo_$n.wav ] && continue
    python3 tools/kie.py $P vo_$n google/gemini-3-8-flash-tts $P/work/kie/vo_$n.json --ext wav >> $P/work/job_vo_$n.log 2>&1 &
  done; wait
  ls $P/assets/gen/vo_n{1,2,3,4}.wav >/dev/null 2>&1 && exit 0
  sleep 120
done
