#!/bin/bash
# concat per-role ElevenLabs lines (0.8 s gaps), tempo, loudnorm -> assets/vo_<who>.wav
set -e
role() { who=$1; tempo=$2; shift 2; inp=(); fc=""; i=0
  for n in "$@"; do inp+=(-i assets/gen/el_$n.mp3); fc+="[$i]aresample=48000,aformat=channel_layouts=mono,apad=pad_dur=0.8[a$i];"; i=$((i+1)); done
  cat=""; for ((k=0;k<i;k++)); do cat+="[a$k]"; done
  ffmpeg -v error -y "${inp[@]}" -filter_complex "${fc}${cat}concat=n=$i:v=0:a=1,atempo=$tempo,loudnorm=I=-18:TP=-2:LRA=11[o]" -map "[o]" -ar 48000 -ac 1 assets/vo_$who.wav
  echo "$who $(ffprobe -v error -show_entries format=duration -of csv=p=0 assets/vo_$who.wav)"; }
role kai 1.0 k1 k2 k3 k4 k5
role jesus 1.04 j1 j2 j3a j3b j4a j4b j5
role narr 1.0 n1 n2
