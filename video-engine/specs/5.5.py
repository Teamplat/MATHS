from engine.api import *

DY = "\\frac{\\mathrm{d}y}{\\mathrm{d}x}"
D2 = "\\frac{\\mathrm{d}^2y}{\\mathrm{d}x^2}"

VIDEO = Video(
    id="5.5", title="Implicit differentiation", chip="5.5 Implicit diff",
    hook=Hook("Implicit differentiation", "Curves where y is tangled up with x",
              "Implicit differentiation. It turns up almost every year, on Paper 1 and Paper 2, as a first part worth three to five marks, "
              "and then it feeds a long question about tangents and normals. The first part is always the same trick, so by the end it will feel easy."),
    plan=Plan("What we'll cover", "Six questions, six question types.", [
        ("Tangent and normal to a curve", "First, differentiate and find a normal."),
        ("Products, exponentials and chain rule", "Second, curves with e to the 2 x and a product."),
        ("Horizontal tangents and second derivative", "Third, stationary points and the second derivative."),
        ("Curve with a calculator", "Fourth, a calculator question with an exponential curve."),
        ("Horizontal tangent, exact answer", "Fifth, an exact answer with cube roots."),
        ("Two curves: angle and area", "Last, a long question on two curves meeting."),
    ]),
    core=[
        Core("The one trick", "Big idea one. Treat y as a function of x.", [
            ("Differentiate every term with respect to $x$", "Differentiate every term with respect to x."),
            ("M:\\frac{\\mathrm{d}}{\\mathrm{d}x}\\left(y^2\\right)=2y\\,\\frac{\\mathrm{d}y}{\\mathrm{d}x}", "When you differentiate y squared, you get 2 y, times d y by d x. That is the chain rule."),
            ("A term like $xy$ needs the product rule", "A term with x times y needs the product rule."),
        ]),
        Core("Then rearrange", "Big idea two. The answer has x and y in it.", [
            ("Collect all the $\\frac{\\mathrm{d}y}{\\mathrm{d}x}$ terms on one side", "Collect every d y by d x term on one side."),
            ("Factorise, then divide", "Factorise out d y by d x, then divide."),
            ("Put in the point to get a number", "Put in the point, and you get a number for the gradient."),
        ]),
        Core("What the gradient tells you", "Big idea three. Examiners ask the same things.", [
            ("Tangent: $y-y_1=m(x-x_1)$", "Tangent. Use y minus y one equals m, times x minus x one."),
            ("Normal: gradient $-\\frac{1}{m}$", "Normal. Use the negative reciprocal."),
            ("Horizontal tangent: top is zero. Vertical tangent: bottom is zero", "Horizontal tangent, the top is zero. Vertical tangent, the bottom is zero."),
        ]),
    ],
    questions=[
        # ---------------------------------------------------------------- Q1
        Question(num=1, kind="Tangent and normal to a curve", calc=False,
            q_lines=["A curve has equation $x^2+xy+y^2=7$.",
                     ("a", "Show that $\\frac{\\mathrm{d}y}{\\mathrm{d}x}=-\\frac{2x+y}{x+2y}$.", 3),
                     ("b", "Find the equation of the normal at the point $(1,2)$, in the form $ax+by+c=0$ where $a,b,c$ are integers.", 4)],
            say_q="A curve has equation x squared plus x y plus y squared equals 7. "
                  "Part a. Show that d y by d x equals minus, 2 x plus y, over, x plus 2 y. "
                  "Part b. Find the equation of the normal at the point 1, 2, in the form eigh x plus b y plus c equals zero, where eigh, b and c are integers.",
            plan="Differentiate every term. Use the product rule on x y. Then collect d y by d x.",
            say_plan="Differentiate every term. Product rule on x y, chain rule on y squared. Then collect the d y by d x terms.",
            beats=[
                Step(["x^2+xy+y^2=7"], "Differentiate each term with respect to x, one at a time.", focus="a"),
                Step(["2x+\\left(x" + DY + "+y\\right)+2y" + DY + "=0"],
                     "x squared gives 2 x. The x y term needs the product rule. And y squared gives 2 y, times d y by d x."),
                Why("$y$ depends on $x$, so every $y$ term brings a $\\frac{\\mathrm{d}y}{\\mathrm{d}x}$. Forgetting it is the top mistake.",
                    "This is where people lose marks. Every y term brings a d y by d x with it.", kind="trap"),
                Step(["x" + DY + "+2y" + DY + "=-2x-y"], "Move everything without d y by d x to the right.", clear=True),
                Step(["(x+2y)" + DY + "=-(2x+y)"], "Factorise out d y by d x."),
                Ans("a", [DY + "=-\\frac{2x+y}{x+2y}\\ \\ \\mathrm{shown}"], "Divide, and that is the result we had to show."),
                Step(["x=1,\\ y=2:\\quad" + DY + "=-\\frac{2+2}{1+4}=-\\frac{4}{5}"], "Part b. Put the point into the gradient formula.", clear=True, focus="b"),
                Step(["m_{\\mathrm{normal}}=-\\frac{1}{-\\frac{4}{5}}=\\frac{5}{4}"], "The normal is perpendicular, so flip the gradient and change the sign."),
                Why("Tangent gradient first, then flip. Do not flip twice.", "Find the tangent gradient first, then flip and change sign.", kind="trap"),
                Step(["y-2=\\frac{5}{4}(x-1)", "4y-8=5x-5"], "Write the line through 1, 2. Multiply by 4 to clear the fraction."),
                Ans("b", ["5x-4y+3=0"], "So the normal is 5 x minus 4 y plus 3 equals zero."),
            ],
            rule="Differentiate every term. Each y term gets a d y by d x. Collect, factorise, divide.",
            say_rule="Pattern rule. Each y term gets a d y by d x. Then collect, factorise and divide."),

        # ---------------------------------------------------------------- Q2
        Question(num=2, kind="Products, exponentials and chain rule", calc=False,
            q_lines=["The curve $C$ has equation $\\mathrm{e}^{2x}y+y^3=2$. The point $(0,1)$ lies on $C$.",
                     ("a", "Find an expression for $\\frac{\\mathrm{d}y}{\\mathrm{d}x}$ in terms of $x$ and $y$.", 4),
                     ("b", "The tangent to $C$ at $(0,1)$ meets the $x$-axis at $A$. Find the coordinates of $A$.", 4)],
            say_q="The curve C has equation e to the 2 x, times y, plus y cubed, equals 2. The point 0, 1 lies on C. "
                  "Part a. Find an expression for d y by d x in terms of x and y. "
                  "Part b. The tangent to C at 0, 1 meets the x axis at the point eigh. Find the coordinates of eigh.",
            plan="Product rule on the first term. Chain rule on e to the 2 x, and on y cubed.",
            say_plan="The first term is a product. Then every y term gets a d y by d x.",
            beats=[
                Step(["\\mathrm{e}^{2x}y+y^3=2"], "The first term is e to the 2 x times y. That is a product.", focus="a"),
                Step(["2\\mathrm{e}^{2x}y+\\mathrm{e}^{2x}" + DY + "+3y^2" + DY + "=0"],
                     "Product rule. Derivative of e to the 2 x is 2 e to the 2 x. Then y cubed gives 3 y squared, times d y by d x."),
                Why("The derivative of $\\mathrm{e}^{2x}$ is $2\\mathrm{e}^{2x}$. The 2 comes from the chain rule.", "Do not lose the 2 in front. It comes from the chain rule.", kind="trap"),
                Step(["\\left(\\mathrm{e}^{2x}+3y^2\\right)" + DY + "=-2\\mathrm{e}^{2x}y"], "Collect the d y by d x terms and factorise.", clear=True),
                Ans("a", [DY + "=-\\frac{2\\mathrm{e}^{2x}y}{\\mathrm{e}^{2x}+3y^2}"], "Divide by the bracket, and that is the answer."),
                Step(["x=0,\\ y=1:\\quad" + DY + "=-\\frac{2(1)(1)}{1+3}=-\\frac{1}{2}"], "Part b. At 0, 1, e to the zero is 1. The gradient is minus one half.", clear=True, focus="b"),
                Step(["y-1=-\\frac{1}{2}(x-0)"], "Write the tangent line."),
                Step(["y=0:\\quad -1=-\\frac{1}{2}x", "x=2"], "The x axis is where y is zero. Put y equals zero in, and solve."),
                Why("Tangent meets the $x$-axis: set $y=0$. Do not set $x=0$.", "On the x axis, y is zero. Do not mix it up with x equals zero.", kind="trap"),
                Ans("b", ["A=(2,0)"], "So eigh is the point 2, 0."),
            ],
            rule="Product rule where x and y multiply. Chain rule on every function of y.",
            say_rule="Pattern rule. Product rule where x and y multiply. Chain rule on every y function."),

        # ---------------------------------------------------------------- Q3
        Question(num=3, kind="Horizontal tangents and second derivative", calc=False,
            q_lines=["A curve has equation $x^2-xy+y^2=3$.",
                     ("a", "Show that $\\frac{\\mathrm{d}y}{\\mathrm{d}x}=\\frac{y-2x}{2y-x}$.", 3),
                     ("b", "Find the coordinates of the two points where the tangent is horizontal.", 4),
                     ("c", "Find $\\frac{\\mathrm{d}^2y}{\\mathrm{d}x^2}$ at $(1,2)$, and hence classify this point.", 5)],
            say_q="A curve has equation x squared minus x y plus y squared equals 3. "
                  "Part a. Show that d y by d x equals y minus 2 x, over, 2 y minus x. "
                  "Part b. Find the coordinates of the two points where the tangent is horizontal. "
                  "Part c. Find d 2 y by d x squared at the point 1, 2, and hence classify this point.",
            plan="Differentiate. Horizontal means the top is zero. For the second derivative, differentiate again.",
            say_plan="Differentiate first. A horizontal tangent means the top is zero. Then differentiate a second time.",
            beats=[
                Step(["x^2-xy+y^2=3"], "Differentiate every term.", focus="a"),
                Step(["2x-\\left(x" + DY + "+y\\right)+2y" + DY + "=0"], "Product rule on x y, and keep the brackets."),
                Why("The minus sign belongs to the whole product. Bracket it, or the signs go wrong.", "The minus sign hits the whole product. Use brackets.", kind="trap"),
                Step(["2x-y-x" + DY + "+2y" + DY + "=0", "(2y-x)" + DY + "=y-2x"], "Expand, then collect the d y by d x terms and factorise."),
                Ans("a", [DY + "=\\frac{y-2x}{2y-x}\\ \\ \\mathrm{shown}"], "Divide by 2 y minus x. Shown."),
                Step(["" + DY + "=0\\ \\Rightarrow\\ y-2x=0"], "Part b. Horizontal means the gradient is zero, so the top is zero.", clear=True, focus="b"),
                Why("A fraction is zero when its top is zero. Put $y=2x$ back into the curve, not into $\\frac{\\mathrm{d}y}{\\mathrm{d}x}$.", "Then put y equals 2 x back into the original curve.", kind="tip"),
                Step(["x^2-x(2x)+(2x)^2=3", "3x^2=3\\ \\Rightarrow\\ x=\\pm1"], "Substitute, simplify, and solve."),
                Ans("b", ["(1,2)\\ \\ \\mathrm{and}\\ \\ (-1,-2)"], "Use y equals 2 x for the y values. The points are 1, 2 and minus 1, minus 2."),
                Step(["2x-y-x" + DY + "+2y" + DY + "=0"], "Part c. Differentiate the line again with respect to x.", clear=True, focus="c"),
                Step(["2-" + DY + "-\\left(x" + D2 + "+" + DY + "\\right)", "\\quad+2\\left(" + DY + "\\right)^2+2y" + D2 + "=0"],
                     "Product rule on x times d y by d x. And product rule on 2 y times d y by d x."),
                Step(["x=1,\\ y=2,\\ " + DY + "=0:", "2-(" + D2 + ")+4" + D2 + "=0"], "At 1, 2 the gradient is zero, so the d y by d x terms vanish."),
                Why("Substitute the zero gradient only after you differentiate. Never before.", "Put in the gradient only after differentiating, never before.", kind="trap"),
                Step([D2 + "=-\\frac{2}{3}"], "That gives 3 times the second derivative equals minus 2."),
                Ans("c", ["\\frac{\\mathrm{d}^2y}{\\mathrm{d}x^2}<0", "\\mathrm{local\\ maximum}"], "The second derivative is minus two thirds, which is negative. So 1, 2 is a local maximum."),
            ],
            rule="Horizontal tangent: top is zero. Second derivative: differentiate again, then substitute.",
            say_rule="Pattern rule. Horizontal tangent, top is zero. For the second derivative, differentiate again, then substitute."),

        # ---------------------------------------------------------------- Q4
        Question(num=4, kind="Exponential curve with the calculator", calc=True,
            q_lines=["The curve $C$ has equation $x^2+y^2=\\mathrm{e}^{x-y}$.",
                     ("a", "Show that $\\frac{\\mathrm{d}y}{\\mathrm{d}x}=\\frac{\\mathrm{e}^{x-y}-2x}{2y+\\mathrm{e}^{x-y}}$.", 4),
                     ("b", "Find the value of $y$ on $C$ when $x=1$ and $y>0$.", 2),
                     ("c", "Find the equation of the normal at this point, giving $y=mx+c$ to 3 s.f.", 3),
                     ("d", "Find the $x$-coordinates of the points where the tangent is horizontal.", 3)],
            say_q="The curve C has equation x squared plus y squared equals e to the power x minus y. "
                  "Part a. Show that d y by d x equals e to the x minus y, minus 2 x, over, 2 y plus e to the x minus y. "
                  "Part b. Find the value of y on C when x equals 1 and y is positive. "
                  "Part c. Find the equation of the normal at this point, giving y equals m x plus c to 3 significant figures. "
                  "Part d. Find the x coordinates of the points where the tangent is horizontal.",
            plan="Chain rule on the exponent. Use the calculator for the numbers. Keep full values.",
            say_plan="Chain rule on the exponent, then the calculator does the number work. Keep the full values.",
            beats=[
                Step(["x^2+y^2=\\mathrm{e}^{x-y}"], "Differentiate both sides.", focus="a"),
                Step(["2x+2y" + DY + "=\\mathrm{e}^{x-y}\\left(1-" + DY + "\\right)"],
                     "The exponent is x minus y. Its derivative is 1 minus d y by d x. Multiply by e to the x minus y."),
                Why("Chain rule: derivative of the power times the function. The power is $x-y$, so it is $1-\\frac{\\mathrm{d}y}{\\mathrm{d}x}$.", "Derivative of the power, times the function. And y brings a d y by d x.", kind="trap"),
                Step(["2y" + DY + "+\\mathrm{e}^{x-y}" + DY + "=\\mathrm{e}^{x-y}-2x"], "Collect the d y by d x terms on the left.", clear=True),
                Step(["\\left(2y+\\mathrm{e}^{x-y}\\right)" + DY + "=\\mathrm{e}^{x-y}-2x"], "Factorise."),
                Ans("a", [DY + "=\\frac{\\mathrm{e}^{x-y}-2x}{2y+\\mathrm{e}^{x-y}}\\ \\ \\mathrm{shown}"], "Divide. Shown."),
                Step(["x=1:\\quad 1+y^2=\\mathrm{e}^{1-y}"], "Part b. Put x equals 1 into the equation of the curve.", clear=True, focus="b"),
                Why("Press menu, Solve, Numerical solve. Or graph $y=1+x^2$ and $y=\\mathrm{e}^{1-x}$, and find the intersection with a positive value.", "On the calculator, use numerical solve. Or graph both sides and find the intersection.", kind="gdc"),
                Ans("b", ["y=0.649"], "The positive solution is y equals 0.649."),
                Step(["" + DY + "=\\frac{\\mathrm{e}^{1-0.649}-2}{2(0.649)+\\mathrm{e}^{1-0.649}}=-0.213"], "Part c. Put x equals 1 and y equals 0.649 into the gradient formula.", clear=True, focus="c"),
                Why("Use the calculator's stored answer for $y$, not the rounded one. It protects your 3 s.f.", "Use the stored value of y, not the rounded one.", kind="tip"),
                Step(["m_{\\mathrm{normal}}=-\\frac{1}{-0.213}=4.69", "y-0.649=4.69(x-1)"], "Normal gradient is the negative reciprocal. Then the line through the point."),
                Ans("c", ["y=4.69x-4.05"], "So y equals 4.69 x minus 4.05."),
                Step(["" + DY + "=0\\ \\Rightarrow\\ \\mathrm{e}^{x-y}=2x"], "Part d. Horizontal means the top is zero.", clear=True, focus="d"),
                Step(["x-y=\\ln(2x)\\ \\Rightarrow\\ y=x-\\ln(2x)", "x^2+\\left(x-\\ln(2x)\\right)^2=2x"], "Then e to the x minus y is 2 x, so put that on the right of the curve. Replace y."),
                Why("Graph the left side minus the right side, then find the zeros. Use Analyze Graph, Zero, twice.", "Graph left side minus right side, then use Analyze Graph, Zero, twice.", kind="gdc"),
                Ans("d", ["x=0.331,\\ \\ x=1.84"], "The x values are 0.331 and 1.84."),
            ],
            rule="Chain rule on e to a power. For horizontal tangents, set the top to zero, then use the calculator.",
            say_rule="Pattern rule. Chain rule on e to a power. Horizontal tangent, top zero, then the calculator."),

        # ---------------------------------------------------------------- Q5
        Question(num=5, kind="Horizontal tangent, exact answer", calc=False,
            q_lines=["The curve $C$ has equation $x^3+y^3=9xy$. The point $P(2,4)$ lies on $C$.",
                     ("a", "Show that $\\frac{\\mathrm{d}y}{\\mathrm{d}x}=\\frac{3y-x^2}{y^2-3x}$.", 4),
                     ("b", "Find the equation of the tangent at $P$ in the form $ax+by+c=0$.", 3),
                     ("c", "Find the exact coordinates of the point, other than the origin, where the tangent is horizontal.", 5)],
            say_q="The curve C has equation x cubed plus y cubed equals 9 x y. The point P, 2, 4, lies on C. "
                  "Part a. Show that d y by d x equals 3 y minus x squared, over, y squared minus 3 x. "
                  "Part b. Find the equation of the tangent at P, in the form eigh x plus b y plus c equals zero. "
                  "Part c. Find the exact coordinates of the point, other than the origin, where the tangent is horizontal.",
            plan="Differentiate. Then a horizontal tangent gives y in terms of x. Put it back in the curve.",
            say_plan="Differentiate, then a horizontal tangent gives y in terms of x. Put that back into the curve.",
            beats=[
                Step(["x^3+y^3=9xy"], "Differentiate each term. Product rule on the right.", focus="a"),
                Step(["3x^2+3y^2" + DY + "=9\\left(x" + DY + "+y\\right)"], "Cubes give 3 x squared and 3 y squared, times d y by d x. Then 9 times the product rule."),
                Step(["x^2+y^2" + DY + "=3x" + DY + "+3y"], "Divide everything by 3."),
                Step(["\\left(y^2-3x\\right)" + DY + "=3y-x^2"], "Collect the d y by d x terms and factorise."),
                Ans("a", [DY + "=\\frac{3y-x^2}{y^2-3x}\\ \\ \\mathrm{shown}"], "Divide. Shown."),
                Step(["" + DY + "=\\frac{3(4)-2^2}{4^2-3(2)}=\\frac{8}{10}=\\frac{4}{5}"], "Part b. Put x equals 2 and y equals 4 into the gradient.", clear=True, focus="b"),
                Step(["y-4=\\frac{4}{5}(x-2)", "5y-20=4x-8"], "Tangent through P. Multiply by 5."),
                Ans("b", ["4x-5y+12=0"], "So the tangent is 4 x minus 5 y plus 12 equals zero."),
                Step(["" + DY + "=0\\ \\Rightarrow\\ 3y-x^2=0\\ \\Rightarrow\\ y=\\frac{x^2}{3}"], "Part c. Horizontal means the top is zero. Solve for y.", clear=True, focus="c"),
                Step(["x^3+\\left(\\frac{x^2}{3}\\right)^3=9x\\left(\\frac{x^2}{3}\\right)", "x^3+\\frac{x^6}{27}=3x^3"], "Put that into the curve. Simplify each side."),
                Step(["x^6=54x^3", "x^3=54"], "Multiply by 27 and move across. Then divide by x cubed."),
                Why("Dividing by $x^3$ drops the root $x=0$, which is the origin. The question said to ignore it.", "Dividing by x cubed removes x equals 0, which is the origin. We were told to ignore it.", kind="tip"),
                Step(["x=\\sqrt[3]{54}=3\\sqrt[3]{2}"], "Take the cube root. 54 is 27 times 2."),
                Step(["y=\\frac{x^2}{3}=\\frac{9\\sqrt[3]{4}}{3}=3\\sqrt[3]{4}"], "Now y equals x squared over 3."),
                Ans("c", ["\\left(3\\sqrt[3]{2},\\ 3\\sqrt[3]{4}\\right)"], "The point is 3 cube root 2, 3 cube root 4."),
            ],
            rule="Horizontal tangent: top is zero. Solve for y, then put it back in the curve.",
            say_rule="Pattern rule. Horizontal tangent, top is zero. Solve for y, then put it back in the curve."),

        # ---------------------------------------------------------------- Q6
        Question(num=6, kind="Two curves: angle and area", calc=True,
            q_lines=["$C_1$: $x^2+y^2=20$. $C_2$: $xy=8$.",
                     ("a", "Find $\\frac{\\mathrm{d}y}{\\mathrm{d}x}$ for each curve.", 4),
                     ("b", "Show that $P(2,4)$ lies on both curves.", 2),
                     ("c", "Find the acute angle between the tangents to the curves at $P$.", 4),
                     ("d", "The tangent to $C_2$ at $P$ meets the axes at $A$ and $B$. Find the area of triangle $OAB$.", 3)],
            say_q="Curve C 1 is x squared plus y squared equals 20. Curve C 2 is x y equals 8. "
                  "Part a. Find d y by d x for each curve. "
                  "Part b. Show that the point P, 2, 4, lies on both curves. "
                  "Part c. Find the acute angle between the tangents to the curves at P. "
                  "Part d. The tangent to C 2 at P meets the axes at A and B. Find the area of triangle O A B, where O is the origin.",
            plan="Differentiate each curve separately. Get two gradients at P. Then angles, using inverse tan.",
            say_plan="Differentiate each curve on its own. That gives two gradients at P. Then use inverse tan for the angle.",
            beats=[
                Step(["C_1:\\ 2x+2y" + DY + "=0", DY + "=-\\frac{x}{y}"], "Curve one. Differentiate and solve. A circle gives minus x over y.", focus="a"),
                Step(["C_2:\\ y+x" + DY + "=0", DY + "=-\\frac{y}{x}"], "Curve two. Product rule on x y, and the right side is a constant, so it gives zero."),
                Ans("a", ["C_1:\\ " + DY + "=-\\frac{x}{y}", "C_2:\\ " + DY + "=-\\frac{y}{x}"], "So minus x over y for curve one, and minus y over x for curve two."),
                Step(["C_1:\\ 2^2+4^2=4+16=20", "C_2:\\ 2\\times4=8"], "Part b. Substitute 2 and 4 into both equations.", clear=True, focus="b"),
                Ans("b", ["\\mathrm{Both\\ true,\\ so\\ P\\ lies\\ on\\ both}"], "Both are true, so P lies on both curves."),
                Step(["m_1=-\\frac{2}{4}=-\\frac{1}{2}", "m_2=-\\frac{4}{2}=-2"], "Part c. Find each gradient at P.", clear=True, focus="c"),
                Step(["\\arctan(2)=63.43^\\circ", "\\arctan\\left(\\frac{1}{2}\\right)=26.57^\\circ"], "Both gradients are negative. So the angles with the x axis have these sizes."),
                Why("Both lines slope down, so both angles are measured the same way. Then you subtract.", "Both lines slope downwards, so subtract the two angles.", kind="trap"),
                Step(["63.43^\\circ-26.57^\\circ=36.87^\\circ"], "Subtract."),
                Ans("c", ["36.9^\\circ"], "The acute angle is 36.9 degrees."),
                Step(["y-4=-2(x-2)", "y=-2x+8"], "Part d. The tangent to curve two has gradient minus 2.", clear=True, focus="d"),
                Step(["y=0:\\ x=4\\ \\Rightarrow\\ A(4,0)", "x=0:\\ y=8\\ \\Rightarrow\\ B(0,8)"], "Axes crossings. Set y to zero, then x to zero."),
                Step(["\\mathrm{Area}=\\frac{1}{2}\\times4\\times8"], "Right angle at the origin. Half base times height."),
                Ans("d", ["\\mathrm{Area}=16"], "The area is 16."),
            ],
            rule="Two curves: differentiate each. Angle: use inverse tan of each gradient, then subtract.",
            say_rule="Pattern rule. Differentiate each curve. For the angle, use inverse tan of each gradient, then subtract."),
    ],
    outro=Outro(
        recap=[
            ("Tangent and normal", "Differentiate, put in the point, then tangent or normal."),
            ("Product and chain rule", "Product rule for x y, chain rule on functions of y."),
            ("Horizontal tangent, second derivative", "Horizontal, top zero. Second derivative, differentiate again."),
            ("Calculator and exact versions", "Numerical solve, or exact algebra."),
            ("Two curves: angles and area", "Two gradients, inverse tan, subtract."),
        ],
        say_recap="Let's recap.",
        stuck=[("Did every y term get a dy/dx?", "First, did every y term get a d y by d x?"),
               ("Did I use product or chain rule?", "Second, did I use the product rule and the chain rule where needed?"),
               ("Tangent, normal, horizontal or vertical?", "Third, do I need a tangent, a normal, a horizontal tangent or a vertical one?")],
        say_stuck="When you are stuck, ask three questions.",
        say_final="Now go do the past papers."),
)
