"""Usage: sheets.py OUTDIR "SESS LVL PAPER TZ Q;..."  -> labelled contact sheets"""
import json,sys
S='/tmp/claude-0/-home-user-MATHS/c74cec73-a361-5bf9-b107-03993ef57cb9/scratchpad'
sys.path.insert(0,S+'/scripts'); import crop
from PIL import Image, ImageDraw
P=json.load(open(S+'/questions.json'))
out_dir=sys.argv[1]; want=[w.split() for w in sys.argv[2].split(';') if w.strip()]
maxh=int(sys.argv[3]) if len(sys.argv)>3 else 2300
ims=[]
for s,l,pp,tz,qn in want:
    p=[p for p in P if p['session']==s and p['level']==l and p['paper']==pp and p['tz']==tz][0]
    q=[x for x in p['questions'] if x['q']==int(qn)][0]
    ims.append((' '.join([s,l,pp,tz,qn]),crop.question_image(p['file'],q,dpi=110)))
sheets=[];cur=[];h=0
for w,im in ims:
    if h+im.height>maxh and cur: sheets.append(cur);cur=[];h=0
    cur.append((w,im)); h+=im.height+30
sheets.append(cur)
for i,sh in enumerate(sheets):
    H=sum(im.height+30 for _,im in sh); W=max(im.width for _,im in sh)
    out=Image.new('RGB',(W,H),'white'); dr=ImageDraw.Draw(out); y=0
    for w,im in sh:
        dr.rectangle([0,y,W,y+24],fill=(255,220,220)); dr.text((5,y+5),w,fill=(0,0,0)); y+=26
        out.paste(im,(0,y)); y+=im.height+4
    out.save(f'{out_dir}/sheet{i:02d}.png'); print(i,out.size,[w for w,_ in sh])
