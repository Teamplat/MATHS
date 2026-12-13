from engine.api import *

D2 = Diagram(xlim=(-2, 12), ylim=(-2, 18), xticks=[0, 4, 8], yticks=[0, 5, 10, 15], xlabel="x", ylabel="y",
             layers=[Poly([(0, 0), (8, 0), (0, 15)], color="c"),
                     Label(4.5, 8, "$17$", color="y"), Label(4, -1.2, "$x$", color="g"), Label(-1.2, 7.5, "$y$", color="p")])

VIDEO = Video(
    id="5.6", title="Related Rates of Change", chip="5.6 Related rates",
    hook=Hook("Related rates", "Chain rule, connected variables and rates over time",
              "Related rates. This is a classic calculus question. Two things change together, and you are told how fast one changes. "
              "You find how fast the other one changes. It appears nearly every year, worth four to seven marks, and the method never changes."),
    plan=Plan("What we'll cover", "Six questions, in four groups.", [
        ("Volume and surface area", "First, a cube, where one rate feeds another."),
        ("Pythagoras and a sliding ladder", "Second, a right angled triangle with moving sides."),
        ("Filling a cone", "Third, similar triangles, then the chain rule."),
        ("Angles of elevation", "Fourth, rates that involve an angle."),
        ("Two moving objects", "Fifth, distance between two moving points."),
        ("A hinged triangle", "And last, a long calculator question with trigonometry."),
    ]),
    core=[
        Core("The chain rule is the whole topic", "Big idea one.", [
            ("M:\\frac{dy}{dt}=\\frac{dy}{dx}\\times\\frac{dx}{dt}", "A rate over time is a rate between the variables, times another rate over time."),
            ("Rates are derivatives with respect to time $t$", "Every rate is a derivative with respect to time."),
            ("Decreasing means a negative rate", "If something is shrinking, its rate is negative."),
        ]),
        Core("The method", "Big idea two. Always the same five steps.", [
            ("1. Write an equation linking the variables", "One, write an equation that links the variables."),
            ("2. Differentiate both sides with respect to $t$", "Two, differentiate both sides with respect to time."),
            ("3. Substitute the values at that instant", "Three, only now put in the numbers for that moment."),
            ("4. Solve for the unknown rate", "Four, solve for the rate you want."),
        ]),
    ],
    questions=[
        # ---------------------------------------------------------- Q1
        Question(num=1, kind="Cube: volume and surface area", calc=False,
            q_lines=["The edge of a cube is $x$ cm. The volume $V$ increases at $6$ cm$^3$ per second.",
                     ("a", "Find the rate of change of $x$ when $x=2$.", 3),
                     ("b", "Find the rate of change of the surface area $S=6x^2$ at that instant.", 3)],
            say_q="The edge of a cube is x centimetres. The volume V increases at 6 cubic centimetres per second. "
                  "Part a. Find the rate of change of x when x equals 2. "
                  "Part b. Find the rate of change of the surface area S, equal to 6 x squared, at that instant.",
            plan="Link V to x, differentiate, then chain rule again for S.",
            say_plan="Link the volume to x. Use the chain rule to get the rate of x. Then use it again for the surface area.",
            beats=[
                Step(["V=x^3", "\\frac{dV}{dx}=3x^2"], "Part a. The volume of a cube is x cubed. Differentiate with respect to x.", focus="a"),
                Step(["\\frac{dV}{dt}=\\frac{dV}{dx}\\times\\frac{dx}{dt}", "6=3(2)^2\\times\\frac{dx}{dt}"],
                     "Chain rule. The given rate is 6, and x is 2.", clear=True),
                Why("Substitute x only after differentiating. Never put numbers in first.", "Put the numbers in after you differentiate, never before.", kind="trap"),
                Ans("a", ["\\frac{dx}{dt}=\\frac{1}{2}\\ \\mathrm{cm\\ s^{-1}}"], "So x grows at one half centimetre per second."),
                Step(["\\frac{dS}{dx}=12x"], "Part b. Differentiate the surface area.", clear=True, focus="b"),
                Step(["\\frac{dS}{dt}=\\frac{dS}{dx}\\times\\frac{dx}{dt}", "=12(2)\\times\\frac{1}{2}"],
                     "Chain rule again, using the rate from part a."),
                Why("Reuse part a. The word hence is hiding here.", "Use your answer from part a. It saves time.", kind="tip"),
                Ans("b", ["\\frac{dS}{dt}=12\\ \\mathrm{cm^2\\ s^{-1}}"], "The surface area grows at 12 square centimetres per second."),
            ],
            rule="Link the variables, differentiate, chain rule, then substitute.",
            say_rule="Pattern rule. Link the variables, differentiate, use the chain rule, and substitute last."),

        # ---------------------------------------------------------- Q2
        Question(num=2, kind="Sliding ladder with Pythagoras", calc=False,
            q_lines=["A ladder of length $17$ m leans against a vertical wall. The foot is $x$ m from the wall and the top is $y$ m up the wall. The foot slides away from the wall at $3$ m s$^{-1}$.",
                     ("a", "When $x=8$, find the rate of change of $y$.", 4),
                     ("b", "Find the rate of change of the area of the triangle at that instant.", 3)],
            say_q="A ladder of length 17 metres leans against a vertical wall. The foot is x metres from the wall and the top is y metres up the wall. "
                  "The foot slides away from the wall at 3 metres per second. "
                  "Part a. When x equals 8, find the rate of change of y. "
                  "Part b. Find the rate of change of the area of the triangle at that instant.",
            plan="Pythagoras links x and y. Differentiate with respect to t.",
            say_plan="Pythagoras links x and y. Differentiate with respect to time. Then use the product rule for the area.",
            diagram=D2,
            beats=[
                Diag("Here is the triangle. The ladder is the long side.", n=4, focus="a"),
                Step(["x^2+y^2=17^2", "2x\\frac{dx}{dt}+2y\\frac{dy}{dt}=0"],
                     "Part a. Write Pythagoras, then differentiate both sides with respect to time."),
                Why("The ladder length is constant, so its derivative is zero.", "The ladder length never changes, so the right side differentiates to zero.", kind="why"),
                Step(["x=8\\ \\Rightarrow\\ y^2=289-64=225", "y=15"], "Find y at that instant.", clear=True),
                Step(["2(8)(3)+2(15)\\frac{dy}{dt}=0", "\\frac{dy}{dt}=-\\frac{48}{30}=-\\frac{8}{5}"],
                     "Substitute x, y and the rate of x. Then solve."),
                Why("Negative means the top slides down. Keep the sign.", "The answer is negative because the top is sliding down. Keep the sign.", kind="trap"),
                Ans("a", ["\\frac{dy}{dt}=-1.6\\ \\mathrm{m\\ s^{-1}}"], "The top moves down at 1.6 metres per second."),
                Step(["A=\\frac{1}{2}xy"], "Part b. Area of a right angled triangle.", clear=True, focus="b"),
                Step(["\\frac{dA}{dt}=\\frac{1}{2}\\left(\\frac{dx}{dt}\\,y+x\\,\\frac{dy}{dt}\\right)", "=\\frac{1}{2}\\left(3(15)+8(-1.6)\\right)"],
                     "Product rule, because x and y both change. Use the minus 1.6 from part a."),
                Ans("b", ["\\frac{dA}{dt}=16.1\\ \\mathrm{m^2\\ s^{-1}}"], "The area grows at 16.1 square metres per second."),
            ],
            rule="Constant length means the derivative is zero. Product of two changing things: product rule.",
            say_rule="Pattern rule. A fixed length differentiates to zero. Two changing quantities multiplied need the product rule."),

        # ---------------------------------------------------------- Q3
        Question(num=3, kind="Filling a cone", calc=True,
            q_lines=["Water pours into a container shaped like an inverted cone. The water has depth $h$ cm and surface radius $r=\\frac{2}{3}h$. Water enters at $5$ cm$^3$ per second.",
                     ("a", "Show that the volume is $V=\\frac{4\\pi}{27}h^3$.", 2),
                     ("b", "Find $\\frac{dh}{dt}$ when $h=6$.", 3),
                     ("c", "Find the rate of change of the surface area of the water at that instant.", 3)],
            say_q="Water pours into a container shaped like an inverted cone. The water has depth h centimetres and surface radius r equals 2 over 3 of h. "
                  "Water enters at 5 cubic centimetres per second. "
                  "Part a. Show that the volume is 4 pi over 27, times h cubed. "
                  "Part b. Find d h by d t when h equals 6. "
                  "Part c. Find the rate of change of the surface area of the water at that instant.",
            plan="Get V in terms of h alone, then differentiate with the chain rule.",
            say_plan="Two variables are not allowed. Write the volume using h only, then use the chain rule.",
            beats=[
                Step(["V=\\frac{1}{3}\\pi r^2h", "=\\frac{1}{3}\\pi\\left(\\frac{2h}{3}\\right)^2h"], "Part a. Cone volume, with r replaced by two h over 3.", focus="a"),
                Ans("a", ["V=\\frac{4\\pi}{27}h^3"], "Square the bracket and multiply. That gives 4 pi over 27, h cubed."),
                Step(["\\frac{dV}{dh}=\\frac{4\\pi}{9}h^2=16\\pi\\ \\ (h=6)"], "Part b. Differentiate, then put in h equals 6.", clear=True, focus="b"),
                Why("Replace r first. If V has both r and h you cannot differentiate with one chain rule.", "If the volume has r and h together, replace r first.", kind="trap"),
                Step(["\\frac{dh}{dt}=\\frac{dV}{dt}\\div\\frac{dV}{dh}", "=\\frac{5}{16\\pi}"], "Divide the given rate by dV by d h."),
                Ans("b", ["\\frac{dh}{dt}=0.0995\\ \\mathrm{cm\\ s^{-1}}"], "So the depth rises at 0.0995 centimetres per second."),
                Step(["A=\\pi r^2=\\frac{4\\pi}{9}h^2", "\\frac{dA}{dh}=\\frac{8\\pi}{9}h=\\frac{16\\pi}{3}"], "Part c. Surface is a circle. Write A using h, then differentiate.", clear=True, focus="c"),
                Step(["\\frac{dA}{dt}=\\frac{16\\pi}{3}\\times\\frac{5}{16\\pi}"], "Chain rule with the rate from part b."),
                Why("Keep pi exact. The pi cancels, and you get a clean answer.", "Keep the exact value. The pi cancels.", kind="tip"),
                Ans("c", ["\\frac{dA}{dt}=\\frac{5}{3}\\ \\mathrm{cm^2\\ s^{-1}}"], "The surface area grows at five thirds square centimetres per second."),
            ],
            rule="One variable in the formula, then dV by dt equals dV by dh times dh by dt.",
            say_rule="Pattern rule. Get one variable in the formula. Then d V by d t equals d V by d h, times d h by d t."),

        # ---------------------------------------------------------- Q4
        Question(num=4, kind="Rate of an angle", calc=True,
            q_lines=["A balloon rises vertically at $3$ m s$^{-1}$ from a point $80$ m from an observer. The angle of elevation is $\\theta$ and the height is $h$.",
                     ("a", "Show that $\\frac{d\\theta}{dt}=\\frac{80}{6400+h^2}\\times\\frac{dh}{dt}$.", 3),
                     ("b", "Find the rate of change of $\\theta$ when $h=60$.", 2)],
            say_q="A balloon rises vertically at 3 metres per second from a point 80 metres from an observer. The angle of elevation is theta and the height is h. "
                  "Part a. Show that d theta by d t equals 80 over 6400 plus h squared, times d h by d t. "
                  "Part b. Find the rate of change of theta when h equals 60.",
            plan="Write theta as arctan of h over 80. Differentiate, then the chain rule.",
            say_plan="Write the angle with tan, differentiate with the chain rule, then substitute.",
            beats=[
                Step(["\\tan\\theta=\\frac{h}{80}", "\\theta=\\arctan\\left(\\frac{h}{80}\\right)"], "Part a. Opposite over adjacent gives tan theta. So theta is arctan of h over 80.", focus="a"),
                Step(["\\frac{d\\theta}{dh}=\\frac{1}{1+\\frac{h^2}{6400}}\\times\\frac{1}{80}", "=\\frac{80}{6400+h^2}"],
                     "Differentiate arctan. Then multiply top and bottom by 6400."),
                Why("The derivative of arctan u is 1 over 1 plus u squared, times u dash. This is in the formula booklet.", "The derivative of arctan is in the formula booklet. Remember the u dash.", kind="tip"),
                Ans("a", ["\\frac{d\\theta}{dt}=\\frac{80}{6400+h^2}\\times\\frac{dh}{dt}"], "Multiply by d h by d t. That is the result."),
                Step(["\\frac{d\\theta}{dt}=\\frac{80}{6400+60^2}\\times3", "=\\frac{240}{10000}"], "Part b. Put in h equals 60 and the rate 3.", clear=True, focus="b"),
                Why("The angle is in radians, so the answer is in radians per second.", "The unit is radians per second. Keep your calculator in radian mode.", kind="gdc"),
                Ans("b", ["\\frac{d\\theta}{dt}=0.024\\ \\mathrm{rad\\ s^{-1}}"], "The angle grows at 0.024 radians per second."),
            ],
            rule="Angle in the question: use tan, sin or cos, then differentiate in radians.",
            say_rule="Pattern rule. An angle means a trig ratio. Differentiate it, and work in radians."),

        # ---------------------------------------------------------- Q5
        Question(num=5, kind="Distance between two moving objects", calc=True,
            q_lines=["Two cars approach a crossroads. Car A is $9$ km west of it, heading east at $45$ km h$^{-1}$. Car B is $12$ km north of it, heading south at $80$ km h$^{-1}$. After $t$ hours the distance between them is $D$ km.",
                     ("a", "Find $\\frac{dD}{dt}$ when $t=0$.", 4),
                     ("b", "Find the minimum value of $D$.", 3)],
            say_q="Two cars approach a crossroads. Car A is 9 kilometres west of it, heading east at 45 kilometres per hour. "
                  "Car B is 12 kilometres north of it, heading south at 80 kilometres per hour. After t hours the distance between them is D kilometres. "
                  "Part a. Find d D by d t when t equals 0. Part b. Find the minimum value of D.",
            plan="D squared equals x squared plus y squared. Differentiate. Approaching means negative rates.",
            say_plan="Use Pythagoras for the distance. Approaching the crossroads means negative rates.",
            beats=[
                Step(["D^2=x^2+y^2", "2D\\frac{dD}{dt}=2x\\frac{dx}{dt}+2y\\frac{dy}{dt}"], "Part a. Pythagoras, then differentiate with respect to time.", focus="a"),
                Step(["x=9,\\ y=12\\ \\Rightarrow\\ D=15", "\\frac{dx}{dt}=-45,\\ \\frac{dy}{dt}=-80"], "Find D at the start. Both distances are shrinking, so both rates are negative.", clear=True),
                Why("Car A heads east but it is west of the crossroads, so its distance to it falls. The sign comes from the distance.", "The rate is about the distance to the crossroads. Both distances shrink, so both rates are negative.", kind="trap"),
                Step(["2(15)\\frac{dD}{dt}=2(9)(-45)+2(12)(-80)", "\\frac{dD}{dt}=\\frac{-810-1920}{30}"], "Substitute and solve."),
                Ans("a", ["\\frac{dD}{dt}=-91\\ \\mathrm{km\\ h^{-1}}"], "The cars close at 91 kilometres per hour."),
                Step(["D^2=(9-45t)^2+(12-80t)^2"], "Part b. Write D squared at time t.", clear=True, focus="b"),
                Why("Minimise D squared instead of D. Same minimum, easier to type.", "Minimise D squared. It has the same minimum and is easier.", kind="tip"),
                Why("Menu, Analyze Graph, Minimum. Enter y equals the square root of the bracket sum. Minimum at t equals 0.162.", "On the calculator, graph D, then Analyze Graph, Minimum. It is at t equals 0.162.", kind="gdc"),
                Ans("b", ["D_{\\min}=1.96\\ \\mathrm{km}"], "The minimum distance is 1.96 kilometres."),
            ],
            rule="Two moving points: Pythagoras, differentiate, rates negative when approaching.",
            say_rule="Pattern rule. Two moving points means Pythagoras. Approaching means negative rates."),

        # ---------------------------------------------------------- Q6
        Question(num=6, kind="Hinged triangle with trigonometry", calc=True,
            q_lines=["A triangle has two sides of $10$ cm and $16$ cm with an angle $\\theta$ between them. The angle increases at $0.05$ rad s$^{-1}$. The third side is $x$ cm.",
                     ("a", "Find the acute $\\theta$ when the area is $40$ cm$^2$.", 2),
                     ("b", "Find the rate of change of the area then.", 3),
                     ("c", "Find $\\frac{dx}{dt}$ then.", 4),
                     ("d", "If $\\theta$ were obtuse, is the area increasing?", 1)],
            say_q="A triangle has two sides of 10 centimetres and 16 centimetres, with an angle theta between them. The angle increases at 0.05 radians per second. The third side is x centimetres. "
                  "Part a. Find the acute theta when the area is 40 square centimetres. "
                  "Part b. Find the rate of change of the area then. "
                  "Part c. Find d x by d t then. "
                  "Part d. If theta were obtuse, is the area increasing?",
            plan="Area formula and cosine rule. Differentiate each with respect to time.",
            say_plan="Two formulas. The area, and the cosine rule for the third side. Differentiate both.",
            beats=[
                Step(["A=\\frac{1}{2}(10)(16)\\sin\\theta=80\\sin\\theta", "80\\sin\\theta=40\\ \\Rightarrow\\ \\sin\\theta=\\frac{1}{2}"], "Part a. Area is half a b sine C. Set it to 40.", focus="a"),
                Ans("a", ["\\theta=\\frac{\\pi}{6}"], "The acute angle is pi over 6."),
                Step(["\\frac{dA}{dt}=80\\cos\\theta\\times\\frac{d\\theta}{dt}", "=80\\cos\\frac{\\pi}{6}\\times0.05"], "Part b. Differentiate the area. Sine becomes cosine, times the angle rate.", clear=True, focus="b"),
                Why("Differentiate in radians. Check the calculator mode before you evaluate.", "Radians, not degrees. Check your mode.", kind="gdc"),
                Ans("b", ["\\frac{dA}{dt}=2\\sqrt{3}=3.46\\ \\mathrm{cm^2\\ s^{-1}}"], "The area grows at 3.46 square centimetres per second."),
                Step(["x^2=10^2+16^2-2(10)(16)\\cos\\theta", "x^2=356-320\\cos\\theta"], "Part c. Cosine rule for the third side.", clear=True, focus="c"),
                Step(["2x\\frac{dx}{dt}=320\\sin\\theta\\times\\frac{d\\theta}{dt}"], "Differentiate with respect to time. The minus and the minus sine make a plus."),
                Step(["x^2=356-320\\cos\\frac{\\pi}{6}\\ \\Rightarrow\\ x=8.88"], "Find x at that moment."),
                Step(["2(8.88)\\frac{dx}{dt}=320\\left(\\frac{1}{2}\\right)(0.05)", "\\frac{dx}{dt}=\\frac{8}{17.76}"], "Substitute and solve."),
                Why("Do not forget to find x first. It sits in front of dx by dt.", "You must find x first. It multiplies d x by d t.", kind="trap"),
                Ans("c", ["\\frac{dx}{dt}=0.450\\ \\mathrm{cm\\ s^{-1}}"], "The third side grows at 0.450 centimetres per second."),
                Step(["\\theta=\\frac{5\\pi}{6}\\ \\Rightarrow\\ \\cos\\theta<0"], "Part d. The obtuse angle is 5 pi over 6. Cosine is negative there.", clear=True, focus="d"),
                Ans("d", ["\\frac{dA}{dt}=80\\cos\\theta\\times0.05<0", "\\mathrm{The\\ area\\ is\\ decreasing}"], "So the rate of the area is negative. The area is decreasing."),
            ],
            rule="List every formula linking the variables. Differentiate the ones you need.",
            say_rule="Pattern rule. Find every formula that links the variables. Differentiate the ones you need, and check the sign."),
    ],
    outro=Outro(
        recap=[("Chain rule: $\\frac{dy}{dt}=\\frac{dy}{dx}\\times\\frac{dx}{dt}$", "Use the chain rule."),
               ("Write one equation, differentiate, then substitute", "Write one equation, differentiate, substitute last."),
               ("Shrinking means a negative rate", "Shrinking means negative."),
               ("Angles in radians", "Angles in radians.")],
        say_recap="Quick recap.",
        stuck=[("What changes, and what is given?", "Name what changes and what is given."),
               ("Which formula links them?", "Which formula links the variables?"),
               ("Have I got one variable per rate?", "Replace extra variables before you differentiate.")],
        say_stuck="If you get stuck, ask yourself three things.",
        say_final="Now go do the past papers."),
)
