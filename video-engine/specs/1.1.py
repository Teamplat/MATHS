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
              "and the long Section B question often comes back to it. It is worth five to sixteen marks, "
              "and the rules are short. By the end of this video, they will feel easy."),
    plan=Plan("What we'll cover", "Seven questions, seven question types.", [
        ("Arithmetic: find u1 and d, greatest sum", "First, an arithmetic sequence with two clues, and the greatest sum."),
        ("From the sum S_n to the term u_n", "Second, going from the sum formula back to the terms."),
        ("Geometric: find r, then S infinity", "Third, a geometric sequence, the plus or minus trap, and an infinite sum."),
        ("Geometric application, limit and tail", "Fourth, a calculator question on totals, limits and logs."),
        ("Sigma notation and recurring decimals", "Fifth, sigma notation, a sum over a power of two, and a recurring decimal."),
        ("Same terms: arithmetic or geometric?", "Sixth, one set of terms, used as arithmetic and then as geometric."),
        ("Logs of a geometric sequence", "And last, a long question linking logs, arithmetic and geometric."),
    ]),
    core=[
        Core("Arithmetic sequences", "Big idea one. Arithmetic means you add the same number every time.", [
            ("M:u_n=u_1+(n-1)d", "The nth term is the first term, plus n minus 1 lots of d."),
            ("M:S_n=\\frac{n}{2}\\left(2u_1+(n-1)d\\right)=\\frac{n}{2}(u_1+u_n)", "The sum is n over 2, times first plus last. Or use the long version if you do not know the last term."),
            ("A term is a difference of sums: $u_n=S_n-S_{n-1}$", "And any single term is one sum take away the sum before it."),
        ]),
        Core("Geometric sequences", "Big idea two. Geometric means you multiply by the same number every time.", [
            ("M:u_n=u_1r^{n-1}", "The nth term is u 1 times r to the power n minus 1."),
            ("M:S_n=\\frac{u_1(1-r^n)}{1-r}=\\frac{u_1(r^n-1)}{r-1}", "The sum of n terms. Use the version that keeps the top and bottom positive."),
            ("Infinite sum, only if $|r|<1$: $S_\\infty=\\frac{u_1}{1-r}$", "And if r is between minus 1 and 1, the series has a total forever. It is u 1 over 1 minus r."),
        ]),
        Core("Two moves for every question", "Big idea three. Two moves solve most exam questions.", [
            ("Clues become equations: 2 unknowns, 2 equations", "First, each clue becomes an equation. Two unknowns need two equations."),
            ("Three terms $a,b,c$: arithmetic $2b=a+c$, geometric $b^2=ac$", "Second, three terms in a row. Arithmetic means twice the middle is the outside two added. Geometric means the middle squared is the outside two multiplied."),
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
            plan="Two unknowns, so two equations. Then the sum is greatest where the terms stop being positive.",
            say_plan="Two unknowns need two equations, one from the term and one from the sum. Then, the sum is greatest when the terms stop being positive.",
            beats=[
                Step(["u_n=u_1+(n-1)d", "u_9=u_1+[[c|8]]d=30"], "Part a. Use the nth term formula for the ninth term. That gives u 1 plus 8 d equals 30.", focus="a"),
                Why("The ninth term is only 8 steps from the start. It is $n-1$ lots of $d$, not $n$.", "The ninth term is only 8 steps from the start. It is n minus 1 lots of d, not n.", kind="trap"),
                Step(["S_{12}=\\frac{12}{2}(2u_1+11d)=465", "[[:e2|2u_1+11d=77.5]]"],
                     "Now the sum formula with n equals 12. Divide both sides by 6, and that is the second equation.", hl=["e2"], clear=True),
                Why("Open the simultaneous equation solver, 2 unknowns. Row 1: 1, 8, 30. Row 2: 2, 11, 77.5.",
                    "On the calculator, open the simultaneous equation solver with 2 unknowns. Enter 1, 8, 30, on the first row, and 2, 11, 77.5 on the second.", kind="gdc"),
                Ans("a", ["u_1=58,\\quad d=-3.5"], "So the first term is 58, and d is minus 3 point 5."),
                Step(["u_n=58-3.5(n-1)", "58-3.5(n-1)<0"], "Part b. Write the nth term. We want to know when it goes below zero.", clear=True, focus="b"),
                Why("Solve $58-3.5(n-1)=0$ on the equation solver. It gives $n=17.57$.", "Use the equation solver on 58 minus 3.5 bracket n minus 1, equals zero. It gives n equals 17 point 57.", kind="gdc"),
                Step(["n=17.57\\ldots", "u_{17}=2>0,\\quad u_{18}=-1.5<0"], "n must be a whole number, so we check the terms either side. The 17th term is still 2. The 18th is minus 1.5."),
                Why("Do not round 17.57 down to 17. Check both terms. The first negative one is the next whole number up.", "Do not just round 17 point 57. Check both terms, and write them down.", kind="trap"),
                Ans("b", ["u_{18}=-1.5"], "So the first negative term is the 18th, and it is minus 1 point 5."),
                Step(["T:Terms are positive up to $u_{17}$.", "T:Adding $u_{18}$ makes the total smaller."],
                     "Part c. The sum grows while the terms are positive. It shrinks once they go negative. So we stop at the 17th term.", clear=True, focus="c"),
                Step(["S_{17}=\\frac{17}{2}(58+2)", "=510"], "Use n over 2 times first plus last. First is 58, last is 2. Seventeen over 2, times 60, is 510."),
                Why("Use $S_n=\\frac{n}{2}(u_1+u_n)$ when you know the last term. It is quicker, and you skip $d$.", "When you know the last term, use first plus last. It is quicker, and you skip d.", kind="tip"),
                Ans("c", ["S_{\\max}=S_{17}=510"], "The greatest value of S n is 510."),
            ],
            rule="Clues become equations. Greatest sum: stop at the last positive term. First negative: check both whole numbers.",
            say_rule="Pattern rule. Two unknowns, two equations. For the greatest sum, stop at the last positive term. And for the first negative term, check the whole numbers either side."),

        # ------------------------------------------------------------------ Q2
        Question(num=2, kind="From the sum S_n to the term u_n", calc=False,
            q_lines=["The sum of the first $n$ terms of an arithmetic sequence is $S_n=pn^2-2n$, where $p$ is a constant. The fifth term is $u_5=25$.",
                     ("a", "Find the value of $p$.", 3),
                     ("b", "Find an expression for $u_n$ in terms of $n$.", 4),
                     ("c", "Find the value of $u_{11}+u_{12}+\\ldots+u_{20}$.", 3)],
            say_q="The sum of the first n terms of an arithmetic sequence is S n equals p n squared minus 2 n, where p is a constant. The fifth term is 25. "
                  "Part a. Find the value of p. "
                  "Part b. Find an expression for u n in terms of n. "
                  "Part c. Find the value of u 11 plus u 12, and so on, up to u 20.",
            plan="A term is one sum take away the sum before it: u n equals S n minus S n minus 1.",
            say_plan="Here is the key trick. A term is one sum, take away the sum before it.",
            beats=[
                Step(["u_5=S_5-S_4"], "Part a. The fifth term is the sum of 5 terms, minus the sum of 4 terms.", focus="a"),
                Why("$S_5$ adds five terms and $S_4$ adds four. What is left over is exactly $u_5$.", "S 5 adds five terms, and S 4 adds four. What is left over is exactly the fifth term.", kind="why"),
                Step(["S_5=25p-10", "S_4=16p-8"], "Put n equals 5, then n equals 4, into the formula."),
                Step(["(25p-10)-(16p-8)=25", "9p-2=25\\ \\Rightarrow\\ p=3"], "Subtract, and set the answer equal to 25. Then solve for p."),
                Why("Keep the brackets round $S_4$. Minus a minus 8 becomes plus 8.", "Keep the brackets round S 4. Minus a minus 8 becomes plus 8.", kind="trap"),
                Ans("a", ["p=3"], "So p is 3."),
                Step(["S_n=3n^2-2n", "S_{n-1}=3(n-1)^2-2(n-1)"], "Part b. Do the same for any n. Replace n by n minus 1 in the formula.", clear=True, focus="b"),
                Step(["u_n=S_n-S_{n-1}", "=3n^2-2n-[3n^2-8n+5]"], "Subtract. The bracket expands to 3 n squared, minus 8 n, plus 5."),
                Step(["=[[:s1|3n^2]]-2n-[[:s2|3n^2]]+8n-5", "=6n-5"], "The n squared terms cancel. What is left is 6 n minus 5.", strike=["s1", "s2"]),
                Why("Check with $n=1$: $6-5=1$ and $S_1=3-2=1$. It matches.", "Quick check. n equals 1 gives 6 minus 5, which is 1. And S 1 is 3 minus 2, which is 1. It matches.", kind="tip"),
                Ans("b", ["u_n=6n-5"], "So u n is 6 n minus 5. That is arithmetic, with first term 1 and d equals 6."),
                Step(["u_{11}+\\ldots+u_{20}=S_{20}-S_{10}"], "Part c. Terms 11 to 20 are the sum of the first 20, minus the sum of the first 10.", clear=True, focus="c"),
                Why("Subtract $S_{10}$, not $S_{11}$. We want to keep $u_{11}$ in the answer.", "Take away S 10, not S 11. We want to keep the eleventh term.", kind="trap"),
                Step(["S_{20}=3(400)-40=1160", "S_{10}=3(100)-20=280"], "Put n equals 20, and n equals 10, into S n."),
                Ans("c", ["1160-280=880"], "So the sum is 1160 minus 280, which is 880."),
            ],
            rule="u_n = S_n minus S_(n-1). Terms j to k: S_k minus S_(j-1).",
            say_rule="Pattern rule. A term is S n minus S n minus 1. And for terms j to k, take S k, minus S of j minus 1."),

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
            say_plan="We do not know u 1, so we divide the two terms. That cancels u 1 and leaves r squared.",
            beats=[
                Step(["u_3=u_1r^2=18", "u_5=u_1r^4=2"], "Part a. Write both terms using u 1 and r. The power is n minus 1.", focus="a"),
                Step(["\\frac{u_5}{u_3}=\\frac{u_1r^4}{u_1r^2}=r^2", "r^2=\\frac{2}{18}=\\frac{1}{9}"], "Divide the second by the first. The u 1 cancels, and r squared is left."),
                Why("Dividing kills the unknown $u_1$. Two terms two places apart always give $r^2$.", "Dividing kills the unknown u 1. Two terms, two places apart, always give r squared.", kind="why"),
                Step(["r=\\pm\\frac{1}{3}"], "Take the square root of one ninth. That gives plus or minus one third."),
                Why("A square root gives two answers. Forgetting the negative root loses marks.", "This is where people lose marks. A square root gives two answers, plus and minus.", kind="trap"),
                Ans("a", ["r=\\frac{1}{3}\\ \\ \\mathrm{or}\\ \\ r=-\\frac{1}{3}"], "So r is one third, or minus one third."),
                Step(["u_1r^2=18\\ \\Rightarrow\\ u_1>0", "u_4=u_1r^3<0\\ \\Rightarrow\\ r=-\\frac{1}{3}"],
                     "Part b. Since u 1 times r squared is 18, u 1 must be positive. Then u 4 is negative only when r is negative.", clear=True, focus="b"),
                Step(["u_1\\left(\\frac{1}{9}\\right)=18", "u_1=162"], "Put r squared equals one ninth into the third term equation. So u 1 is 162."),
                Step(["|r|=\\frac{1}{3}<1\\ \\Rightarrow\\ S_\\infty\\ \\mathrm{exists}", "S_\\infty=\\frac{162}{1-(-\\frac{1}{3})}=\\frac{162}{\\frac{4}{3}}=\\frac{243}{2}"],
                     "The ratio is between minus 1 and 1, so the sum to infinity exists. One minus minus a third is four thirds. 162 times three over four is 243 over 2."),
                Why("Write $|r|<1$ before using $S_\\infty$. And $1-(-\\frac{1}{3})=\\frac{4}{3}$, not $\\frac{2}{3}$.", "Write that the size of r is below 1. And watch the signs. One minus minus a third is four thirds, not two thirds.", kind="trap"),
                Ans("b", ["u_1=162", "S_\\infty=\\frac{243}{2}"], "So u 1 is 162, and the sum to infinity is 243 over 2."),
                Step(["u_4=162\\left(-\\frac{1}{3}\\right)^3=-6", "\\mathrm{new\\ series:}\\ \\ u_1=-6,\\ r=-\\frac{1}{3}"],
                     "Part c. From u 4 onwards, it is a new geometric series. Its first term is u 4, which is minus 6. The ratio is the same.", clear=True, focus="c"),
                Step(["S=\\frac{-6}{1-(-\\frac{1}{3})}=\\frac{-6}{\\frac{4}{3}}", "=-\\frac{9}{2}"], "Minus 6, over four thirds, is minus 9 over 2."),
                Why("Check: $S_\\infty-(162-54+18)=121.5-126=-4.5$. Same answer.", "A quick check. Take the first three terms off the total. 121.5 minus 126 is minus 4.5. It matches.", kind="tip"),
                Ans("c", ["-\\frac{9}{2}"], "The sum is minus 9 over 2."),
            ],
            rule="Terms k places apart: divide to get r to the power k, and remember plus or minus. Check |r|<1 before S infinity.",
            say_rule="Pattern rule. Divide two terms to get r to a power. Remember plus and minus. Then check the size of r is below 1 before using the infinite sum."),

        # ------------------------------------------------------------------ Q4
        Question(num=4, kind="Geometric application: total, limit and tail", calc=True,
            q_lines=["A factory emits $500$ tonnes of carbon dioxide in its first year. Each year after that, emissions fall by $12\\%$ of the previous year's value.",
                     ("a", "Find the emissions in year 8.", 2),
                     ("b", "Find the total emissions in the first 10 years.", 2),
                     ("c", "Show that the total emissions can never exceed $4170$ tonnes, to 3 significant figures.", 3),
                     ("d", "Let $S_n$ be the total after $n$ years. Find the least $n$ such that $S_\\infty-S_n<100$.", 4)],
            say_q="A factory emits 500 tonnes of carbon dioxide in its first year. Each year after that, emissions fall by 12 percent of the previous year's value. "
                  "Part a. Find the emissions in year 8. "
                  "Part b. Find the total emissions in the first 10 years. "
                  "Part c. Show that the total emissions can never exceed 4170 tonnes, to 3 significant figures. "
                  "Part d. Let S n be the total after n years. Find the least n such that S infinity minus S n is less than 100.",
            diagram=D4,
            plan="A percentage fall is a geometric sequence with r equals 1 minus the percentage. Then use the right formula for each part.",
            say_plan="A percentage fall means geometric. We multiply by 1 minus the percentage each year. Then we pick the right formula for each part.",
            beats=[
                Step(["u_1=500,\\quad r=1-0.12=[[c|0.88]]"], "Part a. Fall by 12 percent means we keep 88 percent. So r is 0.88, and the first term is 500.", focus="a"),
                Why("A 12% fall is times $0.88$. It is not times $0.12$.", "A 12 percent fall means times 0.88. It is not times 0.12.", kind="trap"),
                Step(["u_8=500\\times0.88^{7}", "=204.34\\ldots"], "Year 8 is the 8th term, so the power is 7. The calculator gives 204.34."),
                Ans("a", ["204\\ \\mathrm{tonnes}\\ \\ (3\\ \\mathrm{s.f.})"], "So the emissions in year 8 are 204 tonnes."),
                Step(["S_{10}=\\frac{500(1-0.88^{10})}{1-0.88}", "=3006.2\\ldots"], "Part b. Use the sum formula. With r below 1, it is 1 minus r to the n, over 1 minus r.", clear=True, focus="b"),
                Why("Type: 500 (1 − 0.88^10) ÷ (1 − 0.88). Put brackets on the top and on the bottom.", "On the calculator, use brackets on the top and on the bottom. 500, bracket, 1 minus 0.88 to the 10, close bracket, divided by bracket, 1 minus 0.88, close bracket.", kind="gdc"),
                Ans("b", ["3010\\ \\mathrm{tonnes}\\ \\ (3\\ \\mathrm{s.f.})"], "So the total is 3010 tonnes, to 3 significant figures."),
                Step(["|r|=0.88<1\\ \\Rightarrow\\ S_\\infty\\ \\mathrm{exists}", "S_\\infty=\\frac{500}{1-0.88}=\\frac{500}{0.12}"], "Part c. The ratio is between minus 1 and 1, so the total has a limit. Use u 1 over 1 minus r.", clear=True, focus="c"),
                Step(["=4166.67\\ldots\\approx4170", "S_n<S_\\infty<4170"], "That is 4166.67, which is 4170 to 3 significant figures. Every partial sum is below the limit, so it never exceeds 4170."),
                Why("Write $|r|<1$ first. It is the reason $S_\\infty$ exists, and the mark scheme looks for it.", "Write down that the size of r is below 1. It is the reason the limit exists, and there is a mark for it.", kind="tip"),
                Ans("c", ["S_\\infty=4166.67\\ldots", "\\approx4170\\ \\ \\mathrm{shown}"], "So the limit is 4166.67, and the total never exceeds 4170."),
                Step(["S_\\infty-S_n=\\frac{500}{0.12}-\\frac{500(1-0.88^n)}{0.12}", "=\\frac{500}{0.12}\\times0.88^n"], "Part d. Subtract. What is left is the tail, and it simplifies to the limit times 0.88 to the n.", clear=True, focus="d"),
                Why("The tail after $n$ terms is always $S_\\infty\\,r^n$. Remember this shortcut.", "The tail after n terms is always the limit times r to the n. Remember this shortcut.", kind="tip"),
                Step(["4166.67\\times0.88^n<100", "0.88^n<0.024"], "We want the tail under 100. Divide both sides by 4166.67."),
                Diag("Here is the picture. The tail falls, and we want the first whole number where it is under the green line.", n=3),
                Why("Graph $y=4166.67\\times0.88^x$ and $y=100$. Intersect: $x=29.18$. Or scroll a table.", "On the calculator, graph y equals 4166.67 times 0.88 to the x, and y equals 100. The intersection is at x equals 29.18. Or scroll a table.", kind="gdc"),
                Step(["n>29.18\\ldots\\ \\Rightarrow\\ n=30"], "n must be a whole number, and n must be bigger than 29.18. So we round up to 30."),
                Why("Always round UP for 'least $n$'. Check: $n=29$ gives 102, and $n=30$ gives 90.", "Always round up for the least n. Check it. n equals 29 gives a tail of 102, which is too big. n equals 30 gives 90.", kind="trap"),
                Ans("d", ["n=30"], "So the least n is 30."),
            ],
            rule="Percent fall: r = 1 − p. Limit: u1 over 1−r. Tail after n terms: S∞ r^n. Round up for 'least n'.",
            say_rule="Pattern rule. A percent fall means r is 1 minus the percentage. The limit is u 1 over 1 minus r. The tail is the limit times r to the n. And round up for the least n."),

        # ------------------------------------------------------------------ Q5
        Question(num=5, kind="Sigma notation and recurring decimals", calc=False,
            q_lines=[("a", "Evaluate $\\sum_{k=3}^{20}(5k-2)$.", 3),
                     ("b", "Find the least $n$ such that $\\sum_{k=1}^{n}3\\times2^{k-1}>5000$.", 4),
                     ("c", "The decimal $0.3181818\\ldots$ has the digits 18 repeating for ever. Use a geometric series to write it as a fraction in its simplest form.", 4)],
            say_q="Part a. Evaluate the sum from k equals 3 to 20, of 5 k minus 2. "
                  "Part b. Find the least n such that the sum from k equals 1 to n, of 3 times 2 to the power k minus 1, is greater than 5000. "
                  "Part c. The decimal 0.3181818 and so on, has the digits 1, 8 repeating forever. Use a geometric series to write it as a fraction in its simplest form.",
            plan="Read sigma as: first term, last term, how many terms. Then pick arithmetic or geometric.",
            say_plan="Read each sigma as three things. The first term, the last term, and how many terms. Then decide, arithmetic or geometric.",
            beats=[
                Step(["\\sum_{k=3}^{20}(5k-2)=13+18+\\ldots+98"], "Part a. Read the sigma as a list. Start at k equals 3, so the first term is 13. Finish at k equals 20, so the last term is 98.", focus="a"),
                Step(["n=20-3+1=18"], "Now count the terms. 20 minus 3, plus 1, is 18."),
                Why("The count is not 20. Starting at 3 loses two terms. Use top minus bottom plus 1.", "The count is not 20. Starting at 3 loses two terms. Use top, minus bottom, plus 1.", kind="trap"),
                Step(["S_{18}=\\frac{18}{2}(13+98)", "=9\\times111=999"], "Use n over 2 times first plus last. Nine times 111 is 999."),
                Ans("a", ["999"], "The sum is 999."),
                Step(["u_1=3,\\quad r=2", "S_n=\\frac{3(2^n-1)}{2-1}=3(2^n-1)"], "Part b. The first term is 3, and the ratio is 2. When r is bigger than 1, use r to the n minus 1, over r minus 1.", clear=True, focus="b"),
                Step(["3(2^n-1)>5000", "2^n>\\frac{5003}{3}=1667.67\\ldots"], "Divide by 3, then add 1. We need 2 to the n to be bigger than about 1668."),
                Step(["2^{10}=1024<1668", "2^{11}=2048>1668"], "No calculator, so use powers of 2. 2 to the 10 is 1024, too small. 2 to the 11 is 2048, big enough."),
                Why("Learn the powers of 2 up to $2^{12}=4096$. Paper 1 loves them.", "Learn the powers of 2 up to 2 to the 12, which is 4096. Paper 1 loves them.", kind="tip"),
                Ans("b", ["n=11"], "So the least n is 11."),
                Step(["0.3181818\\ldots=0.3+(0.018+0.00018+0.0000018+\\ldots)"], "Part c. Split off the part that does not repeat, which is 0.3. What is left is a geometric series.", clear=True, focus="c"),
                Step(["u_1=0.018,\\quad r=0.01", "S_\\infty=\\frac{0.018}{0.99}=\\frac{18}{990}=\\frac{1}{55}"], "The first term is 0.018. Each term is 100 times smaller, so r is 0.01. The sum is 0.018 over 0.99, which simplifies to one over 55."),
                Why("The ratio is $0.01$, not $0.18$. Two repeating digits means shift two places, so divide by 100.", "The ratio is 0.01, not 0.18. Two repeating digits means shift two places, so divide by 100.", kind="trap"),
                Step(["0.3+\\frac{1}{55}=\\frac{33}{110}+\\frac{2}{110}", "=\\frac{35}{110}=\\frac{7}{22}"], "Now add back the 0.3. Use a common denominator of 110. That gives 35 over 110, which is 7 over 22."),
                Ans("c", ["\\frac{7}{22}"], "So the decimal is 7 over 22."),
            ],
            rule="Sigma: first term, last term, count = top minus bottom plus 1. Recurring decimal: split off the start, then S infinity.",
            say_rule="Pattern rule. For sigma, find the first term, the last term, and the count, which is top minus bottom plus 1. For recurring decimals, split off the start, then use the infinite sum."),

        # ------------------------------------------------------------------ Q6
        Question(num=6, kind="Same terms: arithmetic or geometric?", calc=False,
            q_lines=["The expressions $3k+1$, $k+3$ and $k-1$ are the first three terms of a sequence, where $k$ is a constant.",
                     ("a", "Given that the sequence is arithmetic, find $k$ and $d$.", 3),
                     ("b", "Given instead that it is geometric, show that $k^2-4k-5=0$.", 3),
                     ("c", "Find the possible values of $k$, and $r$ for each.", 3),
                     ("d", "One value of $k$ gives a sum to infinity. Say which, with a reason, and find it.", 3),
                     ("e", "Find the sum of the first 20 terms of the sequence in part (a).", 2)],
            say_q="The expressions 3 k plus 1, k plus 3, and k minus 1, are the first three terms of a sequence, where k is a constant. "
                  "Part a. Given that the sequence is arithmetic, find k and d. "
                  "Part b. Given instead that it is geometric, show that k squared minus 4 k minus 5 equals zero. "
                  "Part c. Find the possible values of k, and r for each. "
                  "Part d. One value of k gives a sum to infinity. Say which, with a reason, and find it. "
                  "Part e. Find the sum of the first 20 terms of the sequence in part a.",
            plan="Three terms in a row: use the middle term rule. Twice the middle for arithmetic, the middle squared for geometric.",
            say_plan="Three terms in a row means the middle term rule. Twice the middle for arithmetic. The middle squared for geometric.",
            beats=[
                Step(["u_2-u_1=u_3-u_2", "2u_2=u_1+u_3"], "Part a. In an arithmetic sequence the gaps are equal. So twice the middle term equals the first plus the third.", focus="a"),
                Step(["2(k+3)=(3k+1)+(k-1)", "2k+6=4k\\ \\Rightarrow\\ k=3"], "Substitute, and collect the k terms. 2 k plus 6 equals 4 k. So k is 3."),
                Step(["\\mathrm{terms:}\\ \\ 10,\\ 6,\\ 2", "d=6-10=-4"], "Put k equals 3 back in. The terms are 10, 6 and 2. So d is minus 4."),
                Ans("a", ["k=3,\\quad d=-4"], "So k is 3, and d is minus 4."),
                Step(["\\frac{u_2}{u_1}=\\frac{u_3}{u_2}", "u_2^2=u_1u_3"], "Part b. In a geometric sequence the ratios are equal. Cross multiply, and the middle term squared equals first times third.", clear=True, focus="b"),
                Step(["(k+3)^2=(3k+1)(k-1)", "k^2+6k+9=3k^2-2k-1"], "Substitute, and expand both sides."),
                Why("$(k+3)^2$ is not $k^2+9$. Expand it fully, and keep the middle term $6k$.", "Expand the square fully. k plus 3, all squared, is not k squared plus 9. Keep the middle term 6 k.", kind="trap"),
                Step(["0=2k^2-8k-10", "k^2-4k-5=0"], "Move everything to one side, and divide by 2. That is exactly what we were asked to show."),
                Ans("b", ["k^2-4k-5=0\\ \\ \\mathrm{shown}"], "So we have shown that k squared minus 4 k minus 5 is zero."),
                Step(["(k-5)(k+1)=0", "k=5\\ \\ \\mathrm{or}\\ \\ k=-1"], "Part c. Factorise. We need two numbers that multiply to minus 5 and add to minus 4. Those are minus 5 and plus 1.", clear=True, focus="c"),
                Step(["k=5:\\ \\ 16,\\ 8,\\ 4\\ \\Rightarrow\\ r=\\frac{1}{2}", "k=-1:\\ \\ -2,\\ 2,\\ -2\\ \\Rightarrow\\ r=-1"], "Put each k back in to get the terms. For k equals 5, r is a half. For k equals minus 1, r is minus 1."),
                Why("Always substitute back to get $r$. A ratio of $-1$ is allowed, but it will not converge.", "Always substitute back to find r. A ratio of minus 1 is allowed, but it will not converge.", kind="trap"),
                Ans("c", ["k=5,\\ r=\\frac{1}{2}", "k=-1,\\ r=-1"], "So k is 5 with r a half, or k is minus 1 with r minus 1."),
                Step(["\\mathrm{need}\\ |r|<1", "k=5:\\ |r|=\\frac{1}{2}\\ \\checkmark", "k=-1:\\ |r|=1\\ \\times"], "Part d. A sum to infinity needs r between minus 1 and 1. A half works. Minus 1 does not, because the terms just flip between minus 2 and 2.", clear=True, focus="d"),
                Step(["S_\\infty=\\frac{16}{1-\\frac{1}{2}}=32"], "With k equals 5, the first term is 16. 16 divided by a half is 32."),
                Ans("d", ["k=5,\\quad S_\\infty=32"], "So k is 5, and the sum to infinity is 32."),
                Step(["u_1=10,\\ d=-4,\\ n=20", "S_{20}=\\frac{20}{2}\\left(2(10)+19(-4)\\right)"], "Part e. Back to the arithmetic one. First term 10, d minus 4, and 20 terms. Use n over 2, times 2 u 1 plus n minus 1 d.", clear=True, focus="e"),
                Step(["=10(20-76)=10(-56)", "=-560"], "20 minus 76 is minus 56. Times 10 is minus 560."),
                Ans("e", ["S_{20}=-560"], "So the sum of 20 terms is minus 560."),
            ],
            rule="Three terms a, b, c: arithmetic 2b = a + c. Geometric b squared = a c. Substitute back. Infinite sum needs |r| < 1.",
            say_rule="Pattern rule. Arithmetic means twice the middle equals the outside two added. Geometric means the middle squared equals the outside two multiplied. Then substitute back, and check the size of r."),

        # ------------------------------------------------------------------ Q7
        Question(num=7, kind="Logs of a geometric sequence", calc=False,
            q_lines=["A geometric sequence has $u_n=2\\times3^{n-1}$.",
                     ("a", "Show that $\\ln u_n$ is an arithmetic sequence, and state its first term and common difference.", 4),
                     ("b", "Hence show that $\\sum_{n=1}^{N}\\ln u_n=N\\ln2+\\frac{N(N-1)}{2}\\ln3$.", 4),
                     ("c", "Given that $u_1u_2\\cdots u_N=2^{10}\\times3^{45}$, find $N$.", 3),
                     ("d", "Find $\\sum_{n=1}^{\\infty}\\frac{1}{u_n}$.", 3)],
            say_q="A geometric sequence has u n equals 2 times 3 to the power n minus 1. "
                  "Part a. Show that the natural log of u n is an arithmetic sequence, and state its first term and common difference. "
                  "Part b. Hence show that the sum from n equals 1 to capital N of the natural log of u n, equals capital N ln 2, plus capital N times capital N minus 1, over 2, times ln 3. "
                  "Part c. Given that the product u 1 times u 2, and so on up to u capital N, equals 2 to the 10 times 3 to the 45, find capital N. "
                  "Part d. Find the sum to infinity of 1 over u n.",
            plan="Log laws turn a product into a sum, and a power into a multiplier. That makes the sequence arithmetic.",
            say_plan="Log laws are the key. A product becomes a sum, and a power comes down to the front. That turns a geometric sequence into an arithmetic one.",
            beats=[
                Step(["\\ln u_n=\\ln\\left(2\\times3^{n-1}\\right)", "=\\ln2+\\ln3^{n-1}"], "Part a. Take the log of the nth term. The log of a product is a sum of two logs.", focus="a"),
                Step(["=\\ln2+(n-1)\\ln3"], "Now the power law. The power n minus 1 comes down in front of ln 3."),
                Why("Log laws are the whole trick. Product becomes sum. Power comes to the front.", "Log laws are the whole trick. A product becomes a sum. A power comes to the front.", kind="tip"),
                Step(["\\mathrm{form:}\\ \\ u_1+(n-1)d", "\\ln u_n=[[c|\\ln2]]+(n-1)[[y|\\ln3]]"], "This matches the arithmetic form. The first term is ln 2, and the common difference is ln 3."),
                Why("To prove arithmetic, say it has the form $u_1+(n-1)d$ with $d$ constant. Or show $\\ln u_{n+1}-\\ln u_n$ is constant.", "To prove it is arithmetic, say it has that form with a constant d. That sentence is the proof.", kind="trap"),
                Ans("a", ["\\mathrm{arithmetic:}\\ \\ \\mathrm{first\\ term}\\ \\ln2", "d=\\ln3"], "So it is arithmetic. The first term is ln 2, and d is ln 3."),
                Step(["\\sum_{n=1}^{N}\\ln u_n=\\frac{N}{2}\\left(2\\ln2+(N-1)\\ln3\\right)"], "Part b. This is the sum of an arithmetic sequence. Use N over 2, times 2 u 1 plus N minus 1 d.", clear=True, focus="b"),
                Step(["=N\\ln2+\\frac{N(N-1)}{2}\\ln3"], "Multiply N over 2 into the bracket. 2 ln 2 times N over 2 is N ln 2. That is the result we had to show."),
                Ans("b", ["N\\ln2+\\frac{N(N-1)}{2}\\ln3\\ \\ \\mathrm{shown}"], "So the result is shown."),
                Step(["\\ln(u_1u_2\\cdots u_N)=\\ln u_1+\\ln u_2+\\ldots+\\ln u_N"], "Part c. The log of a product is the sum of the logs. So the sum from part b is the log of the product.", clear=True, focus="c"),
                Step(["\\ln(u_1\\cdots u_N)=\\ln\\left(2^N\\times3^{\\frac{N(N-1)}{2}}\\right)", "u_1\\cdots u_N=2^N\\times3^{\\frac{N(N-1)}{2}}"], "Put the multipliers back as powers inside one log. So the product is 2 to the N, times 3 to the N times N minus 1, over 2."),
                Step(["2^N=2^{10}\\ \\Rightarrow\\ N=10", "\\mathrm{check:}\\ \\frac{10\\times9}{2}=45\\ \\checkmark"], "Match the powers of 2. That gives N equals 10. Then check the power of 3. 10 times 9 over 2 is 45. It works."),
                Why("Always check the second power. It proves both parts match.", "Always check the second power. It shows both parts match.", kind="tip"),
                Ans("c", ["N=10"], "So N is 10."),
                Step(["\\frac{1}{u_n}=\\frac{1}{2}\\left(\\frac{1}{3}\\right)^{n-1}", "u_1=\\frac{1}{2},\\quad r=\\frac{1}{3}"], "Part d. The reciprocals are also geometric. The first term is a half, and the ratio is a third.", clear=True, focus="d"),
                Step(["|r|<1\\ \\Rightarrow\\ S_\\infty=\\frac{\\frac{1}{2}}{1-\\frac{1}{3}}=\\frac{\\frac{1}{2}}{\\frac{2}{3}}", "=\\frac{3}{4}"], "The size of r is below 1, so it converges. A half, divided by two thirds, is three quarters."),
                Ans("d", ["\\frac{3}{4}"], "So the sum to infinity is three quarters."),
            ],
            rule="Log of a geometric sequence is arithmetic. Log of a product is the sum of logs. Reciprocals of geometric: ratio 1 over r.",
            say_rule="Pattern rule. The log of a geometric sequence is arithmetic. The log of a product is the sum of logs. And the reciprocals of a geometric sequence have ratio 1 over r."),
    ],
    outro=Outro(
        recap=[
            ("Arithmetic: clues to equations, greatest sum", "Arithmetic. Turn clues into two equations. For the greatest sum, stop at the last positive term."),
            ("Term from sums: $u_n=S_n-S_{n-1}$", "A term is a sum, take away the sum before it."),
            ("Geometric: divide terms, plus or minus r", "Geometric. Divide to find r, and remember the plus and minus."),
            ("Percent change, limit and tail", "Percent change means r is 1 plus or minus the percentage. The tail is the limit times r to the n."),
            ("Sigma: first, last, count", "Sigma notation means first term, last term, and the count."),
            ("Three terms: $2b=a+c$ or $b^2=ac$", "Three terms in a row. Twice the middle, or the middle squared."),
            ("Logs: product to sum, power to front", "Logs turn products into sums, and powers into multipliers."),
        ],
        say_recap="Let's recap all seven types.",
        stuck=[("Arithmetic (add d) or geometric (multiply r)?", "First, is it arithmetic, where we add d, or geometric, where we multiply by r?"),
               ("What are my unknowns, and which clues give equations?", "Second, what are the unknowns, and which clues give me an equation for each one?"),
               ("Is n a whole number? Is |r| < 1? Do I reject an answer?", "Third, must n be a whole number? Is the size of r below 1? Do I need to reject an answer?")],
        say_stuck="When you are stuck, ask three questions.",
        say_final="Now go do the past papers."),
)
