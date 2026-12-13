from engine.api import *

VIDEO = Video(
    id="1.5", title="Counting Principles", chip="1.5 · Number & Algebra",
    hook=Hook("Counting Principles", "Permutations, combinations and the tricks examiners love",
              "Counting principles. Almost every paper has one question on this, often for five to seven marks, and many of them are calculator questions. "
              "The maths is just multiplying and choosing. The skill is spotting the pattern. By the end, you will."),
    plan=Plan("What we'll cover", "Six questions, in five groups.", [
        ("Choosing a group", "First, choosing a group, with total minus bad."),
        ("Together, apart and order", "Second, people in a row, together, and in order."),
        ("Digits and number codes", "Third, building numbers, and the zero trap."),
        ("Solve for n", "Fourth, equations with n P r and n choose r."),
        ("Gaps and blocks", "Fifth, no two next to each other."),
        ("Choose, then arrange", "And last, a long question that mixes it all."),
    ]),
    core=[
        Core("Order matters or not?", "Big idea one. Always ask this first.", [
            ("Order matters: $^nP_r=\\frac{n!}{(n-r)!}$", "If order matters, it is n P r. Seats, codes, positions."),
            ("Order does not matter: $\\binom{n}{r}=\\frac{n!}{r!(n-r)!}$", "If order does not matter, it is n choose r. Teams, committees, hands."),
            ("Choose first, then arrange: $\\binom{n}{r}\\times r!=\\ ^nP_r$", "Choosing and then arranging gives you n P r."),
        ]),
        Core("Multiply for AND, add for OR", "Big idea two.", [
            ("Step then step: multiply", "If one thing happens and then another, multiply the ways."),
            ("Separate cases: add", "If there are separate cases that cannot overlap, add them."),
        ]),
        Core("Three counting tricks", "Big idea three.", [
            ("At least, or never together: total minus bad", "When the bad case is small, do total minus bad."),
            ("Together: glue into one block", "Glue people into a block, arrange the block, then arrange inside it."),
            ("Apart: place the others first, use the gaps", "Place the others first, then slot people into the gaps."),
        ]),
    ],
    questions=[
        # ---------------------------------------------------------- Q1
        Question(num=1, kind="Choosing a group", calc=False,
            q_lines=["A club has $6$ boys and $5$ girls. A committee of $5$ people is chosen.",
                     ("a", "Find the number of possible committees.", 1),
                     ("b", "Find the number with exactly $2$ girls.", 3),
                     ("c", "Ana and Ben are in the club. Find the number of committees that do not contain both of them.", 3)],
            say_q="A club has 6 boys and 5 girls. A committee of 5 people is chosen. Part a. Find the number of possible committees. "
                  "Part b. Find the number with exactly 2 girls. "
                  "Part c. Ana and Ben are in the club. Find the number of committees that do not contain both of them.",
            plan="Order does not matter, so use n choose r. For 'not both', do total minus both.",
            say_plan="A committee has no order, so we use n choose r. For not both, we do total minus both.",
            beats=[
                Step(["\\binom{11}{5}=\\frac{11\\times10\\times9\\times8\\times7}{5\\times4\\times3\\times2\\times1}"], "Eleven people, choose five. Order does not matter.", focus="a"),
                Why("Write the choose line first. It earns the method mark even if you slip later.", "Write the choose line first. It is a method mark.", kind="tip"),
                Ans("a", ["462"], "That is 462 committees."),
                Step(["\\binom{5}{2}\\times\\binom{6}{3}", "=10\\times20"], "Part b. Choose 2 of the 5 girls, and AND choose 3 of the 6 boys. We multiply.", clear=True, focus="b"),
                Why("Two girls and three boys makes five. Check the numbers add up to the committee size.", "Two girls plus three boys makes five. Always check that.", kind="trap"),
                Ans("b", ["200"], "So 200 committees."),
                Step(["\\mathrm{both\\ in:}\\ \\binom{9}{3}=84"], "Part c. Count the bad ones. If Ana and Ben are both in, we choose the other 3 from the remaining 9.", clear=True, focus="c"),
                Why("The two are already placed. Only 3 seats are left, and only 9 people.", "Two are already in, so only 3 places and 9 people remain.", kind="why"),
                Step(["462-84=378"], "Total minus both."),
                Ans("c", ["378"], "So 378 committees."),
            ],
            rule="Order does not matter: n choose r. Not both, at least one: total minus the bad case.",
            say_rule="Pattern rule. No order means n choose r. For not both, do total minus the bad case."),

        # ---------------------------------------------------------- Q2
        Question(num=2, kind="People in a row: together and order", calc=True,
            q_lines=["Nine friends, including Ana and Ben, stand in a row for a photo.",
                     ("a", "Find the number of ways they can stand if Ana and Ben stand next to each other.", 3),
                     ("b", "Find the number of ways they can stand if Ana and Ben are not next to each other.", 2),
                     ("c", "Find the number of ways in which Ana stands somewhere to the left of Ben.", 2)],
            say_q="Nine friends, including Ana and Ben, stand in a row for a photo. "
                  "Part a. Find the number of ways they can stand if Ana and Ben stand next to each other. "
                  "Part b. Find the number of ways if Ana and Ben are not next to each other. "
                  "Part c. Find the number of ways in which Ana stands somewhere to the left of Ben.",
            plan="Glue the pair into one block. Not together is total minus together. Left of is half.",
            say_plan="Next to each other means glue them into a block. Not together is total minus together. And left of is exactly half.",
            beats=[
                Step(["\\mathrm{Block\\ (Ana,\\ Ben)\\ +\\ 7\\ others}=8\\ \\mathrm{objects}"], "Glue Ana and Ben into one block. Now there are 8 objects.", focus="a"),
                Step(["8!\\ \\times\\ 2"], "Arrange the 8 objects. Then the pair can sit Ana Ben or Ben Ana, so times 2."),
                Why("Forgetting the 2 inside the block is the most common lost mark.", "Do not forget the 2 orders inside the block. This is where people lose marks.", kind="trap"),
                Why("Type 8, then the factorial key, then times 2. Press equals.", "On the calculator, type 8, factorial, times 2.", kind="gdc"),
                Ans("a", ["2\\times8!=80\\,640"], "So 80 640 ways."),
                Step(["9!-80\\,640", "=362\\,880-80\\,640"], "Part b. Total ways is 9 factorial. Take away the together ways.", clear=True, focus="b"),
                Ans("b", ["282\\,240"], "So 282 240 ways."),
                Step(["\\mathrm{Ana\\ left\\ of\\ Ben}\\ =\\ \\frac{9!}{2}"], "Part c. Swap Ana and Ben in any arrangement and you flip left and right. So exactly half of all arrangements have Ana on the left.", clear=True, focus="c"),
                Why("Pairs of arrangements: one has Ana left, one has Ana right. No need to count positions.", "Every arrangement pairs up with its swap. So the answer is half.", kind="tip"),
                Ans("c", ["\\frac{362\\,880}{2}=181\\,440"], "So 181 440 ways."),
            ],
            rule="Next to each other: glue into a block, times the orders inside. 'Left of': half of the total.",
            say_rule="Pattern rule. Next to each other means a block, times the orders inside it. Left of means half of the total."),

        # ---------------------------------------------------------- Q3
        Question(num=3, kind="Number codes and the zero trap", calc=True,
            q_lines=["Five-digit numbers are made from the digits $0$ to $9$. No digit is used more than once, and the first digit cannot be $0$.",
                     ("a", "Find how many such numbers there are.", 2),
                     ("b", "Find how many of these numbers are even.", 4),
                     ("c", "Find how many have digits that strictly decrease from left to right.", 2)],
            say_q="Five digit numbers are made from the digits 0 to 9. No digit is used more than once, and the first digit cannot be 0. "
                  "Part a. Find how many such numbers there are. Part b. Find how many of these numbers are even. "
                  "Part c. Find how many have digits that strictly decrease from left to right.",
            plan="Fill the slots one at a time. For even, split into last digit zero or not zero.",
            say_plan="Fill the slots one at a time. For even, split into two cases, because zero is special.",
            beats=[
                Step(["9\\times9\\times8\\times7\\times6"], "Fill the five slots. The first digit has 9 choices, not 10, since it cannot be 0.", focus="a"),
                Why("After the first digit, zero is allowed again. So the second slot has 9 choices, not 8.", "The second slot has 9 choices. Zero is back in, and one digit is used.", kind="trap"),
                Ans("a", ["27\\,216"], "So 27 216 numbers."),
                Step(["\\mathrm{Case\\ 1:\\ last\\ digit\\ 0}", "9\\times8\\times7\\times6=3024"], "Part b. The last digit decides it, so start there. Case one, the last digit is 0. The other four slots are free.", clear=True, focus="b"),
                Step(["\\mathrm{Case\\ 2:\\ last\\ digit\\ 2,4,6,8}", "[[c|4]]\\times8\\times8\\times7\\times6=10\\,752"], "Case two, the last digit is 2, 4, 6 or 8. That is 4 choices. The first digit cannot be 0 or the last digit, so 8 choices."),
                Why("Fill the restricted slots first: last digit, then first digit, then the rest.", "Always fill the most restricted slots first.", kind="tip"),
                Step(["3024+10\\,752"], "The cases cannot overlap, so we add."),
                Ans("b", ["13\\,776"], "So 13 776 even numbers."),
                Step(["\\mathrm{Choose\\ 5\\ digits\\ from\\ 10}", "\\binom{10}{5}"], "Part c. Pick any 5 digits. Then there is only one way to put them in decreasing order. So order is decided, and it is just n choose r.", clear=True, focus="c"),
                Why("Zero would be last in a decreasing number, so the first digit is never zero. Nothing to fix.", "A zero would sit at the end, so the first digit is never zero.", kind="why"),
                Ans("c", ["\\binom{10}{5}=252"], "So 252 numbers."),
            ],
            rule="Fill slots, restricted first. Split into cases when zero or evenness matters. Forced order means n choose r.",
            say_rule="Pattern rule. Fill the slots, restricted ones first. Split into cases for zero or even. A forced order means n choose r."),

        # ---------------------------------------------------------- Q4
        Question(num=4, kind="Equations with n P r and n choose r", calc=False,
            q_lines=["A school council has $n$ members, where $n\\geq 3$. A chairperson and a secretary are chosen, in that order, in $156$ ways.",
                     ("a", "Show that $n^2-n-156=0$ and find $n$.", 4),
                     "A second council has $m$ members. The number of ways to choose a team of $3$ is twice the number of ways to choose a chairperson and a secretary.",
                     ("b", "Find $m$.", 4)],
            say_q="A school council has n members, where n is at least 3. A chairperson and a secretary are chosen, in that order, in 156 ways. "
                  "Part a. Show that n squared minus n minus 156 equals zero, and find n. "
                  "A second council has m members. The number of ways to choose a team of 3 is twice the number of ways to choose a chairperson and a secretary. Part b. Find m.",
            plan="Write each count with factorials, cancel, and solve. Reject any answer that does not fit.",
            say_plan="Write each count as a product, cancel, and solve. Then reject any answer that does not fit.",
            beats=[
                Step(["^nP_2=n(n-1)=156"], "Chair then secretary: order matters. So it is n P 2, which is n times n minus 1.", focus="a"),
                Why("Do not use the factorial key here. Write n times n minus 1 straight away.", "Write n P 2 as n times n minus 1. No factorials needed.", kind="tip"),
                Step(["n^2-n-156=0", "(n-13)(n+12)=0"], "Expand to get the equation. Then factorise. 13 times 12 is 156."),
                Why("Reject $n=-12$. A number of people cannot be negative.", "Reject minus 12. A number of people cannot be negative.", kind="trap"),
                Ans("a", ["n=13"], "So n is 13."),
                Step(["\\binom{m}{3}=2\\times\\ ^mP_2", "\\frac{m(m-1)(m-2)}{6}=2m(m-1)"], "Part b. A team has no order, so choose. The roles have order, so P. Write both as products.", clear=True, focus="b"),
                Step(["m-2=12"], "Divide both sides by m times m minus 1, then multiply by 6."),
                Why("You can divide by $m(m-1)$ only because $m\\geq 3$, so it is not zero.", "We can divide by m times m minus 1, since it is not zero.", kind="trap"),
                Ans("b", ["m=14"], "So m is 14."),
            ],
            rule="Equation with P or choose: expand as products, cancel common factors, solve, then reject impossible values.",
            say_rule="Pattern rule. Expand as products, cancel the common factors, solve, then reject impossible values."),

        # ---------------------------------------------------------- Q5
        Question(num=5, kind="Blocks and gaps", calc=True,
            q_lines=["$7$ girls and $4$ boys stand in a row for a photo.",
                     ("a", "Find the number of ways they can stand with no restriction.", 1),
                     ("b", "Find the number of ways if all the boys stand together.", 3),
                     ("c", "Find the number of ways if no two boys stand next to each other.", 4)],
            say_q="7 girls and 4 boys stand in a row for a photo. Part a. Find the number of ways they can stand with no restriction. "
                  "Part b. Find the number of ways if all the boys stand together. "
                  "Part c. Find the number of ways if no two boys stand next to each other.",
            plan="Together means a block. Apart means girls first, then boys into the gaps.",
            say_plan="Together means a block. Apart means place the girls first, then slot the boys into the gaps.",
            beats=[
                Step(["11!"], "Eleven people, all different, so 11 factorial.", focus="a"),
                Ans("a", ["39\\,916\\,800"], "That is 39 916 800 ways."),
                Step(["\\mathrm{Block\\ of\\ boys\\ +\\ 7\\ girls}=8\\ \\mathrm{objects}", "8!\\times4!"], "Part b. Glue the 4 boys into one block. Eight objects make 8 factorial. Inside the block, the boys can swap in 4 factorial ways.", clear=True, focus="b"),
                Ans("b", ["8!\\times4!=967\\,680"], "So 967 680 ways."),
                Step(["\\mathrm{Girls\\ first:}\\ 7!=5040"], "Part c. Stand the 7 girls in a row first. That is 7 factorial.", clear=True, focus="c"),
                Step(["T:_ G _ G _ G _ G _ G _ G _ G _", "T:8 gaps, 7 girls"], "Here are the girls, with the 8 gaps marked."),
                Step(["\\mathrm{Boys\\ into\\ 4\\ of\\ 8\\ gaps:}\\ ^8P_4=1680"], "Put the 4 boys into 4 different gaps. The boys are different people, so order matters. It is 8 P 4."),
                Why("Different gaps means no two boys touch. Order matters, so P, not choose.", "Different gaps means no two boys touch. Boys are different, so use P.", kind="why"),
                Step(["7!\\times\\ ^8P_4=5040\\times1680"], "Multiply: girls AND boys."),
                Why("Press 8, then n P r, then 4. Or use 8 choose 4 times 4 factorial.", "On the calculator, type 8, nPr, 4. Or 8 choose 4, times 4 factorial.", kind="gdc"),
                Ans("c", ["8\\,467\\,200"], "So 8 467 200 ways."),
            ],
            rule="Together: block, times the order inside. Apart: place the others first, then choose gaps.",
            say_rule="Pattern rule. Together means a block. Apart means place the others first, then pick the gaps."),

        # ---------------------------------------------------------- Q6
        Question(num=6, kind="Choose, then arrange", calc=True,
            q_lines=["A choir has $5$ men and $7$ women, including Ben and Cara. Six singers are chosen for a concert.",
                     ("a", "Find the number of ways to choose $6$ singers with at least $2$ men and at least $2$ women.", 4),
                     ("b", "The $6$ chosen singers are $3$ men and $3$ women. They stand in a row so that no two men are next to each other. Find the number of ways.", 4),
                     ("c", "The $6$ singers are chosen at random from all $12$. Find the probability that Ben and Cara are both chosen.", 3)],
            say_q="A choir has 5 men and 7 women, including Ben and Cara. Six singers are chosen for a concert. "
                  "Part a. Find the number of ways to choose 6 singers with at least 2 men and at least 2 women. "
                  "Part b. The 6 chosen singers are 3 men and 3 women. They stand in a row so that no two men are next to each other. Find the number of ways. "
                  "Part c. The 6 singers are chosen at random from all 12. Find the probability that Ben and Cara are both chosen.",
            plan="At least means total minus the bad cases. Then arrange with gaps. Then probability is good over total.",
            say_plan="At least means total minus the bad cases. Then arrange using gaps. Then probability is good over total.",
            beats=[
                Step(["\\mathrm{Total:}\\ \\binom{12}{6}=924"], "Start with all the ways to choose 6 from 12.", focus="a"),
                Step(["\\mathrm{Bad:\\ 0\\ men\\ or\\ 1\\ man}", "\\binom{7}{6}+\\binom{5}{1}\\binom{7}{5}=7+105=112"], "The bad cases have fewer than 2 men. That is no men, or exactly one man."),
                Step(["\\mathrm{Bad:\\ 0\\ women\\ or\\ 1\\ woman}", "0+\\binom{7}{1}\\binom{5}{5}=7"], "And fewer than 2 women. No women is impossible, since there are only 5 men. Exactly one woman gives 7."),
                Why("Check the cases do not overlap. You cannot have both too few men and too few women here.", "These bad cases do not overlap, so we can add them.", kind="trap"),
                Step(["924-112-7"], "Take both bad sets away from the total."),
                Ans("a", ["805"], "So 805 ways."),
                Step(["T:_ W _ W _ W _", "T:4 gaps, 3 women"], "Part b. Stand the 3 women first, in 3 factorial ways. That makes 4 gaps.", clear=True, focus="b"),
                Step(["3!\\times\\binom{4}{3}\\times3!", "=6\\times4\\times6"], "Women in 3 factorial ways. Choose 3 of the 4 gaps. Then the men fill them in 3 factorial ways."),
                Ans("b", ["144"], "So 144 ways."),
                Step(["\\mathrm{Both\\ in:}\\ \\binom{10}{4}=210"], "Part c. Ben and Cara are already in. Choose the other 4 from the remaining 10.", clear=True, focus="c"),
                Step(["P=\\frac{210}{924}=\\frac{5}{22}"], "Probability is favourable over total. The total is 924 from part a."),
                Ans("c", ["\\frac{5}{22}\\approx0.227"], "So 5 over 22, which is about 0.227."),
            ],
            rule="At least: total minus bad. Apart: place others, pick gaps. Probability: ways wanted over total ways.",
            say_rule="Pattern rule. At least means total minus bad. Apart means place the others and pick gaps. Probability is ways wanted over total ways."),
    ],
    outro=Outro(
        recap=[("Choose a group: n choose r", "Choosing a group with no order: n choose r."),
               ("Together: block times inside", "Together: glue a block, and arrange inside it."),
               ("Slots: restricted first, split cases", "Number codes: fill slots, restricted ones first."),
               ("Equations: expand, cancel, reject", "Equations: expand, cancel, solve, reject."),
               ("Apart: others first, then gaps", "Apart: place the others, then use the gaps."),
               ("At least: total minus bad", "At least: total minus bad.")],
        say_recap="Here is the recap.",
        stuck=[("Does order matter?", "Does order matter? If yes, P. If no, choose."),
               ("AND or OR?", "Is it and, so multiply, or or, so add?"),
               ("Is total minus bad quicker?", "Would total minus the bad case be quicker?")],
        say_stuck="When you are stuck, ask yourself three things.", say_final="Now go do the past papers."),
)
