# GUIDE: making one video with the shared engine

You are one of several authors. Each author makes ONE subtopic video (IB Maths AA HL). The renderer, voice,
sound, animation and mixing are done by the engine. YOUR job is the content: pick the questions, verify the maths,
write the script as a spec file, check it, run the build, and report.

Read /home/user/vid/PROMPT.md first (the user's brief). Rules from it that matter most:
exam difficulty, 6 to 8 ORIGINAL questions, NEVER a real past paper question, answers verified with sympy/numpy,
friendly tutor voice, WHAT / WHY / TRAP for each step, game plan line before and pattern rule after each question.
Use of Revision Village questions is optional. DEFAULT: use none (write your own). Say "RV questions used: none" in your report.

Do NOT edit anything in /home/user/vid/engine. If you hit an engine limitation, work around it and mention it in your report.
Do NOT run git commands, do NOT push, do NOT create PRs. Work only in /home/user/vid (specs/, work/<id>/) and read from /home/user/src-branch.

## 0. Paths
- Question bank (read only): /home/user/src-branch  (practice-pdfs/index.csv, practice-pdfs/Topic*/..., build-tools/ms/<id>.ms)
- Subject guide PDF: /home/user/MATHS/"Mathematics - Analysis and Approaches Subject Guide.pdf"  (pdftotext -layout, then grep the topic)
- Engine + your files: /home/user/vid   (run everything from this directory)
- Your spec: /home/user/vid/specs/<id>.py  (e.g. specs/2.5.py)   Your verification: /home/user/vid/specs/<id>_verify.py
- Finished videos land in /home/user/MATHS/videos/

## 1. Scan the sources (budget your effort, do not read everything)
    cd /home/user/vid
    python3 tools/scan.py 2.5 --ms        # question table + calc/marks stats + mixed questions + ALL markscheme text (solution paths)
    python3 tools/scan.py 2.5 --img 3     # render past-paper question #3 to /tmp/scan/*.png, then view it with the Read tool
Question statements are images in the PDFs; the .ms text shows the solution path, which tells you the question type.
COST RULE (user request): work mainly from the .ms markscheme text and scan.py table; view at most 2 question images, only when a diagram or wording is unclear. (Old guidance, now overridden: view roughly 6 to 12 question images (the most frequent types, the longest Section B ones, and every "mixed" question
for your subtopic that looks hard) to learn the real wording, twists and diagrams.) Check the subject guide for
included / not required / untested content. Then write down (for yourself, in work/<id>/notes.md): question types with
frequency, paper (P1/P2/P3), marks, and the twists examiners use.

## 2. Choose and verify the questions
- 5 to 6 questions (user request to keep cost down; the brief's 6 to 8 is relaxed to 5 to 6), easiest first, last one or two Section B style. Mix calc / no calc like the real papers.
- Write ORIGINAL questions. Never copy a past paper question (change context, numbers and structure).
- Clean numbers. Verify EVERY answer in specs/<id>_verify.py with sympy/numpy (asserts). Run it: python3 specs/<id>_verify.py
- Each question has a title like "Factor and remainder theorem" (the TYPE), not a topic dump.
- The question text must read well when spoken. Parts (a), (b), (c) with marks like the real exam.

## 3. Write the spec: specs/<id>.py
Look at specs/test.py for a tiny working example of every beat type. Template:

    from engine.api import *
    D = Diagram(...)            # optional, one per question, see section 5
    VIDEO = Video(id="2.5", title="Polynomials", chip="2.5 · Functions",
        hook=Hook(title="Polynomials", sub="short line what is inside", say="~15 s spoken hook incl. why it matters in the exam"),
        plan=Plan("What we'll cover", say="intro line", items=[("Factor theorem", "spoken line"), ...]),   # one item per question type
        core=[Core("Big idea title", say="spoken intro", lines=[("text with $maths$", "spoken"), ("M:f(x)=(x-a)q(x)", "spoken")]), ...],  # 2 or 3 cards
        questions=[Question(num=1, kind="Factor theorem", calc=False, q_lines=[...], say_q="...", plan="...", say_plan="...",
                            beats=[...], rule="...", say_rule="...", diagram=D, rv=None), ...],
        outro=Outro(recap=[(text, say), ...], say_recap="...", stuck=[(q1, say), (q2, say), (q3, say)], say_stuck="...", say_final="Now go do the past papers."))

Video id: use the subtopic number ("2.5"). title: the subtopic name ("Polynomials"). Output files are named
"<id> <title> all question types.mp4" and "... with beat.mp4".

### Question
- q_lines: list. A plain string = a line of text (may contain $maths$, wraps automatically). A tuple ("a", "text $maths$", 3) = part (a) worth [3] marks.
  The card auto-shrinks its text to fit about 6 to 7 short lines (max ~260 px tall); longer questions: merge or shorten. Column vectors do not render inside question text: write them as row vectors like $(1,2,3)$ or use \binom for 2D. Use $...$ for ALL maths in question text.
- say_q: the voice reads ALL of the question. Write maths as words: "f of x equals x cubed minus 2 x squared".
- plan: one-line game plan (display), say_plan: spoken version. rule / say_rule: pattern rule (display / spoken).
- say_title (optional): default is "Question N. <kind>. Calculator allowed./No calculator."

### Beats (the solution, in order). Each beat = one spoken line + one visual action.
- Step(lines, say, hl=[], strike=[], clear=False, focus=None): a working step card on the left. lines = list of 1 or 2 maths lines.
- Fx(say, hl=[], strike=[], step=-1, focus=None): highlight (yellow sweep) or strike (red line, for cancelling) on a step already on screen.
- Why(text, say, kind="why"|"trap"|"gdc"|"tip", focus=None): right-hand box with an arrow from the last step. text <= ~24 words (box auto-shrinks text; the check warns if too tall), may contain $maths$.
  Use kind "trap" for common mistakes, "gdc" for exact calculator keystrokes/menus, "tip" for mark-scheme habits.
- Diag(say, n=1, focus=None): reveal the next n layers of the question's diagram (axes appear with the first reveal).
- Ans(part, lines, say, focus=None): green ANSWER card (part "a", or "" for single-part). Say the answer out loud.
- Clear(say=None): wipe the left column.   Note(say, focus=None): voice only (use rarely).
- focus="a" dims the other parts on the question card. Put focus on the first beat of each part.
Rules: one idea per beat. A Step's `say` must describe that step (it appears the instant the voice starts it). 5 to 8 steps fit on screen,
then it auto-clears (or add clear=True on the first step of a new part). Aim for 12 to 22 beats per question. Each `say` about 8 to 30 words.
Total video 10 to 15 minutes (the --check run prints the length). Typical: 7 questions x ~1.4 min + 3 min intro/outro.

### Maths markup (inside Step/Ans lines and "M:" lines). It is matplotlib mathtext (cm fonts), NOT full LaTeX.
- Write plain maths: `x^2-3x+2=0`, `\frac{a}{b}`, `\sqrt{x}`, `\sqrt[3]{x}`, `\int_0^1 x\,dx`, `\sum_{r=1}^{n}`, `\binom{n}{r}`, `\vec{v}`, `\overrightarrow{AB}`,
  `\mathbf{a}`, `\left( \right)`, `\Rightarrow`, `\therefore`, `\pm`, `\leq`, `\neq`, `\approx`, `\infty`, `\pi`, `\theta`, `\ln`, `\sin`, `\log_{10}`, `\mathrm{e}`, `30^\circ`.
- NOT supported: \text{...} (use \mathrm{...} with \ for spaces: `\mathrm{is\ a\ factor}`), \begin{...} environments, \mathbb, \big, \!, \dfrac, \phantom, \cancel.
- Use `\,` or `\ ` for spaces. Words inside maths: `\mathrm{rem}`.
- Colour a part: `[[c|3]]` (c cyan, p pink, y yellow, g green, v purple, r red, w white). Name it for effects: `[[c:a|3]]`, then hl=["a"]. Name only: `[[:a|x+1]]`.
  Substitution rule: colour the term in the formula line and use the SAME colour on the substituted value in the next line.
  Cancelling: name the terms `[[:k|3x]]` and use strike=["k"]. Keep colour markup out of the middle of a fraction; colour whole tokens.
- A line starting with `T:` is plain text (can contain $maths$): `T:Remember the remainder is a number`.
- Column vector / matrix / table / piecewise (braces allowed inside): `@col{1,\frac{1}{2},-3}`, `@mat{1,2;3,4}`, `@tab{x,1,2,3;P(X=x),0.2,0.5,0.3}`, `@cases{x^2|x<0;2x|x\geq 0}`.
- Lines wider than ~620 px shrink automatically; if the check warns "too wide" split it into two lines or two steps.
- Lines that contain \frac are rendered 28% bigger automatically.

### Diagram (optional, one per question, on the right; reveal with Diag beats)
    D = Diagram(xlim=(-3,5), ylim=(-4,8), xticks=[-2,0,2,4], yticks=[-4,0,4,8], xlabel="x", ylabel="y",
                layers=[Curve("x**3-2*x**2-x+2", color="c", label="$f$"),      # expr in x (numpy: sin cos exp log sqrt abs pi e), also x0=, x1=, dashed=True
                        Pts([(-1,0,"$-1$"),(1,0,"$1$")], color="y"),
                        VLine(2, color="p", dashed=True), HLine(3, color="g"),
                        Shade("x**2", 0, 2, f2=0, color="c"),                  # shade between f1 and f2 (number or expr) from a to b
                        Arrow((0,0),(2,3), color="y", label="$\mathbf{v}$"), Label(1,2,"text", color="w"),
                        Bars([1,2,3],[4,6,2]), Poly([(0,0),(3,0),(0,4)], color="c"), Circle(0,0,2, color="p")])
Colours: "c","p","y","g","v","w","r" (or any matplotlib colour). Each layer is one Diag reveal step (n=2 reveals two).
Special diagrams (use axes=False, equal=True where it says):
- Tree([("R","\\frac{3}{10}",[("R","\\frac{2}{9}",None),("B","\\frac{7}{9}",None)]),("B","\\frac{7}{10}",[...])], root_label="start")  with Diagram((0,1),(0,1),[Tree(...)], axes=False)
- Venn(("A","B"), {"A":"$12$","AB":"$5$","B":"$9$","out":"$4$"})  with Diagram((0,10),(0,7),[Venn(...)], axes=False, equal=True)  (3 sets: labels ("A","B","C") and regions C, AC, BC, ABC)
- 3D (oblique): Diagram((-1.5,3.5),(-1.5,3.5),[Axes3(3), Vec3((0,0,0),(1,2,3),"y","$\mathbf{a}$"), Pts3([(1,2,3,"P")]), Poly3([(0,0,0),(2,0,0),(2,2,0),(0,2,0)],"c",0.18,"$\Pi$")], axes=False, equal=True)
- Argand: Diagram(xlim, ylim, [Arrow((0,0),(3,4),"y",label="$z$"), Pts(...), Circle(...)], xlabel="Re", ylabel="Im", equal=True)
- Anything else: Custom(lambda ax, p: ...) draws with matplotlib; p goes 0..1 while it animates (scale/alpha with p).
Statistics: histograms with Bars; normal curve with Curve("1/(2.5*sqrt(2*pi))*exp(-0.5*((x-10)/2)**2)") + Shade(...). Use a diagram where a picture really helps
(graphs, regions, vectors, trees, distributions); skip it when the working is purely algebra. Right column space is small (about 480x260): label sparingly.

## 4. Speaking rules (the `say` strings; the engine fixes "part a" -> "part eigh" and "z" -> "zed")
- Plain words only. No LaTeX, no symbols like ^ = / in `say`. Numbers as digits are fine ("x equals 3"). Say "f of x", "x squared", "x cubed", "x to the power n",
  "the square root of 3", "n choose r", "d y by d x", "minus", "over".
- The letter a as a variable: write "eigh" yourself ("the value of eigh"). Part labels: "part a" is auto-fixed. The word "a" as an article is fine.
- sin/cos/tan, ln etc. are auto-fixed ("sine", "cosine", "natural log"); you can also just write the words.
- No em dashes or en dashes. Short sentences. Friendly tutor tone. Do not read out the whole working twice.
- Per step: WHAT we do, WHY, and the TRAP when there is one (put the trap in a Why(kind="trap") box).
- GDC steps: say exactly which menu / what to type (e.g. "Press menu, then Solve, then Numerical Solve", "polynomial root finder", "binomial CDF").

## 5. Check, preview, build (in this order)
    cd /home/user/vid
    python3 specs/<id>_verify.py                          # all answers verified
    python3 -m engine.build specs/<id>.py --check         # builds voice (cached), runs layout sim, prints WARN lines and estimated length. Must show 0 warnings.
    python3 -m engine.build specs/<id>.py --contact       # busiest frame of every question -> work/<id>/contact.png ; LOOK at it with the Read tool
    python3 -m engine.build specs/<id>.py --only q3       # (optional) render just one segment to work/<id>/seg_XX.mp4 to inspect; then
    ffmpeg -ss 5 -i work/<id>/seg_02.mp4 -frames:v 1 /tmp/x.png   and Read the PNG
    python3 -m engine.build specs/<id>.py                 # FULL build, writes both mp4s to /home/user/MATHS/videos/ (waits in a queue if another build is running; ~5 to 12 min)
Fix every WARN (overflow, too wide, too tall, bad id). Re-run --check after each change (voice is cached, so it is quick).
The full build prints the output paths. Then verify: ffprobe -v error -show_entries stream=width,height,r_frame_rate,sample_rate -of compact <mp4>
(1280x720, 30 fps, 48000 Hz) and look at 3 or 4 frames from the final video.

## 6. Final report (your last message, plain language, short sentences, no em dashes)
- Output file paths (both mp4s) and the video length
- Question types covered (one line each, with calc / no calc)
- RV questions used: none (unless you used some, with numbers)
- What is NOT covered and why (e.g. never tested, not in syllabus, or too rare)
- For each video question: which past paper questions (from `scan.py` table: source + Q number) it prepares the student for
- Any engine limitation you hit
Also save the report to /home/user/vid/work/<id>/REPORT.md.

## Engine capacities (updated)
- Plan / recap / stuck cards: up to 7 rows. Question card: about 6 to 7 lines. Why box: about 24 words. One column-vector line per step if the vectors have 3 rows.
- A Why box stays until the next Why or until a Clear / clear=True step (which also removes it).
- Write fractions in full: \\frac{1}{3}, not \\frac13.
- Keep the work lean: do not re-read big files twice, keep the spec compact, aim for a video of 10 to 13 minutes.

## UPDATE (user): only the "with beat" mp4 is produced now. Animation quality may be slightly lower (crf 26, ultrafast). Do not spend effort polishing visuals.
