"""Re-insert [n marks] lines in an ms block so they follow the question's per-part marks list.
Usage: resplit.py file.ms "KEY" 2,2,3,...   (only METHOD 1 / EITHER lines count)."""
import sys, re
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from msparse import code_sum
path, key, marks = sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3].split(',')]
lines = open(path, encoding='utf-8').read().split('\n')
i0 = lines.index('### ' + key)
i1 = next((j for j in range(i0 + 1, len(lines)) if lines[j].startswith('### ')), len(lines))
block = [l for l in lines[i0 + 1:i1] if not re.fullmatch(r'\[\d+ marks?\]', l.strip())]
out = []; acc = 0; k = 0; alt = False
for l in block:
    s = l.strip()
    if s.startswith('Total'):
        out.append(l); continue
    if s in ('METHOD 1', 'EITHER', 'THEN') or re.fullmatch(r'(\([a-z]\))?(\((i|ii|iii|iv|v|vi)\))?', s) and s: alt = False
    elif s.startswith('METHOD') or s == 'OR': alt = True
    out.append(l)
    if '||' in l and not alt:
        acc += code_sum(l.rsplit('||', 1)[1])
        if '-v' in sys.argv: print(k, acc, l[-30:])
        if k < len(marks) and acc == marks[k]:
            # attach following AG-only / note lines? place marks line now
            out.append(f'[{marks[k]} mark{"s" if marks[k] != 1 else ""}]'); acc = 0; k += 1
        elif k < len(marks) and acc > marks[k]:
            sys.exit(f'overflow at part {k}: {l}')
assert k == len(marks), (k, marks)
lines[i0 + 1:i1] = out
open(path, 'w', encoding='utf-8').write('\n'.join(lines))
print('ok', key)
