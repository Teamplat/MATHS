"""Parse the markscheme DSL (*.ms) and validate mark arithmetic.

Format per question:
### PP <SESS> <LVL> <PAPER> <TZ> <Q>      or   ### RV <bank> <Q>
(a)(i)                       part label line
working text || M1A1          working line with optional marks after ' || '
Note: ...                    note
METHOD n / EITHER / OR / THEN  method headings
[n marks]                    end of part
Total [n marks]
"""
import re, glob

CODE = re.compile(r'\(?([MARN])(\d)\)?')


def parse_file(path):
    out = {}
    cur = None
    for raw in open(path, encoding='utf-8').read().splitlines():
        line = raw.rstrip()
        if line.startswith('### '):
            key = line[4:].strip()
            cur = out[key] = []
            continue
        if cur is None or not line.strip():
            continue
        s = line.strip()
        if re.fullmatch(r'(\([a-z]\))?(\((i|ii|iii|iv|v|vi)\))?', s) and s:
            cur.append(('part', s))
        elif re.fullmatch(r'Total \[(\d+) marks?\]', s):
            cur.append(('total', int(re.findall(r'\d+', s)[0])))
        elif re.fullmatch(r'\[(\d+) marks?\]', s):
            cur.append(('marks', int(re.findall(r'\d+', s)[0])))
        elif s.startswith('Note:'):
            cur.append(('note', s[5:].strip()))
        elif re.fullmatch(r'(METHOD \d+|EITHER|OR|THEN)', s):
            cur.append(('method', s))
        else:
            if ' || ' in s:
                w, m = s.rsplit(' || ', 1)
            else:
                w, m = s, ''
            cur.append(('line', w.strip(), m.strip()))
    return out


def code_sum(m):
    return sum(int(d) for _, d in CODE.findall(m.replace('AG', '')))


def validate(items, part_marks=None, total=None):
    """Return list of problems. Counts only METHOD 1 (or EITHER branch) when alternatives exist."""
    probs = []
    seg_sum = 0; in_alt = False; parts = []
    for it in items:
        if it[0] == 'method':
            if it[1] in ('METHOD 1', 'EITHER'):
                in_alt = False
            elif it[1].startswith('METHOD') or it[1] == 'OR':
                in_alt = True
            elif it[1] == 'THEN':
                in_alt = False
        elif it[0] == 'line' and not in_alt:
            seg_sum += code_sum(it[2])
        elif it[0] == 'marks':
            if seg_sum != it[1]:
                probs.append(f'part ending [{it[1]} marks] has mark codes summing to {seg_sum}')
            parts.append(it[1]); seg_sum = 0; in_alt = False
        elif it[0] == 'total':
            if parts:
                if sum(parts) != it[1]:
                    probs.append(f'parts sum {sum(parts)} != Total {it[1]}')
            elif seg_sum != it[1]:
                probs.append(f'single-part codes sum {seg_sum} != Total {it[1]}')
            if total is not None and it[1] != total:
                probs.append(f'Total {it[1]} != question max {total}')
            if part_marks is not None and parts and parts != part_marks:
                probs.append(f'part marks {parts} != question parts {part_marks}')
    if not any(it[0] == 'total' for it in items):
        probs.append('no Total line')
    return probs


if __name__ == '__main__':
    import sys
    for f in sys.argv[1:]:
        d = parse_file(f)
        for k, items in d.items():
            p = validate(items)
            print(('OK  ' if not p else 'BAD ') + k, '; '.join(p))
