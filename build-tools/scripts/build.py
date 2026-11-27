"""Build practice PDFs.
Usage: build.py <subtopic code or T#> [...]   e.g. build.py 3.6
Reads: questions.json, rv_*.json, class/*.tsv, ms/*.ms, official markscheme map.
Writes: /home/user/MATHS/practice-pdfs/<Topic>/<file>.pdf, plus build log json for index/review."""
import json, sys, os, re, glob, html, subprocess, warnings, io
import numpy as np
from PIL import Image
import fitz
warnings.filterwarnings('ignore')
S = '/tmp/claude-0/-home-user-MATHS/c74cec73-a361-5bf9-b107-03993ef57cb9/scratchpad'
sys.path.insert(0, S + '/scripts')
import crop, msparse

OUT = '/home/user/MATHS/practice-pdfs'
KATEX = S + '/tools/node_modules/katex/dist'
WORK = S + '/build'
os.makedirs(WORK, exist_ok=True)

TOPICS = {
    '1': 'Topic 1 Number & Algebra', '2': 'Topic 2 Functions', '3': 'Topic 3 Geometry & Trigonometry',
    '4': 'Topic 4 Statistics & Probability', '5': 'Topic 5 Calculus'}
SUB = {
    '1.1': 'Sequences & Series', '1.2': 'Financial and Growth Models', '1.3': 'Exponents & Logarithms',
    '1.4': 'The Binomial Theorem', '1.5': 'Counting Principles', '1.6': 'Complex Numbers: Algebraic Operations',
    '1.7': 'Complex Numbers: Geometric Representations',
    '1.8': 'Proof by Deduction, Contradiction, and Counterexample',
    '1.9': 'Proof by Induction: Series, Divisibility, and Inequalities',
    '1.10': 'Proof by Induction: Differentiation & Integration', '1.11': 'Systems of Linear Equations',
    '2.1': 'Composite & Inverse Functions', '2.2': 'Linear and Quadratic Functions', '2.3': 'Rational Functions',
    '2.4': 'Exponential and Logarithmic Functions', '2.5': 'Polynomials', '2.6': 'Modulus Equations and Functions',
    '2.7': 'Transformations', '2.8': 'Function Sketching',
    '3.1': 'Triangle Geometry', '3.2': 'Circle Geometry', '3.3': 'Mixed Geometry',
    '3.4': 'Trigonometric Identities & Equations', '3.5': 'Trigonometric Functions & Graphs',
    '3.6': 'Vectors, Points & Lines', '3.7': 'Vectors & Planes',
    '4.1': 'Descriptive Statistics', '4.2': 'Bivariate Statistics', '4.3': 'Probability',
    '4.4': 'Discrete Random Variables', '4.5': 'Continuous Random Variables', '4.6': 'The Binomial Distribution',
    '4.7': 'The Normal Distribution',
    '5.1': 'Differentiation Fundamentals', '5.2': 'Trigonometric Differentiation', '5.3': 'Optimization',
    '5.4': "L'Hopital's Rule", '5.5': 'Implicit Differentiation', '5.6': 'Related Rates of Change',
    '5.7': 'Kinematics I: Differentiation', '5.8': 'Integration Fundamentals and Areas', '5.9': 'Volumes of Revolution',
    '5.10': 'Integration by Parts and by Substitution', '5.11': 'Trigonometric Integration',
    '5.12': 'Kinematics II: Integration and Mixed', '5.13': 'Differential Equations', '5.14': 'Maclaurin Series'}
MONTH = {'M': 'May', 'N': 'Nov'}

# --------------------------------------------------------------------------- data


def load_pp():
    out = {}
    for p in json.load(open(S + '/questions.json')):
        for q in p['questions']:
            key = f"PP {p['session']} {p['level']} {p['paper']} {p['tz']} {q['q']}"
            parts = [int(x) for x in re.findall(r'\[(\d{1,2})\]', q['text'])]
            out[key] = dict(kind='PP', paper=p, q=q, marks=q['marks'], parts=parts,
                            calc='no calc' if p['paper'] == '1' else 'calc')
    return out


def load_rv():
    out = {}
    for f in [S + f'/rv_{b}.json' for b in BANK]:
        for q in json.load(open(f)):
            out[f"RV {q['file']} {q['q']}"] = dict(kind='RV', q=q, marks=q['marks'], calc=q['calc'])
    return out


def load_class():
    rows = {}
    for f in sorted(glob.glob(S + '/class/*.tsv')):
        for ln in open(f, encoding='utf-8'):
            if ln.startswith('#') or not ln.strip():
                continue
            c = ln.rstrip('\n').split('\t')
            rows[c[0]] = dict(covered=c[1], dest=c[2], note=c[3] if len(c) > 3 else '')
    return rows


def load_ms():
    ms = {}
    for f in glob.glob(S + '/ms/*.ms'):
        ms.update(msparse.parse_file(f))
    return ms


def load_official():
    f = S + '/official_ms.json'
    return json.load(open(f)) if os.path.exists(f) else {}

GROUPS = {k: g for g in json.load(open(S + '/pp_dups.json')) for k in g}


def pp_class(k, CL):
    for g in GROUPS.get(k, [k]):
        if g in CL:
            return CL[g]
    return None


def cls(k, CL):
    return CL[k] if k in CL else pp_class(k, CL)

# --------------------------------------------------------------------------- labels


def sess_long(s):
    return f"{MONTH[s[0]]} 20{s[1:]}"


def pp_label(e, k):
    p = e['paper']
    tz = p['tz'] if p['tz'] != '—' else 'TZ0'
    return f"{sess_long(p['session'])} | AA {p['level']} Paper {p['paper']} | {tz} | Q{e['q']['q']} | {e['calc']} | {e['marks']} marks"


BANK = {'geometry-trigonometry': 'Geometry & Trigonometry bank', 'calculus': 'Calculus bank',
        'functions': 'Functions bank', 'numbers-and-algebra': 'Number & Algebra bank',
        'statistics-probability': 'Statistics & Probability bank'}


def rv_label(e, subname):
    q = e['q']
    return f"Revision Village | {subname} | Q{q['q']} | {q['diff']} | {e['calc']}"


def pp_sort(e):
    p = e['paper']
    lvl = 0 if p['level'] == 'SL' else 1
    sec = 0 if e['q']['section'] == 'A' else 1
    yr = int(p['session'][1:]); mo = 5 if p['session'][0] == 'M' else 11
    return (lvl, sec, yr, mo, p['paper'], p['tz'], e['q']['q'])


DIFF = {'Easy': 0, 'Medium': 1, 'Hard': 2, '?': 3}

# --------------------------------------------------------------------------- images


def to_gray_png(img, path):
    g = img.convert('L')
    g.save(path, optimize=True)


def slice_image(img, max_h_px):
    """Split tall image at blank rows so each slice <= max_h_px."""
    out = []
    a = np.asarray(img.convert('L'))
    white = (a > 235).all(1)
    start = 0
    H = a.shape[0]
    while H - start > max_h_px:
        lo, hi = start + int(0.55 * max_h_px), start + max_h_px
        cut = None
        y = hi
        while y > lo:
            if white[y - 6:y].all():
                cut = y - 3; break
            y -= 1
        if cut is None:
            cut = hi
        out.append(img.crop((0, start, img.width, cut)))
        start = cut
    out.append(img.crop((0, start, img.width, H)))
    return [crop.trim(o) or o for o in out]

# --------------------------------------------------------------------------- html


CSS = """
@page { size: A4; }
body { font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; color:#111; margin:0; }
section { break-before: page; }
section.first { break-before: auto; }
.hdr { border:1.5px solid #1f3b63; background:#eaf0f8; padding:5px 9px; font-size:11.5px; font-weight:600;
       color:#1f3b63; display:flex; justify-content:space-between; margin-bottom:8px; }
.hdr .n { font-weight:400; color:#555; }
.qimg { display:block; }
.mshdr { border:1.5px solid #6b3a00; background:#fbf1e4; padding:5px 9px; font-size:11.5px; font-weight:600; color:#6b3a00;
         display:flex; justify-content:space-between; margin-bottom:6px; }
.badge { font-size:10px; padding:3px 8px; border-radius:3px; margin:0 0 8px 0; display:inline-block; }
.badge.unoff { background:#fff4c2; border:1px solid #d6b200; color:#5c4a00; }
.badge.off { background:#e3f4e1; border:1px solid #4a9a3f; color:#1f5a17; }
table.ms { width:100%; border-collapse:collapse; font-size:12.5px; }
table.ms td { padding:3px 4px; vertical-align:middle; }
table.ms tr { break-inside: avoid; }
table.ms td.m { width:92px; text-align:right; font-weight:600; white-space:nowrap; font-family: 'Courier New', monospace; }
table.ms tr.part td { font-weight:700; padding-top:9px; }
table.ms tr.note td { font-size:11px; color:#333; background:#f5f5f5; border-left:3px solid #aaa; padding:4px 8px; }
table.ms tr.method td { font-weight:700; font-size:11.5px; padding-top:7px; letter-spacing:0.5px; }
table.ms tr.pm td.m { font-style:italic; font-weight:600; font-family: inherit; padding-bottom:4px; border-bottom:1px solid #ddd; }
table.ms tr.total td.m { font-weight:700; font-family: inherit; font-size:13px; padding-top:6px; }
h1 { font-size:20px; margin:0 0 4px 0; color:#1f3b63; }
.sub { font-size:11px; color:#444; margin:0 0 10px 0; line-height:1.45; }
table.toc { width:100%; border-collapse:collapse; font-size:10.5px; }
table.toc th { text-align:left; border-bottom:1.5px solid #1f3b63; padding:4px 3px; color:#1f3b63; }
table.toc td { border-bottom:1px solid #e3e3e3; padding:3px 3px; }
table.toc td.r, table.toc th.r { text-align:right; }
.tot { font-size:12px; font-weight:700; margin:8px 0; }
.anchor { font-size:1px; color:#fff; }
.katex { font-size:1.05em; }
"""


def esc(s):
    return html.escape(s, quote=False)


def ms_html(items):
    rows = []
    for it in items:
        if it[0] == 'part':
            rows.append(f'<tr class="part"><td colspan="2">{esc(it[1])}</td></tr>')
        elif it[0] == 'line':
            rows.append(f'<tr><td class="w">{esc(it[1])}</td><td class="m">{esc(it[2])}</td></tr>')
        elif it[0] == 'note':
            rows.append(f'<tr class="note"><td colspan="2"><b>Note:</b> {esc(it[1])}</td></tr>')
        elif it[0] == 'method':
            rows.append(f'<tr class="method"><td colspan="2">{esc(it[1])}</td></tr>')
        elif it[0] == 'marks':
            rows.append(f'<tr class="pm"><td></td><td class="m">[{it[1]} mark{"s" if it[1] != 1 else ""}]</td></tr>')
        elif it[0] == 'total':
            rows.append(f'<tr class="total"><td></td><td class="m">Total [{it[1]} marks]</td></tr>')
    return '<table class="ms">' + '\n'.join(rows) + '</table>'


def build_pdf(title, subtitle_html, entries, out_pdf, tag):
    """entries: list of dict(label, calc, marks, images(list of PIL), dpi, ms_kind, ms_html or ms_images, toc_src)"""
    d = f'{WORK}/{tag}'
    os.makedirs(d, exist_ok=True)
    for f in glob.glob(d + '/*.png'):
        os.remove(f)
    CONTENT_W_MM, MAX_IMG_H_MM = 186, 250
    body = []
    toc_rows = []
    for i, e in enumerate(entries, 1):
        toc_rows.append(f'<tr><td>{i}</td><td>{esc(e["toc_src"])}</td><td>{esc(e["calc"])}</td>'
                        f'<td class="r">{e["marks"] if e["marks"] is not None else "?"}</td><td>{e["ms_kind"]}</td>'
                        f'<td class="r">{{{{P{i}}}}}</td></tr>')
        img = e['image']
        w_mm = min(CONTENT_W_MM, img.width / e['dpi'] * 25.4)
        mm_per_px = w_mm / img.width
        slices = slice_image(img, int(MAX_IMG_H_MM / mm_per_px))
        for k, sl in enumerate(slices):
            fn = f'{d}/q{i:03d}_{k}.png'
            to_gray_png(sl, fn)
            cont = ' (continued)' if k else ''
            body.append(f'<section><div class="hdr"><span>{esc(e["label"])}{cont}</span><span class="n">Question {i} of {len(entries)}</span></div>'
                        f'<span class="anchor">QANCHOR{i}{"c" if k else ""}</span>'
                        f'<img class="qimg" src="file://{fn}" style="width:{sl.width * mm_per_px:.2f}mm"></section>')
        # markscheme
        badge = ('<div class="badge off">Official IB markscheme (cropped from the original)</div>' if e['ms_kind'] == 'official'
                 else '<div class="badge unoff">Unofficial markscheme written by Claude, not the IB. Mark allocations follow IB conventions but may differ from the real markscheme.</div>'
                 if e['ms_kind'] == 'unofficial' else '<div class="badge unoff">No markscheme available</div>')
        msb = f'<section><div class="mshdr"><span>MARKSCHEME: {esc(e["label"])}</span><span>Question {i}</span></div><span class="anchor">MANCHOR{i}</span>{badge}'
        if e['ms_kind'] == 'official':
            for k, im in enumerate(e['ms_images']):
                mw = min(CONTENT_W_MM, im.width / e['ms_dpi'] * 25.4); mpp = mw / im.width
                for j, sl in enumerate(slice_image(im, int(235 / mpp))):
                    fn = f'{d}/m{i:03d}_{k}_{j}.png'; to_gray_png(sl, fn)
                    msb += f'<img class="qimg" src="file://{fn}" style="width:{sl.width * mpp:.2f}mm;margin-bottom:4px">'
        elif e['ms_kind'] == 'unofficial':
            msb += e['ms_html']
        msb += '</section>'
        body.append(msb)
    total_marks = sum(e['marks'] or 0 for e in entries)
    toc = (f'<section class="first"><h1>{esc(title)}</h1><div class="sub">{subtitle_html}</div>'
           f'<div class="tot">{len(entries)} questions &nbsp;·&nbsp; {total_marks} marks in total</div>'
           '<table class="toc"><tr><th>#</th><th>Source</th><th>Calculator</th><th class="r">Marks</th><th>Markscheme</th><th class="r">Page</th></tr>'
           + '\n'.join(toc_rows) + '</table></section>')

    def page_html(pages):
        t = toc
        for i in range(1, len(entries) + 1):
            t = t.replace('{{P%d}}' % i, str(pages.get(i, '')))
        return ('<!doctype html><html><head><meta charset="utf-8">'
                f'<link rel="stylesheet" href="file://{KATEX}/katex.min.css"><style>{CSS}</style>'
                f'<script src="file://{KATEX}/katex.min.js"></script><script src="file://{KATEX}/contrib/auto-render.min.js"></script>'
                '</head><body>' + t + '\n'.join(body) +
                '<script>renderMathInElement(document.body,{delimiters:[{left:"$",right:"$",display:false}],throwOnError:false});'
                'window.__katexDone=true;</script></body></html>')

    hf = f'{d}/doc.html'
    open(hf, 'w').write(page_html({}))
    tmp = f'{d}/pass1.pdf'
    subprocess.run(['node', S + '/scripts/render.js', hf, tmp], check=True, cwd='/tmp')
    doc = fitz.open(tmp)
    qpage, mpage = {}, {}
    for pi, pg in enumerate(doc):
        t = pg.get_text()
        for m in re.finditer(r'QANCHOR(\d+)(c?)', t):
            if not m.group(2): qpage[int(m.group(1))] = pi + 1
        for m in re.finditer(r'MANCHOR(\d+)', t):
            mpage[int(m.group(1))] = pi + 1
    doc.close()
    open(hf, 'w').write(page_html(qpage))
    os.makedirs(os.path.dirname(out_pdf), exist_ok=True)
    subprocess.run(['node', S + '/scripts/render.js', hf, out_pdf], check=True, cwd='/tmp')
    # verify page structure and add bookmarks
    doc = fitz.open(out_pdf)
    qpage, mpage = {}, {}
    for pi, pg in enumerate(doc):
        t = pg.get_text()
        for m in re.finditer(r'QANCHOR(\d+)(c?)', t):
            if not m.group(2): qpage[int(m.group(1))] = pi + 1
        for m in re.finditer(r'MANCHOR(\d+)', t):
            mpage[int(m.group(1))] = pi + 1
    toc_bm = [[1, 'Contents', 1]]
    problems = []
    for i, e in enumerate(entries, 1):
        if i not in qpage or i not in mpage:
            problems.append(f'Q{i}: anchor missing'); continue
        if mpage[i] <= qpage[i]:
            problems.append(f'Q{i}: markscheme not on a later page')
        toc_bm.append([1, f'{i}. {e["toc_src"]}', qpage[i]])
        toc_bm.append([2, 'Markscheme', mpage[i]])
    doc.set_toc(toc_bm)
    doc.set_metadata({'title': title, 'author': 'Practice set builder', 'subject': 'IB Maths AA HL practice'})
    doc.saveIncr()
    n = len(doc)
    doc.close()
    return dict(pages=n, qpage=qpage, mpage=mpage, problems=problems, total_marks=total_marks)

# --------------------------------------------------------------------------- main


def build_subtopic(code, PP, RV, CL, MS, OFF, log):
    topic = code.split('.')[0] if not code.startswith('T') else code[1:]
    folder = f'{OUT}/{TOPICS[topic]}'
    if code.startswith('T'):
        name = f'{TOPICS[topic]} (Mixed)'
        subname = 'Mixed'
    else:
        name = f'{code} {SUB[code]}'
        subname = SUB[code]
    keys = [k for k, c in CL.items() if k.startswith('RV') and c['dest'] == code]
    keys += [k for k in PP if pp_class(k, CL) and pp_class(k, CL)['dest'] == code]
    for kind in ('PP', 'RV'):
        ks = [k for k in keys if k.startswith(kind + ' ')]
        if not ks:
            continue
        entries = []
        for k in ks:
            e = (PP if kind == 'PP' else RV)[k]
            ent = dict(key=k, calc=e['calc'], marks=e['marks'])
            if kind == 'PP':
                ent['label'] = pp_label(e, k)
                ent['toc_src'] = ent['label'].rsplit(' | ', 2)[0]
                ent['image'] = crop.question_image(e['paper']['file'], e['q'], dpi=220); ent['dpi'] = 220
                ent['sort'] = pp_sort(e)
            else:
                ent['label'] = rv_label(e, subname)
                ent['toc_src'] = f"Revision Village · {BANK[e['q']['file']]} Q{e['q']['q']} · {e['q']['diff']}"
                ent['image'] = crop.rv_question_image(e['q']); ent['dpi'] = 200
                ent['sort'] = (DIFF[e['q']['diff']], e['q']['file'], e['q']['q'])
            probs = []
            grp = GROUPS.get(k, [k])
            offk = next((g for g in grp if g in OFF), None)
            msk = next((g for g in grp if g in MS), None)
            if offk:
                ent['ms_kind'] = 'official'
                ent['ms_images'] = [crop.stitch([crop.trim(crop.render_region(OFF[offk]['file'], pg, x0, y0, x1, y1, 200)) for pg, x0, y0, x1, y1 in OFF[offk]['segs']])]
                ent['ms_dpi'] = 200
            elif msk:
                ent['ms_kind'] = 'unofficial'
                ent['ms_html'] = ms_html(MS[msk])
                probs = msparse.validate(MS[msk], total=e['marks'], part_marks=e.get('parts') or None)
            else:
                ent['ms_kind'] = 'none'
                probs = ['no markscheme']
            ent['ms_problems'] = probs
            entries.append(ent)
        entries.sort(key=lambda x: x['sort'])
        suffix = 'Past Papers' if kind == 'PP' else 'RV'
        out_pdf = f'{folder}/{name} - {suffix}.pdf'
        if kind == 'PP':
            sub = ('IB Mathematics: analysis and approaches past paper questions (2021 onwards). Order: SL then HL; Section A (short) before Section B (long); oldest to newest. '
                   'Calculator rule: Paper 1 = no calculator; Papers 2 and 3 = calculator. Each question starts on a new page; its markscheme is on the following page(s).')
        else:
            sub = ('Revision Village question bank (from the printouts in this repo), ordered easy to hard using RV\'s own difficulty labels. '
                   'RV prints parts as 1, 2, 3 (and sub-parts as 1, 2 again); the markschemes call them (a), (b), (c) and (i), (ii) in the same order. '
                   'Calculator label is RV\'s own. Each question starts on a new page; its markscheme is on the following page(s).')
        n_unoff = sum(1 for x in entries if x['ms_kind'] == 'unofficial')
        if n_unoff:
            sub += f'<br><b>{n_unoff} of {len(entries)} markschemes are unofficial</b> (written by Claude; marked "Unofficial" in yellow).'
        res = build_pdf(f'{name} - {suffix}', sub, entries, out_pdf, re.sub(r'\W+', '_', f'{code}_{suffix}'))
        log.append(dict(pdf=os.path.relpath(out_pdf, '/home/user/MATHS'), questions=[
            dict(key=x['key'], label=x['label'], calc=x['calc'], marks=x['marks'], ms=x['ms_kind'],
                 ms_problems=x['ms_problems'], covered=cls(x['key'], CL)['covered'], note=cls(x['key'], CL)['note'],
                 qpage=res['qpage'].get(i + 1), mpage=res['mpage'].get(i + 1))
            for i, x in enumerate(entries)], pages=res['pages'], total_marks=res['total_marks'], problems=res['problems']))
        print(out_pdf, res['pages'], 'pages', len(entries), 'questions', res['problems'],
              [(x['key'], x['ms_problems']) for x in entries if x['ms_problems']])


if __name__ == '__main__':
    PP, RV, CL, MS, OFF = load_pp(), load_rv(), load_class(), load_ms(), load_official()
    log = []
    for code in sys.argv[1:]:
        build_subtopic(code, PP, RV, CL, MS, OFF, log)
    lf = S + '/buildlog.json'
    old = json.load(open(lf)) if os.path.exists(lf) else []
    done = {l['pdf'] for l in log}
    json.dump([l for l in old if l['pdf'] not in done] + log, open(lf, 'w'), indent=1)
