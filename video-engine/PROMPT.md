# THE USER'S BRIEF (verbatim). Replace [SUBTOPIC] with your assigned subtopic.

SUBTOPIC: [e.g. 2.5 Polynomials]

You are making me a narrated maths study video for one IB Maths AA HL subtopic. I watch the video first, then I do every past paper question for that subtopic myself. The video has to prepare me for the real exam, so it must be exam difficulty, but explained so simply that it feels easy. Read this whole prompt before starting.

==================================================
1. SOURCES
==================================================
- My private GitHub repo: Teamplat/MATHS, branch claude/ib-maths-aa-past-papers-erj4nk. (Checked out for you at /home/user/src-branch; the subject guide PDF is at /home/user/MATHS/"Mathematics - Analysis and Approaches Subject Guide.pdf".)
- practice-pdfs/Topic X .../  has a "Past Papers" PDF and an "RV" (Revision Village) PDF for each subtopic.
- practice-pdfs/index.csv lists every question: source, calc/no calc, marks, subtopic.
- build-tools/ms/<subtopic>.ms has the markschemes in text form. Use them to see how marks are given.
- The subject guide PDF is in the repo root. Check it for what is included, "not required", and syllabus content the papers haven't tested yet.
- Questions that mix this subtopic with others are in the "Topic X (Mixed)" PDFs and in other subtopics (index.csv shows this). Look at those too, because those are often the hardest exam versions.

Before writing anything, scan all of these and list for yourself:
- every question type that appears, how often, which paper (P1 no calc, P2 calc, P3), and typical marks
- the traps and "twists" examiners use (unknowns, hence parts, show that, domain checks, reject a solution, etc.)
- anything in the syllabus that's never been tested

==================================================
2. CHOOSING THE QUESTIONS
==================================================
- 6 to 8 questions MAX. Each one can have parts (a), (b), (c).
- Together they must cover the large majority of the question types, weighted by how often they appear. Common types get more screen time. Rare types get a short part, not a whole question.
- Difficulty: the same level as the real exam. Multi-step, unknowns to find, "show that", "hence", and Section B style long questions where the topic has them. No baby warm-ups. Order from easier to harder, and make the last one or two feel like a real Section B question.
- Mix calc and no calc the same way the real papers do. Label each question "calc" or "no calc" on screen and say it out loud.
- Mostly write your own questions in the exam style.
- You MAY use a real Revision Village question if it covers a lot of types in one go. If you do, put the RV number on the slide, like "RV 156", and list every RV question you used in your final message so I know to skip it later.
- NEVER use a past paper question. I need to do those cold.
- Check every answer with code (sympy/numpy) before you write the script. If a number is ugly, change the question so the numbers are clean, like the IB does on Paper 1.

==================================================
3. HOW TO EXPLAIN (the script)
==================================================
- Talk like a friendly tutor sitting next to me, not a textbook. Short sentences. Simple words.
- For every step say three things: WHAT we do, WHY we do it, and what the TRAP is if there is one.
- Before solving each question, give a one-line game plan: "We want x, but it's stuck in a power, so we need logs."
- After each question, give a one-line pattern rule: "When you see 'at least', do total minus none." Show it on screen too.
- Say maths the way a person reads it: "x squared", "n choose r", "the square root of 3".
- Some energy, but no cringe. Short lines like "This is where people lose marks." or "Nice, that's the answer." are fine, sparingly.
- Mention mark-scheme habits when they matter: "Write this line, it's a method mark." or "Give 3 significant figures."
- If a step is done on the GDC, say exactly what to type or which menu.

==================================================
4. VIDEO STRUCTURE
==================================================
1. HOOK (about 15 s): the topic name, then why it matters in the exam, like "this shows up in almost every Paper 1".
2. PLAN: the list of question types, each line animating in as it's said.
3. CORE IDEAS: the 2 or 3 big ideas behind the whole topic, each on its own animated card.
4. For each question:
   a. A title card with the number, type, calc/no calc and the RV source if used. Whoosh plus wipe transition.
   b. The full question appears, and the voice reads ALL of it out loud.
   c. A "YOUR TURN" countdown: 5 seconds, an animated ring, a tick each second. Say "pause and try it".
   d. The game plan line.
   e. The solution, step by step, animated.
   f. A green ANSWER card for each part, said out loud.
   g. A pattern rule card.
5. OUTRO: recap of all types, plus the 3 questions to ask yourself when stuck. "Now go do the past papers."
Aim for 10 to 15 minutes in total.

(Sections 5 to 9 of the brief, visual design, animation, voice, sound and known rendering bugs, are ALREADY IMPLEMENTED by the shared engine in /home/user/vid/engine. You do not render anything by hand. See GUIDE.md.)

==================================================
11. DELIVERY
==================================================
- Two mp4 files, clean names: "[Subtopic] all question types.mp4" and "[Subtopic] all question types with beat.mp4" (the engine names and writes them to /home/user/MATHS/videos/ for you).
- Then a short message with:
  - the question types covered (one line each, with calc/no calc)
  - any RV questions used (so I skip them)
  - the video length
  - what's NOT covered and why
  - which past paper questions in my PDF each video question prepares me for
- Plain language, short sentences, no em dashes.
