import json,sys
S='/tmp/claude-0/-home-user-MATHS/c74cec73-a361-5bf9-b107-03993ef57cb9/scratchpad'
sys.path.insert(0,S+'/scripts'); import crop
from PIL import Image, ImageDraw
name,out_dir,nums=sys.argv[1],sys.argv[2],[int(x) for x in sys.argv[3].split(',')]
maxh=int(sys.argv[4]) if len(sys.argv)>4 else 2400
qs={q['q']:q for q in json.load(open(f'{S}/rv_{name}.json'))}
ims=[(f"{name} Q{n} {qs[n]['diff']} {qs[n]['calc']} [{qs[n]['marks']}]",crop.rv_question_image(qs[n],0.55)) for n in nums]
sheets=[];cur=[];h=0
for w,im in ims:
    if h+im.height>maxh and cur: sheets.append(cur);cur=[];h=0
    cur.append((w,im)); h+=im.height+30
sheets.append(cur)
import os; os.makedirs(out_dir,exist_ok=True)
for i,sh in enumerate(sheets):
    H=sum(im.height+30 for _,im in sh); W=max(im.width for _,im in sh)
    o=Image.new('RGB',(W,H),'white'); dr=ImageDraw.Draw(o); y=0
    for w,im in sh:
        dr.rectangle([0,y,W,y+24],fill=(200,230,255)); dr.text((5,y+5),w,fill=(0,0,0)); y+=26
        o.paste(im,(0,y)); y+=im.height+4
    o.save(f'{out_dir}/sheet{i:02d}.png'); print(i,o.size,[w.split()[1] for w,_ in sh])
