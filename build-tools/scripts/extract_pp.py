"""Extract question regions from IB question papers.
Output: questions.json with, per question, a list of (page, y0, y1) segments in PDF points."""
import fitz, json, re, sys, warnings, collections
warnings.filterwarnings('ignore')
S = '/tmp/claude-0/-home-user-MATHS/c74cec73-a361-5bf9-b107-03993ef57cb9/scratchpad'
REPO = '/home/user/MATHS/'

DOT = re.compile(r'[�\.]{15,}')
TERMINATORS = [
    'Do not write solutions on this page', 'Please do not write on this page',
    'Answers written on this page', 'Blank page', 'Section B', 'Section A',
    'Answer all questions in the answer booklet', 'Answer  all  questions',
    'Answer all questions', 'References:', 'Full marks are not necessarily',
    'Please start each question on a new page', 'Disclaimer',
]
SKIP_LINES = ['continues on the following page', 'continued)', 'continued', 'Turn over']


def norm(s):
    return ' '.join(s.replace('\xa0', ' ').replace(' ', ' ').split())


def lines_of(page):
    out = []
    for b in page.get_text('dict')['blocks']:
        if b['type'] != 0:
            continue
        for l in b['lines']:
            t = ''.join(s['text'] for s in l['spans'])
            out.append((l['bbox'], t))
    out.sort(key=lambda x: (round(x[0][1]), x[0][0]))
    return out


def extract(paper):
    d = fitz.open(REPO + paper['file'])
    H = d[0].rect.height
    starts = []          # (qnum, page, y)
    sectionB = None      # (page, y)
    page_lines = {}
    for pi in range(1, len(d)):
        L = lines_of(d[pi])
        page_lines[pi] = L
        txt = norm(d[pi].get_text())
        for bb, t in L:
            tn = norm(t)
            if tn.startswith('Section B') and bb[0] > 200:
                sectionB = (pi, bb[1])
            m = re.match(r'^(\d{1,2})\.(\s|$)', tn)
            if m and bb[0] < 85:
                # require a Maximum mark nearby on the same line band
                near = [norm(t2) for bb2, t2 in L if abs(bb2[1] - bb[1]) < 6]
                if any('Maximum mark' in n for n in near):
                    starts.append((int(m.group(1)), pi, bb[1]))
    # dedupe & order
    seen = set(); st = []
    for s in starts:
        if s[0] not in seen:
            seen.add(s[0]); st.append(s)
    starts = st
    allx = [bb for pi in page_lines for bb, t in page_lines[pi] if bb[1] > 58 and bb[3] < 790 and not DOT.search(t)]
    XL = max(20, min(b[0] for b in allx) - 8)
    XR = max(b[2] for b in allx) + 6
    qs = []
    for k, (qn, p0, y0) in enumerate(starts):
        if k + 1 < len(starts):
            p1, y1 = starts[k + 1][1], starts[k + 1][2]
        else:
            p1, y1 = len(d) - 1, H
        segs = []
        for pi in range(p0, p1 + 1):
            L = page_lines[pi]
            ptxt = norm(d[pi].get_text())
            if 'Please do not write on this page' in ptxt or 'Blank page' in ptxt and len(ptxt) < 120:
                continue
            top = y0 - 4 if pi == p0 else 58
            pg = d[pi]
            dr = pg.get_drawings()
            # barcode: >=10 short vertical strokes sharing a y0 in the footer zone
            bc = collections.Counter(round(x['rect'].y0) for x in dr
                                     if x['rect'].y0 > 0.8 * H and x['rect'].height > 5 and x['rect'].width < 4)
            bcy = [y for y, n in bc.items() if n >= 10]
            footer = (min(bcy) - 3) if bcy else 0.935 * H
            bot = min((y1 - 4) if pi == p1 else footer, footer)
            # page-top notices / continuation headers move the top down
            for bb, t in L:
                tn = norm(t)
                if bb[1] < 125 and (tn.startswith('Do not write solutions on this page') or re.search(r'question \d+ continued', tn, re.I)):
                    if pi != p0 or bb[1] < y0:
                        top = max(top, bb[3] + 2)
            # terminators cut the region
            for bb, t in L:
                tn = norm(t)
                if bb[1] <= top + 2 or bb[1] >= bot:
                    continue
                if any(tn.startswith(T) or T in tn for T in TERMINATORS) and not re.match(r'^\(?[a-z]\)', tn):
                    if pi == p0 and bb[1] < y0 + 3:
                        continue
                    bot = min(bot, bb[1] - 3)
            # 'Question N continued' header at top of a continuation page
            if pi != p0:
                for bb, t in L:
                    tn = norm(t)
                    if re.search(r'question \d+ continued', tn, re.I) and bb[1] < 120:
                        top = max(top, bb[3] + 2)
            # bands to exclude: dot lines (answer boxes) and 'continues' notes
            bands = []
            dots = [bb for bb, t in L if DOT.search(t) and top < bb[1] < bot]
            dots.sort(key=lambda b: b[1])
            for bb in dots:
                if bands and bb[1] - bands[-1][1] < 40:
                    bands[-1][1] = bb[3]
                else:
                    bands.append([bb[1], bb[3]])
            bands = [[a - 16, b + 16] for a, b in bands]
            # blank answer boxes: tall vertical border lines near both content edges
            vl = [x['rect'] for x in dr if x['rect'].width < 2 and x['rect'].height > 60 and 0 < x['rect'].y0 < H]
            for r in vl:
                if r.x0 < XL + 20 and any(abs(r2.y0 - r.y0) < 3 and abs(r2.y1 - r.y1) < 3 and r2.x0 > XR - 25 for r2 in vl):
                    # only a BLANK box: no text and no inner drawings (framed graphs/diagrams are kept)
                    inner = fitz.Rect(r.x0 + 4, r.y0 + 4, XR - 30, r.y1 - 4)
                    words = [w for w in d[pi].get_text('words', clip=inner) if not re.fullmatch(r'[�\.]+', w[4])]
                    ndraw = sum(1 for x in dr if (x['rect'].width > 6 or x['rect'].height > 6) and (inner.contains(x['rect']) or (inner.intersects(x['rect']) and x['rect'].width < inner.width * 0.9)))
                    if words or ndraw > 2:
                        continue
                    bands.append([r.y0 - 6, r.y1 + 6])
            for x in dr:
                r = x['rect']
                if r.height < 2.5 and r.width > 0.8 * (XR - XL) and top < r.y0 < bot:
                    bands.append([r.y0 - 4, r.y1 + 4])
            for bb, t in L:
                tn = norm(t)
                if any(s in tn for s in ['continues on the following page', 'Turn over']) and top < bb[1] < bot:
                    bands.append([bb[1] - 3, bb[3] + 3])
            # build included intervals
            iv = [[top, bot]]
            for a, b in sorted(bands):
                new = []
                for x, y in iv:
                    if b <= x or a >= y:
                        new.append([x, y]); continue
                    if a > x: new.append([x, a])
                    if b < y: new.append([b, y])
                iv = new
            for x, y in iv:
                if y - x > 8:
                    segs.append([pi, round(x, 1), round(y, 1)])
        # marks
        mk = None
        for pi in [p0]:
            for bb, t in page_lines[pi]:
                if abs(bb[1] - y0) < 8:
                    m = re.search(r'Maximum marks?:?\s*(\d+)', norm(t))
                    if m: mk = int(m.group(1))
        text = ' '.join(norm(d[s[0]].get_textbox(fitz.Rect(XL, s[1], XR, s[2]))) for s in segs)
        sect = 'B'
        if paper['paper'] in ('1', '2') and sectionB and (p0, y0) < sectionB:
            sect = 'A'
        qs.append(dict(xl=round(XL,1), xr=round(XR,1), q=qn, marks=mk, section=sect, segs=segs, text=text))
    return qs


if __name__ == '__main__':
    papers = json.load(open(S + '/papers.json'))
    out = []
    for p in papers:
        qs = extract(p)
        d = fitz.open(REPO + p['file'])
        full = norm(' '.join(pg.get_text() for pg in d))
        tm = re.search(r'maximum mark for this examination paper is \[(\d+) marks\]', full)
        tot = int(tm.group(1)) if tm else None
        nums = [q['q'] for q in qs]
        ms = sum(q['marks'] or 0 for q in qs)
        flag = ''
        if nums != list(range(1, len(nums) + 1)): flag += f' NUMS{nums}'
        if tot != ms: flag += f' MARKS {ms}/{tot}'
        if any(q['marks'] is None for q in qs): flag += ' NOMARK'
        if any(not q['segs'] for q in qs): flag += ' NOSEG'
        if flag: print(p['file'], flag)
        p2 = dict(p); p2['questions'] = qs; p2['total'] = tot
        out.append(p2)
    json.dump(out, open(S + '/questions.json', 'w'), indent=1)
    print('papers', len(out), 'questions', sum(len(p['questions']) for p in out))
