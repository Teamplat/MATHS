from engine.api import *

D1 = Diagram(xlim=(-6, 6), ylim=(-8, 10), xticks=[-4, -2, 0, 2, 4], yticks=[-8, -4, 0, 4, 8], xlabel="x", ylabel="y",
             layers=[VLine(1, color="p", dashed=True), HLine(2, color="g", dashed=True),
                     Pts([(-2, 0, "$-2$"), (0, -4, "$-4$")], color="y"),
                     Curve("(2*x+4)/(x-1)", color="c", x0=-6, x1=0.6, label="$f$"),
                     Curve("(2*x+4)/(x-1)", color="c", x0=1.6, x1=6)])

D5 = Diagram(xlim=(-2, 6), ylim=(-2, 12), xticks=[0, 2, 4, 6], yticks=[0, 4, 8, 12], xlabel="x", ylabel="y",
             layers=[VLine(1, color="p", dashed=True), HLine(3, color="g", dashed=True),
                     Curve("(3*x+1)/(x-1)", color="c", x0=-2, x1=0.7), Curve("(3*x+1)/(x-1)", color="c", x0=1.4, x1=6, label="$f$"),
                     Shade("(3*x+1)/(x-1)", 2, 4, f2=0, color="y")])

D6 = Diagram(xlim=(-6, 6), ylim=(-12, 18), xticks=[-4, -2, 0, 2, 4], yticks=[-8, 0, 8, 16], xlabel="x", ylabel="y",
             layers=[VLine(1, color="p", dashed=True), VLine(-1, color="p", dashed=True), HLine(3, color="g", dashed=True),
                     Pts([(-2, 0, "$-2$"), (2, 0, "$2$"), (0, 12, "$12$")], color="y"),
                     Curve("(3*x**2-12)/(x**2-1)", color="c", x0=-6, x1=-1.3),
                     Curve("(3*x**2-12)/(x**2-1)", color="c", x0=-0.6, x1=0.6, label="$f$"),
                     Curve("(3*x**2-12)/(x**2-1)", color="c", x0=1.3, x1=6)])

VIDEO = Video(
    id="2.3", title="Rational functions", chip="2.3 Rational functions",
    hook=Hook("Rational functions", "Asymptotes, intercepts, inverses and inequalities",
              "Rational functions. A fraction with x on the top and x on the bottom. They appear in almost every Paper 1, "
              "usually as asymptotes and a sketch, and they sneak into the long questions with inverses, inequalities and calculus. "
              "The ideas are small, and by the end they will feel easy."),
    plan=Plan("What we'll cover", "Six questions, six types.", [
        ("Asymptotes, intercepts, sketch", "First, asymptotes, intercepts, a sketch, and a simple inequality."),
        ("Find unknowns, transformations", "Second, finding unknowns from asymptotes, then transformations."),
        ("Inverse and self-inverse", "Third, inverse functions and self-inverse functions."),
        ("Equation and inequality (GDC)", "Fourth, a rational equation and inequality on the calculator."),
        ("Calculus with a rational function", "Fifth, a long calculus question: gradient and area."),
        ("Even rational, asymptotes, range", "And last, an even function, with a tricky range."),
    ]),
    core=[
        Core("Asymptotes and intercepts", "Big idea one. Three things to find, every time.", [
            ("Vertical: bottom $=0$", "Vertical asymptote. Set the bottom equal to zero."),
            ("Horizontal: ratio of leading coefficients", "Horizontal asymptote. Let x get huge, and compare the leading terms."),
            ("Intercepts: $x=0$ and top $=0$", "Intercepts. Put x equals zero for the y one, and the top equal to zero for the x one."),
        ]),
        Core("Split the fraction", "Big idea two. Rewrite it as a shifted reciprocal.", [
            ("M:\\frac{ax+b}{cx+d}=p+\\frac{q}{x-h}", "Divide the top by the bottom, to get a constant plus a small fraction."),
            ("Asymptotes: $x=h$ and $y=p$", "Now the asymptotes can be read straight off."),
            ("Graph of $\\frac{1}{x}$, shifted and stretched", "It is just the graph of one over x, shifted and stretched."),
        ]),
        Core("Inverse and range", "Big idea three. Swap, then rearrange.", [
            ("Swap $x$ and $y$, make $y$ the subject", "For the inverse, swap x and y, then make y the subject."),
            ("Domain of $f^{-1}$ = range of $f$", "The domain of the inverse is the range of the original."),
        ]),
    ],
    questions=[
        # ------------------------------------------------------------ Q1
        Question(num=1, kind="Asymptotes, intercepts and sketch", calc=False,
            q_lines=["The function $f(x)=\\frac{2x+4}{x-1}$, for $x\\neq 1$.",
                     ("a", "Write down the equations of the two asymptotes.", 2),
                     ("b", "Find the coordinates of the axes intercepts.", 2),
                     ("c", "Sketch the graph of $y=f(x)$.", 2),
                     ("d", "Hence solve $f(x)>0$.", 2)],
            say_q="The function f of x equals 2 x plus 4, all over x minus 1, for x not equal to 1. "
                  "Part a. Write down the equations of the two asymptotes. Part b. Find the coordinates of the axes intercepts. "
                  "Part c. Sketch the graph of y equals f of x. Part d. Hence solve f of x greater than zero.",
            plan="Bottom zero gives the vertical asymptote. Leading terms give the horizontal one. Then the intercepts.",
            say_plan="Bottom zero gives one asymptote. The leading terms give the other. Then we find where it crosses the axes.",
            diagram=D1,
            beats=[
                Step(["x-1=0\\ \\Rightarrow\\ x=1"], "Vertical asymptote. Set the bottom equal to zero.", focus="a"),
                Why("The function cannot divide by zero, so $x=1$ is a wall the graph never touches.", "You cannot divide by zero, so the graph never touches that line.", kind="why"),
                Step(["x\\to\\infty:\\ \\ f\\to\\frac{2x}{x}=2"], "Horizontal asymptote. For huge x, only the leading terms matter. Two x over x is 2."),
                Ans("a", ["x=1,\\quad y=2"], "The asymptotes are x equals 1, and y equals 2."),
                Step(["x=0:\\ \\ f(0)=\\frac{4}{-1}=-4"], "Part b. Put x equals zero for the y intercept.", clear=True, focus="b"),
                Step(["2x+4=0\\ \\Rightarrow\\ x=-2"], "For the x intercept, make the top zero."),
                Ans("b", ["(-2,0)\\ \\mathrm{and}\\ (0,-4)"], "So the intercepts are minus 2, 0, and 0, minus 4."),
                Diag("Part c. Draw the dashed asymptotes first, then plot the two intercepts.", n=3, focus="c"),
                Why("One branch passes through both intercepts. The other branch sits in the opposite corner of the asymptotes.", "The branch through the intercepts is left of the wall. The other branch is in the opposite corner.", kind="tip"),
                Diag("Now draw the curve, hugging the asymptotes without crossing them.", n=2),
                Ans("c", ["\\mathrm{Two\\ branches,\\ asymptotes\\ and\\ intercepts\\ labelled}"], "That is the sketch. Label every asymptote and intercept."),
                Step(["f(x)>0:\\ \\mathrm{graph\\ above\\ the\\ axis}"], "Part d. Read it off the graph. We want the parts above the x axis.", clear=True, focus="d"),
                Why("The left branch is above the axis for $x<-2$. The right branch is above for all $x>1$. Not $x=1$ itself.", "Left of minus 2, and right of 1. Do not include 1 itself.", kind="trap"),
                Ans("d", ["x<-2\\ \\ \\mathrm{or}\\ \\ x>1"], "So x is less than minus 2, or x is greater than 1."),
            ],
            rule="Vertical: bottom is zero. Horizontal: leading terms. Then intercepts, and read inequalities off the sketch.",
            say_rule="Pattern rule. Bottom zero for vertical. Leading terms for horizontal. Then read inequalities off the sketch."),

        # ------------------------------------------------------------ Q2
        Question(num=2, kind="Unknowns from asymptotes, transformations", calc=False,
            q_lines=["The function $f(x)=\\frac{ax+b}{x+c}$ has asymptotes $x=3$ and $y=2$. The graph passes through $(0,-4)$.",
                     ("a", "Find the values of $a$, $b$ and $c$.", 5),
                     ("b", "Show that $f(x)=2+\\frac{18}{x-3}$.", 2),
                     ("c", "Describe a sequence of two transformations that maps $y=\\frac{1}{x}$ onto $y=f(x)$.", 3)],
            say_q="The function f of x equals eigh x plus b, all over x plus c, has asymptotes x equals 3 and y equals 2. "
                  "The graph passes through the point 0, minus 4. Part a. Find the values of eigh, b and c. "
                  "Part b. Show that f of x equals 2 plus 18 over x minus 3. "
                  "Part c. Describe a sequence of two transformations that maps y equals 1 over x onto y equals f of x.",
            plan="Use each asymptote and the point, one fact at a time. Then split the fraction.",
            say_plan="Each asymptote gives one unknown. The point gives the last one. Then we split the fraction.",
            beats=[
                Step(["x+c=0\\ \\mathrm{at}\\ x=3\\ \\Rightarrow\\ c=-3"], "The vertical asymptote is where the bottom is zero. So x plus c is zero at x equals 3.", focus="a"),
                Why("Sign trap. The bottom is $x-3$, so $c=-3$, not $3$.", "Careful with the sign. The bottom is x minus 3, so c is minus 3.", kind="trap"),
                Step(["y=\\frac{a}{1}=a\\ \\Rightarrow\\ a=2"], "The horizontal asymptote is the ratio of the leading coefficients. That is eigh over 1, so eigh is 2."),
                Step(["f(0)=\\frac{b}{-3}=-4\\ \\Rightarrow\\ b=12"], "Now the point. Put x equals zero, and f equals minus 4."),
                Ans("a", ["a=2,\\quad b=12,\\quad c=-3"], "So eigh is 2, b is 12, and c is minus 3."),
                Step(["f(x)=\\frac{2x+12}{x-3}", "2x+12=2(x-3)+18"], "Part b. Rewrite the top using the bottom. Two lots of x minus 3, plus 18.", clear=True, focus="b"),
                Step(["f(x)=\\frac{2(x-3)+18}{x-3}=2+\\frac{18}{x-3}"], "Split the fraction. The first part cancels to 2."),
                Why("Write the middle line. That is the method mark, since this is a show that.", "Write the middle line. It is a show that question, so every line counts.", kind="tip"),
                Ans("b", ["f(x)=2+\\frac{18}{x-3}"], "That is what we wanted."),
                Step(["y=\\frac{1}{x}\\ \\to\\ y=\\frac{18}{x}"], "Part c. First, a vertical stretch with scale factor 18.", clear=True, focus="c"),
                Step(["y=\\frac{18}{x}\\ \\to\\ y=\\frac{18}{x-3}+2"], "Then a translation. 3 to the right, and 2 up."),
                Why("Say both words: stretch AND translation. Give the scale factor and the vector.", "Name both transformations, with the scale factor and the vector.", kind="tip"),
                Ans("c", ["\\mathrm{Vertical\\ stretch,\\ scale\\ factor\\ 18}", "\\mathrm{then\\ translation}\\ \\binom{3}{2}"], "Stretch vertically by 18, then translate by 3, 2."),
            ],
            rule="Bottom zero gives c. Leading terms give the horizontal line. Split the fraction to read the transformations.",
            say_rule="Pattern rule. Each asymptote gives an unknown. Split the fraction to see the transformations."),

        # ------------------------------------------------------------ Q3
        Question(num=3, kind="Inverse and self-inverse", calc=False,
            q_lines=["The function $f(x)=\\frac{3x+1}{x-2}$, for $x\\neq 2$.",
                     ("a", "Find an expression for $f^{-1}(x)$.", 4),
                     ("b", "Write down the domain and range of $f^{-1}$.", 2),
                     "The function $g(x)=\\frac{kx+4}{x-3}$, for $x\\neq 3$, is self-inverse.",
                     ("c", "Find the value of $k$.", 4)],
            say_q="The function f of x equals 3 x plus 1, all over x minus 2, for x not equal to 2. "
                  "Part a. Find an expression for f inverse of x. Part b. Write down the domain and range of f inverse. "
                  "The function g of x equals k x plus 4, all over x minus 3, for x not equal to 3, is self inverse. "
                  "Part c. Find the value of k.",
            plan="Swap x and y, then collect the y terms. Self-inverse means g inverse equals g.",
            say_plan="Swap x and y, and collect the y terms. For the self-inverse, g inverse must equal g.",
            beats=[
                Step(["y=\\frac{3x+1}{x-2}"], "Write y equals f of x.", focus="a"),
                Step(["x=\\frac{3y+1}{y-2}"], "Swap x and y. This is the inverse idea."),
                Step(["x(y-2)=3y+1", "xy-2x=3y+1"], "Multiply out the bottom, and expand the bracket."),
                Step(["xy-3y=2x+1", "y(x-3)=2x+1"], "Collect every y term on one side, and factorise."),
                Why("Get all the y terms together. This factorising step is the one that earns the mark.", "All the y terms go on one side, then factorise. That is the key step.", kind="tip"),
                Ans("a", ["f^{-1}(x)=\\frac{2x+1}{x-3}"], "So f inverse of x is 2 x plus 1, over x minus 3."),
                Step(["\\mathrm{domain\\ of\\ }f^{-1}=\\mathrm{range\\ of\\ }f", "\\mathrm{asymptotes\\ of\\ }f^{-1}:\\ x=3,\\ y=2"], "Part b. The inverse has its own asymptotes. Read them from the formula.", clear=True, focus="b"),
                Why("Domain of the inverse is the range of $f$. The horizontal asymptote of $f$ is $y=3$, so the range misses 3.", "The domain of the inverse is the range of f. That is why the domain misses 3.", kind="why"),
                Ans("b", ["\\mathrm{Domain:}\\ x\\neq 3", "\\mathrm{Range:}\\ y\\neq 2"], "The domain is x not equal to 3. The range is y not equal to 2."),
                Step(["x=\\frac{ky+4}{y-3}", "xy-3x=ky+4"], "Part c. Find g inverse the same way. Swap, then multiply out.", clear=True, focus="c"),
                Step(["y(x-k)=3x+4", "g^{-1}(x)=\\frac{3x+4}{x-k}"], "Collect the y terms, and factorise."),
                Step(["\\frac{3x+4}{x-k}=\\frac{kx+4}{x-3}"], "Self-inverse means g inverse is the same function as g."),
                Why("Quick check: comparing the bottoms, $k=3$. Also the top: $3x+4$ matches $kx+4$ when $k=3$.", "Compare the bottoms, and the tops. Both say k equals 3.", kind="tip"),
                Ans("c", ["k=3"], "So k is 3."),
            ],
            rule="Inverse: swap, collect the y terms, factorise. Self-inverse: the inverse equals the original.",
            say_rule="Pattern rule. For an inverse, swap, collect the y terms, and factorise. Self inverse means the inverse equals the original."),

        # ------------------------------------------------------------ Q4
        Question(num=4, kind="Rational equation and inequality", calc=True,
            q_lines=["The functions $f(x)=\\frac{2x+1}{x-1}$ for $x\\neq 1$, and $g(x)=x+1$.",
                     ("a", "Find the exact solutions of $f(x)=g(x)$.", 4),
                     ("b", "Hence solve $f(x)>g(x)$.", 3)],
            say_q="The functions f of x equals 2 x plus 1, all over x minus 1, for x not equal to 1, and g of x equals x plus 1. "
                  "Part a. Find the exact solutions of f of x equals g of x. Part b. Hence solve f of x greater than g of x.",
            plan="Multiply out the fraction to get a quadratic. Then graph both, and read the inequality from the picture.",
            say_plan="Clear the fraction to get a quadratic. Then read the inequality from the graph.",
            beats=[
                Step(["\\frac{2x+1}{x-1}=x+1"], "Set the two functions equal.", focus="a"),
                Step(["2x+1=(x+1)(x-1)", "2x+1=x^2-1"], "Multiply both sides by x minus 1. The brackets make a difference of squares."),
                Why("Never cancel an $x$ term. Multiply every term, then bring all to one side.", "Multiply through, never divide by something with x in it. Bring everything to one side.", kind="trap"),
                Step(["x^2-2x-2=0"], "Rearrange to a quadratic equals zero."),
                Why("Menu, Equation, Polynomial. Degree 2. Enter 1, minus 2, minus 2. Solve. Or use the quadratic formula for exact roots.", "On the calculator, use the polynomial solver, degree 2, with 1, minus 2, minus 2.", kind="gdc"),
                Step(["x=\\frac{2\\pm\\sqrt{12}}{2}=1\\pm\\sqrt{3}"], "For the exact answer, use the quadratic formula. Root 12 is 2 root 3."),
                Ans("a", ["x=1+\\sqrt{3}\\ (\\approx 2.73)", "x=1-\\sqrt{3}\\ (\\approx -0.732)"], "So x is 1 plus root 3, or 1 minus root 3."),
                Step(["\\mathrm{Graph\\ }y=f(x)\\ \\mathrm{and\\ }y=g(x)"], "Part b. Sketch or plot both on the calculator. We want where the curve is above the line.", clear=True, focus="b"),
                Why("Do not forget the asymptote $x=1$. The graph jumps there, so the sign changes at $x=1$ too.", "Do not forget the asymptote at x equals 1. The graph jumps there, so it splits the answer.", kind="trap"),
                Step(["x<1-\\sqrt{3}\\ \\ \\mathrm{or}\\ \\ 1<x<1+\\sqrt{3}"], "The curve is above the line left of the first crossing, and between the asymptote and the second crossing."),
                Ans("b", ["x<-0.732\\ \\ \\mathrm{or}\\ \\ 1<x<2.73"], "So x is less than minus 0.732, or between 1 and 2.73."),
            ],
            rule="Equation: multiply out, then solve the quadratic. Inequality: use the graph, and split at the asymptote.",
            say_rule="Pattern rule. For an equation, multiply out. For an inequality, use the graph, and split at the asymptote."),

        # ------------------------------------------------------------ Q5
        Question(num=5, kind="Gradient and area of a rational function", calc=False,
            q_lines=["The function $f(x)=\\frac{3x+1}{x-1}$, for $x\\neq 1$.",
                     ("a", "Use the quotient rule to show that $f'(x)=-\\frac{4}{(x-1)^2}$.", 3),
                     ("b", "Find the coordinates of the points where the gradient of the curve is $-1$.", 4),
                     ("c", "Find the exact area bounded by the curve, the $x$-axis, $x=2$ and $x=4$.", 5)],
            say_q="The function f of x equals 3 x plus 1, all over x minus 1, for x not equal to 1. "
                  "Part a. Use the quotient rule to show that f dash of x equals minus 4 over x minus 1, all squared. "
                  "Part b. Find the coordinates of the points where the gradient of the curve is minus 1. "
                  "Part c. Find the exact area bounded by the curve, the x axis, x equals 2 and x equals 4.",
            plan="Quotient rule for the gradient. For the area, split the fraction first, so it integrates to a log.",
            say_plan="Quotient rule for the gradient. For the area, split the fraction first, so it becomes a log.",
            diagram=D5,
            beats=[
                Step(["f'=\\frac{u'v-uv'}{v^2}", "u=3x+1,\\ \\ v=x-1"], "Part a. Quotient rule. Name the top u and the bottom v.", focus="a"),
                Step(["f'(x)=\\frac{3(x-1)-(3x+1)(1)}{(x-1)^2}"], "Put in u dash is 3, and v dash is 1."),
                Step(["=\\frac{3x-3-3x-1}{(x-1)^2}=-\\frac{4}{(x-1)^2}"], "Expand the top. The x terms cancel."),
                Why("Careful with the minus sign. Put the whole second product in brackets.", "Watch the minus sign. Put the second product in brackets.", kind="trap"),
                Ans("a", ["f'(x)=-\\frac{4}{(x-1)^2}"], "That is the result, and it is a show that, so keep the middle line."),
                Step(["-\\frac{4}{(x-1)^2}=-1", "(x-1)^2=4"], "Part b. Set the gradient equal to minus 1, and rearrange.", clear=True, focus="b"),
                Step(["x-1=\\pm 2\\ \\Rightarrow\\ x=3\\ \\mathrm{or}\\ x=-1"], "Square root both sides, with plus and minus."),
                Why("Do not forget the minus root. Then find $y$ for both $x$ values.", "Do not drop the negative root. And find y for both.", kind="trap"),
                Step(["f(3)=\\frac{10}{2}=5", "f(-1)=\\frac{-2}{-2}=1"], "Find the y coordinates."),
                Ans("b", ["(3,5)\\ \\mathrm{and}\\ (-1,1)"], "So the points are 3, 5, and minus 1, 1."),
                Diag("Part c. The curve is above the axis between 2 and 4, so the area is just the integral.", n=4, focus="c"),
                Step(["f(x)=3+\\frac{4}{x-1}"], "First, split the fraction. 3 times x minus 1 plus 4 is 3 x plus 1.", clear=True),
                Step(["A=\\int_2^4 \\left(3+\\frac{4}{x-1}\\right)dx", "=\\left[3x+4\\ln(x-1)\\right]_2^4"], "Integrate. The one over x minus 1 term gives a natural log."),
                Step(["=(12+4\\ln 3)-(6+4\\ln 1)"], "Substitute the limits, top minus bottom."),
                Why("$\\ln 1=0$. Leave the answer exact, with $\\ln 3$. No decimals.", "Natural log of 1 is zero. Keep the answer exact.", kind="tip"),
                Ans("c", ["A=6+4\\ln 3"], "So the area is 6 plus 4 natural log of 3."),
            ],
            rule="Gradient: quotient rule. Area: split the fraction, then integrate to a log.",
            say_rule="Pattern rule. For the gradient, use the quotient rule. For the area, split the fraction, then integrate to a log."),

        # ------------------------------------------------------------ Q6
        Question(num=6, kind="Even rational function and range", calc=True,
            q_lines=["The function $f(x)=\\frac{3x^2-12}{x^2-1}$, for $x\\neq \\pm 1$.",
                     ("a", "Show that $f$ is an even function.", 2),
                     ("b", "Write down the equations of the three asymptotes, and the axes intercepts.", 4),
                     ("c", "Find the range of $f$.", 4),
                     ("d", "Solve $f(x)=-1$.", 2)],
            say_q="The function f of x equals 3 x squared minus 12, all over x squared minus 1, for x not equal to plus or minus 1. "
                  "Part a. Show that f is an even function. Part b. Write down the equations of the three asymptotes, and the axes intercepts. "
                  "Part c. Find the range of f. Part d. Solve f of x equals minus 1.",
            plan="Even means f of minus x equals f of x. Split the fraction, then look at the sketch for the range.",
            say_plan="Even means f of minus x equals f of x. Then split the fraction, and use the sketch to find the range.",
            diagram=D6,
            beats=[
                Step(["f(-x)=\\frac{3(-x)^2-12}{(-x)^2-1}=\\frac{3x^2-12}{x^2-1}=f(x)"], "Replace x with minus x. Squares kill the sign, so we get f of x back.", focus="a"),
                Ans("a", ["f(-x)=f(x)\\ \\Rightarrow\\ f\\ \\mathrm{is\\ even}"], "So f is even. The graph is symmetric in the y axis."),
                Step(["x^2-1=0\\ \\Rightarrow\\ x=1,\\ x=-1"], "Part b. Bottom zero gives two vertical asymptotes.", clear=True, focus="b"),
                Step(["x\\to\\infty:\\ \\ y=\\frac{3x^2}{x^2}=3"], "The leading terms give the horizontal asymptote, y equals 3."),
                Step(["f(0)=\\frac{-12}{-1}=12", "3x^2-12=0\\ \\Rightarrow\\ x=\\pm 2"], "Intercepts. Put x equals zero, and make the top zero."),
                Ans("b", ["x=\\pm 1,\\quad y=3", "(0,12),\\ (2,0),\\ (-2,0)"], "Asymptotes x equals plus or minus 1, and y equals 3. Intercepts 0, 12, and plus or minus 2, 0."),
                Diag("Part c. Use the sketch. Three pieces: left, middle and right.", n=4, focus="c"),
                Step(["f(x)=3-\\frac{9}{x^2-1}"], "Split the fraction, to see how f behaves.", clear=True),
                Step(["|x|>1:\\ \\ x^2-1>0\\ \\Rightarrow\\ f<3"], "For the outer pieces, the bottom is positive, so we take away something positive."),
                Step(["|x|<1:\\ \\ -1\\leq x^2-1<0\\ \\Rightarrow\\ f\\geq 12"], "For the middle piece, the bottom is negative, from minus 1 up to zero, so f is 12 or more."),
                Why("The middle piece has its minimum at $(0,12)$. The range is two separate parts.", "The middle piece starts at 12 and goes up. The range is in two parts.", kind="trap"),
                Ans("c", ["f(x)<3\\ \\ \\mathrm{or}\\ \\ f(x)\\geq 12"], "The range is f less than 3, or f at least 12."),
                Step(["3-\\frac{9}{x^2-1}=-1"], "Part d. Use the split form, or plot it on the calculator.", clear=True, focus="d"),
                Why("Graph $y=f(x)$ and $y=-1$. Press menu, Analyze Graph, Intersection. Or solve by hand: $x^2=\\frac{13}{4}$.", "On the calculator, graph both, then Analyze Graph, Intersection. Or solve by hand.", kind="gdc"),
                Ans("d", ["x=\\pm 1.80\\ (3\\ \\mathrm{s.f.})"], "So x is plus or minus 1.80, to 3 significant figures."),
            ],
            rule="Even: f of minus x is f of x. Range: split the fraction, then check each piece of the graph.",
            say_rule="Pattern rule. Even means f of minus x equals f of x. For the range, split the fraction and check each piece."),
    ],
    outro=Outro(
        recap=[
            ("Asymptotes, intercepts, sketch", "Bottom zero, leading terms, and the intercepts."),
            ("Unknowns and transformations", "Asymptotes give unknowns. Split the fraction for transformations."),
            ("Inverse and self-inverse", "Swap, collect the y terms, factorise."),
            ("Equation and inequality", "Multiply out, then use the graph and the asymptote."),
            ("Calculus", "Quotient rule for gradient. Split, then log for area."),
            ("Even function and range", "Check each piece of the graph for the range."),
        ],
        say_recap="Let's recap.",
        stuck=[("Can I split the fraction into a constant plus a small fraction?", "First, can I split the fraction into a constant and a small fraction?"),
               ("Where are the asymptotes, and did I check each piece of the graph?", "Second, where are the asymptotes, and have I checked every piece of the graph?"),
               ("Did I exclude the value that makes the bottom zero?", "Third, did I exclude the value that makes the bottom zero?")],
        say_stuck="When you are stuck, ask three questions.",
        say_final="Now go do the past papers."),
)
