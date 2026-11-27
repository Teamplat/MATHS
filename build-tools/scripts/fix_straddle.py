"""Extend each crop segment's bottom edge to include any text line it cuts through
(e.g. a fraction denominator just below the detected text baseline)."""
import json, re, fitz, os
QJ = os.path.join(os.path.dirname(__file__), '..', 'questions.json')
ROOT = '/home/user/MATHS'
d = json.load(open(QJ))
n = 0
for p in d:
    doc = fitz.open(os.path.join(ROOT, p['file']))
    for q in p['questions']:
        for s in q['segs']:
            pg, y0, y1 = s
            words = doc[pg].get_text('words')
            new = y1
            for w in words:
                if re.fullmatch(r'[�.]{3,}', w[4]): continue
                if w[0] < q['xl'] - 5 or w[0] > q['xr']: continue
                if w[1] < y1 - 1 and w[3] > y1 + 0.5 and w[3] - y1 < 15:
                    new = max(new, w[3] + 1)
            if new != y1:
                n += 1; print(p['file'], q['q'], pg, y1, '->', round(new, 1)); s[2] = new
json.dump(d, open(QJ, 'w'))
print('changed', n)
