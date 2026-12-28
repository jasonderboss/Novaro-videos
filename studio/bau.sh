#!/bin/bash
# bau.sh <id> probe  -> Ton + Kontaktbogen (.work/<id>/bogen.jpg) + Hörprobe als Text
# bau.sh <id> video  -> fertiges Video videos/<id>.mp4
set -e
cd "$(dirname "$0")/.."; W=${NOVARO_WORK:-/tmp/nv}; id=$1; o=.work/$id; PY=$W/venv/bin/python
if [ "$2" = probe ]; then
  rm -rf "$o"
  $PY studio/ton.py studio/skripte/$id.json $o; node studio/render.js $o still
  n=$(ls $o/st|wc -l); ffmpeg -y -loglevel error -i $o/st/%03d.jpg -vf "scale=300:-1,tile=6x$(((n+5)/6))" -frames:v 1 $o/bogen.jpg
  $PY studio/hoeren.py $o
else
  node studio/render.js $o video
  for k in 0 1 2 3; do echo "file seg$k.mp4"; done > $o/l.txt
  ffmpeg -y -loglevel error -f concat -safe 0 -i $o/l.txt -i $o/vo.wav -i $o/mu.wav -filter_complex "[1]aresample=44100,asplit[v][k];[2]volume=.42[m];[m][k]sidechaincompress=threshold=.03:ratio=5:attack=15:release=250[d];[v][d]amix=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=44100[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k -movflags +faststart -shortest videos/$id.mp4
  ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height -of compact videos/$id.mp4; rm -f $o/seg*.mp4
fi
