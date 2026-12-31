#!/bin/bash
# tools/fetch_clips.sh <slug> NN=file.mp4 ...   adds finished clips (CDN file names) to films/<slug>/clips.json, fetches them, makes /tmp/ckclips/sheet.jpg of the new ones
set -e; S=$1; shift; cd "$(dirname "$0")/.."; git pull -q origin main
python3 - "$S" "$@" <<'PY'
import json,sys,os
p=f"films/{sys.argv[1]}/clips.json"; d=json.load(open(p)) if os.path.exists(p) else {}
for a in sys.argv[2:]:
    k,f=a.split("="); d[k]=f"https://taaft-videogen.b-cdn.net/m/{f[0]}/{f[1]}/{f}"
json.dump(d,open(p,"w"),indent=1,sort_keys=True)
PY
git add -A; git -c user.name=Saurabh -c user.email=jami85in@users.noreply.github.com commit -qm "$S clips"; git push -q origin main
B=film-clips-$S; O=$(git rev-parse -q --verify origin/$B || echo none)
gh api -X POST repos/jami85in/chhoti-kahani-media/actions/workflows/film-clips.yml/dispatches -f ref=main -f "inputs[slug]=$S"
for i in $(seq 1 30); do sleep 7; git fetch -q origin +$B:refs/remotes/origin/$B 2>/dev/null || true; [ "$(git rev-parse -q --verify origin/$B || echo none)" != "$O" ] && break; done
mkdir -p /home/claude/films/$S/clips; git archive origin/$B | tar -x -C /home/claude/films/$S/clips
mkdir -p /tmp/ckclips; rm -f /tmp/ckclips/sh_*.jpg; for a in "$@"; do k=${a%%=*}; ffmpeg -v error -y -i /home/claude/films/$S/clips/$k.mp4 -vf "fps=1,scale=320:-1,tile=8x1" -frames:v 1 /tmp/ckclips/sh_$k.jpg; done
python3 -c "
import glob;from PIL import Image
f=[Image.open(x) for x in sorted(glob.glob('/tmp/ckclips/sh_*.jpg'))];o=Image.new('RGB',(f[0].width,sum(i.height for i in f)));y=0
for i in f: o.paste(i,(0,y));y+=i.height
o.save('/tmp/ckclips/sheet.jpg')"; ls /home/claude/films/$S/clips | tr '\n' ' '
