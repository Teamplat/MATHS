"""Extract Revision Village (pirateIB printout) questions from image-only PDFs.
For each page: render at DPI, OCR (tesseract TSV), detect box border lines.
Output rv_<name>.json: list of questions with segments (page, y0, y1) in pixels at DPI, x-range, metadata, OCR text."""
import fitz, numpy as np, subprocess, json, re, sys, os, io
from PIL import Image
S = '/tmp/claude-0/-home-user-MATHS/c74cec73-a361-5bf9-b107-03993ef57cb9/scratchpad'
DPI = 200
CACHE = S + '/rvcache'
os.makedirs(CACHE, exist_ok=True)


def page_img(name, i):
    f = f'{CACHE}/{name}_{i:03d}.png'
    if not os.path.exists(f):
        d = fitz.open(f'/home/user/MATHS/{name}.pdf')
        d[i].get_pixmap(dpi=DPI, alpha=False).save(f)
    return f


def ocr(name, i):
    f = f'{CACHE}/{name}_{i:03d}.tsv'
    if not os.path.exists(f):
        img = page_img(name, i)
        subprocess.run(['tesseract', img, f[:-4], '--psm', '3', 'tsv'], capture_output=True)
    rows = []
    for ln in open(f).read().splitlines()[1:]:
        c = ln.split('\t')
        if len(c) == 12 and c[11].strip():
            rows.append(dict(x=int(c[6]), y=int(c[7]), w=int(c[8]), h=int(c[9]), t=c[11], blk=(c[2], c[3], c[4])))
    return rows


def hlines(img):
    """y positions of box borders: long dark horizontal runs."""
    a = np.asarray(Image.open(img).convert('L'))
    H, W = a.shape
    dark = a < 110
    xl, xr = int(0.06 * W), int(0.93 * W)
    frac = dark[:, xl:xr].mean(1)
    ys = np.where(frac > 0.80)[0]
    out = []
    for y in ys:
        if out and y - out[-1][1] <= 3:
            out[-1][1] = y
        else:
            out.append([y, y])
    # box left/right edges: columns dark over long vertical runs
    return [int((a0 + b0) // 2) for a0, b0 in out], H, W


def extract(name):
    d = fitz.open(f'/home/user/MATHS/{name}.pdf')
    n = len(d)
    pages = {}
    for i in range(n):
        img = page_img(name, i)
        lines, H, W = hlines(img)
        pages[i] = dict(lines=lines, H=H, W=W, words=ocr(name, i), img=img)
    # walk border lines in document order; they alternate top/bottom
    boxes = []; inside = False; cur = None
    for i in range(n):
        P = pages[i]
        foot = [w['y'] for w in P['words'] if w['y'] > 0.9 * P['H'] and ('https' in w['t'] or 'village' in w['t'] or re.fullmatch(r'\d+/\d+', w['t']))]
        head = [w['y'] + w['h'] for w in P['words'] if w['y'] < 0.06 * P['H'] and ('pirate' in w['t'].lower() or 'Village' in w['t'] or re.match(r'\d\d-\d\d-', w['t']))]
        y_top_content = (max(head) + 12) if head else int(0.04 * P['H'])
        y_bot_content = (min(foot) - 10) if foot else int(0.965 * P['H'])
        if inside:
            cur['segs'].append([i, y_top_content, None])
        for l in P['lines']:
            if not inside:
                cur = dict(segs=[[i, l + 8, None]]); inside = True
            else:
                cur['segs'][-1][2] = l - 8; boxes.append(cur); inside = False
        if inside:
            cur['segs'][-1][2] = y_bot_content
    for b in boxes:
        b['segs'] = [s for s in b['segs'] if s[2] - s[1] > 25]
    qs = []
    prev = 0
    for b in boxes:
        pg, y0, y1 = b['segs'][0]
        words = [w for w in pages[pg]['words'] if y0 - 10 <= w['y'] <= min(y1, y0 + 140)]
        qn = None
        for k, w in enumerate(words):
            m = re.fullmatch(r'Question(\d{1,3})?', w['t'])
            if m:
                if m.group(1): qn = int(m.group(1))
                elif k + 1 < len(words) and re.fullmatch(r'\d{1,3}', words[k + 1]['t']): qn = int(words[k + 1]['t'])
                break
        inferred = False
        if qn is None or qn != prev + 1:
            if qn is None: inferred = True
            qn = qn if (qn is not None and qn > prev) else prev + 1
        prev = qn
        txt = [w['t'] for s in b['segs'] for w in pages[s[0]]['words'] if s[1] <= w['y'] <= s[2]]
        t = ' '.join(txt)
        hdr = ' '.join(w['t'] for w in words)
        calc = 'calc' if 'Calculator Allowed' in hdr else ('no calc' if 'Not Allowed' in hdr else '?')
        mk = re.search(r'Maximum mark:?\s*(\d+)', t)
        qs.append(dict(file=name, q=qn, qn_inferred=inferred, calc=calc, diff=bar_colour(pages[pg]['img'], y0),
                       marks=int(mk.group(1)) if mk else None, segs=b['segs'], text=t))
    return qs


def bar_colour(img, y0):
    """Difficulty bar in right column just below the box top: green=Easy, orange=Medium, red=Hard."""
    a = np.asarray(Image.open(img).convert('RGB')).astype(int)
    H, W, _ = a.shape
    reg = a[y0:y0 + 140, int(0.72 * W):int(0.995 * W)]
    r, g, b = reg[..., 0], reg[..., 1], reg[..., 2]
    sat = (np.maximum(np.maximum(r, g), b) - np.minimum(np.minimum(r, g), b)) > 90
    if sat.sum() < 30: return '?'
    R, G, B = r[sat].mean(), g[sat].mean(), b[sat].mean()
    if G > R: return 'Easy'
    if G > 0.35 * R: return 'Medium'
    return 'Hard'


if __name__ == '__main__':
    for name in sys.argv[1:]:
        qs = extract(name)
        json.dump(qs, open(f'{S}/rv_{name}.json', 'w'), indent=1)
        nums = [q['q'] for q in qs]
        missing = sorted(set(range(1, max(nums) + 1)) - set(nums))
        print(name, len(qs), 'missing', missing, 'dups', [k for k in set(nums) if nums.count(k) > 1], 'inferred', [q['q'] for q in qs if q['qn_inferred']], 'calc?', [q['q'] for q in qs if q['calc'] == '?'],
              'diff?', [q['q'] for q in qs if q['diff'] == '?'], 'marks?', [q['q'] for q in qs if q['marks'] is None])
