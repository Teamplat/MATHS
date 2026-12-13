from engine.api import *

D1 = Diagram(xlim=(-1, 3), ylim=(0, 4), xticks=[0, 1, 2], yticks=[0, 1, 2, 3], xlabel="x", ylabel="y",
             layers=[Curve("3/(x+1)", color="c", x0=0, x1=2.6, label="$y$"), Shade("3/(x+1)", 0, 2, f2=0, color="c"),
                     Pts([(0, 3, "$3$"), (2, 1, "$1$")], color="y")])
D2 = Diagram(xlim=(-0.5, 3.5), ylim=(0, 7), xticks=[0, 1, 2, 3], yticks=[0, 2, 4, 6], xlabel="x", ylabel="y",
             layers=[Curve("x**2", color="c", x0=0, x1=2.5, label="$y=x^2$"), Curve("6-x", color="p", x0=0, x1=3.5, label="$y=6-x$"),
                     Shade("6-x", 0, 2, f2="x**2", color="g"), Pts([(2, 4, "$(2,4)$")], color="y")])
D3 = Diagram(xlim=(-6, 6), ylim=(-1, 10), xticks=[-6, -3, 0, 3, 6], yticks=[0, 3, 6, 9], xlabel="x", ylabel="y",
             layers=[Curve("x**2/4", color="c", x0=-6, x1=6, label="$y$"), HLine(9, color="y", dashed=True), Pts([(6, 9, "$(6,9)$")], color="y")])

VIDEO = Video(
    id="5.9", title="Volumes of Revolution", chip="5.9 Volumes",
    hook=Hook("Volumes of Revolution", "Spin a region round an axis and find the volume",
              "Volumes of revolution. This shows up almost every year. Paper 2 gives you a five or six mark question with a calculator, "
              "and Paper 1 loves an exact one with a trick inside. One formula, and a few habits, and it feels easy."),
    plan=Plan("What we'll cover", "Six questions.", [
        ("About the x-axis, exact", "First, the basic formula, and a region between two curves."),
        ("About the y-axis", "Second, spinning about the y-axis, so we swap x and y."),
        ("Unknown constant", "Third, an unknown constant, with no calculator."),
        ("Region between curves", "Fourth, a washer shape, with a calculator."),
        ("Show that, exact answer", "Fifth, a show that question with a hidden trick."),
        ("Container, long question", "And last, a long question on a bowl, with rates."),
    ]),
    core=[
        Core("About the x-axis", "Big idea one.", [
            ("M:V=\\pi\\int_a^b y^2\\,dx", "Spin the curve about the x-axis. Volume is pi times the integral of y squared, d x."),
            ("Square the whole function, then integrate", "Square the whole function first. Pi goes outside."),
        ]),
        Core("About the y-axis", "Big idea two.", [
            ("M:V=\\pi\\int_c^d x^2\\,dy", "About the y-axis, it is pi times the integral of x squared, d y."),
            ("Rewrite $x$ in terms of $y$. Limits are $y$ values.", "So write x in terms of y first. The limits must be y values."),
        ]),
        Core("Two curves: outer minus inner", "Big idea three.", [
            ("M:V=\\pi\\int_a^b \\left(y_1^2-y_2^2\\right)dx", "With a gap in the middle, square each curve and subtract."),
            ("Never square the difference", "Do not do top minus bottom, then square. Square first, then subtract."),
        ]),
    ],
    questions=[
        # ---------------------------------------------------------------- Q1
        Question(num=1, kind="Rotation about the x-axis", calc=False,
            q_lines=["Let $f(x)=\\frac{3}{x+1}$ for $0\\leq x\\leq 2$. The region under the graph of $f$ is rotated $360^\\circ$ about the $x$-axis.",
                     ("a", "Find the exact volume of the solid formed.", 4),
                     ("b", "The curve $y=x^2$ and the line $y=2x$ enclose a region. It is rotated $360^\\circ$ about the $x$-axis. Find its exact volume.", 5)],
            say_q="Let f of x equal 3 over x plus 1, for x from 0 to 2. The region under the graph of f is rotated 360 degrees about the x axis. "
                  "Part a. Find the exact volume of the solid formed. "
                  "Part b. The curve y equals x squared and the line y equals 2 x enclose a region. It is rotated 360 degrees about the x axis. Find its exact volume.",
            plan="Pi, integral of y squared. For part b, find where the curves meet, then outer squared minus inner squared.",
            say_plan="Pi times the integral of y squared. In part b, find where the curves meet first.",
            diagram=D1,
            beats=[
                Diag("Here is the region, under the curve.", n=3, focus="a"),
                Step(["V=\\pi\\int_0^2 \\left(\\frac{3}{x+1}\\right)^2 dx", "=9\\pi\\int_0^2 (x+1)^{-2}\\,dx"],
                     "Use the formula. Square the whole function. Nine comes out front, with pi."),
                Why("Square the 3 as well. People write 3 over x plus 1 squared, and lose the mark.", "Square the 3 as well. This is where people lose marks.", kind="trap"),
                Step(["=9\\pi\\left[-(x+1)^{-1}\\right]_0^2", "=9\\pi\\left(-\\frac{1}{3}+1\\right)"], "Integrate. Then put in 2, minus the value at 0."),
                Ans("a", ["V=6\\pi"], "Nine times two thirds is 6. So the volume is 6 pi."),
                Step(["x^2=2x\\ \\Rightarrow\\ x=0\\ \\mathrm{or}\\ 2", "\\mathrm{Line\\ is\\ above:}\\ 2x\\geq x^2"],
                     "Part b. Where do they meet? Set them equal. x is 0 or 2. In between, the line is higher.", clear=True, focus="b"),
                Step(["V=\\pi\\int_0^2 \\left((2x)^2-(x^2)^2\\right)dx", "=\\pi\\int_0^2 \\left(4x^2-x^4\\right)dx"],
                     "Outer squared, minus inner squared."),
                Why("Square each curve first, then subtract. Not top minus bottom, all squared.", "Square each curve first, then subtract.", kind="trap"),
                Step(["=\\pi\\left[\\frac{4x^3}{3}-\\frac{x^5}{5}\\right]_0^2", "=\\pi\\left(\\frac{32}{3}-\\frac{32}{5}\\right)"], "Integrate and substitute 2."),
                Ans("b", ["V=\\frac{64\\pi}{15}"], "Common denominator 15. The volume is 64 pi over 15."),
            ],
            rule="About the x-axis: V = pi times the integral of y squared. Two curves: outer squared minus inner squared.",
            say_rule="Pattern rule. About the x axis, pi times the integral of y squared. Two curves, outer squared minus inner squared."),

        # ---------------------------------------------------------------- Q2
        Question(num=2, kind="Rotation about the y-axis", calc=True,
            q_lines=["The curve $C$ has equation $y=3\\ln x$. The region bounded by $C$, the $y$-axis and the lines $y=0$ and $y=3$ is rotated $360^\\circ$ about the $y$-axis.",
                     ("a", "Express $x$ in terms of $y$.", 2),
                     ("b", "Find the volume of the solid formed, to 3 significant figures.", 4)],
            say_q="The curve C has equation y equals 3 natural log x. The region bounded by C, the y axis, and the lines y equals 0 and y equals 3 is rotated 360 degrees about the y axis. "
                  "Part a. Express x in terms of y. Part b. Find the volume of the solid formed, to 3 significant figures.",
            plan="About the y-axis, so write x in terms of y and integrate x squared with y limits.",
            say_plan="About the y axis. So we need x in terms of y, and limits that are y values.",
            beats=[
                Step(["\\frac{y}{3}=\\ln x"], "Part a. Divide by 3 to get ln x on its own.", focus="a"),
                Step(["x=\\mathrm{e}^{y/3}"], "Take e to the power of both sides."),
                Ans("a", ["x=\\mathrm{e}^{\\frac{y}{3}}"], "So x is e to the power y over 3."),
                Step(["V=\\pi\\int_0^3 \\left(\\mathrm{e}^{y/3}\\right)^2 dy", "=\\pi\\int_0^3 \\mathrm{e}^{2y/3}\\,dy"],
                     "Part b. Pi times the integral of x squared, d y. The limits are 0 and 3, already y values.", clear=True, focus="b"),
                Why("The limits are y values here. Do not turn them into x values.", "Keep the y limits, 0 and 3.", kind="trap"),
                Step(["=\\pi\\left[\\frac{3}{2}\\mathrm{e}^{2y/3}\\right]_0^3"], "Integrate. The one over two thirds gives three halves."),
                Why("Or use the calculator. Menu, Analysis, Integral. Type pi times e to the power 2y over 3, from 0 to 3.", "You can also use the calculator. Type pi times e to the 2 y over 3, from 0 to 3.", kind="gdc"),
                Ans("b", ["V=\\frac{3\\pi}{2}\\left(\\mathrm{e}^{2}-1\\right)", "V=30.1"], "The volume is 30.1, to 3 significant figures."),
            ],
            rule="About the y-axis: write x in terms of y, square it, use y limits.",
            say_rule="Pattern rule. About the y axis, write x in terms of y, then square it, and use y limits."),

        # ---------------------------------------------------------------- Q3
        Question(num=3, kind="Unknown constant in the volume", calc=False,
            q_lines=["Let $f(x)=a\\mathrm{e}^{-x}$, where $a>0$, for $0\\leq x\\leq \\ln 2$. The region under $f$ is rotated $360^\\circ$ about the $x$-axis.",
                     ("a", "Show that the volume is $\\frac{3\\pi a^2}{8}$.", 4),
                     ("b", "Given that the volume is $6\\pi$, find the value of $a$.", 2)],
            say_q="Let f of x equal eigh e to the minus x, where eigh is positive, for x from 0 to natural log 2. The region under f is rotated 360 degrees about the x axis. "
                  "Part a. Show that the volume is 3 pi eigh squared over 8. Part b. Given that the volume is 6 pi, find the value of eigh.",
            plan="Square the function, take constants out, integrate, then use e to the minus 2 ln 2 equals one quarter.",
            say_plan="Square the function, and take constants out. The tricky bit is e to the power of minus 2 natural log 2.",
            beats=[
                Step(["V=\\pi\\int_0^{\\ln 2}\\left(a\\mathrm{e}^{-x}\\right)^2 dx", "=\\pi a^2\\int_0^{\\ln 2}\\mathrm{e}^{-2x}\\,dx"],
                     "Part a. Use the formula. Square the function, and take pi and eigh squared outside.", focus="a"),
                Step(["=\\pi a^2\\left[-\\frac{1}{2}\\mathrm{e}^{-2x}\\right]_0^{\\ln 2}"], "Integrate. Divide by the minus 2."),
                Step(["=\\pi a^2\\left(-\\frac{1}{2}\\mathrm{e}^{-2\\ln 2}+\\frac{1}{2}\\right)"], "Substitute the limits. Top minus bottom."),
                Why("$\\mathrm{e}^{-2\\ln 2}=\\mathrm{e}^{\\ln (1/4)}=\\frac{1}{4}$. Use the power law of logs.", "Use the power law. Minus 2 natural log 2 is natural log of one quarter. So e to that is one quarter.", kind="tip"),
                Step(["=\\pi a^2\\left(-\\frac{1}{8}+\\frac{1}{2}\\right)"], "Now it is just fractions."),
                Ans("a", ["V=\\frac{3\\pi a^2}{8}"], "Three eighths. We have shown the result."),
                Step(["\\frac{3\\pi a^2}{8}=6\\pi", "a^2=16"], "Part b. Set it equal to 6 pi. Multiply by 8, divide by 3 pi.", clear=True, focus="b"),
                Why("The question says a is positive. Reject minus 4.", "The question says eigh is positive, so reject minus 4.", kind="trap"),
                Ans("b", ["a=4"], "So eigh is 4."),
            ],
            rule="Unknown in a volume: do the integral with the letter, then set equal to the given volume.",
            say_rule="Pattern rule. Keep the letter through the integral, then set it equal to the given volume."),

        # ---------------------------------------------------------------- Q4
        Question(num=4, kind="Region between two curves", calc=True,
            q_lines=["The curve $y=x^2$ and the line $y=6-x$ intersect at the point $P$ where $x>0$. The region $R$ is bounded by the curve, the line and the $y$-axis.",
                     ("a", "Find the coordinates of $P$.", 2),
                     ("b", "$R$ is rotated $360^\\circ$ about the $x$-axis. Find the volume of the solid, to 3 significant figures.", 4)],
            say_q="The curve y equals x squared and the line y equals 6 minus x intersect at the point P, where x is positive. The region R is bounded by the curve, the line and the y axis. "
                  "Part a. Find the coordinates of P. Part b. R is rotated 360 degrees about the x axis. Find the volume of the solid, to 3 significant figures.",
            plan="Find the meeting point for the limit, then line squared minus curve squared.",
            say_plan="The meeting point gives the upper limit. Then line squared minus curve squared.",
            diagram=D2,
            beats=[
                Step(["x^2=6-x", "x^2+x-6=0"], "Part a. Set the two equal.", focus="a"),
                Why("Calculator: solve x squared plus x minus 6 equals 0, or factorise to x plus 3, times x minus 2.", "Factorise, or use the polynomial solver. x is 2 or minus 3.", kind="gdc"),
                Ans("a", ["P=(2,\\ 4)"], "Take x positive. x is 2, and y is 6 minus 2, which is 4."),
                Diag("Here is the region, between the line and the curve.", n=4, focus="b"),
                Step(["V=\\pi\\int_0^2 \\left((6-x)^2-(x^2)^2\\right)dx", "=\\pi\\int_0^2 \\left((6-x)^2-x^4\\right)dx"],
                     "Part b. The line is above the curve. Line squared minus curve squared. Limits 0 to 2.", clear=True),
                Why("Do not write top minus bottom, squared. Square each one first.", "Square each one first. This is the classic lost mark.", kind="trap"),
                Why("Menu, Analysis, Integral. Type pi times the bracket, from 0 to 2.", "On the calculator, type pi times line squared minus x to the 4, from 0 to 2.", kind="gdc"),
                Ans("b", ["V=\\frac{664\\pi}{15}", "V=139"], "The volume is 139, to 3 significant figures."),
            ],
            rule="Between curves about the x-axis: pi times the integral of (top squared minus bottom squared).",
            say_rule="Pattern rule. Pi times the integral of top squared minus bottom squared."),

        # ---------------------------------------------------------------- Q5
        Question(num=5, kind="Show that, exact value", calc=False,
            q_lines=["Let $f(x)=\\frac{x}{\\sqrt{x^2+1}}$ for $0\\leq x\\leq 1$. The region under the graph of $f$ is rotated $360^\\circ$ about the $x$-axis.",
                     ("a", "Write down an expression for the volume $V$ as an integral.", 2),
                     ("b", "Hence show that $V=\\frac{\\pi(4-\\pi)}{4}$.", 5)],
            say_q="Let f of x equal x over the square root of x squared plus 1, for x from 0 to 1. The region under the graph of f is rotated 360 degrees about the x axis. "
                  "Part a. Write down an expression for the volume V as an integral. "
                  "Part b. Hence show that V equals pi times 4 minus pi, all over 4.",
            plan="Square f so the root disappears, then split the fraction with a bit of algebra.",
            say_plan="Squaring removes the root. Then we rewrite the fraction so it can be integrated.",
            beats=[
                Step(["V=\\pi\\int_0^1 \\left(\\frac{x}{\\sqrt{x^2+1}}\\right)^2 dx", "=\\pi\\int_0^1 \\frac{x^2}{x^2+1}\\,dx"], "Part a. Use the formula. Squaring kills the square root.", focus="a"),
                Ans("a", ["V=\\pi\\int_0^1 \\frac{x^2}{x^2+1}\\,dx"], "That is the integral."),
                Step(["\\frac{x^2}{x^2+1}=\\frac{(x^2+1)-1}{x^2+1}", "=1-\\frac{1}{x^2+1}"], "Part b. Add and subtract 1 on top, then split the fraction.", clear=True, focus="b"),
                Why("When top and bottom have the same degree, split off a 1. It is the standard trick.", "When the top and bottom have the same degree, split off a 1.", kind="tip"),
                Step(["V=\\pi\\int_0^1 \\left(1-\\frac{1}{x^2+1}\\right)dx"], "Put it back in the integral."),
                Step(["=\\pi\\left[x-\\arctan x\\right]_0^1"], "One over x squared plus 1 integrates to arctan x. This is in the formula booklet."),
                Step(["=\\pi\\left(1-\\frac{\\pi}{4}\\right)", "=\\frac{\\pi(4-\\pi)}{4}"], "Arctan of 1 is pi over 4. Arctan of 0 is zero."),
                Why("For a show that question, write the last line exactly as given.", "For show that, finish on exactly the line they gave.", kind="tip"),
                Ans("b", ["V=\\frac{\\pi(4-\\pi)}{4}"], "That is the result we were asked to show."),
            ],
            rule="Same degree top and bottom: split off a 1. Then use arctan for 1 over x squared plus 1.",
            say_rule="Pattern rule. If top and bottom have the same degree, split off a 1. Then one over x squared plus 1 gives arctan."),

        # ---------------------------------------------------------------- Q6
        Question(num=6, kind="Container and rates, Section B", calc=True,
            q_lines=["A bowl is formed by rotating the curve $y=\\frac{x^2}{4}$ for $0\\leq y\\leq 9$ about the $y$-axis. Lengths are in cm. Water depth is $h$.",
                     ("a", "Show that the volume of water is $V=2\\pi h^2$.", 3),
                     ("b", "Find the capacity of the bowl, to the nearest cm$^3$.", 2),
                     ("c", "Water enters at $6\\pi$ cm$^3$ per second. Find $\\frac{dh}{dt}$ when $h=3$.", 4),
                     ("d", "Find the time to fill the bowl from empty.", 2)],
            say_q="A bowl is formed by rotating the curve y equals x squared over 4, for y from 0 to 9, about the y axis. Lengths are in centimetres. Water is in the bowl to a depth h. "
                  "Part a. Show that the volume of water is V equals 2 pi h squared. Part b. Find the capacity of the bowl, to the nearest cubic centimetre. "
                  "Part c. Water is poured in at 6 pi cubic centimetres per second. Find the rate at which h increases when h equals 3. "
                  "Part d. Find the time to fill the bowl from empty.",
            plan="About the y-axis, so x squared in terms of y. Then differentiate V to link the rates.",
            say_plan="Write x squared in terms of y, integrate for the volume, then differentiate for the rates.",
            diagram=D3,
            beats=[
                Diag("Here is the bowl, as a cross section.", n=3, focus="a"),
                Step(["x^2=4y", "V=\\pi\\int_0^h 4y\\,dy"], "Part a. Make x squared the subject. Then pi times the integral of x squared, d y, from 0 up to h."),
                Step(["=\\pi\\left[2y^2\\right]_0^h", "=2\\pi h^2"], "Integrate and substitute. We get 2 pi h squared."),
                Ans("a", ["V=2\\pi h^2"], "That is the result we were asked to show."),
                Step(["h=9:\\ \\ V=2\\pi(9)^2=162\\pi"], "Part b. The bowl is full at depth 9.", clear=True, focus="b"),
                Ans("b", ["\\mathrm{Capacity}=509\\ \\mathrm{cm}^3"], "162 pi is 509 cubic centimetres."),
                Step(["V=2\\pi h^2", "\\frac{dV}{dh}=4\\pi h"], "Part c. Differentiate V with respect to h.", clear=True, focus="c"),
                Step(["\\frac{dV}{dt}=\\frac{dV}{dh}\\times\\frac{dh}{dt}", "6\\pi=4\\pi(3)\\times\\frac{dh}{dt}"], "Chain rule. dV by dt is the 6 pi we are given. Put h equals 3."),
                Why("Differentiate before you substitute h equals 3.", "Differentiate first, then put in h equals 3. Not the other way round.", kind="trap"),
                Ans("c", ["\\frac{dh}{dt}=0.5\\ \\mathrm{cm/s}"], "6 pi over 12 pi. The depth rises at 0.5 centimetres per second."),
                Step(["\\mathrm{time}=\\frac{162\\pi}{6\\pi}"], "Part d. Capacity divided by the rate.", clear=True, focus="d"),
                Ans("d", ["27\\ \\mathrm{seconds}"], "27 seconds."),
            ],
            rule="Container: volume by integration, then differentiate V with respect to h and use the chain rule.",
            say_rule="Pattern rule. Get V by integrating, then differentiate and use the chain rule for rates."),
    ],
    outro=Outro(
        recap=[
            ("About the x-axis", "About the x axis, pi times the integral of y squared."),
            ("About the y-axis", "About the y axis, write x in terms of y, and use y limits."),
            ("Unknown constant", "Keep the letter, and solve at the end."),
            ("Region between curves", "Outer squared minus inner squared."),
            ("Show that, exact", "Square, simplify, integrate, and finish on the given line."),
            ("Container and rates", "Volume, then differentiate, then chain rule."),
        ],
        say_recap="Let's recap.",
        stuck=[("Which axis is it rotated about?", "First, which axis is it rotated about? That decides x or y."),
               ("Is the function squared, with the right limits?", "Second, have I squared the function, and are the limits for the right variable?"),
               ("Is there a gap, so outer minus inner?", "Third, is there a gap in the middle? Then it is outer squared minus inner squared.")],
        say_stuck="When you are stuck, ask three questions.",
        say_final="Now go do the past papers."),
)
