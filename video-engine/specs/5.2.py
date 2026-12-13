from engine.api import *

D3 = Diagram(xlim=(0, 12), ylim=(4, 12), xticks=[0, 3, 6, 9, 12], yticks=[5, 8, 11], xlabel="t", ylabel="d",
             layers=[Curve("8+3*sin(pi*x/6)", color="c", label="$d$"),
                     Pts([(4.318, 10.31, "$4.32$"), (7.682, 5.69, "$7.68$")], color="y")])

D4 = Diagram(xlim=(0, 6.5), ylim=(-3, 8), xticks=[0, 2, 4, 6], yticks=[-2, 0, 4, 8], xlabel="x", ylabel="y",
             layers=[Curve("x-2*sin(x)", color="c", label="$f$"),
                     Pts([(1.0472, -0.6849, "min"), (5.236, 6.9692, "max"), (3.1416, 3.1416, "infl")], color="y")])

VIDEO = Video(
    id="5.2", title="Trigonometric Differentiation", chip="5.2 Trig differentiation",
    hook=Hook("Trig differentiation", "Sine, cosine, tan, the chain rule, and what comes next",
              "Trig differentiation. This is a Paper 1 favourite, and it hides inside the long questions too. "
              "Tangents, stationary points, rates of change. The rules are short, and by the end they will feel easy."),
    plan=Plan("What we'll cover", "Six questions, in five groups.", [
        ("Chain rule and tangent", "First, differentiate a trig function with the chain rule, then find a tangent."),
        ("Product and quotient rule", "Second, the product rule and the quotient rule with trig."),
        ("Rate of change model", "Third, a calculator question on a real life model."),
        ("Stationary points and inflection", "Fourth, stationary points, their nature, and inflection."),
        ("Tan, sec and the gradient", "Fifth, differentiating tan, and a bound on the gradient."),
        ("Section B style, with e to the minus x", "Last, a long question that mixes trig and exponentials."),
    ]),
    core=[
        Core("The basic derivatives", "Big idea one. Radians only.", [
            ("M:\\frac{d}{dx}\\sin x=\\cos x", "The derivative of sine x is cosine x."),
            ("M:\\frac{d}{dx}\\cos x=-\\sin x", "The derivative of cosine x is minus sine x. Watch the minus."),
            ("M:\\frac{d}{dx}\\tan x=\\sec^2 x", "The derivative of tan x is sec squared x, which is one over cosine squared x."),
        ]),
        Core("Chain, product, quotient", "Big idea two. Trig is rarely alone.", [
            ("Chain: $\\frac{d}{dx}\\sin(kx)=k\\cos(kx)$", "Chain rule. Differentiate the outside, then multiply by the derivative of the inside."),
            ("Product: $(uv)'=u'v+uv'$", "Product rule, for two things multiplied."),
            ("Quotient: $\\left(\\frac{u}{v}\\right)'=\\frac{u'v-uv'}{v^2}$", "Quotient rule, for one thing divided by another."),
        ]),
        Core("What the derivatives tell you", "Big idea three.", [
            ("Tangent gradient $=f'(a)$", "The derivative is the gradient of the tangent."),
            ("Stationary: $f'(x)=0$. Nature: $f''$", "Stationary points need f dash zero. Then f double dash decides the nature."),
            ("Inflection: $f''=0$ and $f''$ changes sign", "Inflection needs f double dash zero, and a sign change."),
        ]),
    ],
    questions=[
        # ---------------------------------------------------------------- Q1
        Question(num=1, kind="Chain rule and tangent", calc=False,
            q_lines=["The function $f(x)=4x-\\cos(2x)$.",
                     ("a", "Find $f'(x)$.", 2),
                     ("b", "Find the equation of the tangent to the curve at $x=\\frac{\\pi}{4}$.", 4)],
            say_q="The function f of x equals 4 x minus cosine of 2 x. Part a. Find f dash of x. "
                  "Part b. Find the equation of the tangent to the curve at x equals pi over 4.",
            plan="Chain rule for the cosine. Then gradient from f dash, point from f, then y minus y one.",
            say_plan="Chain rule first. Then we need a gradient and a point, and we build the line.",
            beats=[
                Step(["f(x)=4x-\\cos([[c|2x]])"], "Part a. The cosine has 2 x inside. That means the chain rule.", focus="a"),
                Step(["\\frac{d}{dx}\\cos(2x)=-\\sin(2x)\\times[[c|2]]"], "Differentiate cosine to get minus sine, then multiply by the derivative of the inside, which is 2."),
                Why("Two traps. Cosine gives a minus sign, and the 2 from the inside must be there.", "Two traps. Cosine gives a minus sign, and you must multiply by 2.", kind="trap"),
                Step(["f'(x)=4-(-2\\sin(2x))"], "Now subtract. A minus times a minus is a plus."),
                Ans("a", ["f'(x)=4+2\\sin(2x)"], "So f dash of x is 4 plus 2 sine of 2 x."),
                Step(["f'\\left(\\frac{\\pi}{4}\\right)=4+2\\sin\\left(\\frac{\\pi}{2}\\right)=6"], "Part b. The gradient is f dash at pi over 4. Sine of pi over 2 is 1, so the gradient is 6.", clear=True, focus="b"),
                Step(["f\\left(\\frac{\\pi}{4}\\right)=\\pi-\\cos\\left(\\frac{\\pi}{2}\\right)=\\pi"], "For the point, use f, not f dash. Cosine of pi over 2 is zero, so y is pi."),
                Why("Do not mix up f and $f'$. One gives the point, the other the gradient.", "Do not mix up f and f dash. One is the point, the other is the gradient.", kind="trap"),
                Step(["y-\\pi=6\\left(x-\\frac{\\pi}{4}\\right)"], "Use y minus y one equals m times x minus x one."),
                Ans("b", ["y=6x-\\frac{\\pi}{2}"], "That simplifies to y equals 6 x minus pi over 2."),
            ],
            rule="Trig with kx inside: chain rule, multiply by k. Tangent: f dash gives gradient, f gives the point.",
            say_rule="Pattern rule. Inside the trig function, multiply by the derivative of the inside. For a tangent, f dash is the gradient and f is the point."),

        # ---------------------------------------------------------------- Q2
        Question(num=2, kind="Product and quotient rule", calc=False,
            q_lines=["Let $g(x)=x^2\\sin x$ and $h(x)=\\frac{\\cos x}{1+\\sin x}$, for $0\\leq x\\leq\\pi$.",
                     ("a", "Find the exact value of $g'(\\pi)$.", 3),
                     ("b", "Show that $h'(x)=-\\frac{1}{1+\\sin x}$.", 4),
                     ("c", "Hence find the exact value of $h'\\left(\\frac{\\pi}{6}\\right)$.", 2)],
            say_q="Let g of x equal x squared sine x, and h of x equal cosine x over 1 plus sine x, for x between 0 and pi. "
                  "Part a. Find the exact value of g dash of pi. "
                  "Part b. Show that h dash of x equals minus 1 over 1 plus sine x. "
                  "Part c. Hence find the exact value of h dash of pi over 6.",
            plan="Product rule for g, quotient rule for h. Then the identity sine squared plus cosine squared is one.",
            say_plan="Product rule for g, quotient rule for h. The identity sine squared plus cosine squared equals 1 finishes the show that.",
            beats=[
                Step(["u=x^2,\\quad v=\\sin x", "u'=2x,\\quad v'=\\cos x"], "Part a. Two things multiplied, so the product rule. Name the pieces and differentiate each.", focus="a"),
                Step(["g'(x)=u'v+uv'=2x\\sin x+x^2\\cos x"], "Derivative of the first times the second, plus the first times the derivative of the second."),
                Step(["g'(\\pi)=2\\pi\\sin\\pi+\\pi^2\\cos\\pi", "=0+\\pi^2(-1)"], "Put x equals pi in. Sine of pi is zero, and cosine of pi is minus 1."),
                Ans("a", ["g'(\\pi)=-\\pi^2"], "So g dash of pi is minus pi squared."),
                Step(["u=\\cos x,\\quad v=1+\\sin x", "u'=-\\sin x,\\quad v'=\\cos x"], "Part b. One thing over another, so the quotient rule. Name the pieces.", clear=True, focus="b"),
                Step(["h'(x)=\\frac{u'v-uv'}{v^2}", "=\\frac{-\\sin x(1+\\sin x)-\\cos^2 x}{(1+\\sin x)^2}"], "Bottom times derivative of top, minus top times derivative of bottom, over bottom squared."),
                Why("Order matters on top. It is $u'v$ minus $uv'$. Swap them and the sign flips.", "Order matters on top. Swap the two and the sign flips.", kind="trap"),
                Step(["=\\frac{-\\sin x-\\sin^2 x-\\cos^2 x}{(1+\\sin x)^2}", "=\\frac{-\\sin x-1}{(1+\\sin x)^2}"], "Expand the top. Then sine squared plus cosine squared is 1."),
                Step(["=\\frac{-(1+\\sin x)}{(1+\\sin x)^2}"], "Take out minus 1 from the top."),
                Ans("b", ["h'(x)=-\\frac{1}{1+\\sin x}\\ \\ \\mathrm{shown}"], "Cancel one bracket, and that is the result we had to show."),
                Step(["h'\\left(\\frac{\\pi}{6}\\right)=-\\frac{1}{1+\\frac{1}{2}}"], "Part c. Use the simple form from part b. Sine of pi over 6 is one half.", clear=True, focus="c"),
                Why("Hence means use part b. The quotient rule again earns nothing.", "Hence means use part b. Do not start the quotient rule again.", kind="tip"),
                Ans("c", ["h'\\left(\\frac{\\pi}{6}\\right)=-\\frac{2}{3}"], "One plus one half is three halves, so the answer is minus two thirds."),
            ],
            rule="Multiplied: product rule. Divided: quotient rule. Then tidy up with sin squared plus cos squared equals 1.",
            say_rule="Pattern rule. Multiplied means product rule, divided means quotient rule. Then tidy up with sine squared plus cosine squared equals 1."),

        # ---------------------------------------------------------------- Q3
        Question(num=3, kind="Rate of change model", calc=True,
            q_lines=["The depth of water in a harbour, in metres, is $d(t)=8+3\\sin\\left(\\frac{\\pi t}{6}\\right)$, where $t$ is hours after midnight, $0\\leq t\\leq 12$.",
                     ("a", "Find the exact rate of change of depth at $t=2$.", 3),
                     ("b", "Find the times when the depth is decreasing at $1$ metre per hour.", 4),
                     ("c", "Find the greatest rate at which the depth decreases.", 2)],
            say_q="The depth of water in a harbour, in metres, is d of t equals 8 plus 3 sine of pi t over 6, where t is hours after midnight, and t is between 0 and 12. "
                  "Part a. Find the exact rate of change of depth at t equals 2. "
                  "Part b. Find the times when the depth is decreasing at 1 metre per hour. "
                  "Part c. Find the greatest rate at which the depth decreases.",
            plan="Rate of change means derivative. Decreasing at 1 means d dash equals minus 1. Use radians.",
            say_plan="Rate of change means derivative. Decreasing at 1 means d dash equals minus 1. And the calculator must be in radians.",
            diagram=D3,
            beats=[
                Step(["d'(t)=3\\cos\\left(\\frac{\\pi t}{6}\\right)\\times\\frac{\\pi}{6}", "=\\frac{\\pi}{2}\\cos\\left(\\frac{\\pi t}{6}\\right)"], "Part a. Chain rule. Cosine, times the derivative of the inside, which is pi over 6.", focus="a"),
                Step(["d'(2)=\\frac{\\pi}{2}\\cos\\left(\\frac{\\pi}{3}\\right)", "=\\frac{\\pi}{2}\\times\\frac{1}{2}"], "Put t equals 2 in. Cosine of pi over 3 is one half."),
                Ans("a", ["d'(2)=\\frac{\\pi}{4}\\ \\ \\mathrm{m/h}"], "So the rate is pi over 4 metres per hour."),
                Diag("Here is the graph. Part b.", n=1, focus="b"),
                Step(["\\frac{\\pi}{2}\\cos\\left(\\frac{\\pi t}{6}\\right)=-1", "\\cos\\left(\\frac{\\pi t}{6}\\right)=-\\frac{2}{\\pi}"], "Decreasing at 1 means d dash is minus 1. Rearrange for the cosine.", clear=True),
                Why("Press menu, Settings, and set the angle to Radian. In degrees every answer is wrong.", "Check your calculator is in radian mode. In degrees every answer is wrong.", kind="gdc"),
                Why("Use Numerical Solve on $\\frac{\\pi}{2}\\cos\\left(\\frac{\\pi t}{6}\\right)=-1$. Add the bounds $0<t<12$.", "Press menu, Solve, Numerical Solve. Type the equation, and add the bounds 0 and 12. You get two answers.", kind="gdc"),
                Step(["t=4.32\\ \\ \\mathrm{or}\\ \\ t=7.68"], "Two times, because the cosine is negative in two places in one cycle."),
                Diag("The depth falls at the same speed twice.", n=1),
                Ans("b", ["t=4.32\\ \\mathrm{h},\\ \\ t=7.68\\ \\mathrm{h}"], "So t is 4.32 hours and 7.68 hours."),
                Step(["d'(t)=\\frac{\\pi}{2}\\cos\\left(\\frac{\\pi t}{6}\\right)\\geq-\\frac{\\pi}{2}"], "Part c. Cosine is never below minus 1, so d dash is never below minus pi over 2.", clear=True, focus="c"),
                Why("Greatest rate of decrease means the most negative gradient. Give the size, as a positive rate.", "The greatest rate of decrease is the most negative gradient. Give its size.", kind="trap"),
                Ans("c", ["\\frac{\\pi}{2}\\approx1.57\\ \\ \\mathrm{m/h}\\ \\ (t=6)"], "The greatest rate of decrease is pi over 2, about 1.57 metres per hour, at t equals 6."),
            ],
            rule="Rate of change: differentiate. Given a rate: set the derivative equal to it, and solve in radians.",
            say_rule="Pattern rule. Rate of change means differentiate. Given a rate, set the derivative equal to it, and solve in radians."),

        # ---------------------------------------------------------------- Q4
        Question(num=4, kind="Stationary points and inflection", calc=False,
            q_lines=["The function $f(x)=x-2\\sin x$, for $0\\leq x\\leq 2\\pi$.",
                     ("a", "Find the $x$-coordinates of the stationary points of $f$.", 3),
                     ("b", "Use $f''(x)$ to find the nature of each stationary point.", 3),
                     ("c", "Show that $f$ has a point of inflection at $x=\\pi$.", 3)],
            say_q="The function f of x equals x minus 2 sine x, for x between 0 and 2 pi. "
                  "Part a. Find the x coordinates of the stationary points of f. "
                  "Part b. Use f double dash of x to find the nature of each stationary point. "
                  "Part c. Show that f has a point of inflection at x equals pi.",
            plan="Stationary: f dash zero. Nature: sign of f double dash. Inflection: f double dash zero with a sign change.",
            say_plan="Stationary means f dash is zero. The second derivative gives the nature. Inflection needs f double dash zero, and a sign change.",
            diagram=D4,
            beats=[
                Step(["f'(x)=1-2\\cos x"], "Part a. Differentiate. Minus 2 times the derivative of sine, which is cosine.", focus="a"),
                Step(["1-2\\cos x=0", "\\cos x=\\frac{1}{2}"], "Stationary means f dash equals zero."),
                Why("Cosine is positive in two quadrants. Find both answers in the given range.", "Cosine is positive in two quadrants. Find both answers in the range.", kind="trap"),
                Ans("a", ["x=\\frac{\\pi}{3},\\ \\ x=\\frac{5\\pi}{3}"], "Cosine is one half at pi over 3, and at 2 pi minus pi over 3, which is 5 pi over 3."),
                Diag("Here is the graph, to see what we expect.", n=2, focus="b"),
                Step(["f''(x)=2\\sin x"], "Part b. Differentiate again. Minus 2 times minus sine gives plus 2 sine."),
                Step(["f''\\left(\\frac{\\pi}{3}\\right)=2\\times\\frac{\\sqrt{3}}{2}=\\sqrt{3}>0", "f''\\left(\\frac{5\\pi}{3}\\right)=-\\sqrt{3}<0"], "Test each point. Sine of pi over 3 is root 3 over 2, and sine of 5 pi over 3 is minus root 3 over 2."),
                Why("Positive $f''$ means a minimum, like a smile. Negative means a maximum.", "Positive second derivative means a minimum. Negative means a maximum.", kind="tip"),
                Ans("b", ["x=\\frac{\\pi}{3}:\\ \\mathrm{minimum}", "x=\\frac{5\\pi}{3}:\\ \\mathrm{maximum}"], "So a minimum at pi over 3, and a maximum at 5 pi over 3."),
                Step(["f''(\\pi)=2\\sin\\pi=0"], "Part c. First, f double dash at pi is zero.", clear=True, focus="c"),
                Step(["x=\\frac{\\pi}{2}:\\ f''=2>0", "x=\\frac{3\\pi}{2}:\\ f''=-2<0"], "Zero is not enough. Check the sign either side. It goes from positive to negative."),
                Why("Write the sign change. Without it you lose the mark, since $f''=0$ alone does not prove inflection.", "Write the sign change. Second derivative zero alone does not prove inflection.", kind="trap"),
                Ans("c", ["f''=0\\ \\mathrm{and\\ changes\\ sign}", "\\Rightarrow\\ \\mathrm{inflection\\ at\\ }x=\\pi"], "The second derivative is zero and changes sign, so there is an inflection at x equals pi."),
            ],
            rule="Stationary: f dash zero. Nature: f double dash sign. Inflection: f double dash zero and sign change.",
            say_rule="Pattern rule. Stationary is f dash zero. Nature is the sign of f double dash. Inflection needs f double dash zero and a sign change."),

        # ---------------------------------------------------------------- Q5
        Question(num=5, kind="Tan, sec squared and a gradient bound", calc=False,
            q_lines=["The function $f(x)=\\tan(2x)$, for $0<x<\\frac{\\pi}{2}$, $x\\neq\\frac{\\pi}{4}$.",
                     ("a", "Find $f'(x)$.", 2),
                     ("b", "Show that $f'(x)\\geq 2$ for every $x$ in the domain.", 2),
                     ("c", "Find the points on the curve where the gradient is $8$.", 4)],
            say_q="The function f of x equals tan of 2 x, for x between 0 and pi over 2, and x not equal to pi over 4. "
                  "Part a. Find f dash of x. Part b. Show that f dash of x is at least 2 for every x in the domain. "
                  "Part c. Find the points on the curve where the gradient is 8.",
            plan="Derivative of tan is sec squared, times 2 for the chain rule. Sec squared is at least 1. Then solve with cosine.",
            say_plan="Tan gives sec squared, and the chain rule gives a factor of 2. Sec squared is at least 1, and that gives the bound.",
            beats=[
                Step(["\\frac{d}{dx}\\tan(2x)=\\sec^2(2x)\\times2"], "Part a. Derivative of tan is sec squared. Multiply by 2 for the inside.", focus="a"),
                Why("The formula sheet gives $\\tan x\\to\\sec^2 x$. Do not forget the 2 from the chain rule.", "Do not forget the 2 from the chain rule.", kind="trap"),
                Ans("a", ["f'(x)=2\\sec^2(2x)=\\frac{2}{\\cos^2(2x)}"], "So f dash of x is 2 sec squared of 2 x, or 2 over cosine squared of 2 x."),
                Step(["0<\\cos^2(2x)\\leq1", "\\frac{1}{\\cos^2(2x)}\\geq1"], "Part b. A square of a cosine is at most 1, and above 0 because the domain avoids pi over 4. So one over it is at least 1.", clear=True, focus="b"),
                Ans("b", ["f'(x)=2\\times\\frac{1}{\\cos^2(2x)}\\geq2\\ \\ \\mathrm{shown}"], "Multiply by 2, and the gradient is at least 2."),
                Step(["\\frac{2}{\\cos^2(2x)}=8", "\\cos^2(2x)=\\frac{1}{4}"], "Part c. Set f dash equal to 8, and rearrange for cosine squared.", clear=True, focus="c"),
                Step(["\\cos(2x)=\\pm\\frac{1}{2}", "0<2x<\\pi\\ \\Rightarrow\\ 2x=\\frac{\\pi}{3},\\ \\frac{2\\pi}{3}"], "Take both square roots. And the range for 2 x is 0 to pi, so we get two angles."),
                Why("Do not drop the minus. The plus and minus both give a solution here.", "Do not forget the plus or minus. Both give a solution.", kind="trap"),
                Step(["x=\\frac{\\pi}{6},\\ \\ x=\\frac{\\pi}{3}"], "Divide by 2."),
                Step(["f\\left(\\frac{\\pi}{6}\\right)=\\tan\\frac{\\pi}{3}=\\sqrt{3}", "f\\left(\\frac{\\pi}{3}\\right)=\\tan\\frac{2\\pi}{3}=-\\sqrt{3}"], "Now the y values. Tan of 2 pi over 3 is minus root 3."),
                Ans("c", ["\\left(\\frac{\\pi}{6},\\sqrt{3}\\right),\\ \\ \\left(\\frac{\\pi}{3},-\\sqrt{3}\\right)"], "The points are pi over 6, root 3, and pi over 3, minus root 3."),
            ],
            rule="Tan: sec squared. A squared trig function has a built in range, so use it for bounds and for the plus or minus.",
            say_rule="Pattern rule. Tan gives sec squared, with the chain rule factor. A squared trig function has a built in range, so use it for bounds, and watch the plus or minus."),

        # ---------------------------------------------------------------- Q6
        Question(num=6, kind="Section B: trig times exponential", calc=True,
            q_lines=["The function $f(x)=\\mathrm{e}^{-x}\\sin x$, for $0\\leq x\\leq 2\\pi$.",
                     ("a", "Show that $f'(x)=\\mathrm{e}^{-x}(\\cos x-\\sin x)$.", 3),
                     ("b", "Find the exact $x$-coordinates of the stationary points.", 3),
                     ("c", "Given $f''(x)=-2\\mathrm{e}^{-x}\\cos x$, find the nature of each stationary point.", 3),
                     ("d", "Find the minimum value of $f'(x)$, to 3 significant figures.", 4)],
            say_q="The function f of x equals e to the minus x, times sine x, for x between 0 and 2 pi. "
                  "Part a. Show that f dash of x equals e to the minus x, times cosine x minus sine x. "
                  "Part b. Find the exact x coordinates of the stationary points. "
                  "Part c. Given f double dash of x equals minus 2 e to the minus x cosine x, find the nature of each stationary point. "
                  "Part d. Find the minimum value of f dash of x, to 3 significant figures.",
            plan="Product rule. Set f dash zero, and e to the minus x is never zero. Second derivative for nature. Then check the ends.",
            say_plan="Product rule first. Then e to the minus x is never zero, so only the bracket matters. For the minimum, check the ends as well.",
            beats=[
                Step(["u=\\mathrm{e}^{-x},\\quad v=\\sin x", "u'=-\\mathrm{e}^{-x},\\quad v'=\\cos x"], "Part a. Product rule. Differentiate e to the minus x, and notice the minus from the chain rule.", focus="a"),
                Step(["f'(x)=u'v+uv'", "=-\\mathrm{e}^{-x}\\sin x+\\mathrm{e}^{-x}\\cos x"], "Derivative of the first times the second, plus the first times the derivative of the second."),
                Ans("a", ["f'(x)=\\mathrm{e}^{-x}(\\cos x-\\sin x)\\ \\ \\mathrm{shown}"], "Take out e to the minus x, and that is the result."),
                Step(["\\mathrm{e}^{-x}(\\cos x-\\sin x)=0"], "Part b. Stationary means f dash equals zero.", clear=True, focus="b"),
                Why("$\\mathrm{e}^{-x}$ is never zero. So only the bracket can be zero.", "E to the minus x is never zero. So only the bracket can be zero.", kind="tip"),
                Step(["\\cos x=\\sin x", "\\tan x=1"], "The bracket is zero when cosine equals sine. Divide by cosine."),
                Ans("b", ["x=\\frac{\\pi}{4},\\ \\ x=\\frac{5\\pi}{4}"], "Tan is 1 at pi over 4, and pi later, at 5 pi over 4. Two answers in the range."),
                Step(["f''\\left(\\frac{\\pi}{4}\\right)=-2\\mathrm{e}^{-\\pi/4}\\cos\\frac{\\pi}{4}<0"], "Part c. At pi over 4, cosine is positive, so f double dash is negative.", clear=True, focus="c"),
                Step(["f''\\left(\\frac{5\\pi}{4}\\right)=-2\\mathrm{e}^{-5\\pi/4}\\cos\\frac{5\\pi}{4}>0"], "At 5 pi over 4, cosine is negative, so f double dash is positive."),
                Why("You only need the sign. The exponential is always positive, so just look at the cosine.", "You only need the sign. The exponential is always positive.", kind="tip"),
                Ans("c", ["x=\\frac{\\pi}{4}:\\ \\mathrm{maximum}", "x=\\frac{5\\pi}{4}:\\ \\mathrm{minimum}"], "A maximum at pi over 4, and a minimum at 5 pi over 4."),
                Step(["\\mathrm{minimum\\ of\\ }f'\\ \\Rightarrow\\ f''(x)=0"], "Part d. The smallest gradient is where f dash is stationary, so f double dash is zero.", clear=True, focus="d"),
                Step(["\\cos x=0\\ \\Rightarrow\\ x=\\frac{\\pi}{2},\\ \\frac{3\\pi}{2}"], "Cosine is zero at pi over 2 and 3 pi over 2."),
                Why("On the calculator, store $f'(x)$ in a table, or use Analyze Graph, Minimum. Check radian mode.", "On the calculator, graph f dash, then Analyze Graph, Minimum. Check radian mode.", kind="gdc"),
                Step(["f'\\left(\\frac{\\pi}{2}\\right)=\\mathrm{e}^{-\\pi/2}(0-1)=-0.208"], "Put pi over 2 in. Cosine is 0 and sine is 1, so the value is minus 0.208."),
                Step(["f'(0)=1,\\quad f'(2\\pi)=0.00187", "f'\\left(\\frac{3\\pi}{2}\\right)=0.00898"], "Compare with the end points and the other candidate. Only pi over 2 is negative."),
                Why("Always check the end points of the domain. A minimum can be at the edge.", "Always check the end points. A minimum can be at the edge.", kind="trap"),
                Ans("d", ["f'_{\\min}=-0.208\\ \\ (x=\\frac{\\pi}{2})"], "The minimum value of f dash is minus 0.208."),
            ],
            rule="Trig times exponential: product rule, factor out the exponential. Min or max of a derivative: set the second derivative to zero, and check the ends.",
            say_rule="Pattern rule. Trig times exponential means product rule, and factor out the exponential. For a minimum of f dash, set f double dash to zero and check the end points."),
    ],
    outro=Outro(
        recap=[
            ("Chain rule and tangent", "Multiply by the derivative of the inside. Tangent needs a gradient and a point."),
            ("Product and quotient rule", "Multiplied means product. Divided means quotient. Tidy with sine squared plus cosine squared."),
            ("Rate of change model", "Rate means derivative. Set it equal to the given rate, in radians."),
            ("Stationary points and inflection", "f dash zero, then the sign of f double dash. Inflection needs a sign change."),
            ("Tan and sec squared", "Tan gives sec squared. Use the range of squares for bounds."),
            ("Trig times exponential", "Product rule, factor out the exponential, and check the ends."),
        ],
        say_recap="Let's recap.",
        stuck=[("Is there a function inside the trig function?", "First, is there something inside the trig function? Then the chain rule."),
               ("Multiplied or divided?", "Second, is it multiplied or divided? Product rule, or quotient rule."),
               ("Radians, and a minus for cosine?", "Third, are you in radians, and did you keep the minus for cosine?")],
        say_stuck="When you are stuck, ask three questions.",
        say_final="Now go do the past papers."),
)
