#!/bin/bash
# pruef.sh <id>: nach "probe". Startbilder (.work/<id>/start.jpg) und Übungen in Mittel- und Endstellung (.work/<id>/moves.jpg)
cd "$(dirname "$0")/.."; o=.work/$1
read -r a < <(python3 -c "
import json
e=json.load(open('$o/tl.json'))['scenes'][1]['end'];print(*[round(k*(e-.1)/11,2) for k in range(12)])")
read -r b < <(python3 -c "
import json
r=[]
for s in json.load(open('$o/tl.json'))['scenes']:
  v=s['bild']
  if v.get('m'):t=v.get('tempo',1.7);r+=[s['start']+.3+t/4,s['start']+.3+t/2]
print(*r or [0])")
node studio/render.js $o still $a >/dev/null; ffmpeg -y -loglevel error -i $o/st/%03d.jpg -vf "scale=300:-1,tile=6x2" -frames:v 1 $o/start.jpg
rm -f $o/st/*; node studio/render.js $o still $b >/dev/null; ffmpeg -y -loglevel error -i $o/st/%03d.jpg -vf "scale=300:-1,tile=6x3" -frames:v 1 $o/moves.jpg
