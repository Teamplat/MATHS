"""Find question regions in official IB markschemes -> official_ms.json {PP key: {file, segs:[[pg,x0,y0,x1,y1]]}}"""
import fitz, re, json, warnings
warnings.filterwarnings('ignore')
S = '/tmp/claude-0/-home-user-MATHS/c74cec73-a361-5bf9-b107-03993ef57cb9/scratchpad'
REPO = '/home/user/MATHS/'
FILES = {'Mathematics_analysis_and_approaches_paper_2__TZ1_SL_markscheme (1).pdf': 'PP M21 SL 2 TZ1',
         'Mathematics_analysis_and_approaches_paper_2__TZ1_SL_markscheme.pdf': 'PP M23 SL 2 TZ1',
         'Mathematics_analysis_and_approaches_paper_1__TZ1_HL_markscheme.pdf': 'PP M23 HL 1 TZ1'}
qs = {}
for f in json.load(open(S + '/questions.json')):
    for q in f['questions']:
        qs[f"PP {f['session']} {f['level']} {f['paper']} {f['tz']} {q['q']}"] = q['marks']
out = {}
for fn, pref in FILES.items():
    d = fitz.open(REPO + fn)
    lines = []
    for pi, p in enumerate(d):
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                t = ''.join(s['text'] for s in l['spans']).strip()
                if t: lines.append((pi, l['bbox'], t))
    lines.sort(key=lambda x: (x[0], x[1][1], x[1][0]))
    first_marks = next(i for i, (pi, bb, t) in enumerate(lines) if re.fullmatch(r'\[\d+ marks?\]|Total \[\d+ marks?\]', t))
    starts = [(i, int(t.rstrip('. '))) for i, (pi, bb, t) in enumerate(lines) if re.fullmatch(r'\d{1,2} ?\.', t) and bb[0] < 55]
    one = max(i for i, n in starts if n == 1 and i < first_marks)
    seq = []; nxt = 1
    for i, n in starts:
        if i >= one and n == nxt:
            seq.append((i, n)); nxt += 1
    for k, (i, n) in enumerate(seq):
        end = seq[k + 1][0] if k + 1 < len(seq) else len(lines)
        block = lines[i:end]
        tot = [int(re.findall(r'\d+', t)[0]) for _, _, t in block if t.startswith('Total [')]
        singles = [int(re.findall(r'\d+', t)[0]) for _, _, t in block if re.fullmatch(r'\[\d+ marks?\]', t)]
        segs = {}
        for pi, bb, t in block:
            if bb[1] < 70 or bb[1] > 800: continue
            s = segs.setdefault(pi, [pi, 36, bb[1], 562, bb[3]])
            s[2] = min(s[2], bb[1]); s[4] = max(s[4], bb[3])
        key = f'{pref} {n}'
        mtot = tot[-1] if tot else (singles[-1] if singles else None)
        flag = '' if mtot == qs.get(key) else f'  <-- MS total {mtot} vs QP {qs.get(key)}'
        out[key] = dict(file=fn, segs=[[a, b, c - 4, e, f + 4] for a, b, c, e, f in segs.values()], total=mtot)
        print(key, 'pages', list(segs), 'total', mtot, flag)
json.dump(out, open(S + '/official_ms.json', 'w'), indent=1)
