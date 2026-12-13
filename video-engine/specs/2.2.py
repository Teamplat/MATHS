from engine.api import *

D1 = Diagram(xlim=(-6, 12), ylim=(-6, 8), xticks=[-4, 0, 4, 8, 12], yticks=[-4, 0, 4, 8], xlabel="x", ylabel="y",
             layers=[Pts([(-3, 5, "$A$"), (9, -3, "$B$")], color="c"),
                     Pts([(3, 1, "$M$")], color="y"),
                     Curve("1.5*x-3.5", color="g", label="$L$"),
                     Pts([(5, 4, "$P$")], color="p")])

D2 = Diagram(xlim=(-2, 7), ylim=(-10, 26), xticks=[0, 2, 4, 6], yticks=[-8, 0, 8, 16, 24], xlabel="x", ylabel="y",
             layers=[Curve("2*(x-1)*(x-5)", color="c", label="$f$"),
                     Pts([(1, 0, "$1$"), (5, 0, "$q$")], color="y"),
                     VLine(3, color="p", dashed=True),
                     Pts([(3, -8, "$(3,-8)$")], color="g")])

D4 = Diagram(xlim=(-6, 5), ylim=(-6, 14), xticks=[-4, -2, 0, 2, 4], yticks=[-4, 0, 4, 8, 12], xlabel="x", ylabel="y",
             layers=[Curve("x**2+3*x+1", color="c", label="$C$"),
                     Curve("-x-3", color="g", label="$L$"),
                     Pts([(-2, -1, "$(-2,-1)$")], color="y")])

D6 = Diagram(xlim=(-0.5, 3), ylim=(-1, 11), xticks=[0, 1, 2, 3], yticks=[0, 4, 8], xlabel="t", ylabel="h",
             layers=[Curve("-5*x**2+12*x+2", color="c", x0=0, x1=2.55, label="$h$"),
                     Pts([(1.2, 9.2, "$(1.2,\\ 9.2)$")], color="y"),
                     HLine(7, color="g", dashed=True),
                     Pts([(0.537, 7, "$0.537$"), (1.863, 7, "$1.86$")], color="p")])

VIDEO = Video(
    id="2.2", title="Linear and Quadratic Functions", chip="2.2 · Functions",
    hook=Hook("Linear and Quadratic Functions", "Lines, parabolas, vertices and the discriminant",
              "Lines and quadratics. This is the base of the whole functions topic. It shows up in almost every Paper 1, often as a short no calculator question, "
              "and it hides inside the long ones too. The ideas are simple, and by the end they will feel easy."),
    plan=Plan("What we'll cover", "Six questions, in six types.", [
        ("Lines and perpendicular bisectors", "First, straight lines and a perpendicular bisector."),
        ("Quadratic forms and range", "Second, the three forms of a quadratic, and the range."),
        ("Discriminant and unknowns", "Third, the discriminant, with an unknown k."),
        ("Line meets a parabola", "Fourth, a line meeting a parabola, and tangents."),
        ("Vertex on a line", "Fifth, vertices that sit on a line."),
        ("Quadratic model, calculator", "And last, a long calculator question with a quadratic model."),
    ]),
    core=[
        Core("Straight lines", "Big idea one.", [
            ("M:m=\\frac{y_2-y_1}{x_2-x_1}", "The gradient is change in y over change in x."),
            ("M:y-y_1=m(x-x_1)", "Point and gradient give you the equation."),
            ("Perpendicular: $m_1m_2=-1$", "Perpendicular lines have gradients that multiply to minus 1."),
        ]),
        Core("Three forms of a quadratic", "Big idea two. Each form shows you something.", [
            ("$a(x-p)(x-q)$: roots $p$ and $q$", "Factorised form shows the roots."),
            ("$a(x-h)^2+k$: vertex $(h,k)$", "Vertex form shows the vertex."),
            ("Axis of symmetry is halfway between the roots", "The axis sits halfway between the roots."),
        ]),
        Core("The discriminant", "Big idea three.", [
            ("M:\\Delta=b^2-4ac", "The discriminant is b squared minus 4 eigh c."),
            ("$\\Delta>0$: two roots.  $\\Delta=0$: one root.  $\\Delta<0$: none", "Positive means two roots. Zero means one. Negative means none."),
            ("Tangent to a curve: $\\Delta=0$", "Zero means the line just touches. That is a tangent."),
        ]),
    ],
    questions=[
        # ---------------------------------------------------------------- Q1
        Question(num=1, kind="Perpendicular bisector", calc=False,
            q_lines=["The points $A(-3,5)$ and $B(9,-3)$ are given.",
                     ("a", "Find the midpoint $M$ of $AB$.", 2),
                     ("b", "Find the equation of the perpendicular bisector of $AB$, in the form $ax+by+c=0$, where $a,b,c$ are integers.", 4),
                     ("c", "The perpendicular bisector meets the line $y=x-1$ at $P$. Find the coordinates of $P$.", 3)],
            say_q="The points A with coordinates minus 3, 5, and B with coordinates 9, minus 3, are given. "
                  "Part a. Find the midpoint M of A B. "
                  "Part b. Find the equation of the perpendicular bisector of A B, in the form eigh x plus b y plus c equals zero, where eigh, b and c are integers. "
                  "Part c. The perpendicular bisector meets the line y equals x minus 1 at P. Find the coordinates of P.",
            plan="Bisector means through the midpoint. Perpendicular means flip and negate the gradient.",
            say_plan="Bisector means it goes through the midpoint. Perpendicular means we flip the gradient and change its sign.",
            diagram=D1,
            beats=[
                Step(["M=\\left(\\frac{-3+9}{2},\\ \\frac{5+(-3)}{2}\\right)"],
                     "Part a. The midpoint is the average of the x values, and the average of the y values.", focus="a"),
                Ans("a", ["M=(3,\\ 1)"], "So M is 3, 1."),
                Diag("Here are A, B and the midpoint M.", n=2),
                Step(["m_{AB}=\\frac{-3-5}{9-(-3)}=\\frac{-8}{12}=-\\frac{2}{3}"], "Part b. First the gradient of A B. Change in y over change in x.", clear=True, focus="b"),
                Why("Subtract in the same order on top and bottom. Mixing the order flips the sign.", "Subtract in the same order on top and bottom. Mixing the order flips the sign.", kind="trap"),
                Step(["m_{\\perp}=[[g|\\frac{3}{2}]]"], "The perpendicular gradient. Flip the fraction, and change the sign."),
                Step(["y-[[y|1]]=\\frac{3}{2}(x-[[y|3]])", "2y-2=3x-9", "[[:r|3x-2y-7=0]]"],
                     "Now point and gradient, with the midpoint M. Multiply by 2 to clear the fraction, and move everything to one side.", hl=["r"]),
                Why("The question asked for integer coefficients, so clear the fraction. That is an easy mark to lose.", "The question asked for integers, so clear the fraction. That is an easy mark to lose.", kind="trap"),
                Ans("b", ["3x-2y-7=0"], "The bisector is 3 x minus 2 y minus 7 equals zero."),
                Diag("The green line is the bisector.", n=1),
                Step(["3x-2([[c|x-1]])-7=0"], "Part c. We have two lines, so substitute y equals x minus 1 into the bisector.", clear=True, focus="c"),
                Step(["3x-2x+2-7=0", "x=5"], "Expand carefully. Minus 2 times minus 1 is plus 2."),
                Step(["y=5-1=4"], "Put x back into the simple line to find y."),
                Diag("And there is P.", n=1),
                Ans("c", ["P=(5,\\ 4)"], "So P is 5, 4."),
                Why("Check: P is on the bisector, so it must be the same distance from A and B. Both distances squared are 65.", "A quick check. P is on the bisector, so it is the same distance from A and B.", kind="tip"),
            ],
            rule="Bisector: midpoint. Perpendicular: flip and negate. Two lines meet: substitute.",
            say_rule="Pattern rule. Bisector means midpoint. Perpendicular means flip and negate. Where two lines meet, substitute."),

        # ---------------------------------------------------------------- Q2
        Question(num=2, kind="Forms of a quadratic and range", calc=False,
            q_lines=["The quadratic $f(x)=2x^2+bx+c$ crosses the $x$-axis at $x=1$ and $x=q$, where $q>1$. Its axis of symmetry is $x=3$.",
                     ("a", "Find the value of $q$.", 2),
                     ("b", "Write $f(x)$ in the form $a(x-h)^2+k$.", 4),
                     ("c", "Write down the range of $f$.", 1),
                     ("d", "Find the range of $f(x)$ for the domain $-1\\leq x\\leq 4$.", 3)],
            say_q="The quadratic f of x equals 2 x squared plus b x plus c crosses the x axis at x equals 1 and x equals q, where q is greater than 1. Its axis of symmetry is x equals 3. "
                  "Part a. Find the value of q. "
                  "Part b. Write f of x in the form eigh times x minus h squared, plus k. "
                  "Part c. Write down the range of f. "
                  "Part d. Find the range of f of x for the domain x from minus 1 to 4.",
            plan="Axis is halfway between the roots. Then factorised form gives the vertex. For a restricted domain, check the ends.",
            say_plan="The axis is halfway between the roots. The factorised form then gives the vertex. And a restricted domain needs the end points.",
            diagram=D2,
            beats=[
                Step(["\\frac{1+q}{2}=3"], "Part a. The axis of symmetry is halfway between the roots.", focus="a"),
                Step(["1+q=6", "q=5"], "Multiply by 2, then subtract 1."),
                Ans("a", ["q=5"], "So q is 5."),
                Step(["f(x)=2(x-1)(x-5)"], "Part b. The leading coefficient is 2, and the roots are 1 and 5, so we can write the factorised form.", clear=True, focus="b"),
                Why("Do not forget the factor 2 in front. Without it the graph is the wrong shape.", "Do not forget the 2 in front. Without it, the graph has the wrong shape.", kind="trap"),
                Step(["x=3:\\ \\ f(3)=2([[c|2]])([[c|-2]])=[[g|-8]]"], "The vertex is on the axis, so x is 3. Substitute 3 to get the y value.", ),
                Diag("Here is the parabola, with its axis and vertex.", n=3),
                Step(["h=3,\\quad k=-8", "a=2\\ \\ \\mathrm{(same\\ as\\ before)}"], "So h is 3, and k is minus 8. And eigh is still 2."),
                Ans("b", ["f(x)=2(x-3)^2-8"], "So f of x equals 2 times x minus 3 squared, minus 8."),
                Step(["f(x)\\geq-8"], "Part c. The parabola opens upward, so the vertex is the lowest point.", clear=True, focus="c"),
                Ans("c", ["\\mathrm{range:}\\ \\ f(x)\\geq-8"], "The range is f of x is at least minus 8."),
                Step(["f(-1)=2(-2)(-6)=24", "f(4)=2(3)(-1)=-6"], "Part d. Now the domain is restricted. Check both end points.", clear=True, focus="d"),
                Why("Is the vertex inside the domain? Yes, 3 is between $-1$ and $4$. So the minimum is $-8$, not an end value.", "Is the vertex inside the domain? Yes. So the minimum is the vertex, not an end point.", kind="trap"),
                Step(["\\mathrm{min}=-8\\ \\ \\mathrm{(vertex)}", "\\mathrm{max}=24\\ \\ \\mathrm{(at\\ }x=-1)"], "The lowest is the vertex, minus 8. The highest is the larger end, 24."),
                Ans("d", ["-8\\leq f(x)\\leq 24"], "So the range is from minus 8 up to 24."),
            ],
            rule="Axis is halfway between roots. Vertex is on the axis. With a restricted domain, check the vertex and both ends.",
            say_rule="Pattern rule. The axis is halfway between the roots. With a restricted domain, check the vertex and both end points."),

        # ---------------------------------------------------------------- Q3
        Question(num=3, kind="Discriminant with an unknown", calc=False,
            q_lines=["Consider the equation $x^2-2kx+(k+6)=0$, where $k$ is a real constant.",
                     ("a", "Find the values of $k$ for which the equation has two distinct real roots.", 5),
                     ("b", "Find the values of $k$ for which the two roots have opposite signs.", 3)],
            say_q="Consider the equation x squared minus 2 k x plus, in brackets, k plus 6, equals zero, where k is a real constant. "
                  "Part a. Find the values of k for which the equation has two distinct real roots. "
                  "Part b. Find the values of k for which the two roots have opposite signs.",
            plan="Two distinct roots means delta is positive. Opposite signs means the product is negative.",
            say_plan="Two distinct roots means the discriminant is positive. Opposite signs means the product of the roots is negative.",
            beats=[
                Step(["\\Delta=b^2-4ac=(-2k)^2-4(1)(k+6)"], "Part a. Write the discriminant. Here b is minus 2 k, and c is k plus 6.", focus="a"),
                Step(["\\Delta=4k^2-4k-24"], "Expand. Minus 2 k squared is 4 k squared."),
                Why("Square the whole of $-2k$ including the 2. It becomes $4k^2$, not $2k^2$.", "Square the whole of minus 2 k, including the 2. It is 4 k squared.", kind="trap"),
                Step(["4k^2-4k-24>0", "k^2-k-6>0", "(k-3)(k+2)>0"], "Two distinct roots needs delta greater than zero. Divide by 4, then factorise."),
                Why("Sketch an upward parabola with roots $-2$ and $3$. We want the part above the axis: the two outside regions.", "Sketch an upward parabola with roots minus 2 and 3. We want the part above the axis, which is the two outside regions.", kind="tip"),
                Ans("a", ["k<-2\\ \\ \\mathrm{or}\\ \\ k>3"], "So k is less than minus 2, or greater than 3."),
                Step(["\\alpha\\beta=\\frac{c}{a}=k+6"], "Part b. The product of the roots is c over eigh.", clear=True, focus="b"),
                Step(["k+6<0", "k<-6"], "Opposite signs means one positive, one negative, so the product is negative."),
                Why("Check the roots are real! For $k<-6$ we have $k<-2$, so $\\Delta>0$ from part a. Good.", "Always check the roots are real. Minus 6 is below minus 2, so part a says yes.", kind="trap"),
                Ans("b", ["k<-6"], "So k is less than minus 6."),
            ],
            rule="Number of roots: look at delta. Sign of roots: use sum and product. Always check the roots are real.",
            say_rule="Pattern rule. Number of roots is the discriminant. Sign of roots is the sum and product. And always check the roots are real."),

        # ---------------------------------------------------------------- Q4
        Question(num=4, kind="Line meets a parabola, tangent", calc=False,
            q_lines=["The curve $C$ has equation $y=x^2+3x+1$. The line $L$ has equation $y=mx-3$, where $m$ is a constant.",
                     ("a", "Show that the $x$-coordinates of the intersections satisfy $x^2+(3-m)x+4=0$.", 2),
                     ("b", "$L$ is a tangent to $C$. Find the two possible values of $m$.", 3),
                     ("c", "For the positive value of $m$, find the point of contact.", 2),
                     ("d", "Find the values of $m$ for which $L$ meets $C$ at two points.", 2)],
            say_q="The curve C has equation y equals x squared plus 3 x plus 1. The line L has equation y equals m x minus 3, where m is a constant. "
                  "Part a. Show that the x coordinates of the intersections satisfy x squared plus, in brackets, 3 minus m, x, plus 4, equals zero. "
                  "Part b. L is a tangent to C. Find the two possible values of m. "
                  "Part c. For the positive value of m, find the point of contact. "
                  "Part d. Find the values of m for which L meets C at two points.",
            plan="Set the two y values equal. Tangent means one solution, so delta is zero.",
            say_plan="Set the two equations equal. Tangent means exactly one solution, so the discriminant is zero.",
            diagram=D4,
            beats=[
                Step(["[[c|x^2+3x+1]]=[[g|mx-3]]"], "Part a. At an intersection the y values are equal, so set the equations equal.", focus="a"),
                Step(["x^2+3x-mx+1+3=0", "x^2+(3-m)x+4=0"], "Bring everything to the left. Group the x terms, and add up the constants."),
                Ans("a", ["x^2+(3-m)x+4=0\\ \\ \\mathrm{shown}"], "That is the result we needed."),
                Step(["\\Delta=(3-m)^2-4(1)(4)=0"], "Part b. A tangent touches once, so there is exactly one solution. The discriminant is zero.", clear=True, focus="b"),
                Step(["(3-m)^2=16", "3-m=\\pm4"], "Move 16 across, and take the square root."),
                Why("Do not forget the plus and minus. That is where the second value of $m$ comes from.", "Do not forget plus or minus. That is where the second value comes from.", kind="trap"),
                Step(["m=3-4=-1", "m=3+4=7"], "Solve for m in each case."),
                Ans("b", ["m=-1\\ \\ \\mathrm{or}\\ \\ m=7"], "So m is minus 1, or 7."),
                Step(["x^2+(3-7)x+4=0", "x^2-4x+4=0", "(x-2)^2=0\\ \\Rightarrow\\ x=2"], "Part c. Use m equals 7. Put it in the quadratic, and solve. A perfect square gives one root.", clear=True, focus="c"),
                Step(["y=7(2)-3=11"], "Now find y from the line."),
                Why("Check with the curve too: $4+6+1=11$. Both agree.", "Check with the curve as well. 4 plus 6 plus 1 is 11. Both agree.", kind="tip"),
                Ans("c", ["(2,\\ 11)"], "The point of contact is 2, 11."),
                Diag("Here is the other tangent, with m equal to minus 1. The curve and the line touch at minus 2, minus 1.", n=3, focus="d"),
                Step(["\\Delta>0\\ \\Rightarrow\\ (3-m)^2>16"], "Part d. Two points means the discriminant is positive.", clear=True),
                Step(["3-m>4\\ \\ \\mathrm{or}\\ \\ 3-m<-4", "m<-1\\ \\ \\mathrm{or}\\ \\ m>7"], "Square greater than 16 means the bracket is above 4, or below minus 4. Rearrange. The inequality flips when we move m."),
                Ans("d", ["m<-1\\ \\ \\mathrm{or}\\ \\ m>7"], "So m is less than minus 1, or greater than 7."),
            ],
            rule="Line meets curve: set equal. Tangent: delta is zero. Two points: delta is positive. None: delta is negative.",
            say_rule="Pattern rule. Line meets curve, set equal. Tangent means delta is zero. Two points means delta is positive."),

        # ---------------------------------------------------------------- Q5
        Question(num=5, kind="Vertex on a line", calc=False,
            q_lines=["Let $f(x)=2x^2-8x+p$ and $g(x)=-x^2+qx-5$, where $p$ and $q$ are constants and $q>0$.",
                     "The vertex of each graph lies on the line $y=3x-1$.",
                     ("a", "Find the value of $p$.", 3),
                     ("b", "Find the value of $q$.", 5),
                     ("c", "Find the exact distance between the two vertices.", 2)],
            say_q="Let f of x equal 2 x squared minus 8 x plus p, and g of x equal minus x squared plus q x minus 5, where p and q are constants and q is greater than zero. "
                  "The vertex of each graph lies on the line y equals 3 x minus 1. "
                  "Part a. Find the value of p. Part b. Find the value of q. Part c. Find the exact distance between the two vertices.",
            plan="Vertex x is minus b over 2 a. Find its y, then put the point on the line.",
            say_plan="The vertex x value is minus b over 2 eigh. Find its y value, then force the point onto the line.",
            beats=[
                Step(["x_v=-\\frac{b}{2a}=-\\frac{-8}{2(2)}=2"], "Part a. The x value of the vertex is minus b over 2 eigh.", focus="a"),
                Step(["y_v=f(2)=2(4)-16+p=p-8", "\\mathrm{vertex}=(2,\\ p-8)"], "The y value is f of 2. That is p minus 8."),
                Step(["p-8=3(2)-1", "p-8=5", "p=13"], "The vertex is on the line, so its coordinates satisfy y equals 3 x minus 1."),
                Ans("a", ["p=13"], "So p is 13."),
                Step(["x_v=-\\frac{q}{2(-1)}=\\frac{q}{2}"], "Part b. Same idea for g. The x value is minus b over 2 eigh, with eigh equal to minus 1.", clear=True, focus="b"),
                Why("Two minus signs here: $a=-1$ and the formula has $-b$. Watch them carefully.", "Two minus signs here. Eigh is minus 1, and the formula has minus b. Watch them.", kind="trap"),
                Step(["y_v=-\\frac{q^2}{4}+\\frac{q^2}{2}-5", "=\\frac{q^2}{4}-5"], "Now the y value. Substitute q over 2 into g, and simplify."),
                Step(["\\frac{q^2}{4}-5=3\\left(\\frac{q}{2}\\right)-1", "q^2-6q-16=0"], "On the line, so substitute. Multiply by 4, and bring all to one side."),
                Step(["(q-8)(q+2)=0", "q=8\\ \\ \\mathrm{or}\\ \\ q=-2"], "Factorise, and solve."),
                Why("The question said $q>0$. Reject $q=-2$ and say why. That is a mark.", "The question said q is positive. Reject minus 2, and say why. That is a mark.", kind="trap"),
                Ans("b", ["q=8"], "So q is 8."),
                Step(["V_f=(2,\\ 5),\\quad V_g=(4,\\ 11)"], "Part c. The vertices. For g, x is 4, and y is 16 over 4, minus 5, which is 11.", clear=True, focus="c"),
                Step(["d=\\sqrt{(4-2)^2+(11-5)^2}=\\sqrt{40}"], "The distance formula. Differences are 2 and 6."),
                Ans("c", ["d=2\\sqrt{10}"], "Root 40 is 2 root 10. That is the exact distance."),
            ],
            rule="Vertex x is -b over 2a. Find y by substitution. A point on a line satisfies its equation.",
            say_rule="Pattern rule. Vertex x is minus b over 2 eigh. A point on a line satisfies its equation. And check the conditions, like q positive."),

        # ---------------------------------------------------------------- Q6
        Question(num=6, kind="Quadratic model, Section B", calc=True,
            q_lines=["A ball is thrown from a platform. Its height in metres after $t$ seconds is $h(t)=at^2+bt+c$. The height is $2$ at $t=0$, $9$ at $t=1$ and $6$ at $t=2$.",
                     ("a", "Find $a$, $b$ and $c$.", 4),
                     ("b", "Find the greatest height, and when it happens.", 3),
                     ("c", "A bird flies at height $3t+1$. Find when the ball and bird are level.", 3),
                     ("d", "For how long is the ball above $7$ metres?", 3)],
            say_q="A ball is thrown from a platform. Its height in metres after t seconds is h of t equals eigh t squared plus b t plus c. "
                  "The height is 2 at t equals 0, 9 at t equals 1, and 6 at t equals 2. "
                  "Part a. Find eigh, b and c. Part b. Find the greatest height, and when it happens. "
                  "Part c. A bird flies at height 3 t plus 1. Find when the ball and bird are level. "
                  "Part d. For how long is the ball above 7 metres?",
            plan="Each fact gives an equation. Then use the calculator for the solving, and the graph to see it.",
            say_plan="Each fact gives one equation. Then the calculator does the solving, and the graph helps us see it.",
            diagram=D6,
            beats=[
                Step(["h(0)=c=2"], "Part a. At t equals 0 only c survives. So c is 2.", focus="a"),
                Step(["h(1)=a+b+2=9\\ \\Rightarrow\\ a+b=7", "h(2)=4a+2b+2=6\\ \\Rightarrow\\ 2a+b=2"], "Now the other two facts. Substitute, and simplify each one."),
                Why("Open the simultaneous equation solver, 2 unknowns. Row one: 1, 1, 7. Row two: 2, 1, 2.", "On the calculator, open the simultaneous equation solver with 2 unknowns. Enter 1, 1, 7, then 2, 1, 2.", kind="gdc"),
                Ans("a", ["a=-5,\\ \\ b=12,\\ \\ c=2"], "So eigh is minus 5, b is 12, and c is 2."),
                Diag("Here is the path of the ball.", n=1, focus="b"),
                Step(["t=-\\frac{b}{2a}=-\\frac{12}{2(-5)}=1.2"], "Part b. The greatest height is at the vertex. The time is minus b over 2 eigh.", clear=True),
                Step(["h(1.2)=-5(1.44)+14.4+2=9.2"], "Substitute 1.2 into the height formula."),
                Why("Or use the graph. Press menu, then Analyze Graph, then Maximum. The calculator gives $(1.2, 9.2)$.", "Or graph it. Press menu, Analyze Graph, then Maximum. You get 1.2 and 9.2.", kind="gdc"),
                Ans("b", ["\\mathrm{greatest\\ height}=9.2\\ \\mathrm{m}", "\\mathrm{at}\\ t=1.2\\ \\mathrm{s}"], "The greatest height is 9.2 metres, at 1.2 seconds."),
                Step(["-5t^2+12t+2=3t+1", "5t^2-9t-1=0"], "Part c. Level means equal heights. Set the two equal, and rearrange.", clear=True, focus="c"),
                Why("Open the polynomial solver, degree 2. Enter 5, minus 9, minus 1. The roots are $-0.105$ and $1.90$.", "Use the polynomial solver, degree 2. Enter 5, minus 9, minus 1. The roots are minus 0.105 and 1.90.", kind="gdc"),
                Why("Time cannot be negative, so reject $t=-0.105$. The throw starts at $t=0$.", "Time cannot be negative. Reject minus 0.105.", kind="trap"),
                Ans("c", ["t=1.90\\ \\mathrm{s}\\ \\ (3\\ \\mathrm{s.f.})"], "They are level at 1.90 seconds."),
                Step(["-5t^2+12t+2=7", "5t^2-12t+5=0"], "Part d. Above 7 metres. First find when the height equals 7. Rearrange to zero.", clear=True, focus="d"),
                Diag("The pink points are where the ball crosses 7 metres.", n=3),
                Step(["t=0.537\\ \\ \\mathrm{or}\\ \\ t=1.86"], "The polynomial solver gives two times."),
                Step(["1.8633-0.5367=1.33"], "Above 7 metres is between the two times. So subtract."),
                Why("Use the unrounded values from the calculator in the subtraction. Rounding first can change the third digit.", "Use the full calculator values when you subtract. Rounding first can change the last digit.", kind="trap"),
                Ans("d", ["1.33\\ \\mathrm{seconds}"], "The ball is above 7 metres for 1.33 seconds."),
            ],
            rule="Each fact gives an equation. Equal heights: set equal. 'Above' a value: solve equal, then take between the roots. Reject negative time.",
            say_rule="Pattern rule. Each fact gives an equation. Level means set equal. Above a value means between the two roots. And reject negative time."),
    ],
    outro=Outro(
        recap=[("Perpendicular bisector: midpoint, flip, negate", "Lines. Midpoint, flip and negate."),
               ("Forms of a quadratic and range", "Quadratic forms. Axis is halfway between the roots. Check the ends of a domain."),
               ("Discriminant with an unknown", "The discriminant, with an unknown k."),
               ("Line meets parabola: set equal, delta", "A line meeting a parabola. Set equal, then use delta."),
               ("Vertex on a line", "Vertex on a line. Minus b over 2 eigh, then substitute."),
               ("Quadratic model: equations, then solver", "A quadratic model. Equations, then the calculator.")],
        say_recap="Here is the recap of all six types.",
        stuck=[("What form do I have, and what form do I need?", "What form do I have, and what form do I need?"),
               ("Is this about roots? Then think delta, sum or product.", "Is this about roots? If so, think delta, sum or product."),
               ("Have I used every fact, and checked the conditions?", "Have I used every fact, and checked conditions like positive or in the domain?")],
        say_stuck="When you are stuck, ask yourself three questions.",
        say_final="Now go do the past papers."),
)
