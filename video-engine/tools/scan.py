"""Scan the question bank for a subtopic.
usage:
  python tools/scan.py 2.5              # table of questions (past papers) + stats + mixed questions that touch 2.5
  python tools/scan.py 2.5 --ms         # also dump the markscheme text for every question (shows solution paths)
  python tools/scan.py 2.5 --img 3      # render past-paper question #3 (and its markscheme page) to /tmp/scan/ as PNG
  python tools/scan.py 2.5 --rv         # list Revision Village questions for this subtopic (numbers only, optional use)
  python tools/scan.py 2.5 --guide      # print the syllabus section text for the topic area from the subject guide
"""
import csv, sys, os, re, subprocess, collections
SRC = "/home/user/src-branch"
D = sys.argv[1]
rows = list(csv.DictReader(open(f"{SRC}/practice-pdfs/index.csv")))
mine = [r for r in rows if r["destination"] == D]
mixed = [r for r in rows if r["destination"] != D and D in [x.strip() for x in re.split(r"[+,;]", r["subtopics"])]]
pp = [r for r in mine if r["pdf"].endswith("Past Papers.pdf")]
rv = [r for r in mine if r["pdf"].endswith("RV.pdf")]
print(f"== {D}: {len(pp)} past-paper questions, {len(rv)} RV questions, {len(mixed)} mixed/other-destination questions touching {D}")
c = collections.Counter((r["calculator"]) for r in pp)
print("calc split:", dict(c), " marks:", sorted(collections.Counter(int(r["marks"] or 0) for r in pp).items()))
print("\n-- past papers (key = id used in markscheme file) --")
for i, r in enumerate(pp, 1):
    print(f"{i:>3} {r['source']:<45} Q{r['question']:<3} {r['calculator']:<8} {r['marks']:>2}m  key={r['key']}  subs={r['subtopics']}")
print("\n-- mixed / other-destination questions that also touch this subtopic --")
for r in mixed:
    print(f"    {r['source']:<45} Q{r['question']:<3} {r['calculator']:<8} {r['marks']:>2}m  dest={r['destination']} subs={r['subtopics']}")
if "--ms" in sys.argv:
    path = f"{SRC}/build-tools/ms/{D}.ms"
    print("\n== MARKSCHEMES (solution paths) ==")
    print(open(path).read() if os.path.exists(path) else "(no ms file)")
if "--rv" in sys.argv:
    print("\n-- RV --")
    for r in rv:
        print(f"    {r['source']} Q{r['question']} {r['calculator']} {r['marks']}m")
if "--img" in sys.argv:
    n = int(sys.argv[sys.argv.index("--img") + 1])
    r = pp[n - 1]
    pdf = f"{SRC}/practice-pdfs/{r['pdf']}"
    txt = subprocess.run(["pdftotext", "-f", "1", "-l", "3", "-layout", pdf, "-"], capture_output=True, text=True).stdout
    norm = lambda x: re.sub(r"[\s|]+", " ", x).strip()
    target = norm(f"{r['source']} Q{r['question']}")
    page = None
    for line in txt.splitlines():
        m = re.match(r"^\s*\d+\s+(.*?)\s+(no calc|calc)\s+\d+\s+\w+\s+(\d+)\s*$", line)
        if m and norm(m.group(1)).replace("TZ0", "").replace("  ", " ") .split()[:3] == target.replace("TZ0", "").split()[:3] and norm(m.group(1)).split()[-1] == target.split()[-1]:
            if norm(m.group(1)).replace(" TZ0", "") == target.replace(" TZ0", "") or True:
                page = int(m.group(3))
                if norm(m.group(1)) == target:
                    break
    os.makedirs("/tmp/scan", exist_ok=True)
    out = f"/tmp/scan/{D}_{n}"
    subprocess.run(["pdftoppm", "-f", str(page), "-l", str(page), "-r", "75", "-png", pdf, out])
    print("rendered", [f for f in os.listdir("/tmp/scan") if f.startswith(f"{D}_{n}")], "-> /tmp/scan/ (use the Read tool to view the PNG)")
if "--guide" in sys.argv:
    g = f"{SRC}/../MATHS/Mathematics - Analysis and Approaches Subject Guide.pdf"
    print("subject guide PDF:", g, "(use pdftotext -layout and grep for the topic heading)")
