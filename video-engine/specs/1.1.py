from engine.api import *

# Q4 diagram: the tail S_inf * 0.88^x against the line y = 100
D4 = Diagram(xlim=(0, 40), ylim=(-300, 4500), xticks=[0, 10, 20, 30, 40], yticks=[0, 1000, 2000, 3000, 4000],
             xlabel="n", ylabel="tail",
             layers=[Curve("4166.67*0.88**x", color="c", label="$S_\\infty-S_n$"),
                     HLine(100, color="g"),
                     Pts([(29.18, 100, "$29.18$")], color="y")])

VIDEO = Video(
    id="1.1", title="Sequences and Series", chip="1.1 · Number & Algebra",
    hook=Hook("Sequences and Series", "Arithmetic and geometric sequences, sums, sigma notation and infinite series",
              "Sequences and series. This topic is in almost every exam. Paper 1 has a short question on it nearly every session, "
              "and Section B often comes back to it. The rules are short, and by the end they will feel easy."),
    plan=Plan("What we'll cover", "Seven questions, seven question types.", [
        ("Arithmetic: find u1 and d, greatest sum", "First, arithmetic with two clues."),
        ("From the sum S_n to the term u_n", "Second, from the sum back to the term."),
        ("Geometric: find r, then S infinity", "Third, geometric, with a plus or minus trap."),
        ("Geometric application, limit and tail", "Fourth, a calculator question on limits and tails."),
        ("Sigma notation and recurring decimals", "Fifth, sigma notation and recurring decimals."),
        ("Same terms: arithmetic or geometric?", "Sixth, one set of terms, two ways."),
        ("Logs of a geometric sequence", "And last, a long question on logs."),
    ]),
    core=[
        Core("Arithmetic sequences", "Big idea one. Arithmetic means add the same number every time.", [
            ("M:u_n=u_1+(n-1)d", "The nth term is the first term, plus n minus 1 lots of d."),
            ("M:S_n=\\frac{n}{2}\\left(2u_1+(n-1)d\\right)=\\frac{n}{2}(u_1+u_n)", "The sum is n over 2, times first plus last. Or the long version."),
            ("A term is a difference of sums: $u_n=S_n-S_{n-1}$", "And a term is one sum take away the one before."),
        ]),
        Core("Geometric sequences", "Big idea two. Geometric means multiply by the same number.", [
            ("M:u_n=u_1r^{n-1}", "The nth term is u 1 times r to the power n minus 1."),
            ("M:S_n=\\frac{u_1(1-r^n)}{1-r}=\\frac{u_1(r^n-1)}{r-1}", "The sum of n terms. Use the version with positive top and bottom."),
            ("Infinite sum, only if $|r|<1$: $S_\\infty=\\frac{u_1}{1-r}$", "If r is between minus 1 and 1, the infinite total is u 1 over 1 minus r."),
        ]),
        Core("Two moves for every question", "Big idea three. Two moves solve most exam questions.", [
            ("Clues become equations: 2 unknowns, 2 equations", "First, each clue becomes an equation. Two unknowns need two equations."),
            ("Three terms $a,b,c$: arithmetic $2b=a+c$, geometric $b^2=ac$", "Second, three terms in a row. Arithmetic, twice the middle. Geometric, the middle squared."),
        ]),
    ],
    questions=[
        # ------------------------------------------------------------------ Q1
        Question(num=1, kind="Arithmetic: find u1 and d, greatest sum", calc=True,
            q_lines=["An arithmetic sequence has $u_9=30$ and $S_{12}=465$.",
                     ("a", "Find the first term and the common difference.", 5),
                     ("b", "Find the value of the first negative term.", 3),
                     ("c", "Find the greatest possible value of $S_n$.", 3)],
            say_q="An arithmetic sequence has ninth term 30, and the sum of its first 12 terms is 465. "
                  "Part a. Find the first term and the common difference. "
                  "Part b. Find the value of the first negative term. "
                  "Part c. Find the greatest possible value of S n.",
            plan="Two unknowns, so two equations. The sum is greatest where the terms stop being positive.",
            say_plan="Two unknowns, two equations. Then stop adding when terms go negative.",
            beats=[
                Step(["u_n=u_1+(n-1)d", "u_9=u_1+[[c|8]]d=30"], "Part a. Use the nth term formula for the ninth term. That gives u 1 plus 8 d equals 30.", focus="a"),
                Why("The ninth term is only 8 steps from the start. It is $n-1$ lots of $d$, not $n$.", "The ninth term is 8 steps from the start, not 9.", kind="trap"),
                Step(["S_{12}=\\frac{12}{2}(2u_1+11d)=465", "[[:e2|2u_1+11d=77.5]]"], "Now the sum formula for 12 terms. Divide by 6.", hl=["e2"]),
                Why("Simultaneous equation solver, 2 unknowns. Row 1: 1, 8, 30. Row 2: 2, 11, 77.5.",
                    "Open the simultaneous equation solver. Enter 1, 8, 30, then 2, 11, 77.5.", kind="gdc"),
                Ans("a", ["u_1=58,\\quad d=-3.5"], "So the first term is 58, and d is minus 3 point 5."),
                Step(["58-3.5(n-1)<0", "n>17.57\\ldots", "u_{17}=2>0,\\quad u_{18}=-1.5<0"],
                     "Part b. We want the nth term below zero. The solver gives n above 17.57. So check terms 17 and 18.", clear=True, focus="b"),
                Why("Do not just round 17.57. Check both terms and write them down.", "Do not just round. Check both terms.", kind="trap"),
                Ans("b", ["u_{18}=-1.5"], "The first negative term is the 18th, and it is minus 1 point 5."),
                Step(["u_{17}=2\\ \\ \\mathrm{is\\ the\\ last\\ positive\\ term}", "S_{17}=\\frac{17}{2}(58+2)=510"],
                     "Part c. The sum grows while terms are positive, so stop at term 17. First plus last, times 17 over 2, is 510.", clear=True, focus="c"),
                Why("Use $S_n=\\frac{n}{2}(u_1+u_n)$ when you know the last term. You skip $d$.", "When you know the last term, use first plus last. It is quicker.", kind="tip"),
                Ans("c", ["S_{\\max}=S_{17}=510"], "The greatest value of S n is 510."),
            ],
            rule="Clues become equations. Greatest sum: stop at the last positive term. First negative: check both whole numbers.",
            say_rule="Pattern rule. Clues become equations. Greatest sum: stop at the last positive term."),

        # ------------------------------------------------------------------ Q2
        Question(num=2, kind="From the sum S_n to the term u_n", calc=False,
            q_lines=["The sum of the first $n$ terms of an arithmetic sequence is $S_n=pn^2-2n$. The fifth term is $u_5=25$.",
                     ("a", "Find the value of $p$.", 3),
                     ("b", "Find an expression for $u_n$ in terms of $n$.", 4),
                     ("c", "Find $u_{11}+u_{12}+\\ldots+u_{20}$.", 3)],
            say_q="The sum of the first n terms of an arithmetic sequence is S n equals p n squared minus 2 n. The fifth term is 25. "
                  "Part a. Find the value of p. "
                  "Part b. Find an expression for u n in terms of n. "
                  "Part c. Find u 11 plus u 12, and so on, up to u 20.",
            plan="A term is one sum take away the sum before it: u n equals S n minus S n minus 1.",
            say_plan="Key trick. A term is one sum, take away the one before.",
            beats=[
                Step(["u_5=S_5-S_4", "(25p-10)-(16p-8)=25"], "Part a. The fifth term is S 5 minus S 4. Put n equals 5, then 4, into the formula.", focus="a"),
                Why("Keep the brackets round $S_4$. Minus a minus 8 becomes plus 8.", "Keep brackets round S 4. Minus a minus 8 is plus 8.", kind="trap"),
                Ans("a", ["9p-2=25", "p=3"], "That simplifies to 9 p minus 2 equals 25. So p is 3."),
                Step(["u_n=S_n-S_{n-1}", "=3n^2-2n-[3n^2-8n+5]"], "Part b. Do the same for any n. Replace n by n minus 1. The bracket expands to 3 n squared minus 8 n plus 5.", clear=True, focus="b"),
                Step(["=[[:s1|3n^2]]-2n-[[:s2|3n^2]]+8n-5", "=6n-5"], "The n squared terms cancel. What is left is 6 n minus 5.", strike=["s1", "s2"]),
                Ans("b", ["u_n=6n-5"], "So u n is 6 n minus 5. Check, n equals 1 gives 1."),
                Step(["u_{11}+\\ldots+u_{20}=S_{20}-S_{10}", "S_{20}=1160,\\quad S_{10}=280"], "Part c. Terms 11 to 20 are S 20 minus S 10.", clear=True, focus="c"),
                Why("Subtract $S_{10}$, not $S_{11}$. We want to keep $u_{11}$.", "S 10, not S 11. We keep the eleventh term.", kind="trap"),
                Ans("c", ["1160-280=880"], "So the sum is 1160 minus 280, which is 880."),
            ],
            rule="u_n = S_n minus S_(n-1). Terms j to k: S_k minus S_(j-1).",
            say_rule="Pattern rule. A term is S n minus S n minus 1."),

        # ------------------------------------------------------------------ Q3
        Question(num=3, kind="Geometric: find r, then S infinity", calc=False,
            q_lines=["A geometric sequence has $u_3=18$ and $u_5=2$.",
                     ("a", "Find the two possible values of $r$.", 3),
                     ("b", "Given that $u_4<0$, find $u_1$ and the sum to infinity.", 4),
                     ("c", "Find the sum $u_4+u_5+u_6+\\ldots$", 3)],
            say_q="A geometric sequence has third term 18 and fifth term 2. "
                  "Part a. Find the two possible values of r. "
                  "Part b. Given that u 4 is negative, find u 1 and the sum to infinity. "
                  "Part c. Find the sum u 4 plus u 5 plus u 6, and so on, forever.",
            plan="Divide the two terms so that u 1 cancels. That leaves r squared.",
            say_plan="Divide the two terms. The u 1 cancels.",
            beats=[
                Step(["u_1r^2=18,\\quad u_1r^4=2", "\\frac{u_1r^4}{u_1r^2}=r^2=\\frac{2}{18}=\\frac{1}{9}"], "Part a. Write both terms with u 1 and r. Divide. The u 1 cancels, and r squared is one ninth.", focus="a"),
                Why("A square root gives two answers, plus and minus. Forgetting the negative loses marks.", "This is where people lose marks. Plus and minus.", kind="trap"),
                Ans("a", ["r=\\frac{1}{3}\\ \\ \\mathrm{or}\\ \\ r=-\\frac{1}{3}"], "So r is one third, or minus one third."),
                Step(["u_1r^2=18\\ \\Rightarrow\\ u_1>0", "u_4=u_1r^3<0\\ \\Rightarrow\\ r=-\\frac{1}{3}"],
                     "Part b. u 1 is positive, so u 4 is negative only when r is negative.", clear=True, focus="b"),
                Step(["u_1\\left(\\frac{1}{9}\\right)=18\\ \\Rightarrow\\ u_1=162", "S_\\infty=\\frac{162}{1-(-\\frac{1}{3})}=\\frac{162}{\\frac{4}{3}}=\\frac{243}{2}"],
                     "So u 1 is 162. The size of r is below 1, so the infinite sum exists. 162 over four thirds is 243 over 2."),
                Why("Watch the signs: $1-(-\\frac{1}{3})=\\frac{4}{3}$, not $\\frac{2}{3}$.", "Watch the signs. One minus minus a third is four thirds.", kind="trap"),
                Ans("b", ["u_1=162", "S_\\infty=\\frac{243}{2}"], "So u 1 is 162, and the sum to infinity is 243 over 2."),
                Step(["u_4=162\\left(-\\frac{1}{3}\\right)^3=-6", "S=\\frac{-6}{1-(-\\frac{1}{3})}=-\\frac{9}{2}"],
                     "Part c. From u 4 on, it is a new series. First term minus 6, same ratio. Minus 6 over four thirds is minus 9 over 2.", clear=True, focus="c"),
                Ans("c", ["-\\frac{9}{2}"], "The sum is minus 9 over 2."),
            ],
            rule="Terms k places apart: divide to get r to the power k, and remember plus or minus. Check |r|<1 before S infinity.",
            say_rule="Pattern rule. Divide two terms to get r to a power, and remember plus and minus."),

        # ------------------------------------------------------------------ Q4
        Question(num=4, kind="Geometric application: limit and tail", calc=True,
            q_lines=["A factory emits $500$ tonnes of carbon dioxide in year 1. Each year, emissions fall by $12\\%$.",
                     ("a", "Find the emissions in year 8.", 2),
                     ("b", "Show that the total emissions can never exceed $4170$ tonnes (3 s.f.).", 3),
                     ("c", "Let $S_n$ be the total after $n$ years. Find the least $n$ such that $S_\\infty-S_n<100$.", 4)],
            say_q="A factory emits 500 tonnes of carbon dioxide in year 1. Each year, emissions fall by 12 percent. "
                  "Part a. Find the emissions in year 8. "
                  "Part b. Show that the total emissions can never exceed 4170 tonnes, to 3 significant figures. "
                  "Part c. S n is the total after n years. Find the least n such that S infinity minus S n is less than 100.",
            diagram=D4,
            plan="A percentage fall is geometric, with r equals 1 minus the percentage. The limit is u 1 over 1 minus r.",
            say_plan="A percentage fall is geometric. Then use the limit formula.",
            beats=[
                Step(["u_1=500,\\quad r=1-0.12=[[c|0.88]]", "u_8=500\\times0.88^{7}=204.3\\ldots"], "Part a. A 12 percent fall means r is 0.88. Year 8 is the 8th term, so the power is 7.", focus="a"),
                Why("A 12% fall is times $0.88$. It is not times $0.12$.", "A 12 percent fall is times 0.88, not 0.12.", kind="trap"),
                Ans("a", ["204\\ \\mathrm{tonnes}\\ \\ (3\\ \\mathrm{s.f.})"], "So the emissions in year 8 are 204 tonnes."),
                Step(["|r|=0.88<1\\ \\Rightarrow\\ S_\\infty\\ \\mathrm{exists}", "S_\\infty=\\frac{500}{1-0.88}=4166.67\\ldots<4170"], "Part b. The size of r is below 1, so there is a limit. u 1 over 1 minus r is 4166.67, below 4170.", clear=True, focus="b"),
                Why("Write $|r|<1$ first. It is the reason $S_\\infty$ exists, and there is a mark for it.", "Write that the size of r is below 1. It earns a mark.", kind="tip"),
                Ans("b", ["S_\\infty=4166.67\\ldots\\approx4170\\ \\ \\mathrm{shown}"], "The limit is 4166.67, which is 4170 to 3 significant figures."),
                Step(["S_\\infty-S_n=\\frac{500}{0.12}\\times0.88^n", "4166.67\\times0.88^n<100"], "Part c. The tail is the limit times 0.88 to the n. We want it under 100.", clear=True, focus="c"),
                Why("The tail after $n$ terms is always $S_\\infty\\,r^n$. Remember this shortcut.", "Remember it. The tail is always the limit times r to the n.", kind="tip"),
                Diag("The tail falls. We want the first whole n below the green line.", n=3),
                Why("Graph $y=4166.67\\times0.88^x$ and $y=100$. Intersect: $x=29.18$.", "Graph y equals 4166.67 times 0.88 to the x, and y equals 100. They meet at x equals 29.18.", kind="gdc"),
                Step(["n>29.18\\ldots\\ \\Rightarrow\\ n=30"], "n is a whole number above 29.18. Round up to 30."),
                Why("Always round UP for 'least $n$'. Check: $n=29$ gives 102, and $n=30$ gives 90.", "Round up for the least n. n equals 29 gives 102, too big.", kind="trap"),
                Ans("c", ["n=30"], "So the least n is 30."),
            ],
            rule="Percent fall: r = 1 − p. Limit: u1 over 1−r. Tail after n terms: S∞ r^n. Round up for 'least n'.",
            say_rule="Pattern rule. A percent fall means r is 1 minus the percentage. The tail is the limit times r to the n."),

        # ------------------------------------------------------------------ Q5
        Question(num=5, kind="Sigma notation and recurring decimals", calc=False,
            q_lines=[("a", "Evaluate $\\sum_{k=3}^{20}(5k-2)$.", 3),
                     ("b", "Find the least $n$ such that $\\sum_{k=1}^{n}3\\times2^{k-1}>5000$.", 4),
                     ("c", "Use a geometric series to write $0.3181818\\ldots$ (digits 18 repeating) as a fraction in simplest form.", 4)],
            say_q="Part a. Evaluate the sum from k equals 3 to 20, of 5 k minus 2. "
                  "Part b. Find the least n such that the sum from k equals 1 to n, of 3 times 2 to the power k minus 1, is greater than 5000. "
                  "Part c. Use a geometric series to write 0.3181818 and so on, with the digits 1, 8 repeating, as a fraction in simplest form.",
            plan="Read sigma as: first term, last term, how many terms. Then pick arithmetic or geometric.",
            say_plan="Read sigma as first term, last term, and count.",
            beats=[
                Step(["13+18+\\ldots+98:\\ \\ n=20-3+1=18", "S_{18}=\\frac{18}{2}(13+98)=999"], "Part a. The first term is 13, the last is 98. There are 20 minus 3 plus 1, so 18 terms.", focus="a"),
                Why("The count is not 20. Starting at 3 loses two terms. Use top minus bottom plus 1.", "The count is not 20. Use top minus bottom plus 1.", kind="trap"),
                Ans("a", ["999"], "Nine times 111. The sum is 999."),
                Step(["S_n=\\frac{3(2^n-1)}{2-1}", "2^n>\\frac{5003}{3}=1667.67\\ldots"], "Part b. First term 3, ratio 2. With r above 1, use r to the n minus 1, over r minus 1. We need 2 to the n above 1668.", clear=True, focus="b"),
                Step(["2^{10}=1024<1668<2048=2^{11}"], "Powers of 2. 2 to the 10 is 1024, too small. 2 to the 11 is 2048."),
                Why("Learn the powers of 2 up to $2^{12}=4096$. Paper 1 loves them.", "Learn powers of 2 up to 4096. Paper 1 loves them.", kind="tip"),
                Ans("b", ["n=11"], "So the least n is 11."),
                Step(["0.3181818\\ldots=0.3+(0.018+0.00018+\\ldots)", "u_1=0.018,\\ \\ r=0.01"], "Part c. Split off the 0.3. What is left is geometric. The first term is 0.018, and each term is 100 times smaller.", clear=True, focus="c"),
                Why("The ratio is $0.01$, not $0.18$. Two repeating digits means divide by 100.", "The ratio is 0.01, not 0.18.", kind="trap"),
                Step(["S_\\infty=\\frac{0.018}{0.99}=\\frac{1}{55}"], "The infinite sum is 0.018 over 0.99, which is one over 55."),
                Ans("c", ["0.3+\\frac{1}{55}=\\frac{35}{110}", "=\\frac{7}{22}"], "Add back 0.3. That is 35 over 110, which is 7 over 22."),
            ],
            rule="Sigma: first term, last term, count = top minus bottom plus 1. Recurring decimal: split off the start, then S infinity.",
            say_rule="Pattern rule. Sigma: first, last, count. Recurring decimals: split off the start, then use the infinite sum."),

        # ------------------------------------------------------------------ Q6
        Question(num=6, kind="Same terms: arithmetic or geometric?", calc=False,
            q_lines=["The expressions $3k+1$, $k+3$ and $k-1$ are the first three terms of a sequence.",
                     ("a", "Given that it is arithmetic, find $k$ and $d$.", 3),
                     ("b", "Given instead that it is geometric, show that $k^2-4k-5=0$, and hence find the possible values of $k$.", 5),
                     ("c", "Find $r$ for each $k$. One gives a sum to infinity. Find it.", 4)],
            say_q="The expressions 3 k plus 1, k plus 3, and k minus 1, are the first three terms of a sequence. "
                  "Part a. Given that it is arithmetic, find k and d. "
                  "Part b. Given instead that it is geometric, show that k squared minus 4 k minus 5 equals zero, and hence find the possible values of k. "
                  "Part c. Find r for each k. One of them gives a sum to infinity. Find it.",
            plan="Three terms in a row: use the middle term rule. Twice the middle for arithmetic, the middle squared for geometric.",
            say_plan="Three terms in a row means the middle term rule.",
            beats=[
                Step(["2u_2=u_1+u_3", "2(k+3)=(3k+1)+(k-1)\\ \\Rightarrow\\ k=3"], "Part a. The gaps are equal, so twice the middle is the first plus the third. 2 k plus 6 equals 4 k, so k is 3.", focus="a"),
                Why("Learn both middle term rules: $2b=a+c$ for arithmetic, $b^2=ac$ for geometric.", "Twice the middle for arithmetic. The middle squared for geometric.", kind="tip"),
                Ans("a", ["k=3:\\ \\ 10,\\ 6,\\ 2", "d=-4"], "With k equals 3 the terms are 10, 6 and 2. So d is minus 4."),
                Step(["u_2^2=u_1u_3", "(k+3)^2=(3k+1)(k-1)"], "Part b. The ratios are equal, so the middle squared is first times third.", clear=True, focus="b"),
                Why("$(k+3)^2$ is not $k^2+9$. Keep the middle term $6k$.", "k plus 3 all squared is not k squared plus 9. Keep the 6 k.", kind="trap"),
                Step(["k^2+6k+9=3k^2-2k-1", "0=2k^2-8k-10\\ \\Rightarrow\\ k^2-4k-5=0"], "Expand, collect on one side, divide by 2. Shown."),
                Ans("b", ["(k-5)(k+1)=0", "k=5\\ \\ \\mathrm{or}\\ \\ k=-1"], "Now factorise. Minus 5 and plus 1. So k is 5 or minus 1."),
                Step(["k=5:\\ \\ 16,\\ 8,\\ 4\\ \\Rightarrow\\ r=\\frac{1}{2}", "k=-1:\\ \\ -2,\\ 2,\\ -2\\ \\Rightarrow\\ r=-1"], "Part c. Put each k back in. k equals 5 gives r a half. k equals minus 1 gives r minus 1.", clear=True, focus="c"),
                Why("Always substitute back. A ratio of $-1$ is allowed, but it never converges.", "Always substitute back. A ratio of minus 1 never converges.", kind="trap"),
                Step(["|r|<1\\ \\Rightarrow\\ k=5", "S_\\infty=\\frac{16}{1-\\frac{1}{2}}=32"], "A sum to infinity needs the size of r below 1. Only k equals 5. 16 over a half is 32."),
                Ans("c", ["k=5,\\quad S_\\infty=32"], "So k is 5, and the sum to infinity is 32."),
            ],
            rule="Three terms a, b, c: arithmetic 2b = a + c. Geometric b squared = a c. Substitute back. Infinite sum needs |r| < 1.",
            say_rule="Pattern rule. Arithmetic, twice the middle. Geometric, the middle squared. Then substitute back."),

        # ------------------------------------------------------------------ Q7
        Question(num=7, kind="Logs of a geometric sequence", calc=False,
            q_lines=["A geometric sequence has $u_n=2\\times3^{n-1}$.",
                     ("a", "Show that $\\ln u_n$ is arithmetic. State its first term and $d$.", 4),
                     ("b", "Hence show that $\\sum_{n=1}^{N}\\ln u_n=N\\ln2+\\frac{N(N-1)}{2}\\ln3$.", 4),
                     ("c", "Hence, given that $u_1u_2\\cdots u_N=2^{10}\\times3^{45}$, find $N$.", 4)],
            say_q="A geometric sequence has u n equals 2 times 3 to the power n minus 1. "
                  "Part a. Show that the natural log of u n is arithmetic. State its first term and d. "
                  "Part b. Hence show that the sum of ln u n, from n equals 1 to capital N, is capital N ln 2, plus capital N times capital N minus 1 over 2, times ln 3. "
                  "Part c. Hence, given that u 1 times u 2, up to u capital N, equals 2 to the 10 times 3 to the 45, find capital N.",
            plan="Log laws turn a product into a sum, and a power into a multiplier. That makes the sequence arithmetic.",
            say_plan="Log laws turn a geometric sequence into an arithmetic one.",
            beats=[
                Step(["\\ln u_n=\\ln2+\\ln3^{n-1}", "=[[c|\\ln2]]+(n-1)[[y|\\ln3]]"], "Part a. Take the log. A product becomes a sum, and the power comes down in front.", focus="a"),
                Why("Say it has the form $u_1+(n-1)d$ with $d$ constant. That sentence is the proof.", "Say it has the form u 1 plus n minus 1 lots of a constant d. That is the proof.", kind="trap"),
                Ans("a", ["\\mathrm{arithmetic:}\\ \\ u_1=\\ln2", "d=\\ln3"], "So it is arithmetic. The first term is ln 2, and d is ln 3."),
                Step(["\\sum_{n=1}^{N}\\ln u_n=\\frac{N}{2}\\left(2\\ln2+(N-1)\\ln3\\right)", "=N\\ln2+\\frac{N(N-1)}{2}\\ln3"], "Part b. Arithmetic sum, N over 2 times 2 u 1 plus N minus 1 d. Multiply in, and we are done.", clear=True, focus="b"),
                Ans("b", ["N\\ln2+\\frac{N(N-1)}{2}\\ln3\\ \\ \\mathrm{shown}"], "So the result is shown."),
                Step(["\\ln(u_1\\cdots u_N)=\\ln u_1+\\ldots+\\ln u_N", "=\\ln\\left(2^N\\times3^{\\frac{N(N-1)}{2}}\\right)"], "Part c. A sum of logs is the log of the product. Put the multipliers back as powers.", clear=True, focus="c"),
                Step(["u_1\\cdots u_N=2^N\\times3^{\\frac{N(N-1)}{2}}=2^{10}\\times3^{45}", "N=10,\\ \\ \\mathrm{check:}\\ \\frac{10\\times9}{2}=45\\ \\checkmark"], "Match the powers of 2. N is 10. Check the 3s. 10 times 9 over 2 is 45."),
                Why("Always check the second power.", "Always check the second power.", kind="tip"),
                Ans("c", ["N=10"], "So N is 10."),
            ],
            rule="Log of a geometric sequence is arithmetic. Log of a product is the sum of the logs.",
            say_rule="Pattern rule. Logs of a geometric sequence are arithmetic."),
    ],
    outro=Outro(
        recap=[
            ("Arithmetic: clues to equations, greatest sum", "Arithmetic. Clues become equations."),
            ("Term from sums: $u_n=S_n-S_{n-1}$", "A term is a sum, take away the sum before it."),
            ("Geometric: divide terms, plus or minus r", "Geometric. Divide to find r, and remember the plus and minus."),
            ("Percent change, limit and tail", "Percent change. The tail is the limit times r to the n."),
            ("Sigma: first, last, count", "Sigma notation means first term, last term, and the count."),
            ("Three terms: $2b=a+c$ or $b^2=ac$", "Three terms in a row. Twice the middle, or the middle squared."),
            ("Logs: product to sum, power to front", "Logs turn products into sums, and powers into multipliers."),
        ],
        say_recap="Let's recap all seven types.",
        stuck=[("Arithmetic (add d) or geometric (multiply r)?", "First, is it arithmetic, add d, or geometric, multiply by r?"),
               ("What are my unknowns, and which clues give equations?", "Second, which clues give me an equation for each unknown?"),
               ("Is n a whole number? Is |r| < 1? Do I reject an answer?", "Third, is n a whole number? Is the size of r below 1? Do I reject an answer?")],
        say_stuck="When you are stuck, ask three questions.",
        say_final="Now go do the past papers."),
)
