from engine.api import *

# Diagram for Q7: exponential growth, line at 10 000
D7 = Diagram(xlim=(0, 12), ylim=(0, 12000), xticks=[0, 2, 5, 10], yticks=[0, 5000, 10000], xlabel="t", ylabel="N",
             layers=[Curve("160*1.5**x", color="c", label="$N$"),
                     Pts([(2, 360, "$(2,\\,360)$"), (5, 1215, "$(5,\\,1215)$")], color="y"),
                     HLine(10000, color="g")])

VIDEO = Video(
    id="1.3", title="Exponents and Logarithms", chip="1.3 · Number & Algebra",
    hook=Hook("Exponents and Logarithms", "Exponent laws, log laws, change of base and exponential equations",
              "Exponents and logarithms. This is Paper 1 gold. Almost every paper has a no calculator question on log laws, "
              "and it also hides inside functions, sequences and modelling questions. The rules are few, and by the end they will feel easy."),
    plan=Plan("What we'll cover", "Seven questions, in six groups.", [
        ("Laws of exponents", "First, the laws of exponents, with fractional and negative powers."),
        ("Logs in terms of p and q", "Second, writing logs in terms of letters, using change of base."),
        ("Exponential equations", "Third, exponential equations that hide a quadratic."),
        ("Log equations, show that and hence", "Fourth, log equations with different bases, in a show that and hence question."),
        ("Modelling with logs and exponentials", "Fifth, two calculator questions on modelling."),
        ("Sequences and sums of logs", "And last, a long Section B question on sequences of logs."),
    ]),
    core=[
        Core("Laws of exponents", "Big idea one. Get the same base, then compare the powers.", [
            ("M:a^m\\times a^n=a^{m+n}\\qquad (a^m)^n=a^{mn}", "Multiply with the same base, and the powers add. A power of a power, and the powers multiply."),
            ("$a^{-n}=\\frac{1}{a^n}$ and $a^{\\frac{m}{n}}=\\sqrt[n]{a^m}$", "A negative power means flip it. A fraction power means a root on the bottom, and a power on top."),
            ("If $a^x=a^y$ then $x=y$", "Same base on both sides, so the powers must be equal."),
        ]),
        Core("Laws of logarithms", "Big idea two. Logs turn multiplying into adding.", [
            ("M:\\log_a(xy)=\\log_a x+\\log_a y\\qquad \\log_a\\frac{x}{y}=\\log_a x-\\log_a y", "A product becomes a sum. A quotient becomes a difference."),
            ("M:\\log_a x^m=m\\log_a x", "A power comes down to the front."),
            ("M:\\log_a x=\\frac{\\log_b x}{\\log_b a}", "Change of base. Move to any base you like, usually the same base as the rest of the question."),
        ]),
        Core("Exponents and logs are opposites", "Big idea three.", [
            ("M:a^x=b\\ \\Leftrightarrow\\ x=\\log_a b", "An exponent statement and a log statement say the same thing."),
            ("$a^x>0$ always, so reject any negative value", "A power of a positive number is never negative. So reject any negative answer."),
            ("A log needs a positive argument. Check every answer.", "And a log only works on positive numbers, so check every answer at the end."),
        ]),
    ],
    questions=[
        # ------------------------------------------------------------------ Q1
        Question(num=1, kind="Laws of exponents", calc=False,
            q_lines=[("a", "Evaluate $\\left(\\frac{27}{8}\\right)^{-\\frac{2}{3}}$.", 2),
                     ("b", "Solve the equation $4^{x+1}=\\frac{8^{x-2}}{2}$.", 3)],
            say_q="Part a. Evaluate 27 over 8, all to the power minus 2 thirds. "
                  "Part b. Solve the equation 4 to the power x plus 1, equals 8 to the power x minus 2, all over 2.",
            plan="Negative power: flip. Fraction power: root and power. Equations: same base, then compare powers.",
            say_plan="Flip for negative, root and power for fractions, and one base for equations.",
            beats=[
                Step(["\\left(\\frac{27}{8}\\right)^{-\\frac{2}{3}}=\\left(\\frac{8}{27}\\right)^{\\frac{2}{3}}"],
                     "Part a. The negative power means flip the fraction, and the power becomes positive.", focus="a"),
                Why("Negative power means flip. It does not make the answer negative.", "This is where people lose marks. A negative power flips the fraction. It does not make the answer negative.", kind="trap"),
                Step(["=\\left(\\sqrt[3]{\\frac{8}{27}}\\right)^2=\\left(\\frac{2}{3}\\right)^2"],
                     "The bottom of the fraction power is the root. So take the cube root first, then square.", hl=[]),
                Ans("a", ["\\frac{4}{9}"], "So the answer is 4 over 9."),
                Step(["4^{x+1}=(2^2)^{x+1}=2^{2x+2}", "\\frac{8^{x-2}}{2}=\\frac{2^{3x-6}}{2^1}=2^{3x-7}"],
                     "Part b. Write both sides as powers of 2. 4 is 2 squared, and 8 is 2 cubed. Dividing by 2 takes 1 off the power.", clear=True, focus="b"),
                Step(["2^{2x+2}=2^{3x-7}", "2x+2=3x-7"], "Now the bases match, so the powers must match."),
                Ans("b", ["x=9"], "So x is 9."),
            ],
            rule="Same base first. Then multiply: add powers. Divide: subtract powers. Equal bases: equal powers.",
            say_rule="Pattern rule. Get the same base first. Then add powers to multiply, subtract to divide, and equal bases mean equal powers."),

        # ------------------------------------------------------------------ Q2
        Question(num=2, kind="Logs in terms of p and q", calc=False,
            q_lines=["Let $p=\\ln 2$ and $q=\\ln 5$. Write each of these in terms of $p$ and $q$.",
                     ("a", "$\\ln 20$", 2),
                     ("b", "$\\ln\\sqrt{\\frac{25}{2}}$", 2),
                     ("c", "$\\log_4 50$", 3)],
            say_q="Let p equal natural log of 2, and q equal natural log of 5. Write each of these in terms of p and q. "
                  "Part a. Natural log of 20. Part b. Natural log of the square root of 25 over 2. Part c. Log to the base 4 of 50.",
            plan="Break each number into 2s and 5s, then use the log laws. Odd bases need change of base.",
            say_plan="Break every number into twos and fives. Then use the log laws. For an odd base, change the base.",
            beats=[
                Step(["\\ln 20=\\ln(2^2\\times 5)", "=\\ln 2^2+\\ln 5"], "Part a. 20 is 2 squared times 5. A product becomes a sum.", focus="a"),
                Step(["=2[[c|\\ln 2]]+[[y|\\ln 5]]=2[[c|p]]+[[y|q]]"], "Bring the 2 down to the front. Then swap in p and q."),
                Why("Never split a sum inside a log. $\\ln(a+b)$ is not $\\ln a+\\ln b$.", "Only split products. Never split a plus inside a log.", kind="trap"),
                Ans("a", ["2p+q"], "So the answer is 2 p plus q."),
                Step(["\\ln\\sqrt{\\frac{25}{2}}=\\frac{1}{2}\\ln\\frac{25}{2}"], "Part b. A square root is a power of one half. Bring it to the front.", clear=True, focus="b"),
                Step(["=\\frac{1}{2}\\left(\\ln 5^2-\\ln 2\\right)", "=\\frac{1}{2}(2q-p)"], "Split the quotient into a difference. Then 25 is 5 squared."),
                Ans("b", ["q-\\frac{p}{2}"], "So the answer is q minus p over 2."),
                Step(["\\log_4 50=\\frac{\\ln 50}{\\ln 4}"], "Part c. We know ln of 2 and ln of 5, not log base 4. So change the base to ln.", clear=True, focus="c"),
                Step(["\\ln 50=\\ln(2\\times 5^2)=p+2q", "\\ln 4=\\ln 2^2=2p"], "Top and bottom separately. 50 is 2 times 5 squared. And 4 is 2 squared."),
                Ans("c", ["\\frac{p+2q}{2p}"], "So the answer is p plus 2 q, all over 2 p."),
            ],
            rule="Break into the given primes. Product: add. Quotient: subtract. Power: bring down. Odd base: change base.",
            say_rule="Pattern rule. Break numbers into the given primes. Product adds, quotient subtracts, power comes down. And an odd base needs change of base."),

        # ------------------------------------------------------------------ Q3
        Question(num=3, kind="Exponential equation as a quadratic", calc=False,
            q_lines=["Consider the equation $3^{2x}+3^{x+1}=10$.",
                     ("a", "Let $u=3^x$. Show that the equation becomes $u^2+3u-10=0$.", 2),
                     ("b", "Hence find the exact value of $x$, in the form $\\log_3 k$.", 4)],
            say_q="Consider the equation 3 to the power 2 x, plus 3 to the power x plus 1, equals 10. "
                  "Part a. Let u equal 3 to the power x. Show that the equation becomes u squared plus 3 u minus 10 equals zero. "
                  "Part b. Hence find the exact value of x, in the form log to the base 3 of k.",
            plan="Two different powers of 3 means a hidden quadratic. Solve it, reject any negative, then use logs.",
            say_plan="Two powers of 3 with different exponents is a hidden quadratic. Solve it, reject negatives, then use a log.",
            beats=[
                Step(["3^{2x}=\\left(3^x\\right)^2=[[c|u]]^2"], "Part a. 3 to the 2 x is 3 to the x, all squared. That is u squared.", focus="a"),
                Step(["3^{x+1}=3^x\\times 3^1=3[[c|u]]"], "Then 3 to the x plus 1 splits into 3 to the x, times 3. That is 3 u."),
                Why("It is $3\\times 3^x$. It is not $3^x+1$.", "This is where people lose marks. The plus 1 is in the power, so it multiplies by 3.", kind="trap"),
                Ans("a", ["u^2+3u=10\\ \\Rightarrow\\ u^2+3u-10=0"], "So u squared plus 3 u equals 10. Rearranged, u squared plus 3 u minus 10 equals zero."),
                Step(["u^2+3u-10=0", "(u+5)(u-2)=0", "u=-5\\ \\ \\mathrm{or}\\ \\ u=2"], "Part b. Factorise the quadratic in u. The roots are minus 5 and 2.", clear=True, focus="b"),
                Step(["3^x=-5\\ \\times", "3^x=2\\ \\checkmark"], "Now put 3 to the x back. Minus 5 is impossible, and 2 is fine."),
                Why("A power of 3 is always positive. Write that sentence to earn the reasoning mark.", "A power of 3 is always positive. Write that sentence. It earns a mark.", kind="tip"),
                Step(["3^x=2\\ \\Rightarrow\\ x=\\log_3 2"], "Exponent form to log form. 3 to the x equals 2 means x is log base 3 of 2."),
                Ans("b", ["x=\\log_3 2"], "So x is log to the base 3 of 2."),
            ],
            rule="Two powers of the same base: let u be the power, solve the quadratic, reject negatives.",
            say_rule="Pattern rule. Let u be the power. Solve the quadratic, then reject any negative, because a power is never negative."),

        # ------------------------------------------------------------------ Q4
        Question(num=4, kind="Log equation: show that, then hence", calc=False,
            q_lines=["Consider the equation $\\log_2(x+3)-\\log_4 x=2$, where $x>0$.",
                     ("a", "Show that the equation can be written as $x+3=4\\sqrt{x}$.", 4),
                     ("b", "Hence solve the equation.", 3)],
            say_q="Consider the equation log to the base 2 of x plus 3, minus log to the base 4 of x, equals 2, where x is greater than zero. "
                  "Part a. Show that the equation can be written as x plus 3 equals 4 root x. Part b. Hence solve the equation.",
            plan="Different bases: change to base 2. Combine into one log, then undo it.",
            say_plan="Two different bases. Change the 4 to base 2, combine into one log, then undo the log.",
            beats=[
                Step(["\\log_4 x=\\frac{\\log_2 x}{\\log_2 4}=\\frac{\\log_2 x}{2}"], "Part a. Change log base 4 into base 2. Log base 2 of 4 is 2.", focus="a"),
                Step(["\\frac{1}{2}\\log_2 x=\\log_2 x^{\\frac{1}{2}}=\\log_2\\sqrt{x}"], "The one half comes up into the power. That is a square root."),
                Step(["\\log_2(x+3)-\\log_2\\sqrt{x}=2", "\\log_2\\frac{x+3}{\\sqrt{x}}=2"], "Put it back in. Now a difference becomes one log of a quotient."),
                Step(["\\frac{x+3}{\\sqrt{x}}=2^2=4"], "Undo the log. Log base 2 equals 2 means the inside is 2 squared."),
                Ans("a", ["x+3=4\\sqrt{x}\\ \\ \\mathrm{shown}"], "Multiply by root x. That is the result we had to show."),
                Step(["[[c|s]]=\\sqrt{x}\\ \\Rightarrow\\ x=[[c|s]]^2", "s^2+3=4s"], "Part b. The root is the problem. Let s be root x. Then x is s squared.", clear=True, focus="b"),
                Step(["s^2-4s+3=0", "(s-1)(s-3)=0", "s=1\\ \\ \\mathrm{or}\\ \\ s=3"], "Rearrange and factorise. s is 1 or 3."),
                Why("Do not stop at $s$. The question asks for $x$, so square back.", "Do not stop at s. The question asks for x, so square back.", kind="trap"),
                Step(["x=1^2=1", "x=3^2=9"], "Square each one."),
                Why("Check: $x>0$ and $x+3>0$, so both are allowed in the logs.", "Last, check the domain. Both answers are positive, so both are allowed.", kind="tip"),
                Ans("b", ["x=1\\ \\ \\mathrm{or}\\ \\ x=9"], "So x is 1 or 9."),
            ],
            rule="Different bases: change to one base, combine into one log, undo it. Then check the domain.",
            say_rule="Pattern rule. Change to one base, combine into one log, then undo it. And check the domain at the end."),

        # ------------------------------------------------------------------ Q6
        Question(num=5, kind="Modelling with logs: earthquakes", calc=True,
            q_lines=["The energy $E$ joules released by an earthquake of magnitude $M$ satisfies $\\log_{10}E=4.8+1.5M$.",
                     ("a", "Find the energy released by an earthquake of magnitude $6.4$.", 2),
                     ("b", "An earthquake releases $3.2\\times10^{15}$ joules. Find its magnitude.", 2),
                     ("c", "Show that a rise of $1$ in magnitude multiplies the energy by about $31.6$.", 3)],
            say_q="The energy E joules released by an earthquake of magnitude M satisfies log to the base 10 of E, equals 4.8 plus 1.5 M. "
                  "Part a. Find the energy released by an earthquake of magnitude 6.4. "
                  "Part b. An earthquake releases 3.2 times 10 to the power 15 joules. Find its magnitude. "
                  "Part c. Show that a rise of 1 in magnitude multiplies the energy by about 31.6.",
            plan="Part a needs E, so undo the log with a power of 10. Part b needs M, so just take the log.",
            say_plan="When E is wanted, undo the log with a power of 10. When M is wanted, take the log and solve.",
            beats=[
                Step(["\\log_{10}E=4.8+1.5(6.4)=14.4"], "Part a. Put M equals 6.4 in. We get log of E equals 14.4.", focus="a"),
                Step(["E=10^{14.4}"], "Undo the log. Log base 10 of E equals 14.4 means E is 10 to the 14.4."),
                Why("Type 10, then the power key, then 14.4, then enter. It gives $2.5118\\ldots\\times10^{14}$.", "On the calculator, type 10, the power key, then 14.4, and press enter.", kind="gdc"),
                Ans("a", ["E=2.51\\times10^{14}\\ \\mathrm{joules}"], "To 3 significant figures, 2.51 times 10 to the 14 joules."),
                Step(["\\log_{10}\\left(3.2\\times10^{15}\\right)=4.8+1.5M"], "Part b. This time E is known, so take its log.", clear=True, focus="b"),
                Why("Type log, then 3.2 times 10 to the power 15. It gives $15.505\\ldots$.", "On the calculator, press log, type 3.2 times 10 to the power 15, and close the bracket. Use the full calculator value.", kind="gdc"),
                Step(["15.505\\ldots=4.8+1.5M", "M=\\frac{15.505\\ldots-4.8}{1.5}"], "Subtract 4.8, then divide by 1.5."),
                Ans("b", ["M=7.14"], "So the magnitude is 7.14."),
                Step(["\\log_{10}E_1=4.8+1.5M", "\\log_{10}E_2=4.8+1.5([[c|M+1]])"], "Part c. Call the first energy E 1. A rise of 1 in magnitude gives E 2.", clear=True, focus="c"),
                Step(["\\log_{10}E_2-\\log_{10}E_1=1.5"], "Subtract. The 4.8 and the 1.5 M cancel, and 1.5 is left."),
                Step(["\\log_{10}\\frac{E_2}{E_1}=1.5", "\\frac{E_2}{E_1}=10^{1.5}"], "A difference of logs is a log of a quotient. Then undo the log."),
                Why("Do not pick numbers. 'Show that' needs a general argument with $M$.", "Do not just try numbers. Show that needs a general argument.", kind="trap"),
                Ans("c", ["\\frac{E_2}{E_1}=10^{1.5}=31.6\\ \\mathrm{(3\\ s.f.)}"], "So the energy is multiplied by 10 to the 1.5, which is 31.6."),
            ],
            rule="Want the variable inside the log: undo with a power. Want a ratio: subtract the logs.",
            say_rule="Pattern rule. If the unknown is inside the log, undo it with a power. For a ratio, subtract the logs."),

        # ------------------------------------------------------------------ Q7
        Question(num=6, kind="Exponential growth model and ln graph", calc=True,
            q_lines=["A culture of bacteria has $N=A\\times b^t$ bacteria after $t$ hours, where $A>0$ and $b>1$. After 2 hours there are 360, and after 5 hours there are 1215.",
                     ("a", "Find the value of $b$ and the value of $A$.", 5),
                     ("b", "Find when the culture reaches $10\\,000$ bacteria.", 3),
                     ("c", "Show that $\\ln N$ against $t$ is a straight line. Find its gradient and intercept.", 4)],
            say_q="A culture of bacteria has N equals eigh times b to the power t bacteria after t hours, where eigh is positive and b is greater than 1. "
                  "After 2 hours there are 360, and after 5 hours there are 1215. "
                  "Part a. Find the value of b and the value of eigh. Part b. Find when the culture reaches 10 thousand bacteria. "
                  "Part c. Show that natural log of N against t is a straight line. Find its gradient and its intercept.",
            plan="Two data points, two unknowns: divide the equations to kill A. Logs get t out of the power.",
            say_plan="Two points and two unknowns. Divide the equations, so that eigh disappears. And use logs to get t out of the power.",
            diagram=D7,
            beats=[
                Diag("Here is the growth curve, with the two data points.", n=2, focus="a"),
                Step(["A b^2=360", "A b^5=1215"], "Part a. Write one equation for each data point."),
                Step(["\\frac{Ab^5}{Ab^2}=\\frac{1215}{360}", "b^3=\\frac{27}{8}"], "Divide the second by the first. The A cancels, and 1215 over 360 is 27 over 8.", clear=True),
                Why("Divide, do not subtract. Dividing cancels $A$ and leaves one unknown.", "Divide the equations, do not subtract. Dividing cancels A.", kind="tip"),
                Step(["b=\\sqrt[3]{\\frac{27}{8}}=\\frac{3}{2}"], "Take the cube root. b is 3 over 2."),
                Step(["A\\left(\\frac{3}{2}\\right)^2=360", "\\frac{9}{4}A=360\\ \\Rightarrow\\ A=160"], "Back into the first equation to find A."),
                Ans("a", ["b=1.5,\\quad A=160"], "So b is 1.5 and eigh is 160."),
                Diag("Part b. The green line is 10 thousand.", n=1, focus="b"),
                Step(["160\\times1.5^t=10000", "1.5^t=62.5"], "Set N equal to 10 thousand. Divide by 160.", clear=True),
                Step(["\\ln\\left(1.5^t\\right)=\\ln 62.5", "t\\ln 1.5=\\ln 62.5"], "The t is stuck in a power, so take logs of both sides. The t comes down."),
                Step(["t=\\frac{\\ln 62.5}{\\ln 1.5}"], "Divide by ln 1.5."),
                Why("Type ln 62.5, divide by ln 1.5. Use brackets. It gives $10.1985\\ldots$.", "On the calculator, type ln 62.5, divided by ln 1.5. Keep the full value.", kind="gdc"),
                Ans("b", ["t=10.2\\ \\mathrm{hours}"], "So it takes 10.2 hours."),
                Step(["\\ln N=\\ln\\left(Ab^t\\right)"], "Part c. Take ln of both sides of the model.", clear=True, focus="c"),
                Step(["=\\ln A+\\ln b^t", "=[[c|\\ln b]]\\,t+[[y|\\ln A]]"], "A product becomes a sum, and the t comes down. It looks like y equals m x plus c."),
                Why("Compare with $y=mx+c$. Gradient is $\\ln b$ and intercept is $\\ln A$.", "Compare with y equals m x plus c. The gradient is ln b, and the intercept is ln A.", kind="why"),
                Ans("c", ["\\mathrm{straight\\ line}:\\ \\mathrm{gradient}=\\ln 1.5=0.405", "\\mathrm{intercept}=\\ln 160=5.08"], "It is a straight line. The gradient is ln 1.5, which is 0.405. The intercept is ln 160, which is 5.08."),
            ],
            rule="Two points: divide to cancel A. t in a power: take logs. ln of a power model gives a straight line.",
            say_rule="Pattern rule. Divide two points to cancel eigh. A variable in a power means take logs. And ln of a power model is a straight line."),

        # ------------------------------------------------------------------ Q8
        Question(num=7, kind="Sequences and sums of logs", calc=False,
            q_lines=["The first three terms of an arithmetic sequence are $\\ln 2$, $\\ln 6$, $\\ln 18$.",
                     ("a", "Find the common difference.", 2),
                     ("b", "Show that $S_n=n\\ln 2+\\frac{n(n-1)}{2}\\ln 3$.", 3),
                     ("c", "Show that $\\sum_{k=2}^{n}\\ln\\left(1-\\frac{1}{k^2}\\right)=\\ln\\frac{n+1}{2n}$, and find the sum for $n=99$.", 5)],
            say_q="The first three terms of an arithmetic sequence are natural log of 2, natural log of 6, natural log of 18. "
                  "Part a. Find the common difference. Part b. Show that S n equals n ln 2, plus n times n minus 1, over 2, times ln 3. "
                  "Part c. Show that the sum, for k from 2 to n, of natural log of 1 minus 1 over k squared, equals natural log of n plus 1 over 2 n. "
                  "Then find the sum for n equals 99.",
            plan="Subtract logs to get d. Use the sum formula, then split logs. In the last part, factorise so the terms cancel.",
            say_plan="Subtract two terms for d. Use the sum formula and split the logs. In the last part, factorise so the terms cancel.",
            beats=[
                Step(["d=u_2-u_1=\\ln 6-\\ln 2", "=\\ln\\frac{6}{2}=\\ln 3"], "Part a. The common difference is the second term minus the first. A difference of logs is a log of a quotient.", focus="a"),
                Ans("a", ["d=\\ln 3"], "So the common difference is ln 3."),
                Step(["S_n=\\frac{n}{2}\\left(2u_1+(n-1)d\\right)"], "Part b. Use the sum formula for an arithmetic sequence.", clear=True, focus="b"),
                Step(["=\\frac{n}{2}(2[[c|\\ln 2]]+(n-1)[[y|\\ln 3]])"], "Put in the first term, ln 2, and d, ln 3."),
                Step(["=n\\ln 2+\\frac{n(n-1)}{2}\\ln 3"], "Multiply the bracket by n over 2."),
                Ans("b", ["S_n=n\\ln 2+\\frac{n(n-1)}{2}\\ln 3\\ \\ \\mathrm{shown}"], "That is exactly what we had to show."),
                Step(["1-\\frac{1}{k^2}=\\frac{k^2-1}{k^2}=\\frac{(k-1)(k+1)}{k^2}"], "Part c. Write the bracket as one fraction, and factorise the top.", clear=True, focus="c"),
                Step(["\\ln\\frac{(k-1)(k+1)}{k^2}=\\ln\\frac{k-1}{k}+\\ln\\frac{k+1}{k}"], "Split the fraction in two, so the log splits into two."),
                Step(["\\sum\\ln\\frac{k-1}{k}=\\ln\\left(\\frac{1}{2}\\times\\frac{2}{3}\\times\\cdots\\right)", "=\\ln\\left(\\frac{1}{2}\\cdots\\frac{n-1}{n}\\right)=\\ln\\frac{1}{n}"], "Add the first logs, k from 2 to n. The fractions multiply, and everything cancels except 1 over n."),
                Step(["\\sum\\ln\\frac{k+1}{k}=\\ln\\left(\\frac{3}{2}\\times\\frac{4}{3}\\cdots\\frac{n+1}{n}\\right)", "=\\ln\\frac{n+1}{2}"], "The second logs cancel the same way. Only n plus 1 over 2 is left."),
                Why("This is a telescoping sum. Write out the first and last few terms to see what cancels.", "This is called telescoping. Write the first few and last few terms, and see what cancels.", kind="tip"),
                Step(["\\ln\\frac{1}{n}+\\ln\\frac{n+1}{2}=\\ln\\frac{n+1}{2n}"], "Add the two results. The product is n plus 1 over 2 n."),
                Step(["n=99:\\ \\ln\\frac{100}{198}=\\ln\\frac{50}{99}"], "For n equals 99, put it in, and simplify."),
                Ans("c", ["\\ln\\frac{n+1}{2n}\\ \\ \\mathrm{shown};\\ \\ \\ln\\frac{50}{99}"], "Shown. And for n equals 99, the sum is natural log of 50 over 99."),
            ],
            rule="Sum of logs is the log of a product. A product that telescopes cancels almost everything.",
            say_rule="Pattern rule. A sum of logs is a log of a product. Factorise, and a telescoping product cancels almost everything."),
    ],
    outro=Outro(
        recap=[
            ("Laws of exponents", "Same base first. Add, subtract or multiply the powers."),
            ("Logs in terms of p and q", "Break into given primes. Use change of base for odd bases."),
            ("Exponential equations as quadratics", "Let u be the power, solve, and reject negatives."),
            ("Log equations: show that, hence", "One base, one log, then undo it. Check the domain."),
            ("Modelling and growth", "Unknown in the power: take logs. Unknown in the log: use a power."),
            ("Sequences and sums of logs", "A sum of logs is a log of a product. Telescope it."),
        ],
        say_recap="Let's recap.",
        stuck=[("Can I get one base, or one log?", "First, can I get one base, or combine everything into one log?"),
               ("Is the unknown in a power or inside a log?", "Second, is the unknown in a power, so I take logs? Or inside a log, so I use a power?"),
               ("Is my answer allowed? Is it positive inside the log?", "Third, is my answer allowed? Powers are never negative, and logs need positive insides.")],
        say_stuck="When you are stuck, ask three questions.",
        say_final="Now go do the past papers."),
)
