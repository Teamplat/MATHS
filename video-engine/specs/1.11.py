from engine.api import *

VIDEO = Video(
    id="1.11", title="Systems of Linear Equations", chip="1.11 Linear systems",
    hook=Hook("Systems of linear equations", "Three equations, three unknowns: one answer, none, or infinitely many",
              "Linear systems. In the exam you get three equations with three unknowns, and a parameter hiding inside. "
              "The question is always how many solutions there are. By the end, it will feel easy."),
    plan=Plan("What we'll cover", "Five questions, in four groups.", [
        ("Solve with the calculator", "First, a word problem solved with the calculator."),
        ("Infinitely many: a line", "Second, a system with infinitely many solutions, and the line it makes."),
        ("Find the parameter", "Third, finding the parameter for none, one or infinitely many."),
        ("Fit a curve through points", "Fourth, fitting a quadratic through three points."),
        ("Planes and a parameter k", "And last, a long no calculator question on three planes."),
    ]),
    core=[
        Core("How many solutions?", "Big idea one. Three equations are three planes.", [
            ("Determinant $\\neq 0$: exactly one solution", "If the determinant is not zero, there is exactly one solution. The planes meet at one point."),
            ("Determinant $=0$: none or infinitely many", "If the determinant is zero, there is no unique solution. Then you must check which of the other two it is."),
            ("Consistent: a line. Inconsistent: no solution", "Consistent means a line of solutions. Inconsistent means no solution at all."),
        ]),
        Core("The elimination trick", "Big idea two. Combine the equations to see the pattern.", [
            ("M:\\mathrm{row\\ 1}+\\mathrm{row\\ 2}=\\mathrm{row\\ 3}", "If adding two equations gives the third left side, look at the right side."),
            ("Same right side: infinitely many. Different: none", "If the right sides agree, infinitely many solutions. If they differ, no solutions."),
            ("Infinite: set $z=t$ and solve for $x$ and $y$", "For infinitely many, call one variable t, and write the others using t."),
        ]),
    ],
    questions=[
        # ---------------------------------------------------------------- Q1
        Question(num=1, kind="Solve a system with the GDC", calc=True,
            q_lines=["At a market, $a$, $p$ and $m$ are the prices in dollars of an apple, a pear and a mango.",
                     "Box A has 2 apples, 1 pear and 1 mango, and costs $12$. Box B has 1 apple, 2 pears and 3 mangoes, and costs $23$. Box C has 3 apples, 1 pear and 2 mangoes, and costs $19$.",
                     ("a", "Write down a system of three equations for $a$, $p$ and $m$.", 2),
                     ("b", "Find the price of each fruit.", 2),
                     ("c", "Find the cost of one apple, one pear and one mango.", 1)],
            say_q="At a market, a, p and m are the prices in dollars of an apple, a pear and a mango. Box A has 2 apples, 1 pear and 1 mango, and costs 12 dollars. "
                  "Box B has 1 apple, 2 pears and 3 mangoes, and costs 23 dollars. Box C has 3 apples, 1 pear and 2 mangoes, and costs 19 dollars. "
                  "Part a. Write down a system of three equations. Part b. Find the price of each fruit. Part c. Find the cost of one of each.",
            plan="Turn each box into one equation, then let the calculator solve it.",
            say_plan="Each box gives one equation. Then the calculator does the hard work.",
            beats=[
                Step(["Box A: [[c|2]]a+[[c|1]]p+[[c|1]]m=12"], "Box A has 2 apples, 1 pear and 1 mango. That is the first equation.", focus="a"),
                Step(["Box B: [[c|1]]a+[[c|2]]p+[[c|3]]m=23", "Box C: [[c|3]]a+[[c|1]]p+[[c|2]]m=19"], "Do the same for boxes B and C. Line up the letters in the same order each time."),
                Why("Keep the order a, p, m in every equation. A mixed order gives a wrong matrix.", "Keep the same order of letters in every equation.", kind="trap"),
                Ans("a", ["2a+p+m=12", "a+2p+3m=23", "3a+p+2m=19"], "That is the system."),
                Why("Menu, Equation, Simultaneous. Choose 3 unknowns. Type 2, 1, 1, 12, then 1, 2, 3, 23, then 3, 1, 2, 19. Press solve.",
                    "On the calculator, open the simultaneous equation solver with 3 unknowns. Type each row of coefficients, then the number on the right. Press solve.", kind="gdc", focus="b"),
                Step(["a=2,\\quad p=3,\\quad m=5"], "The calculator gives a equals 2, p equals 3 and m equals 5."),
                Why("Check in one equation: $2(2)+3+5=12$. It takes five seconds.", "Always check in one equation. It takes five seconds.", kind="tip"),
                Ans("b", ["\\mathrm{apple}=\\$2,\\ \\mathrm{pear}=\\$3,\\ \\mathrm{mango}=\\$5"], "An apple costs 2 dollars, a pear 3 dollars, and a mango 5 dollars."),
                Ans("c", ["2+3+5=\\$10"], "One of each costs 10 dollars.", focus="c"),
            ],
            rule="Words to equations, same letter order, then the simultaneous solver.",
            say_rule="Pattern rule. Turn words into equations, keep the same order, and use the simultaneous solver."),

        # ---------------------------------------------------------------- Q2
        Question(num=2, kind="Infinitely many solutions: a line", calc=False,
            q_lines=["Consider the system: $x-y+2z=3$, $2x+y-z=3$, $3x+z=6$.",
                     ("a", "Show that the system does not have a unique solution.", 2),
                     ("b", "Find the general solution, in terms of a parameter $t$.", 3),
                     ("c", "Write the solution in Cartesian form, and describe it geometrically.", 2)],
            say_q="Consider the system. x minus y plus 2 z equals 3. 2 x plus y minus z equals 3. 3 x plus z equals 6. "
                  "Part a. Show that the system does not have a unique solution. Part b. Find the general solution, in terms of a parameter t. "
                  "Part c. Write the solution in Cartesian form, and describe it geometrically.",
            plan="Add two equations and compare with the third. Then set x equals t.",
            say_plan="Add the first two equations and compare with the third. If they agree, set a variable to t.",
            beats=[
                Step(["[[c|x-y+2z=3]]", "[[c|2x+y-z=3]]", "[[:s|3x+0y+z=6]]"], "Add the first two equations. The y terms cancel.", focus="a", hl=["s"]),
                Step(["\\mathrm{row\\ 1}+\\mathrm{row\\ 2}:\\ 3x+z=6"], "That gives 3 x plus z equals 6. This is exactly the third equation."),
                Why("The third equation adds nothing new. The right sides match, so it is consistent.", "The third equation is a copy. The right sides match, so the system is consistent.", kind="why"),
                Ans("a", ["\\mathrm{row\\ 3}=\\mathrm{row\\ 1}+\\mathrm{row\\ 2}", "\\Rightarrow\\ \\mathrm{no\\ unique\\ solution}"], "So there is no unique solution. There are infinitely many."),
                Step(["x=[[c|t]]"], "Part b. We have two real equations and three unknowns. So let x equal t.", clear=True, focus="b"),
                Step(["z=6-3[[c|t]]"], "From 3 x plus z equals 6, z is 6 minus 3 t."),
                Step(["y=x+2z-3", "=[[c|t]]+2(6-3t)-3=9-5t"], "From the first equation, y equals x plus 2 z minus 3. Substitute, and simplify."),
                Why("You can choose any variable as the parameter. Your answer looks different but is still correct.", "You can pick any variable as the parameter. Different looking answers can all be correct.", kind="tip"),
                Ans("b", ["x=t,\\ \\ y=9-5t,\\ \\ z=6-3t"], "The general solution is x equals t, y equals 9 minus 5 t, z equals 6 minus 3 t."),
                Step(["t=x", "t=\\frac{y-9}{-5}", "t=\\frac{z-6}{-3}"], "Part c. Make t the subject in each of the three.", clear=True, focus="c"),
                Ans("c", ["x=\\frac{y-9}{-5}=\\frac{z-6}{-3}", "\\mathrm{The\\ planes\\ meet\\ in\\ a\\ line}"], "Set them equal. Geometrically, the three planes meet in a line."),
            ],
            rule="Add or subtract equations. If a row repeats, set a variable to t and solve for the rest.",
            say_rule="Pattern rule. Add equations, and if a row repeats, set one variable to t and solve for the others."),

        # ---------------------------------------------------------------- Q3
        Question(num=3, kind="Find the parameter: none, one or infinitely many", calc=False,
            q_lines=["Consider the system, where $a, b \\in \\mathbb{R}$: $x+y+2z=3$, $2x-y+z=0$, $3x+az=b$.",
                     ("a", "Find the value of $a$ for which the system does not have a unique solution.", 3),
                     ("b", "For this value of $a$, find the value of $b$ for which there are infinitely many solutions, and describe all other values of $b$.", 3)],
            say_q="Consider the system, where a and b are real numbers. x plus y plus 2 z equals 3. 2 x minus y plus z equals 0. 3 x plus a z equals b. "
                  "Part a. Find the value of a for which the system does not have a unique solution. "
                  "Part b. For this value of a, find the value of b for which there are infinitely many solutions, and describe the situation for all other values of b.",
            plan="No unique solution means the determinant is zero. Then compare right sides.",
            say_plan="No unique solution means the determinant is zero. Then we compare the right sides.",
            beats=[
                Step(["\\det=@mat{1,1,2;2,-1,1;3,0,a}"], "Part a. No unique solution means the determinant of the coefficients is zero.", focus="a"),
                Step(["=1(-a-0)-1(2a-3)+2(0+3)"], "Expand along the top row. Be careful with the minus signs."),
                Why("The middle term has a minus sign in front. Forgetting it is the most common slip.", "The middle term carries a minus sign. That is the common slip.", kind="trap"),
                Step(["=-3a+9", "-3a+9=[[g|0]]"], "Simplify to 9 minus 3 a, and set it equal to zero."),
                Ans("a", ["a=3"], "So a equals 3."),
                Step(["x+y+2z=3", "2x-y+z=0", "[[:s|3x+0y+3z=3]]"], "Part b. Now a is 3. Add the first two equations.", clear=True, focus="b", hl=["s"]),
                Step(["\\mathrm{row\\ 1}+\\mathrm{row\\ 2}:\\ 3x+3z=[[c|3]]"], "The left side is exactly the third equation. The right side is 3."),
                Why("Third equation is 3x+3z=b. If b is 3 the rows agree. If b is not 3, they clash.", "The third equation is 3 x plus 3 z equals b. If b is 3, the rows agree. Otherwise they clash.", kind="why"),
                Ans("b", ["b=3:\\ \\mathrm{infinitely\\ many\\ solutions}", "b\\neq3:\\ \\mathrm{no\\ solutions}"], "If b is 3, infinitely many solutions. If b is not 3, there is no solution."),
                Note("Geometrically, when b is not 3 each pair of planes meets in a line, and the three lines are parallel. That is a triangular prism."),
            ],
            rule="Determinant zero first. Then add equations: same right side is infinite, different is none.",
            say_rule="Pattern rule. Set the determinant to zero. Then compare right sides: the same means infinite, different means none."),

        # ---------------------------------------------------------------- Q4
        Question(num=4, kind="Fit a quadratic through three points", calc=True,
            q_lines=["The graph of $y=px^2+qx+r$ passes through the points $(1,4)$, $(2,5)$ and $(3,10)$.",
                     ("a", "Find the value of $p$, of $q$ and of $r$.", 4),
                     ("b", "Find the coordinates of the minimum point of the graph.", 2)],
            say_q="The graph of y equals p x squared plus q x plus r passes through the points 1, 4, and 2, 5, and 3, 10. "
                  "Part a. Find the value of p, of q and of r. Part b. Find the coordinates of the minimum point of the graph.",
            plan="Each point gives one equation in p, q, r. Solve, then use x equals minus q over 2 p.",
            say_plan="Each point gives an equation. Solve with the calculator, then find the vertex.",
            beats=[
                Step(["([[c|1]],[[y|4]]):\\ p([[c|1]])^2+q([[c|1]])+r=[[y|4]]"], "Put the first point into the curve. x is 1, y is 4.", focus="a"),
                Step(["([[c|2]],[[y|5]]):\\ 4p+2q+r=[[y|5]]", "([[c|3]],[[y|10]]):\\ 9p+3q+r=[[y|10]]"], "Do the same with the other two points. Square the x value, and keep r with coefficient 1."),
                Why("Substitute x into $px^2$ as $p\\times x^2$. For $x=3$ that is $9p$, not $3p$.", "Square the x value. For x equals 3, that is 9 p, not 3 p.", kind="trap"),
                Step(["p+q+r=4", "4p+2q+r=5", "9p+3q+r=10"], "Tidy up. This is our system."),
                Why("Simultaneous solver, 3 unknowns. Rows: 1, 1, 1, 4. Then 4, 2, 1, 5. Then 9, 3, 1, 10.", "Open the simultaneous solver with 3 unknowns. Type the three rows, and press solve.", kind="gdc"),
                Ans("a", ["p=2,\\quad q=-5,\\quad r=7"], "p is 2, q is minus 5, and r is 7."),
                Step(["y=2x^2-5x+7"], "Part b. Write the curve with our values. It opens upwards, since p is positive.", clear=True, focus="b"),
                Step(["x=-\\frac{q}{2p}=-\\frac{-5}{4}=\\frac{5}{4}"], "The minimum is at x equals minus q over 2 p. That is five quarters."),
                Step(["y=2\\left(\\frac{5}{4}\\right)^2-5\\left(\\frac{5}{4}\\right)+7=\\frac{31}{8}"], "Substitute back to find y. We get thirty one over eight."),
                Why("Or press the graph key, then Minimum, on the calculator. Both ways give 1.25 and 3.875.", "You can also use the calculator graph and find the minimum. Both give the same answer.", kind="gdc"),
                Ans("b", ["\\left(\\frac{5}{4},\\ \\frac{31}{8}\\right)"], "The minimum point is five quarters, thirty one over eight."),
            ],
            rule="Each point is one equation. Substitute, solve the system, then use the result.",
            say_rule="Pattern rule. Each point gives one equation. Substitute, solve the system, then use the result."),

        # ---------------------------------------------------------------- Q5
        Question(num=5, kind="Three planes and a parameter", calc=False,
            q_lines=["Three planes have equations", "$\\Pi_1: x+2y-z=3$   $\\Pi_2: 2x-y+z=3$", "$\\Pi_3: 3x+y+kz=6$,  where $k\\in\\mathbb{R}$",
                     ("a", "Show that the three planes meet at a single point if and only if $k\\neq0$.", 3),
                     ("b", "For $k\\neq0$, find the coordinates of the point.", 3),
                     ("c", "For $k=0$, find the vector equation of the line of intersection.", 3)],
            say_q="Three planes have equations. Pi 1: x plus 2 y minus z equals 3. Pi 2: 2 x minus y plus z equals 3. Pi 3: 3 x plus y plus k z equals 6, where k is a real number. "
                  "Part a. Show that the three planes meet at a single point if and only if k is not zero. "
                  "Part b. For k not zero, find the coordinates of the point. Part c. For k equals zero, find the vector equation of the line of intersection.",
            plan="Determinant for part a. Then add the first two planes to cut down the unknowns.",
            say_plan="A single point means the determinant is not zero. Then add the first two planes to cut down the unknowns.",
            beats=[
                Step(["\\det=@mat{1,2,-1;2,-1,1;3,1,k}"], "Part a. A single point means the determinant is not zero. Write the coefficient matrix.", focus="a"),
                Step(["=1(-k-1)-2(2k-3)+(-1)(2+3)"], "Expand along the top row, with signs plus, minus, plus."),
                Step(["=-k-1-4k+6-5=[[c|-5k]]"], "Simplify. Everything except k cancels."),
                Ans("a", ["\\det=-5k\\neq0\\ \\Leftrightarrow\\ k\\neq0"], "The determinant is minus 5 k. It is not zero exactly when k is not zero. So a single point."),
                Step(["\\Pi_1+\\Pi_2:\\quad [[c|3x+y]]=6"], "Part b. Add the first two planes. The z terms cancel.", clear=True, focus="b"),
                Step(["\\Pi_3:\\quad [[c|3x+y]]+kz=6"], "Now look at plane 3. The same 3 x plus y appears."),
                Step(["kz=0", "z=0\\quad(k\\neq0)"], "Subtract. Then k z is zero, and since k is not zero, z is zero."),
                Why("You can only divide by k because part a says it is not zero.", "We can only divide by k because k is not zero.", kind="trap"),
                Step(["x+2y=3", "3x+y=6"], "Put z equal to zero in plane 1, and keep 3 x plus y equals 6."),
                Step(["x=\\frac{9}{5},\\quad y=\\frac{3}{5}"], "Solve. Multiply the second by 2, subtract the first, and you get 5 x equals 9."),
                Ans("b", ["\\left(\\frac{9}{5},\\ \\frac{3}{5},\\ 0\\right)"], "The point is nine fifths, three fifths, zero. It does not depend on k."),
                Step(["3x+y=6\\ \\Rightarrow\\ y=6-3x", "x=[[c|t]]"], "Part c. With k zero, plane 3 is the same as the sum of planes 1 and 2. Let x equal t.", clear=True, focus="c"),
                Step(["z=x+2y-3=t+12-6t-3=9-5t"], "From plane 1, z equals x plus 2 y minus 3. Substitute and simplify."),
                Ans("c", ["\\mathbf{r}=@col{0,6,9}+t@col{1,-3,-5}"], "The line is r equals the vector 0, 6, 9, plus t times the vector 1, minus 3, minus 5."),
            ],
            rule="Determinant first. Then add planes to eliminate. If a row repeats, use a parameter.",
            say_rule="Pattern rule. Use the determinant, then add planes to eliminate. If a row repeats, use a parameter."),
    ],
    outro=Outro(
        recap=[("Determinant not zero: one solution", "If the determinant is not zero, there is one solution."),
               ("Determinant zero: compare right sides", "If the determinant is zero, add equations and compare the right sides."),
               ("Infinite: use a parameter t", "For infinitely many, set a variable to t."),
               ("Points on a curve: one equation each", "For points on a curve, each point gives an equation."),
               ("Always use the solver on Paper 2", "On Paper 2, always use the simultaneous solver.")],
        say_recap="Quick recap.",
        stuck=[("Is there a parameter? Try the determinant.", "Is there a parameter? Try the determinant first."),
               ("Can I add two equations?", "Can you add two equations to match the third?"),
               ("Calculator paper? Use the solver.", "On a calculator paper, use the solver.")],
        say_stuck="If you get stuck, ask yourself these.", say_final="Now go do the past papers."),
)
