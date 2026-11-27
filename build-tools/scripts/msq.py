"""Usage: msq.py DEST [maxh] -> sheets in todo/DEST/ of questions in DEST still lacking a markscheme."""
import sys, os, json, glob, shutil, warnings
warnings.filterwarnings('ignore')
S = '/tmp/claude-0/-home-user-MATHS/c74cec73-a361-5bf9-b107-03993ef57cb9/scratchpad'
sys.path.insert(0, S + '/scripts')
import build, crop
from PIL import Image, ImageDraw
dest = sys.argv[1]; maxh = int(sys.argv[2]) if len(sys.argv) > 2 else 2300
PP, RV, CL, MS, OFF = build.load_pp(), build.load_rv(), build.load_class(), build.load_ms(), build.load_official()
todo = []; seen = set()
for k in PP:
    c = build.pp_class(k, CL)
    if not c or c['dest'] != dest: continue
    g = tuple(sorted(build.GROUPS.get(k, [k])))
    if g in seen: continue
    seen.add(g)
    if any(x in OFF or x in MS for x in g): continue
    e = PP[k]
    todo.append((build.pp_sort(e), k, crop.question_image(e['paper']['file'], e['q'], dpi=110), e['q']['marks']))
for k, c in CL.items():
    if k.startswith('RV') and c['dest'] == dest and k not in MS:
        q = RV[k]['q']
        todo.append(((9, build.DIFF[q['diff']], q['file'], q['q']), k, crop.rv_question_image(q, 0.55), q['marks']))
todo.sort(key=lambda x: x[0])
d = f'{S}/todo/{dest}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
sheets = []; cur = []; h = 0
for _, k, im, mk in todo:
    if h + im.height > maxh and cur: sheets.append(cur); cur = []; h = 0
    cur.append((k, im, mk)); h += im.height + 30
if cur: sheets.append(cur)
for i, sh in enumerate(sheets):
    H = sum(im.height + 30 for _, im, _ in sh); W = max(im.width for _, im, _ in sh)
    o = Image.new('RGB', (W, H), 'white'); dr = ImageDraw.Draw(o); y = 0
    for k, im, mk in sh:
        dr.rectangle([0, y, W, y + 24], fill=(255, 235, 200)); dr.text((5, y + 5), f'{k}   [{mk}]', fill=(0, 0, 0)); y += 26
        o.paste(im, (0, y)); y += im.height + 4
    o.save(f'{d}/s{i:02d}.png')
print(dest, len(todo), 'questions,', len(sheets), 'sheets')
for _, k, _, mk in todo: print(' ', k, mk)
