#!/bin/bash
# Probe Gemini TTS every 4 min (failed jobs are free); on success run the remaining voice jobs.
cd /home/user/bible-explainer
P=/home/user/bible-explainer/video-studio/projects/x32-zacchaeus
for i in $(seq 1 11); do
  python3 tools/kie.py $P vo_crowd google/gemini-3-8-flash-tts $P/work/kie/vo_crowd.json --ext wav > $P/work/logs/vo_crowd.log 2>&1
  if grep -q '"success"' $P/work/logs/vo_crowd.log; then
    for w in narr1 narr2 narr3 jesus zac; do python3 tools/kie.py $P vo_$w google/gemini-3-8-flash-tts $P/work/kie/vo_$w.json --ext wav > $P/work/logs/vo_$w.log 2>&1 & sleep 2; done; wait
    echo DONE; exit 0
  fi
  echo "probe $i failed $(date -u +%H:%M)"; sleep 240
done
echo GAVEUP
