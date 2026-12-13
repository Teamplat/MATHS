from engine.api import *

D3 = Diagram(xlim=(-3.5, 2.5), ylim=(-2, 8), xticks=[-3, -2, -1, 0, 1, 2], yticks=[0, 2, 4, 6], xlabel="x", ylabel="y",
             layers=[Curve("6-x**2", color="c", label="$f$"),
                     Curve("2*exp(0.5*x)", color="p", label="$g$"),
                     Shade("6-x**2", -2.3178, 1.4026, f2="2*exp(0.5*x)", color="g")])

D4 = Diagram(xlim=(-3, 3), ylim=(-6, 6), xticks=[-2, -1, 0, 1, 2], yticks=[-4, 0, 4], xlabel="x", ylabel="y",
             layers=[Curve("x**3-4*x", color="c", label="$y$"),
                     Pts([(-2, 0, "$-2$"), (0, 0, "$0$"), (2, 0, "$2$")], color="y"),
                     Shade("x**3-4*x", -2, 0, f2=0, color="g"),
                     Shade("x**3-4*x", 0, 2, f2=0, color="r")])

D5 = Diagram(xlim=(-1, 8.5), ylim=(-1, 3), xticks=[0, 2, 4, 6, 8], yticks=[0, 1, 2], xlabel="x", ylabel="y",
             layers=[Curve("log(x)", color="c", x0=0.05, x1=8, label="$C$"),
                     HLine(2, color="p", dashed=True),
                     Shade("log(x)", 1, 7.389, f2=0, color="g")])

VIDEO = Video(
    id="5.8", title="Integration fundamentals and areas", chip="5.8 Integration areas",
    hook=Hook("Integration and areas", "Antiderivatives, definite integrals and areas under curves",
              "Integration. In the exam it is worth marks in almost every paper. Find an antiderivative, use a point to find the constant, and then find an area. "
              "The big trap is signs, because area is always positive. By the end it will feel easy."),
    plan=Plan("What we'll cover", "Six questions, in five groups.", [
        ("Rewrite, then integrate", "First, tidy the expression, then integrate each term."),
        ("Find f from f dash", "Second, finding the constant from a point."),
        ("Area between curves", "Third, area between two curves with the calculator."),
        ("Area and the x-axis", "Fourth, areas above and below the axis."),
        ("Area using y", "Fifth, integrating with respect to y."),
        ("Find the limit k", "And last, an unknown limit, and rejecting a solution."),
    ]),
    core=[
        Core("Antiderivatives", "Big idea one. Integration undoes differentiation.", [
            ("M:\\int x^n\\,\\mathrm{d}x=\\frac{x^{n+1}}{n+1}+C", "Add one to the power, then divide by the new power."),
            ("$\\int \\frac{1}{x}\\,\\mathrm{d}x=\\ln|x|+C$,  $\\int \\mathrm{e}^{x}\\,\\mathrm{d}x=\\mathrm{e}^{x}+C$", "One over x gives natural log of the size of x. E to the x stays the same."),
            ("$\\int f(ax+b)\\,\\mathrm{d}x$: divide by $a$", "For a linear inside, divide by the number in front of x."),
        ]),
        Core("Definite integrals and constants", "Big idea two. Limits and the plus C.", [
            ("M:\\int_a^b f(x)\\,\\mathrm{d}x=F(b)-F(a)", "Top value minus bottom value. No plus C needed."),
            ("Given a point on $y=F(x)$, use it to find $C$", "If you are given a point on the curve, substitute it to find the constant."),
        ]),
        Core("Areas", "Big idea three. Area is never negative.", [
            ("M:A=\\int_a^b |y|\\,\\mathrm{d}x", "Area is the integral of the size of y."),
            ("Between curves: $\\int (\\mathrm{top}-\\mathrm{bottom})\\,\\mathrm{d}x$", "Between two curves, integrate top minus bottom."),
            ("Split where the curve crosses the axis", "If the curve crosses the axis, split there and make each piece positive."),
        ]),
    ],
    questions=[
        # ---------------------------------------------------------- Q1
        Question(num=1, kind="Rewrite, then integrate", calc=False,
            q_lines=[("a", "Find $\\int \\frac{x^3+2}{x^2}\\,\\mathrm{d}x$.", 3),
                     ("b", "Find the exact value of $\\int_1^4 \\left(1+\\frac{3}{\\sqrt{x}}\\right)\\mathrm{d}x$.", 3)],
            say_q="Part a. Find the integral of x cubed plus 2, all over x squared, with respect to x. "
                  "Part b. Find the exact value of the integral from 1 to 4 of 1 plus 3 over the square root of x, d x.",
            plan="Split the fraction into powers of x. Then integrate each term, and substitute the limits.",
            say_plan="Split the fraction into separate powers of x. Then integrate term by term.",
            beats=[
                Step(["\\frac{x^3+2}{x^2}=x+2x^{-2}"], "Part a. We cannot integrate a fraction like this. Split it into powers of x.", focus="a"),
                Why("Divide every term on top by $x^2$. Write the answer with negative powers.", "Divide each term on top by x squared, and use negative powers.", kind="tip"),
                Step(["\\int (x+2x^{-2})\\,\\mathrm{d}x=\\frac{x^2}{2}+\\frac{2x^{-1}}{-1}+C"], "Add one to each power and divide by the new power."),
                Ans("a", ["\\frac{x^2}{2}-\\frac{2}{x}+C"], "The answer is x squared over 2, minus 2 over x, plus C."),
                Step(["1+3x^{-\\frac{1}{2}}"], "Part b. Write the root as a power first.", clear=True, focus="b"),
                Step(["\\left[x+6x^{\\frac{1}{2}}\\right]_1^4"], "Integrate. Three times x to the half becomes 3 divided by one half, which is 6 root x."),
                Step(["=(4+6\\times 2)-(1+6\\times 1)"], "Top limit minus bottom limit. The square root of 4 is 2."),
                Why("Do not forget the bottom limit. And no $+C$ in a definite integral.", "Subtract the bottom limit as well. No plus C here.", kind="trap"),
                Ans("b", ["16-7=9"], "That is 16 minus 7, which is 9."),
            ],
            rule="Fractions: split into powers of x first. Then add one to the power and divide.",
            say_rule="Pattern rule. If it is a fraction, split it into powers of x first. Then integrate each term."),

        # ---------------------------------------------------------- Q2
        Question(num=2, kind="Find f from f dash using a point", calc=False,
            q_lines=["The gradient function of a curve is $f'(x)=\\cos 2x+6\\mathrm{e}^{3x}$. The curve passes through the point $(0,7)$.",
                     ("", "Find $f(x)$.", 5)],
            say_q="The gradient function of a curve is f dash of x equals cosine of 2 x plus 6 e to the power 3 x. "
                  "The curve passes through the point 0, 7. Find f of x.",
            plan="Integrate f dash, with a plus C. Then use the point to find C.",
            say_plan="Integrate f dash, keeping the plus C. Then use the point to find C.",
            beats=[
                Step(["f(x)=\\int (\\cos 2x+6\\mathrm{e}^{3x})\\,\\mathrm{d}x"], "Integrate f dash to get f."),
                Step(["f(x)=\\frac{1}{2}\\sin 2x+2\\mathrm{e}^{3x}+C"], "Each term has a linear inside, so divide by the number in front of x. Divide by 2, and divide 6 by 3."),
                Why("Do not forget the $+C$. It is worth the last two marks.", "The plus C is where the marks are.", kind="trap"),
                Step(["f(0)=7:\\quad \\frac{1}{2}\\sin 0+2\\mathrm{e}^{0}+C=7"], "Now substitute x equals 0, and set it equal to 7."),
                Step(["0+2+C=7\\ \\Rightarrow\\ C=5"], "Sine of 0 is 0, and e to the 0 is 1."),
                Ans("", ["f(x)=\\frac{1}{2}\\sin 2x+2\\mathrm{e}^{3x}+5"], "So f of x is a half sine 2 x, plus 2 e to the 3 x, plus 5."),
            ],
            rule="Integrate, keep plus C, then use the point to find C. Write the full function at the end.",
            say_rule="Pattern rule. Integrate with a plus C. Use the point to find C. Then write the full function."),

        # ---------------------------------------------------------- Q3
        Question(num=3, kind="Area between two curves, calculator", calc=True,
            q_lines=["Let $f(x)=6-x^2$ and $g(x)=2\\mathrm{e}^{0.5x}$. The graphs of $f$ and $g$ intersect at two points, where $x=a$ and $x=b$, with $a<b$.",
                     ("a", "Find the value of $a$ and the value of $b$.", 3),
                     ("b", "Find the area of the region enclosed by the two graphs.", 3)],
            say_q="Let f of x equals 6 minus x squared, and g of x equals 2 e to the power 0.5 x. The graphs intersect at two points, where x equals eigh and x equals b, with eigh less than b. "
                  "Part a. Find the value of eigh and the value of b. Part b. Find the area of the region enclosed by the two graphs.",
            plan="Intersect on the calculator. Then integrate top minus bottom between the two x values.",
            say_plan="Find the intersections on the calculator. Then integrate the top curve minus the bottom curve.",
            diagram=D3,
            beats=[
                Step(["6-x^2=2\\mathrm{e}^{0.5x}"], "Part a. Set the two functions equal.", focus="a"),
                Why("Graph both functions. Menu, Analyze Graph, Intersection. Do it twice, one on each side.", "Graph both. Use Analyze Graph, then Intersection, once for each crossing.", kind="gdc"),
                Diag("Here are the graphs. The curves cross twice.", n=3),
                Ans("a", ["a=-2.32,\\quad b=1.40"], "So eigh is minus 2.32, and b is 1.40."),
                Step(["A=\\int_a^b (f(x)-g(x))\\,\\mathrm{d}x"], "Part b. The parabola is on top between the crossings, so top minus bottom.", clear=True, focus="b"),
                Step(["A=\\int_{-2.32}^{1.40}\\left(6-x^2-2\\mathrm{e}^{0.5x}\\right)\\mathrm{d}x"], "Substitute the limits and both functions."),
                Why("Store $a$ and $b$ in the calculator to keep full accuracy. Then enter the definite integral.", "Store the full values of eigh and b, then use the calculator's definite integral.", kind="gdc"),
                Why("If you swap top and bottom you get a negative area. Check with the graph.", "Top minus bottom. A negative answer means you swapped them.", kind="trap"),
                Ans("b", ["A=10.4"], "The area is 10.4 square units."),
            ],
            rule="Area between curves: intersect first, then integrate top minus bottom.",
            say_rule="Pattern rule. Find the intersections first. Then integrate top minus bottom."),

        # ---------------------------------------------------------- Q4
        Question(num=4, kind="Area and the x-axis: split at the crossings", calc=False,
            q_lines=["The curve $y=x^3-4x$ is shown.",
                     ("a", "Find the $x$-intercepts of the curve.", 2),
                     ("b", "Find $\\int_0^2 (x^3-4x)\\,\\mathrm{d}x$.", 3),
                     ("c", "Find the total area enclosed by the curve and the $x$-axis.", 3)],
            say_q="The curve y equals x cubed minus 4 x is shown. Part eigh. Find the x intercepts of the curve. "
                  "Part b. Find the integral from 0 to 2 of x cubed minus 4 x, d x. "
                  "Part c. Find the total area enclosed by the curve and the x axis.",
            plan="Intercepts give the crossing points. Integrate each piece separately, and make each area positive.",
            say_plan="The intercepts tell us where to split. Integrate each piece, and make each area positive.",
            diagram=D4,
            beats=[
                Step(["x^3-4x=0", "x(x-2)(x+2)=0"], "Part a. Set y to zero and factorise. Take out x first, then use difference of squares.", focus="a"),
                Ans("a", ["x=-2,\\ 0,\\ 2"], "The intercepts are minus 2, 0 and 2."),
                Diag("Here is the curve. It crosses the axis three times.", n=2, focus="b"),
                Step(["\\int_0^2 (x^3-4x)\\,\\mathrm{d}x=\\left[\\frac{x^4}{4}-2x^2\\right]_0^2"], "Part b. Integrate, then substitute 2 and 0.", clear=True),
                Step(["=(4-8)-0=-4"], "Two to the 4 is 16, over 4 is 4. Then 2 times 4 is 8."),
                Ans("b", ["-4"], "The integral is minus 4."),
                Diag("The negative value means this piece lies below the axis.", n=2, focus="c"),
                Step(["\\int_{-2}^{0}(x^3-4x)\\,\\mathrm{d}x=0-(4-8)=4"], "Part c. The piece from minus 2 to 0 is above the axis. Its integral is positive 4.", clear=True),
                Why("Do not integrate from $-2$ to $2$. The answer would be 0, because the pieces cancel.", "Integrating straight across gives 0, because the signs cancel.", kind="trap"),
                Step(["A=|4|+|-4|"], "Area must be positive. Take the size of each piece and add."),
                Ans("c", ["A=8"], "The total area is 8."),
            ],
            rule="Find the crossings, split there, make each piece positive, then add.",
            say_rule="Pattern rule. Split at the axis crossings. Make each piece positive, then add."),

        # ---------------------------------------------------------- Q5
        Question(num=5, kind="Area using y: integrate with respect to y", calc=False,
            q_lines=["The curve $C$ has equation $y=\\ln x$. The region $R$ lies between $C$, the $y$-axis and the lines $y=0$ and $y=2$.",
                     ("a", "Express $x$ in terms of $y$, and find the area of $R$.", 3),
                     ("b", "Hence find the area under $C$ between $x=1$ and $x=\\mathrm{e}^2$.", 3)],
            say_q="The curve C has equation y equals natural log of x. The region R lies between C, the y axis, and the lines y equals 0 and y equals 2. "
                  "Part eigh. Express x in terms of y, and find the area of R. "
                  "Part b. Hence find the area under C between x equals 1 and x equals e squared.",
            plan="Rewrite x in terms of y. Integrate with respect to y. Then use a rectangle to get the other area.",
            say_plan="Make x the subject, and integrate with respect to y. Then use a rectangle for part b.",
            diagram=D5,
            beats=[
                Step(["y=\\ln x\\ \\Rightarrow\\ x=\\mathrm{e}^{y}"], "Part a. Make x the subject.", focus="a"),
                Diag("Here is the region R. It is between the curve and the y axis.", n=3),
                Step(["A_R=\\int_0^2 \\mathrm{e}^{y}\\,\\mathrm{d}y=\\left[\\mathrm{e}^{y}\\right]_0^2"], "The area next to the y axis is the integral of x dy, with y from 0 to 2."),
                Why("Area against the $y$-axis uses $\\int x\\,\\mathrm{d}y$ with $y$ limits. Do not use the $x$ limits.", "Use y limits, not x limits.", kind="trap"),
                Ans("a", ["x=\\mathrm{e}^{y},\\quad A_R=\\mathrm{e}^2-1"], "x equals e to the y, and the area is e squared minus 1."),
                Step(["\\mathrm{rectangle}=\\mathrm{e}^2\\times 2=2\\mathrm{e}^2"], "Part b. Draw a rectangle from x equals 0 to e squared, and y from 0 to 2. Its area is 2 e squared.", clear=True, focus="b"),
                Step(["\\mathrm{area\\ under\\ }C=2\\mathrm{e}^2-A_R"], "The rectangle is made of R and the area under the curve from 1 to e squared. Subtract."),
                Step(["=2\\mathrm{e}^2-(\\mathrm{e}^2-1)"], "Substitute the answer from part a."),
                Ans("b", ["\\mathrm{e}^2+1"], "The area under the curve is e squared plus 1."),
            ],
            rule="Area next to the y axis: x in terms of y, then integrate dy. Use a rectangle for hence parts.",
            say_rule="Pattern rule. Area next to the y axis means x in terms of y, integrate d y. Hence parts often use a rectangle."),

        # ---------------------------------------------------------- Q6
        Question(num=6, kind="Unknown limit k, and reject a solution", calc=False,
            q_lines=["Let $k>0$. The area under the curve $y=\\frac{4}{2x+1}$, from $x=0$ to $x=k$, is $\\ln 9$.",
                     ("a", "Show that the area equals $2\\ln(2k+1)$.", 3),
                     ("b", "Find the value of $k$.", 3)],
            say_q="Let k be greater than zero. The area under the curve y equals 4 over 2 x plus 1, from x equals 0 to x equals k, is natural log of 9. "
                  "Part eigh. Show that the area equals 2 natural log of 2 k plus 1. Part b. Find the value of k.",
            plan="Integrate with limits 0 and k. Then set it equal to ln 9 and solve, checking the sign of k.",
            say_plan="Integrate between 0 and k. Then set the result equal to natural log of 9, and solve for k.",
            beats=[
                Step(["\\int_0^k \\frac{4}{2x+1}\\,\\mathrm{d}x=\\left[2\\ln|2x+1|\\right]_0^k"], "Part a. This is one over a linear. Divide by 2, so 4 over 2 gives 2 natural log.", focus="a"),
                Step(["=2\\ln(2k+1)-2\\ln 1"], "Substitute the limits."),
                Why("Natural log of 1 is 0. Since $k>0$, $2k+1>0$, so the modulus signs can go.", "Natural log of 1 is zero, and 2 k plus 1 is positive.", kind="tip"),
                Ans("a", ["A=2\\ln(2k+1)"], "So the area is 2 natural log of 2 k plus 1. That is what we wanted."),
                Step(["2\\ln(2k+1)=\\ln 9"], "Part b. Set the area equal to natural log of 9.", clear=True, focus="b"),
                Step(["\\ln(2k+1)^2=\\ln 9"], "Use the power rule to bring the 2 inside the log."),
                Step(["(2k+1)^2=9\\ \\Rightarrow\\ 2k+1=\\pm 3"], "Remove the logs. Do not forget both signs when you square root."),
                Step(["k=1\\quad\\mathrm{or}\\quad k=-2"], "Solve each case."),
                Why("The question says $k>0$, so reject $k=-2$. Always read the conditions.", "k is positive, so reject minus 2.", kind="trap"),
                Ans("b", ["k=1"], "So k equals 1."),
            ],
            rule="Integrate with limit k, then solve. Reject any value that breaks the conditions.",
            say_rule="Pattern rule. Integrate with the limit k, set up the equation, and reject any value that breaks the conditions."),
    ],
    outro=Outro(
        recap=[
            ("Rewrite, then integrate", "Split fractions into powers, then add one and divide."),
            ("Plus C", "Use a point on the curve to find the constant."),
            ("Between curves", "Top minus bottom, between the intersections."),
            ("Area and the axis", "Split at crossings and make each piece positive."),
            ("Area using y", "Make x the subject, and integrate d y."),
            ("Unknown limit", "Solve the equation, and reject values that break the conditions."),
        ],
        say_recap="Let's recap.",
        stuck=[("Do I need to rewrite it first?", "First, is it a fraction or a root? Rewrite it as powers."),
               ("Is part of the area below the axis?", "Second, does the curve cross the axis? Split there."),
               ("Which is the top curve, and did I use the right limits?", "Third, which curve is on top, and are these the right limits?")],
        say_stuck="When you are stuck, ask three questions.",
        say_final="Now go do the past papers."),
)
