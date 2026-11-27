import fitz,glob,os,re,json,warnings
warnings.filterwarnings('ignore')
rows=[]
for f in sorted(glob.glob('/home/user/MATHS/Math*.pdf'))+glob.glob('/root/.claude/uploads/*/*.pdf'):
    d=fitz.open(f)
    cov=None
    for i in range(min(4,len(d))):
        t=d[i].get_text()
        if 'Instructions to candidates' in t or 'Markscheme' in t or 'markscheme' in t.lower(): cov=(i,t);break
    if not cov: print(os.path.basename(f),'NO COVER'); continue
    i,t=cov; s=" ".join(t.split())
    date=re.search(r'(\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \d{4})',s)
    code=re.search(r'(\d{4}) ?[–-] ?(\d{4})',s)
    lvl='HL' if 'Higher level' in s else ('SL' if 'Standard level' in s else '?')
    pap=re.search(r'Paper (\d)',s)
    zones=re.findall(r'Zone [ABC]',s)
    ms_pages=[j for j in range(len(d)) if re.search(r'Markscheme',d[j].get_text()) ]
    blank=sum(1 for p in d if 'Please do not write on this page' in p.get_text())
    allt=" ".join(p.get_text() for p in d)
    qnums=sorted(set(int(x) for x in re.findall(r'\n(\d{1,2})\.\s*\n?\s*\[Maximum mark: \d+\]',"\n".join(p.get_text() for p in d))))
    rows.append(dict(file=os.path.basename(f),pages=len(d),cover=i,date=date.group(1) if date else None,code=code.group(0) if code else None,level=lvl,paper=pap.group(1) if pap else None,zones=len(zones),ms=bool(ms_pages),q=qnums,blank=blank,ai='applications and interpretation' in s.lower()))
for r in rows: print(r)
json.dump(rows,open('/tmp/claude-0/-home-user-MATHS/c74cec73-a361-5bf9-b107-03993ef57cb9/scratchpad/covers.json','w'),indent=1)
