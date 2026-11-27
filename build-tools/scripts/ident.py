import fitz, re, sys, glob, os, json
files = sorted(glob.glob('/home/user/MATHS/*.pdf')) + glob.glob('/root/.claude/uploads/*/*.pdf')
out=[]
for f in files:
    d=fitz.open(f)
    codes=set()
    first=""
    for i,p in enumerate(d):
        t=p.get_text()
        if i<2: first+=t
        for m in re.findall(r'[MN]\d\d/5/MATH[A-Z]*/[A-Z0-9]+/ENG/[A-Z0-9]+(?:/XX)?(?:/M)?', t):
            codes.add(m)
    ms = 'markscheme' in first.lower()
    head=" ".join(first.split())[:160]
    out.append((os.path.basename(f), len(d), sorted(codes), ms, head))
for o in out: print(o[0],'|',o[1],'|',o[2],'|MS' if o[3] else '|QP','|',o[4][:120] if not o[2] else '')
