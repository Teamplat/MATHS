from engine.api import *

# ---------------------------------------------------------------- diagrams
D1 = Diagram(xlim=(-3, 3.5), ylim=(-6, 6), xticks=[-2, 0, 2], yticks=[-4, 0, 4], xlabel="x", ylabel="y",
             layers=[Curve("x**3-4*x", color="c", label="$f$", label_at=-2.4),
                     Pts([(2, 0, "$P$")], color="y"),
                     Curve("8*(x-2)", color="g", x0=1.2, x1=2.6),
                     Curve("-(x-2)/8", color="p", x0=-3, x1=3.5),
                     Pts([(0, 0.25, "$Q$")], color="y")])

D4 = Diagram(xlim=(-2, 4), ylim=(-5, 6), xticks=[-1, 0, 1, 2, 3], yticks=[-4, 0, 4], xlabel="x", ylabel="y",
             layers=[Curve("x**2-2*x-3", color="c", label="$y=f'(x)$", label_at=2.55),
                     Pts([(-1, 0, "$-1$"), (3, 0, "$3$"), (1, -4, "$(1,-4)$"), (0, -3, "$(0,-3)$")], color="y"),
                     VLine(1, color="p", dashed=True)])

D5 = Diagram(xlim=(-3, 4), ylim=(-10, 12), xticks=[-2, 0, 2, 4], yticks=[-8, -4, 0, 4, 8], xlabel="x", ylabel="y",
             layers=[Curve("x**2-4/x", color="c", x0=0.38, x1=4, label="$y=x^2+\\frac{k}{x}$", label_at=2.9),
                     Curve("x**2-4/x", color="c", x0=-3, x1=-0.38),
                     Curve("5*x-8", color="g", x0=0.2, x1=3),
                     Pts([(2, 2, "$(2,2)$")], color="y"),
                     Pts([(1, -3, "?")], color="p")])

D6 = Diagram(xlim=(0, 4), ylim=(-8, 24), xticks=[0, 1, 2, 3, 4], yticks=[-8, 0, 8, 16, 24], xlabel="t", ylabel="V'",
             layers=[Curve("2*exp(x)-10*x", color="c", label="$V'$", label_at=3.3),
                     Pts([(0.259, 0, "$0.259$"), (2.543, 0, "$2.54$")], color="y"),
                     Pts([(1.609, -6.094, "$(1.61,\\,-6.09)$")], color="p")])

D7 = Diagram(xlim=(-1, 5), ylim=(-1.5, 4.5), xticks=[0, 1, 2, 3, 4], yticks=[-1, 0, 1, 2, 3, 4], xlabel="x", ylabel="y",
             layers=[Curve("(3-3*x)*exp(-x)", color="c", label="$f$", label_at=4.0),
                     Pts([(0, 3, "$(0,3)$")], color="y"),
                     Pts([(2, -0.406, "min")], color="g"),
                     Pts([(3, -0.299, "inflexion")], color="p")])

VIDEO = Video(
    id="5.1", title="Differentiation Fundamentals", chip="5.1 · Calculus",
    hook=Hook("Differentiation", "Rules, tangents, stationary points and rates of change",
              "Differentiation. This is the engine of the whole calculus topic. Every Paper 1 and Paper 2 has calculus questions, "
              "and the long ones at the end nearly always start with a derivative. Master the basics now, and they will feel easy."),
    plan=Plan("What we'll cover", "Seven questions, in seven types.", [
        ("First principles, tangent and normal", "First, first principles, then a tangent and a normal."),
        ("Power, product, quotient rules", "Second, the differentiation rules, with show that."),
        ("Chain, product, quotient from values", "Third, chain, product and quotient rules from a list of values."),
        ("Reading the graph of f dash", "Fourth, reading information from the graph of f dash."),
        ("Tangent to a curve, unknowns", "Fifth, a line tangent to a curve, with unknown constants."),
        ("Rates of change, fastest fall", "Sixth, rates of change in context, on the calculator."),
        ("Stationary points and inflexion", "And last, a long question on stationary points and inflexion."),
    ]),
    core=[
        Core("What the derivative means", "Big idea one.", [
            ("$f'(x)$ is the gradient of the curve, and the rate of change", "f dash of x is the gradient of the curve at that point. It is also the rate of change."),
            ("M:f'(x)=\\lim_{h\\to 0}\\frac{f(x+h)-f(x)}{h}", "Formally, it is the limit of rise over run, as h shrinks to zero. This is called first principles."),
            ("$f'>0$ rising, $f'<0$ falling, $f'=0$ stationary", "Positive means rising. Negative means falling. Zero means stationary."),
        ]),
        Core("The rules", "Big idea two. Spot the shape, then pick the rule.", [
            ("M:\\frac{d}{dx}x^n=nx^{n-1}", "Power rule. Multiply by the power, then take one off. Roots and fractions must be rewritten as powers first."),
            ("M:(uv)'=u'v+uv'\\quad\\left(\\frac{u}{v}\\right)'=\\frac{u'v-uv'}{v^2}", "Product rule for two things multiplied. Quotient rule for one over another."),
            ("M:\\frac{dy}{dx}=f'(g(x))\\times g'(x)", "Chain rule for a function inside a function. Outside derivative, times inside derivative."),
        ]),
        Core("Tangents, normals and turning points", "Big idea three.", [
            ("Tangent: $y-y_1=m(x-x_1)$. Normal gradient $=-\\frac{1}{m}$", "A tangent needs a point and a gradient. The normal gradient is minus one over m."),
            ("$f''<0$ maximum, $f''>0$ minimum", "At a stationary point, f double dash negative means maximum. Positive means minimum."),
            ("Inflexion: $f''=0$ and the sign of $f''$ changes", "A point of inflexion needs f double dash to be zero, and to change sign."),
        ]),
    ],
    questions=[
        # ------------------------------------------------------------------ Q1
        Question(num=1, kind="First principles, tangent and normal", calc=False,
            q_lines=["The function $f(x)=x^3-4x$.",
                     ("a", "Use differentiation from first principles to show that $f'(x)=3x^2-4$.", 4),
                     ("b", "Find the equation of the tangent to the graph of $f$ at the point $\\mathrm{P}$ where $x=2$.", 3),
                     ("c", "The normal to the graph at $\\mathrm{P}$ meets the $y$-axis at $\\mathrm{Q}$. Find the coordinates of $\\mathrm{Q}$.", 3)],
            say_q="The function f of x equals x cubed minus 4 x. "
                  "Part a. Use differentiation from first principles to show that f dash of x equals 3 x squared minus 4. "
                  "Part b. Find the equation of the tangent to the graph of f at the point P where x equals 2. "
                  "Part c. The normal to the graph at P meets the y axis at Q. Find the coordinates of Q.",
            plan="First principles: rise over run, expand, divide by h, let h go to zero. Then point and gradient.",
            say_plan="Part a is a recipe. Write the rise over run, expand, divide by h, and let h go to zero. Then for the lines, we need a point and a gradient.",
            diagram=D1,
            beats=[
                Step([r"\frac{f(x+h)-f(x)}{h}", r"f(x+h)-f(x)=[[c|(x+h)^3-4(x+h)]]-(x^3-4x)"],
                     "Part a. Write f of x plus h, minus f of x. This is the rise. We divide by h later.", focus="a"),
                Why("Expand $(x+h)^3$ in full: $x^3+3x^2h+3xh^2+h^3$. Skipping the middle terms is the classic mistake.",
                    "Expand the cube in full. Skipping the middle terms is the classic mistake.", kind="trap"),
                Step([r"=[[:k1|x^3]]+3x^2h+3xh^2+h^3[[:k2|-4x]]-4h[[:k3|-x^3]][[:k4|+4x]]"],
                     "Expand. The x cubed terms cancel, and so do the 4 x terms.", strike=["k1", "k3", "k2", "k4"]),
                Step([r"=3x^2h+3xh^2+h^3-4h"], "What is left, every term has an h."),
                Step([r"\frac{f(x+h)-f(x)}{h}=3x^2+3xh+h^2-4"], "Divide every term by h. This is where it has to factor out, so you can cancel it."),
                Step([r"f'(x)=\lim_{h\to 0}(3x^2+[[r|3xh]]+[[r|h^2]]-4)"], "Now let h go to zero. The terms with h vanish.", clear=False),
                Why("Write the limit line. It is a method mark. Without it, the proof is incomplete.", "Always write the limit line. It earns a method mark.", kind="tip"),
                Ans("a", [r"f'(x)=3x^2-4\ \ \mathrm{shown}"], "So f dash of x is 3 x squared minus 4. Shown."),
                Diag("Part b. Here is the curve, and the point P.", n=2, focus="b"),
                Step([r"f(2)=8-8=0", r"f'(2)=3(2)^2-4=8"], "We need a point and a gradient. f of 2 is 0, so P is 2, 0. The gradient is f dash of 2, which is 8.", clear=True),
                Step([r"y-0=8(x-2)", r"y=8x-16"], "Use y minus y one equals m, times x minus x one."),
                Ans("b", [r"y=8x-16"], "The tangent is y equals 8 x minus 16."),
                Diag("Here is the tangent.", n=1),
                Step([r"m_N=-\frac{1}{8}"], "Part c. The normal is perpendicular to the tangent. Flip the gradient and change the sign.", clear=True, focus="c"),
                Why("Perpendicular gradients multiply to $-1$. Flip it, and change the sign. Do both.", "Do both. Flip the gradient, and change the sign.", kind="trap"),
                Step([r"y=-\frac{1}{8}(x-2)", r"x=0:\ \ y=-\frac{1}{8}(-2)=\frac{1}{4}"], "The normal still goes through P. To meet the y axis, put x equals zero."),
                Diag("Here is the normal, and Q.", n=2),
                Ans("c", [r"\mathrm{Q}\left(0,\ \frac{1}{4}\right)"], "So Q is the point 0, one quarter."),
            ],
            rule="Tangent: point plus gradient f'(a). Normal: flip and change the sign of the gradient.",
            say_rule="Pattern rule. For a tangent, find the point and the gradient. For a normal, flip the gradient and change the sign."),

        # ------------------------------------------------------------------ Q2
        Question(num=2, kind="Differentiation rules, show that", calc=False,
            q_lines=[("a", "Find $\\frac{\\mathrm{d}y}{\\mathrm{d}x}$ when $y=5x^3-8\\sqrt{x}+\\frac{3}{x^2}$.", 3),
                     ("b", "Given $f(x)=x^3\\mathrm{e}^{2x}$, show that $f'(x)=x^2(2x+3)\\mathrm{e}^{2x}$.", 3),
                     ("c", "Given $g(x)=\\frac{\\sin x}{1+\\cos x}$, show that $g'(x)=\\frac{1}{1+\\cos x}$.", 4)],
            say_q="Part a. Find d y by d x when y equals 5 x cubed, minus 8 root x, plus 3 over x squared. "
                  "Part b. Given f of x equals x cubed times e to the 2 x, show that f dash of x equals x squared, times 2 x plus 3, times e to the 2 x. "
                  "Part c. Given g of x equals sine x over 1 plus cosine x, show that g dash of x equals 1 over 1 plus cosine x.",
            plan="Rewrite roots and fractions as powers. Spot product or quotient. Aim at the target and factorise.",
            say_plan="Three parts, three rules. Powers first. Then product. Then quotient. And in show that questions, we aim at the target.",
            beats=[
                Step([r"y=5x^3-8[[c|x^{1/2}]]+3[[c|x^{-2}]]"], "Part a. First rewrite. Root x is x to the one half. And 3 over x squared is 3 x to the minus 2.", focus="a"),
                Why("Rewrite first. The power rule only works on powers of $x$, not on roots or fractions.", "Always rewrite first. The power rule only works on powers.", kind="trap"),
                Step([r"\frac{dy}{dx}=15x^2-4x^{-1/2}-6x^{-3}"], "Multiply by the power, then take one off the power. Minus 8 times a half is minus 4. And 3 times minus 2 is minus 6."),
                Ans("a", [r"\frac{dy}{dx}=15x^2-\frac{4}{\sqrt{x}}-\frac{6}{x^3}"], "So d y by d x is 15 x squared, minus 4 over root x, minus 6 over x cubed."),
                Step([r"f=uv:\ \ u=x^3,\ \ v=\mathrm{e}^{2x}", r"u'=3x^2,\ \ v'=2\mathrm{e}^{2x}"], "Part b. Two things multiplied, so product rule. Let u be x cubed, and v be e to the 2 x.", clear=True, focus="b"),
                Why("The chain rule is hiding. $\\frac{d}{dx}\\mathrm{e}^{2x}=2\\mathrm{e}^{2x}$. Do not forget the 2.", "The chain rule is hiding. The derivative of e to the 2 x is 2 e to the 2 x.", kind="trap"),
                Step([r"f'(x)=u'v+uv'", r"=3x^2\mathrm{e}^{2x}+x^3\cdot 2\mathrm{e}^{2x}"], "Product rule. u dash v, plus u v dash."),
                Step([r"=x^2\mathrm{e}^{2x}\,(3+2x)", r"=x^2(2x+3)\mathrm{e}^{2x}"], "Take out the common factor, x squared and e to the 2 x. That is the target."),
                Ans("b", [r"f'(x)=x^2(2x+3)\mathrm{e}^{2x}\ \ \mathrm{shown}"], "That matches. Shown."),
                Step([r"g=\frac{u}{v}:\ \ u=\sin x,\ \ v=1+\cos x", r"u'=\cos x,\ \ v'=-\sin x"], "Part c. One thing over another, so quotient rule. Top is sine x. Bottom is 1 plus cosine x.", clear=True, focus="c"),
                Why("The derivative of $\\cos x$ is $-\\sin x$. Keep that minus. It makes a plus in the next line.", "The derivative of cosine is minus sine. Keep that minus.", kind="trap"),
                Step([r"g'(x)=\frac{u'v-uv'}{v^2}", r"=\frac{\cos x(1+\cos x)+\sin^2 x}{(1+\cos x)^2}"], "Quotient rule. u dash v, minus u v dash, over v squared. Minus times minus gives a plus."),
                Step([r"=\frac{\cos x+[[y:i|\cos^2 x+\sin^2 x]]}{(1+\cos x)^2}", r"=\frac{\cos x+[[g|1]]}{(1+\cos x)^2}"], "Expand the top. Now cosine squared plus sine squared is 1.", hl=["i"]),
                Why("Whenever $\\sin^2$ and $\\cos^2$ meet, think: that is 1. This identity is why the question works.", "Whenever sine squared and cosine squared meet, think 1.", kind="tip"),
                Step([r"=\frac{1+\cos x}{(1+\cos x)^2}=\frac{1}{1+\cos x}"], "The top is one bracket, the bottom is that bracket squared. Cancel one."),
                Ans("c", [r"g'(x)=\frac{1}{1+\cos x}\ \ \mathrm{shown}"], "That is the answer we were given. Shown."),
            ],
            rule="Rewrite as powers. Two things multiplied: product rule. One over another: quotient rule. Inside brackets: chain rule.",
            say_rule="Pattern rule. Rewrite as powers first. Multiplied, product rule. Divided, quotient rule. A function inside a function, chain rule."),

        # ------------------------------------------------------------------ Q3
        Question(num=3, kind="Chain, product and quotient from values", calc=False,
            q_lines=["The functions $f$ and $g$ are differentiable, and some values are given.",
                     "$f(1)=3,\\ f'(1)=2,\\ f(2)=5,\\ f'(2)=-4$",
                     "$g(1)=2,\\ g'(1)=-1,\\ g(2)=3,\\ g'(2)=4$",
                     ("a", "$h(x)=f(g(x))$. Find $h'(1)$.", 3),
                     ("b", "$p(x)=f(x)g(x)$. Find $p'(2)$, and the tangent to $p$ at $x=2$.", 5),
                     ("c", "$q(x)=\\frac{f(x)}{g(x)}$. Find $q'(1)$.", 3)],
            say_q="The functions f and g are differentiable, and some values are given. "
                  "f of 1 is 3. f dash of 1 is 2. f of 2 is 5. f dash of 2 is minus 4. "
                  "g of 1 is 2. g dash of 1 is minus 1. g of 2 is 3. g dash of 2 is 4. "
                  "Part a. h of x equals f of g of x. Find h dash of 1. "
                  "Part b. p of x equals f of x times g of x. Find p dash of 2, and the equation of the tangent to p at x equals 2. "
                  "Part c. q of x equals f of x over g of x. Find q dash of 1.",
            plan="Write the rule with letters first. Then read the numbers off the list.",
            say_plan="No formulas to differentiate here. Write the rule in letters first, then read the numbers off the list.",
            beats=[
                Step([r"h'(x)=f'(g(x))\times g'(x)"], "Part a. A function inside a function, so chain rule. f dash, evaluated at g of x, times g dash of x.", focus="a"),
                Why("The $f'$ is evaluated at $g(x)$, the inside, not at $x$. This is where people lose marks.", "The f dash is evaluated at g of x, the inside. Not at x.", kind="trap"),
                Step([r"h'(1)=f'([[c|g(1)]])\times g'(1)", r"g(1)=[[c|2]]"], "At x equals 1, the inside value g of 1 is 2. So we need f dash at 2."),
                Step([r"h'(1)=f'([[c|2]])\times g'(1)=(-4)(-1)", r"=4"], "f dash of 2 is minus 4, and g dash of 1 is minus 1. Minus times minus is 4."),
                Ans("a", [r"h'(1)=4"], "So h dash of 1 is 4."),
                Step([r"p'(x)=f'(x)\,g(x)+f(x)\,g'(x)"], "Part b. Two functions multiplied, so product rule.", clear=True, focus="b"),
                Step([r"p'(2)=f'(2)g(2)+f(2)g'(2)", r"=(-4)(3)+(5)(4)=-12+20=8"], "Now read the values at x equals 2 off the list."),
                Step([r"p(2)=f(2)\,g(2)=5\times 3=15"], "For a tangent we also need the point. p of 2 is f of 2 times g of 2. That is 15."),
                Why("A tangent needs a point and a gradient. The point comes from $p$, not $p'$.", "A tangent needs a point and a gradient. The point comes from p, not p dash.", kind="tip"),
                Step([r"y-15=8(x-2)", r"y=8x-1"], "Gradient 8 through the point 2, 15."),
                Ans("b", [r"p'(2)=8", r"y=8x-1"], "So p dash of 2 is 8, and the tangent is y equals 8 x minus 1."),
                Step([r"q'(x)=\frac{f'(x)g(x)-f(x)g'(x)}{[g(x)]^2}"], "Part c. One over another, so quotient rule.", clear=True, focus="c"),
                Why("Order matters. Top derivative times bottom comes first, then minus. Swap them, and the sign flips.", "Order matters. Top derivative first, then minus. Swap them and the sign flips.", kind="trap"),
                Step([r"q'(1)=\frac{(2)(2)-(3)(-1)}{2^2}", r"=\frac{4+3}{4}"], "Substitute x equals 1. Careful, minus times minus gives plus."),
                Ans("c", [r"q'(1)=\frac{7}{4}"], "So q dash of 1 is seven quarters."),
            ],
            rule="Write the rule in letters first. Chain: f' at the inside, times g'. Then read off the numbers.",
            say_rule="Pattern rule. Write the rule in letters first. For the chain rule, f dash is evaluated at the inside. Then read the numbers off."),

        # ------------------------------------------------------------------ Q4
        Question(num=4, kind="Reading the graph of f dash", calc=False,
            q_lines=["The diagram shows the graph of $y=f'(x)$, the derivative of $f$. It meets the $x$-axis at $-1$ and $3$, the $y$-axis at $(0,-3)$, and has its minimum at $(1,-4)$.",
                     ("a", "Find the $x$-values of the stationary points of $f$, and state whether each is a maximum or a minimum.", 4),
                     ("b", "Write down the interval where $f$ is decreasing.", 2),
                     ("c", "Show that $f$ has a point of inflexion at $x=1$.", 3),
                     ("d", "Find the gradient of the normal to the graph of $f$ at $x=0$.", 2)],
            say_q="The diagram shows the graph of y equals f dash of x, the derivative of f. It meets the x axis at minus 1 and 3, the y axis at 0, minus 3, and has its minimum at 1, minus 4. "
                  "Part a. Find the x values of the stationary points of f, and state whether each is a maximum or a minimum. "
                  "Part b. Write down the interval where f is decreasing. "
                  "Part c. Show that f has a point of inflexion at x equals 1. "
                  "Part d. Find the gradient of the normal to the graph of f at x equals 0.",
            plan="The graph shows f dash. Its height is the gradient of f. Its slope is f double dash.",
            say_plan="Careful, this is the graph of f dash. Its height is the gradient of f. And its slope is f double dash.",
            diagram=D4,
            beats=[
                Diag("Here is the graph of f dash. Remember, its height is the gradient of f, not the height of f.", n=2, focus="a"),
                Step([r"f'(x)=0\ \Rightarrow\ x=-1\ \ \mathrm{and}\ \ x=3"], "Part a. Stationary means the gradient is zero. So f dash crosses the x axis, at x equals minus 1 and at 3."),
                Why("Read the graph as a gradient graph. A point on it tells you the gradient of $f$ there.", "Read the graph as a gradient graph. Each point tells you the gradient of f.", kind="trap"),
                Step([r"x<-1:\ f'>0\ \ \nearrow", r"-1<x<3:\ f'<0\ \ \searrow", r"x>3:\ f'>0\ \ \nearrow"], "Now look at the sign of f dash on each side. Positive, f rises. Negative, f falls."),
                Step([r"x=-1:\ \nearrow\ \mathrm{then}\ \searrow\ \Rightarrow\ \mathrm{maximum}", r"x=3:\ \searrow\ \mathrm{then}\ \nearrow\ \Rightarrow\ \mathrm{minimum}"], "At minus 1, f goes up then down, so a maximum. At 3, down then up, a minimum."),
                Why("Write the reason: 'f dash changes from positive to negative'. That is the reasoning mark.", "Write the reason. f dash changes from positive to negative. That is the mark.", kind="tip"),
                Ans("a", [r"x=-1\ \ \mathrm{(maximum)}", r"x=3\ \ \mathrm{(minimum)}"], "So a maximum at x equals minus 1, and a minimum at x equals 3."),
                Step([r"f'(x)<0\ \ \Rightarrow\ \ f\ \mathrm{decreasing}"], "Part b. f is decreasing where f dash is below the axis. That is between the two crossing points.", clear=True, focus="b"),
                Ans("b", [r"-1<x<3"], "So f is decreasing for x between minus 1 and 3."),
                Diag("Part c. Look at f dash around x equals 1.", n=1, focus="c"),
                Step([r"x<1:\ f'\ \mathrm{falling}\ \Rightarrow\ f''<0", r"x=1:\ f'\ \mathrm{at\ its\ minimum}\ \Rightarrow\ f''=0", r"x>1:\ f'\ \mathrm{rising}\ \Rightarrow\ f''>0"], "f double dash is the slope of f dash. Falling before 1, flat at 1, rising after.", clear=True),
                Why("Zero is not enough. An inflexion needs $f''=0$ and a sign change. Say both.", "Zero is not enough. You need f double dash zero, and a sign change. Say both.", kind="trap"),
                Ans("c", [r"f''(1)=0\ \ \mathrm{and}\ \ f''\ \mathrm{changes\ sign}", r"\Rightarrow\ \mathrm{point\ of\ inflexion}"], "f double dash is zero at 1, and it changes sign. So there is a point of inflexion."),
                Step([r"f'(0)=-3", r"m_N=-\frac{1}{-3}=\frac{1}{3}"], "Part d. Read f dash at x equals 0 from the graph. It is minus 3. The normal gradient is minus one over that.", clear=True, focus="d"),
                Ans("d", [r"\frac{1}{3}"], "So the normal gradient is one third."),
            ],
            rule="Graph of f': zero means stationary, sign change means max or min, a turning point of f' means inflexion of f.",
            say_rule="Pattern rule. On the graph of f dash, a zero means stationary. A sign change gives a max or min. And a turning point of f dash is an inflexion of f."),

        # ------------------------------------------------------------------ Q5
        Question(num=5, kind="Tangent to a curve with unknowns", calc=True,
            q_lines=["The line $y=5x+c$ is a tangent to the curve $y=x^2+\\frac{k}{x}$ at the point where $x=2$, where $k$ and $c$ are constants.",
                     ("a", "Find the value of $k$ and the value of $c$.", 5),
                     ("b", "Use your GDC to find the coordinates of the other point where the tangent meets the curve.", 4)],
            say_q="The line y equals 5 x plus c is a tangent to the curve y equals x squared plus k over x, at the point where x equals 2, where k and c are constants. "
                  "Part a. Find the value of k and the value of c. "
                  "Part b. Use your GDC to find the coordinates of the other point where the tangent meets the curve.",
            plan="Tangent at x equals 2 means two matches there: the gradient, and the height.",
            say_plan="Tangent at x equals 2 gives two matches. The gradients match, and the heights match. Two matches, two unknowns.",
            diagram=D5,
            beats=[
                Diag("Here is the curve. It has a gap at x equals zero.", n=2, focus="a"),
                Step([r"y=x^2+kx^{-1}", r"\frac{dy}{dx}=2x-kx^{-2}=2x-\frac{k}{x^2}"], "Part a. Differentiate. Write k over x as k times x to the minus 1."),
                Why("A tangent touches at $x=2$. So two things match there: the gradient, and the height.", "A tangent touches at x equals 2. So the gradient and the height both match.", kind="why"),
                Step([r"\mathrm{gradient:}\ \ 2(2)-\frac{k}{4}=5", r"4-\frac{k}{4}=5\ \Rightarrow\ k=-4"], "First match. The curve gradient at x equals 2 equals the line gradient, 5."),
                Step([r"y=x^2-\frac{4}{x}:\ \ y(2)=4-2=2"], "Second match. Find the height from the curve, using k equals minus 4. At x equals 2, y is 2."),
                Step([r"2=5(2)+c", r"c=-8"], "That point is on the line too. So 2 equals 5 times 2, plus c."),
                Why("Find the height from the curve, then put it in the line. Do not mix them up.", "Find the height from the curve, then put it in the line.", kind="tip"),
                Ans("a", [r"k=-4,\quad c=-8"], "So k is minus 4, and c is minus 8."),
                Diag("Here is the tangent, touching at 2, 2.", n=2),
                Step([r"x^2-\frac{4}{x}=5x-8"], "Part b. Where the line meets the curve, the equations are equal.", clear=True, focus="b"),
                Step([r"x^3-4=5x^2-8x", r"x^3-5x^2+8x-4=0"], "Multiply by x to clear the fraction. Then bring everything to one side."),
                Why("Menu, Equations, Polynomial. Degree 3. Enter 1, minus 5, 8, minus 4. You get 1, then 2 twice.", "On the calculator, open the polynomial solver. Degree 3. Enter 1, minus 5, 8, minus 4. It shows 1, and 2 twice.", kind="gdc"),
                Why("$x=2$ appears twice. A tangent touches the curve, so its $x$-value is a double root.", "The 2 appears twice. A tangent touches, so it is a double root.", kind="tip"),
                Step([r"x=2\ \ \mathrm{(twice)},\qquad x=[[g|1]]"], "So the other point has x equal to 1."),
                Step([r"y=5(1)-8=-3"], "Put x equals 1 into the line. It is easier than the curve."),
                Diag("And there is the other point.", n=1),
                Ans("b", [r"(1,\ -3)"], "So the other point is 1, minus 3."),
            ],
            rule="Tangent at x=a: same gradient and same height. Tangent meets the curve as a double root.",
            say_rule="Pattern rule. A tangent at x equals eigh means the same gradient and the same height. It meets the curve as a double root."),

        # ------------------------------------------------------------------ Q6
        Question(num=6, kind="Rates of change and fastest fall", calc=True,
            q_lines=["The value $V$, in thousands of dollars, of an investment is modelled by $V(t)=40+2\\mathrm{e}^{t}-5t^2$, for $0\\leq t\\leq 4$, where $t$ is the time in years since it was bought.",
                     ("a", "Find $V'(t)$, and the rate of change of $V$ after 1 year.", 3),
                     ("b", "Find the values of $t$ for which the value is decreasing.", 3),
                     ("c", "Find when the value is falling fastest, and the rate of change then.", 5)],
            say_q="The value V, in thousands of dollars, of an investment is modelled by V of t equals 40 plus 2 e to the t, minus 5 t squared, for t between 0 and 4, where t is the time in years since it was bought. "
                  "Part a. Find V dash of t, and the rate of change of V after 1 year. "
                  "Part b. Find the values of t for which the value is decreasing. "
                  "Part c. Find when the value is falling fastest, and the rate of change then.",
            plan="Rate of change is V dash. Decreasing means V dash is negative. Fastest means V dash is at its minimum.",
            say_plan="Rate of change means V dash. Decreasing means V dash is negative. And fastest fall means V dash is at its smallest.",
            diagram=D6,
            beats=[
                Step([r"V'(t)=2\mathrm{e}^t-10t"], "Part a. Differentiate each term. 40 disappears. e to the t stays. And 5 t squared becomes 10 t.", focus="a"),
                Step([r"V'(1)=2\mathrm{e}-10", r"=-4.56\ \ (3\ \mathrm{s.f.})"], "Put t equals 1 in. The calculator gives minus 4.56."),
                Why("Type 2, times the e to the x key, 1, minus 10. Do not type 2.718. Give 3 significant figures.", "Type 2, times the e to the x key, then 1, minus 10. Do not type 2.718.", kind="gdc"),
                Ans("a", [r"V'(t)=2\mathrm{e}^t-10t", r"V'(1)=-4.56"], "V dash of t is 2 e to the t minus 10 t. And after 1 year, the rate of change is minus 4.56."),
                Why("Say what it means: the value is falling by 4.56 thousand dollars per year. Include the units.", "Say what it means. The value is falling by 4.56 thousand dollars per year.", kind="tip"),
                Diag("Part b. Here is the graph of V dash.", n=2, focus="b"),
                Step([r"V'(t)<0", r"2\mathrm{e}^t-10t<0"], "Decreasing means the derivative is negative. So V dash below the axis.", clear=True),
                Why("Graph $y=2e^x-10x$. Menu, Analyze Graph, Zero. Do it twice. You get 0.259 and 2.54.", "Graph V dash. Menu, Analyze Graph, Zero. Do it twice. You get 0.259 and 2.54.", kind="gdc"),
                Step([r"V'(t)=0:\ \ t=0.259,\ \ t=2.54"], "The curve crosses the axis twice."),
                Ans("b", [r"0.259<t<2.54"], "So the value is decreasing between 0.259 and 2.54 years."),
                Step([r"\mathrm{fastest\ fall}\ \Leftrightarrow\ V'\ \mathrm{at\ its\ minimum}"], "Part c. The value falls fastest when V dash is as negative as possible. So we want the minimum of V dash.", clear=True, focus="c"),
                Why("A minimum of $V'$ has zero slope. The slope of $V'$ is $V''$. So solve $V''=0$.", "The minimum of V dash has zero slope. The slope of V dash is V double dash.", kind="why"),
                Step([r"V''(t)=2\mathrm{e}^t-10", r"2\mathrm{e}^t-10=0\ \Rightarrow\ \mathrm{e}^t=5"], "Differentiate again, and set it to zero."),
                Step([r"t=\ln 5=1.61\ \mathrm{years}"], "Take natural logs of both sides. t is natural log of 5."),
                Step([r"V'(\ln 5)=2(5)-10\ln 5", r"=10-10\ln 5=-6.09"], "Now the rate. e to the natural log of 5 is just 5. So V dash is 10 minus 10 natural log of 5."),
                Why("Check it is a minimum: $V''$ goes from negative to positive at $\\ln 5$. The end values $V'(0)=2$ and $V'(4)>0$ are larger.", "V double dash goes from negative to positive, so it is a minimum. The end values are bigger.", kind="trap"),
                Diag("There it is, the lowest point of V dash.", n=1),
                Ans("c", [r"t=1.61\ \mathrm{years}", r"V'=-6.09\ \mathrm{thousand\ dollars\ per\ year}"], "So the value falls fastest after 1.61 years, at 6.09 thousand dollars per year."),
            ],
            rule="Decreasing: f' < 0. Fastest rate: turning point of f', so solve f'' = 0.",
            say_rule="Pattern rule. Decreasing means f dash is negative. Fastest rate means a turning point of f dash, so solve f double dash equals zero."),

        # ------------------------------------------------------------------ Q7
        Question(num=7, kind="Stationary points and inflexion", calc=False,
            q_lines=["The function $f(x)=(ax+b)\\,\\mathrm{e}^{-x}$, where $a$ and $b$ are constants. The graph of $f$ passes through $(0,3)$ and has a stationary point at $x=2$.",
                     ("a", "Find the value of $a$ and the value of $b$.", 5),
                     ("b", "Find the coordinates of the stationary point, and show that it is a minimum.", 4),
                     ("c", "Find the exact coordinates of the point of inflexion, and justify your answer.", 4)],
            say_q="The function f of x equals eigh x plus b, all times e to the minus x, where eigh and b are constants. The graph of f passes through 0, 3 and has a stationary point at x equals 2. "
                  "Part a. Find the value of eigh and the value of b. "
                  "Part b. Find the coordinates of the stationary point, and show that it is a minimum. "
                  "Part c. Find the exact coordinates of the point of inflexion, and justify your answer.",
            plan="Point gives b. Stationary gives f dash of 2 equals zero. Then f dash and f double dash do the rest.",
            say_plan="The point gives b. Stationary gives f dash of 2 equals zero. Then f dash and f double dash do the rest.",
            diagram=D7,
            beats=[
                Step([r"f(0)=(a\cdot 0+b)\,\mathrm{e}^{0}=b", r"b=3"], "Part a. Use the point 0, 3 first. e to the zero is 1, so b is 3.", focus="a"),
                Step([r"u=ax+b,\ \ v=\mathrm{e}^{-x}", r"u'=a,\ \ v'=-\mathrm{e}^{-x}"], "Product rule for f dash. Let u be the bracket, and v be e to the minus x."),
                Why("$\\frac{d}{dx}\\mathrm{e}^{-x}=-\\mathrm{e}^{-x}$. The minus from the chain rule is the classic lost mark.", "The derivative of e to the minus x is minus e to the minus x. That minus is the classic lost mark.", kind="trap"),
                Step([r"f'(x)=a\mathrm{e}^{-x}-(ax+b)\mathrm{e}^{-x}", r"=(a-b-ax)\,\mathrm{e}^{-x}"], "Product rule, then take out e to the minus x."),
                Step([r"f'(2)=0:\ \ (a-b-2a)\,\mathrm{e}^{-2}=0", r"-a-b=0\ \Rightarrow\ a=-b=-3"], "Stationary at 2 means f dash of 2 is zero. e to the minus 2 is never zero, so the bracket is zero."),
                Why("An exponential is never zero. Write that, then set the other factor to zero.", "An exponential is never zero. Say that, then set the other factor to zero.", kind="tip"),
                Ans("a", [r"a=-3,\quad b=3"], "So eigh is minus 3, and b is 3."),
                Diag("Here is the graph of f.", n=2),
                Step([r"f'(x)=(3x-6)\,\mathrm{e}^{-x}", r"f(2)=(3-6)\,\mathrm{e}^{-2}=-3\mathrm{e}^{-2}"], "Part b. Now eigh and b are known, f dash is 3 x minus 6, times e to the minus x. And f of 2 is minus 3 e to the minus 2.", clear=True, focus="b"),
                Step([r"f''(x)=3\mathrm{e}^{-x}-(3x-6)\,\mathrm{e}^{-x}", r"=(9-3x)\,\mathrm{e}^{-x}"], "For the type, differentiate again. Product rule again."),
                Step([r"f''(2)=3\mathrm{e}^{-2}>0"], "At x equals 2, 9 minus 6 is 3. Times e to the minus 2. That is positive."),
                Why("Write the value, the sign, then the word. Positive second derivative means minimum.", "Write the value, the sign, then the word. Positive means minimum.", kind="tip"),
                Diag("The minimum, just below the axis.", n=1),
                Ans("b", [r"\left(2,\ -3\mathrm{e}^{-2}\right)", r"f''(2)>0\ \Rightarrow\ \mathrm{minimum}"], "The stationary point is 2, minus 3 e to the minus 2. It is a minimum."),
                Step([r"f''(x)=0:\ \ (9-3x)\,\mathrm{e}^{-x}=0", r"x=3"], "Part c. An inflexion needs f double dash to be zero. e to the minus x is never zero, so x is 3.", clear=True, focus="c"),
                Step([r"x=2.5:\ f''>0", r"x=3.5:\ f''<0"], "Now check the sign change. Just before 3 it is positive. Just after, negative."),
                Why("Zero is not enough. Show that $f''$ changes sign, or you lose the justification mark.", "Zero is not enough. Show f double dash changes sign, or you lose the mark.", kind="trap"),
                Step([r"f(3)=(3-9)\,\mathrm{e}^{-3}=-6\mathrm{e}^{-3}"], "Last, the y value. f of 3 is 3 minus 9, times e to the minus 3."),
                Diag("And the point of inflexion.", n=1),
                Ans("c", [r"\left(3,\ -6\mathrm{e}^{-3}\right)", r"f''\ \mathrm{changes\ sign}"], "So the inflexion is at 3, minus 6 e to the minus 3. f double dash changes sign there."),
            ],
            rule="Stationary: f'=0, then f'' for the type. Inflexion: f''=0 and a sign change. Exponentials are never zero.",
            say_rule="Pattern rule. Stationary means f dash is zero, then f double dash gives the type. Inflexion needs f double dash zero and a sign change. And exponentials are never zero."),
    ],
    outro=Outro(
        recap=[
            ("First principles, tangent and normal", "First principles, and tangent and normal from a point and a gradient."),
            ("Power, product, quotient, chain", "Rewrite as powers, then pick product, quotient or chain."),
            ("Rules from a list of values", "Write the rule in letters, then read the numbers."),
            ("Graph of f dash", "Zeros, sign changes and turning points of f dash."),
            ("Tangent with unknowns", "Match the gradient and the height."),
            ("Rates of change", "Decreasing means negative. Fastest means second derivative zero."),
            ("Stationary points and inflexion", "f dash zero, f double dash for the type, and a sign change for inflexion."),
        ],
        say_recap="Let's recap.",
        stuck=[("What is the question really asking for: a gradient, a point or a sign?", "First, what is it asking for? A gradient, a point, or a sign?"),
               ("Which rule fits: power, product, quotient or chain?", "Second, which rule fits? Power, product, quotient or chain?"),
               ("Which fact is given: f=0, f'=0 or f''=0?", "Third, which fact are you given? The value, the first derivative, or the second derivative?")],
        say_stuck="When you are stuck, ask three questions.",
        say_final="Now go do the past papers."),
)
