from engine.api import *

D1 = Diagram(xlim=(0, 2.2), ylim=(-2, 10), xticks=[0, 1, 2], yticks=[-1, 4, 9], xlabel="x", ylabel="y",
             layers=[Curve("5*sin(3*x)+4", color="c", label="$f$"),
                     HLine(9, color="g", dashed=True), HLine(-1, color="g", dashed=True),
                     Pts([(0.5236, 9, "$(\\frac{\\pi}{6}, 9)$")], color="y")])

D3 = Diagram(xlim=(-0.5, 2.5), ylim=(-2, 5), xticks=[0, 1, 2], yticks=[-1.5708, 3.1416, 4.7124], xlabel="x", ylabel="y",
             layers=[Curve("2*np.arcsin(x-1)+pi/2", color="c", x0=0, x1=2, label="$f$"),
                     Pts([(0, -1.5708, "$(0,-\\frac{\\pi}{2})$"), (2, 4.7124, "$(2,\\frac{3\\pi}{2})$")], color="y"),
                     HLine(3.1416, color="g", dashed=True)])

D4 = Diagram(xlim=(0, 12), ylim=(0, 10), xticks=[0, 4, 8, 12], yticks=[2, 5, 8], xlabel="t", ylabel="H",
             layers=[Curve("3*sin(pi/6*(x-1))+5", color="c", label="$H$"),
                     Pts([(4, 8, "$(4,8)$"), (10, 2, "$(10,2)$")], color="y"),
                     HLine(6.5, color="g", dashed=True),
                     Pts([(2, 6.5, "$2$"), (6, 6.5, "$6$")], color="p")])

D5 = Diagram(xlim=(0, 40), ylim=(0, 46), xticks=[0, 10, 20, 30, 40], yticks=[2, 22, 42], xlabel="t", ylabel="h",
             layers=[Curve("22-20*cos(pi*x/20)", color="c", label="$h$"),
                     HLine(22, color="w", dashed=True),
                     HLine(35, color="g", dashed=True),
                     Pts([(14.5, 35, "$14.5$"), (25.5, 35, "$25.5$")], color="p")])

VIDEO = Video(
    id="3.5", title="Trigonometric Functions and Graphs", chip="3.5 Trig graphs",
    hook=Hook("Trig graphs", "Amplitude, period, shifts, models and inverse trig",
              "Trig graphs. These questions are everywhere. A no calculator question on transformations, and a long calculator question on a real life model. "
              "Once you can read the numbers off the equation, the marks are easy."),
    plan=Plan("What we'll cover", "Six questions, in five groups.", [
        ("Amplitude, period, midline", "First, finding the numbers in a sine function from its graph."),
        ("Transformations and solving", "Second, describing the shifts, then solving an equation in a domain."),
        ("Inverse trig functions", "Third, arcsine, with domain, range and the inverse."),
        ("Modelling, calculator", "Fourth and fifth, tide and wheel models on the calculator."),
        ("Parameters and counting", "And last, a constant in the function, and counting solutions."),
    ]),
    core=[
        Core("The sine model", "Big idea one. Every trig graph question starts here.", [
            ("M:y=a\\sin(b(x-c))+d", "This is the general form."),
            ("$|a|$ is the amplitude. $d$ is the midline", "The number a is the amplitude, and d is the midline, the middle height."),
            ("Period $=\\frac{2\\pi}{b}$", "The period is 2 pi over b."),
            ("Max $=d+a$, min $=d-a$", "So the maximum is d plus eigh, and the minimum is d minus eigh."),
        ]),
        Core("Transformations", "Big idea two.", [
            ("$x-c$: shift right by $c$", "x minus c shifts the graph right by c. The sign is the opposite of what you expect."),
            ("$+d$: shift up by $d$", "Plus d shifts it up."),
            ("$a$: vertical stretch. $b$: horizontal stretch, factor $\\frac{1}{b}$", "The number a stretches vertically. The number b squeezes horizontally by a factor of one over b."),
            ("$\\cos x=\\sin(x+\\frac{\\pi}{2})$", "And cosine is just sine shifted left by pi over 2."),
        ]),
        Core("Solving and inverse trig", "Big idea three.", [
            ("Solve for the whole bracket, then list every angle in the domain", "Solve for the whole bracket first. Then list every angle in the range of the bracket."),
            ("Domain of $\\arcsin$: $[-1,1]$, range: $[-\\frac{\\pi}{2},\\frac{\\pi}{2}]$", "Arcsine takes inputs from minus 1 to 1, and gives outputs from minus pi over 2 to pi over 2."),
            ("Inverse: swap $x$ and $y$, domain and range swap", "For an inverse, swap x and y. The domain and range swap too."),
        ]),
    ],
    questions=[
        # ------------------------------------------------------------------ Q1
        Question(num=1, kind="Read a sine function from its features", calc=False,
            q_lines=["The function $f(x)=a\\sin(bx)+c$, where $a>0$ and $b>0$, has maximum value $9$, minimum value $-1$ and period $\\frac{2\\pi}{3}$.",
                     ("a", "Find the value of $a$, of $b$ and of $c$.", 4),
                     ("b", "Find the exact value of $f\\left(\\frac{\\pi}{18}\\right)$.", 3),
                     ("c", "Find the smallest positive $x$ with $f(x)=9$.", 2)],
            say_q="The function f of x equals eigh sine of b x, plus c, where eigh and b are positive, has maximum value 9, minimum value minus 1, and period 2 pi over 3. "
                  "Part a. Find the values of eigh, b and c. Part b. Find the exact value of f of pi over 18. Part c. Find the smallest positive x with f of x equals 9.",
            plan="Amplitude is half the range. Midline is the average. Period gives b.",
            say_plan="Use the three features. Amplitude, midline, and period.",
            diagram=D1,
            beats=[
                Step([r"a=\frac{9-(-1)}{2}=[[c|5]]"], "Amplitude is half the distance from the minimum to the maximum.", focus="a"),
                Step([r"c=\frac{9+(-1)}{2}=[[g|4]]"], "The midline is the average of the maximum and minimum."),
                Why(r"Amplitude is half the range, not the full range. Do not say $a=10$.", "Do not use the full range. The amplitude is half of it.", kind="trap"),
                Step([r"\frac{2\pi}{b}=\frac{2\pi}{3}", r"b=[[y|3]]"], "The period is 2 pi over b. Set it equal to 2 pi over 3."),
                Ans("a", [r"a=5,\quad b=3,\quad c=4"], "So eigh is 5, b is 3, and c is 4."),
                Diag("Here is the graph. It oscillates between minus 1 and 9.", n=3),
                Step([r"f\left(\frac{\pi}{18}\right)=5\sin\left(3\cdot\frac{\pi}{18}\right)+4", r"=5\sin\frac{\pi}{6}+4"],
                     "Part b. Substitute. Three times pi over 18 is pi over 6.", clear=True, focus="b"),
                Step([r"=5\times\frac{1}{2}+4=\frac{13}{2}"], "Sine of pi over 6 is one half. That is a value to know."),
                Why("No calculator, so give an exact fraction, not a decimal.", "No calculator, so give the exact fraction.", kind="tip"),
                Ans("b", [r"f\left(\frac{\pi}{18}\right)=\frac{13}{2}"], "The answer is 13 over 2."),
                Step([r"5\sin 3x+4=9", r"\sin 3x=1"], "Part c. The value 9 is the maximum, so sine must equal 1.", clear=True, focus="c"),
                Step([r"3x=\frac{\pi}{2}", r"x=\frac{\pi}{6}"], "Sine is 1 at pi over 2. Divide by 3."),
                Ans("c", [r"x=\frac{\pi}{6}"], "So x is pi over 6, the first peak on the graph."),
            ],
            rule="Amplitude is half the range, midline is the average, period is 2 pi over b.",
            say_rule="Pattern rule. Amplitude is half the range. Midline is the average. Period is 2 pi over b."),

        # ------------------------------------------------------------------ Q2
        Question(num=2, kind="Transformations, then solve in a domain", calc=False,
            q_lines=["The function $g(x)=3\\cos\\left(2\\left(x-\\frac{\\pi}{6}\\right)\\right)+1$.",
                     ("a", "The graph of $y=\\cos x$ is transformed to give $y=g(x)$. Describe the three transformations.", 3),
                     ("b", "Find the maximum value of $g$, and the smallest positive $x$ where it occurs.", 2),
                     ("c", "Solve $g(x)=\\frac{5}{2}$ for $0\\leq x\\leq\\pi$.", 4)],
            say_q="The function g of x equals 3 cosine of 2 times x minus pi over 6, plus 1. "
                  "Part a. The graph of y equals cos x is transformed to give y equals g of x. Describe the three transformations. "
                  "Part b. Find the maximum value of g, and the smallest positive x where it occurs. "
                  "Part c. Solve g of x equals 5 over 2, for x from 0 to pi.",
            plan="Read each number in order. For the equation, solve the bracket, then list all angles in range.",
            say_plan="Read the numbers one by one. Then solve the whole bracket and list every angle in the range.",
            beats=[
                Step([r"y=[[c|3]]\cos([[p|2]](x-[[y|\frac{\pi}{6}]]))+[[g|1]]"], "Part a. Look at each number in turn.", focus="a"),
                Step([r"[[c|3]]:\ \mathrm{vertical\ stretch,\ factor\ 3}"], "The 3 is a vertical stretch, factor 3."),
                Step([r"[[p|2]]:\ \mathrm{horizontal\ stretch,\ factor\ }\frac{1}{2}"], "The 2 inside squeezes horizontally, scale factor one half."),
                Why(r"Inside the bracket the effect is the reverse: $2$ means factor $\frac{1}{2}$, not $2$.", "Inside the bracket, the effect is reversed. A 2 means one half.", kind="trap"),
                Step([r"[[y|\frac{\pi}{6}]]:\ \mathrm{right\ by\ }\frac{\pi}{6}", r"[[g|1]]:\ \mathrm{up\ by\ 1}"], "Then shift right by pi over 6, and up by 1."),
                Ans("a", [r"\mathrm{stretch\ \times 3\ (y),\ \times \frac{1}{2}\ (x)}", r"\mathrm{right\ }\frac{\pi}{6},\ \mathrm{up\ 1}"], "Vertical stretch 3, horizontal stretch one half, then right pi over 6 and up 1."),
                Step([r"\max g=3+1=4"], "Part b. Cosine at most 1, so the maximum is 3 plus 1.", clear=True, focus="b"),
                Step([r"\cos(\ldots)=1\ \Rightarrow\ 2\left(x-\frac{\pi}{6}\right)=0", r"x=\frac{\pi}{6}"], "That happens when the bracket is zero. So x is pi over 6."),
                Ans("b", [r"\mathrm{max}=4\ \mathrm{at}\ x=\frac{\pi}{6}"], "The maximum is 4, at x equals pi over 6."),
                Step([r"3\cos\theta+1=\frac{5}{2}", r"\cos\theta=\frac{1}{2}", r"\theta=2x-\frac{\pi}{3}"], "Part c. Let theta be the bracket, which is 2x minus pi over 3. Solve for cosine.", clear=True, focus="c"),
                Step([r"0\leq x\leq\pi\ \Rightarrow\ -\frac{\pi}{3}\leq\theta\leq\frac{5\pi}{3}"], "Now convert the domain. Double the x range, then take off pi over 3."),
                Why("This is the key step. Convert the domain first, or you will miss solutions.", "Convert the domain first. Otherwise you miss solutions.", kind="trap"),
                Step([r"\theta=-\frac{\pi}{3},\ \frac{\pi}{3},\ \frac{5\pi}{3}"], "Cosine is one half at plus or minus pi over 3, and at 5 pi over 3. All three are in range."),
                Step([r"2x=\theta+\frac{\pi}{3}\ \Rightarrow\ x=0,\ \frac{\pi}{3},\ \pi"], "Add pi over 3 back, and divide by 2."),
                Ans("c", [r"x=0,\ \ \frac{\pi}{3},\ \ \pi"], "The solutions are 0, pi over 3, and pi. The end points count."),
            ],
            rule="Read the numbers in order. For an equation, solve for the bracket, convert the domain, list all angles.",
            say_rule="Pattern rule. Solve for the bracket, convert the domain, then list every angle."),

        # ------------------------------------------------------------------ Q3
        Question(num=3, kind="Inverse sine: domain, range, inverse", calc=False,
            q_lines=["The function $f(x)=2\\arcsin(x-1)+\\frac{\\pi}{2}$.",
                     ("a", "Find the domain and the range of $f$.", 4),
                     ("b", "Solve $f(x)=\\pi$.", 3),
                     ("c", "Find $f^{-1}(x)$, and state its domain.", 4)],
            say_q="The function f of x equals 2 arc sine of x minus 1, plus pi over 2. "
                  "Part a. Find the domain and the range of f. Part b. Solve f of x equals pi. "
                  "Part c. Find f inverse of x, and state its domain.",
            plan="Arcsine needs its input between minus 1 and 1. Outputs give the range.",
            say_plan="The input of arcsine must be between minus 1 and 1. The output gives the range.",
            diagram=D3,
            beats=[
                Step([r"-1\leq x-1\leq 1", r"0\leq x\leq 2"], "Part a. The input of arcsine must be from minus 1 to 1. Add 1.", focus="a"),
                Step([r"-\frac{\pi}{2}\leq\arcsin(x-1)\leq\frac{\pi}{2}"], "The output of arcsine is from minus pi over 2 to pi over 2."),
                Step([r"f_{\min}=2\left(-\frac{\pi}{2}\right)+\frac{\pi}{2}=-\frac{\pi}{2}", r"f_{\max}=2\left(\frac{\pi}{2}\right)+\frac{\pi}{2}=\frac{3\pi}{2}"], "Double, then add pi over 2, at each end."),
                Ans("a", [r"\mathrm{Domain:}\ 0\leq x\leq 2", r"\mathrm{Range:}\ -\frac{\pi}{2}\leq f(x)\leq\frac{3\pi}{2}"], "Domain from 0 to 2. Range from minus pi over 2 to 3 pi over 2."),
                Diag("Here is the graph. It is an increasing curve, between those two end points.", n=3),
                Step([r"2\arcsin(x-1)+\frac{\pi}{2}=\pi", r"\arcsin(x-1)=\frac{\pi}{4}"], "Part b. Subtract pi over 2, and divide by 2.", clear=True, focus="b"),
                Step([r"x-1=\sin\frac{\pi}{4}=\frac{\sqrt{2}}{2}", r"x=1+\frac{\sqrt{2}}{2}"], "Take sine of both sides. Sine of pi over 4 is root 2 over 2."),
                Why("Check it is in the domain from 0 to 2. It is, about 1.71.", "Check it is inside the domain. It is, about 1.7.", kind="tip"),
                Ans("b", [r"x=1+\frac{\sqrt{2}}{2}"], "So x is 1 plus root 2 over 2."),
                Step([r"y=2\arcsin(x-1)+\frac{\pi}{2}", r"x=2\arcsin(y-1)+\frac{\pi}{2}"], "Part c. Swap x and y.", clear=True, focus="c"),
                Step([r"\arcsin(y-1)=\frac{x}{2}-\frac{\pi}{4}", r"y=1+\sin\left(\frac{x}{2}-\frac{\pi}{4}\right)"], "Now rearrange. Take sine, then add 1."),
                Why("The domain of the inverse is the range of $f$. Domains swap.", "The domain of the inverse is the range of f.", kind="trap"),
                Ans("c", [r"f^{-1}(x)=1+\sin\left(\frac{x}{2}-\frac{\pi}{4}\right)", r"-\frac{\pi}{2}\leq x\leq\frac{3\pi}{2}"], "The inverse is 1 plus sine of x over 2 minus pi over 4. Its domain is minus pi over 2 to 3 pi over 2."),
            ],
            rule="Arcsine: input in [-1, 1], output in [-pi/2, pi/2]. Inverse swaps domain and range.",
            say_rule="Pattern rule. Arcsine takes inputs from minus 1 to 1. The inverse swaps domain and range."),

        # ------------------------------------------------------------------ Q4
        Question(num=4, kind="Tide model, equation and rate of change", calc=True,
            q_lines=["The depth of water in a harbour, in metres, is modelled by $H(t)=a\\sin(b(t-c))+d$, where $t$ is hours after midnight.",
                     "High tide is $8$ m at $t=4$. The next low tide is $2$ m at $t=10$.",
                     ("a", "Find $a$, $b$, $d$, and show that $c=1$ is possible.", 5),
                     ("b", "A boat needs depth at least $6.5$ m. Find how long this lasts in the first 12 hours.", 3),
                     ("c", "Find the rate of change of depth at $t=2$.", 2)],
            say_q="The depth of water in a harbour, in metres, is modelled by H of t equals eigh sine of b times t minus c, plus d, where t is hours after midnight. "
                  "High tide is 8 metres at t equals 4. The next low tide is 2 metres at t equals 10. "
                  "Part a. Find eigh, b and d, and show that c equals 1 is possible. "
                  "Part b. A boat needs depth at least 6.5 metres. Find how long this lasts in the first 12 hours. "
                  "Part c. Find the rate of change of depth at t equals 2.",
            plan="High and low give amplitude and midline. High to low is half a period. Then use the GDC.",
            say_plan="High and low tide give amplitude and midline. The gap between them is half a period.",
            diagram=D4,
            beats=[
                Step([r"a=\frac{8-2}{2}=[[c|3]]", r"d=\frac{8+2}{2}=[[g|5]]"], "Part a. Half the range is the amplitude. The average is the midline.", focus="a"),
                Step([r"\mathrm{half\ period}=10-4=6", r"\mathrm{period}=12,\quad b=\frac{2\pi}{12}=[[y|\frac{\pi}{6}]]"], "High to low is half a period, so the period is 12. Then b is 2 pi over 12."),
                Why("High to low is half a period, not a full period.", "High to low is only half a period.", kind="trap"),
                Step([r"H(4)=3\sin\left(\frac{\pi}{6}(4-c)\right)+5=8"], "For c, the maximum at t equals 4 needs sine equal to 1.", clear=True),
                Step([r"\frac{\pi}{6}(4-c)=\frac{\pi}{2}\ \Rightarrow\ 4-c=3\ \Rightarrow\ c=1"], "That needs pi over 6 times 4 minus c to equal pi over 2. So c is 1."),
                Ans("a", [r"a=3,\ \ b=\frac{\pi}{6},\ \ d=5,\ \ c=1"], "So eigh is 3, b is pi over 6, d is 5, and c is 1."),
                Diag("Here is the graph.", n=3, focus="b"),
                Step([r"3\sin\left(\frac{\pi}{6}(t-1)\right)+5=6.5"], "Part b. Set the depth to 6.5, and solve on the calculator.", clear=True),
                Why("Set the calculator to radians. Plot H and the line y equals 6.5, then use intersect. Or numerical solve.", "Check the calculator is in radians. Graph the line y equals 6.5 and find both intersections.", kind="gdc"),
                Step([r"t=2\quad\mathrm{and}\quad t=6"], "The curve crosses 6.5 at t equals 2, and t equals 6."),
                Why("The depth is above 6.5 between the two crossings, so subtract.", "Above the line is between the crossings, so subtract.", kind="tip"),
                Ans("b", [r"6-2=4\ \mathrm{hours}"], "So the boat can use the harbour for 4 hours."),
                Step([r"H'(t)=3\cdot\frac{\pi}{6}\cos\left(\frac{\pi}{6}(t-1)\right)"], "Part c. Rate of change means the derivative. The chain rule brings down pi over 6.", clear=True, focus="c"),
                Step([r"H'(2)=\frac{\pi}{2}\cos\frac{\pi}{6}=\frac{\pi\sqrt{3}}{4}\approx1.36"], "Put t equals 2 in. Or use the calculator derivative at a point."),
                Ans("c", [r"1.36\ \mathrm{m\ per\ hour\ (rising)}"], "The depth is rising at 1.36 metres per hour."),
            ],
            rule="High and low give a and d. High to low is half a period. Solve with the GDC. Rate of change means derivative.",
            say_rule="Pattern rule. High and low give amplitude and midline. High to low is half a period. Rate of change means the derivative."),

        # ------------------------------------------------------------------ Q5
        Question(num=5, kind="Ferris wheel, long modelling", calc=True,
            q_lines=["A Ferris wheel has radius $20$ m. Its centre is $22$ m above the ground, and one turn takes $40$ s. A seat starts at the bottom. Its height is $h(t)=22-20\\cos\\left(\\frac{\\pi t}{20}\\right)$ metres.",
                     ("a", "Find the height of the seat at $t=15$.", 2),
                     ("b", "Find how long, in one turn, the seat is higher than $35$ m.", 4),
                     ("c", "Write $h(t)$ in the form $22+20\\sin(b(t-c))$.", 3),
                     ("d", "Find the greatest speed of the seat's height change.", 3)],
            say_q="A Ferris wheel has radius 20 metres. Its centre is 22 metres above the ground, and one turn takes 40 seconds. A seat starts at the bottom. "
                  "Its height is h of t equals 22 minus 20 cosine of pi t over 20 metres. "
                  "Part a. Find the height of the seat at t equals 15. "
                  "Part b. Find how long, in one turn, the seat is higher than 35 metres. "
                  "Part c. Write h of t in the form 22 plus 20 sine of b times t minus c. "
                  "Part d. Find the greatest rate at which the height changes.",
            plan="Substitute for a. Use the GDC for b. Sine and cosine differ by a shift. Rate means derivative.",
            say_plan="Substitute in, use the calculator to solve, shift cosine into sine, and differentiate for the speed.",
            diagram=D5,
            beats=[
                Step([r"h(15)=22-20\cos\left(\frac{15\pi}{20}\right)", r"=22-20\cos\frac{3\pi}{4}"], "Part a. Substitute t equals 15. The angle is 3 pi over 4.", focus="a"),
                Why("Calculator in radians. The angle is in radians, not degrees.", "Calculator must be in radians.", kind="gdc"),
                Ans("a", [r"h(15)=22+10\sqrt{2}\approx36.1\ \mathrm{m}"], "That is 36.1 metres."),
                Diag("Here is the graph. We want the part above the line at 35.", n=3, focus="b"),
                Step([r"22-20\cos\left(\frac{\pi t}{20}\right)>35"], "Part b. We need the height above 35.", clear=True),
                Step([r"22-20\cos\left(\frac{\pi t}{20}\right)=35", r"t=14.5,\quad t=25.5"], "Solve the equation on the calculator, with the line y equals 35. There are two crossings in one turn."),
                Why("Plot the curve and y equals 35, between 0 and 40. Use intersect twice.", "Plot the curve and the line from 0 to 40. Find both intersections.", kind="gdc"),
                Ans("b", [r"25.5-14.5\approx11.0\ \mathrm{s}"], "Subtract the two times. About 11 seconds."),
                Step([r"-\cos\theta=\sin\left(\theta-\frac{\pi}{2}\right)"], "Part c. Minus cosine is sine, shifted right by pi over 2.", clear=True, focus="c"),
                Step([r"h(t)=22+20\sin\left(\frac{\pi t}{20}-\frac{\pi}{2}\right)", r"=22+20\sin\left(\frac{\pi}{20}(t-10)\right)"], "Now factor out pi over 20, so we can read the shift."),
                Why("Factor out $b$ first. The shift is $c=10$, not $\\frac{\\pi}{2}$.", "Factor out b first. The shift is 10, not pi over 2.", kind="trap"),
                Ans("c", [r"b=\frac{\pi}{20},\quad c=10"], "So b is pi over 20, and c is 10."),
                Step([r"h'(t)=20\cdot\frac{\pi}{20}\sin\left(\frac{\pi t}{20}\right)=\pi\sin\left(\frac{\pi t}{20}\right)"], "Part d. Differentiate. The 20 cancels.", clear=True, focus="d"),
                Step([r"\sin\left(\frac{\pi t}{20}\right)\leq1"], "The sine is at most 1."),
                Ans("d", [r"\mathrm{greatest\ speed}=\pi\approx3.14\ \mathrm{m\ s^{-1}}"], "So the greatest speed is pi, about 3.14 metres per second, at t equals 10."),
            ],
            rule="Substitute, solve with GDC and subtract times, change cos to sin by a shift, derivative for rate.",
            say_rule="Pattern rule. Solve with the calculator and subtract the times. Cosine becomes sine with a shift. Rate means derivative."),

        # ------------------------------------------------------------------ Q6
        Question(num=6, kind="Parameter in a trig function", calc=False,
            q_lines=["The function $g(x)=4\\cos\\left(x+\\frac{\\pi}{6}\\right)+q$, where $q$ is a constant.",
                     ("a", "Given $g(x)>5$ for all $x$, find the smallest integer value of $q$.", 3),
                     ("b", "For this value of $q$, find the exact value of $g(0)$.", 2),
                     ("c", "Find the number of solutions of $g(x)=12$ for $0\\leq x\\leq 4\\pi$.", 3)],
            say_q="The function g of x equals 4 cosine of x plus pi over 6, plus q, where q is a constant. "
                  "Part a. Given g of x is greater than 5 for all x, find the smallest integer value of q. "
                  "Part b. For this value of q, find the exact value of g of 0. "
                  "Part c. Find the number of solutions of g of x equals 12, for x from 0 to 4 pi.",
            plan="Use the minimum value. Then exact values. Then count with the period.",
            say_plan="Use the minimum value first. Then substitute for the exact value. Then count using the period.",
            beats=[
                Step([r"g_{\min}=-4+q"], "Part a. Cosine is at least minus 1, so the smallest value of g is q minus 4.", focus="a"),
                Step([r"q-4>5\ \Rightarrow\ q>9"], "The minimum must still be above 5."),
                Why("Strict inequality: $q=9$ makes the minimum exactly 5, which is not above 5. So $q=10$.", "It is strict. q equals 9 gives a minimum of exactly 5, which fails.", kind="trap"),
                Ans("a", [r"q=10"], "So the smallest integer is 10."),
                Step([r"g(0)=4\cos\frac{\pi}{6}+10", r"=4\times\frac{\sqrt{3}}{2}+10"], "Part b. Substitute x equals 0. Cosine of pi over 6 is root 3 over 2.", clear=True, focus="b"),
                Ans("b", [r"g(0)=10+2\sqrt{3}"], "That is 10 plus 2 root 3."),
                Step([r"4\cos\left(x+\frac{\pi}{6}\right)+10=12", r"\cos\left(x+\frac{\pi}{6}\right)=\frac{1}{2}"], "Part c. Solve for cosine.", clear=True, focus="c"),
                Step([r"\frac{\pi}{6}\leq x+\frac{\pi}{6}\leq4\pi+\frac{\pi}{6}"], "Convert the domain. The bracket goes from pi over 6 to 4 pi plus pi over 6."),
                Step([r"\theta=\frac{\pi}{3},\ \frac{5\pi}{3},\ \frac{7\pi}{3},\ \frac{11\pi}{3}"], "Cosine is one half twice per turn. Two turns give four values. The next one, 13 pi over 3, is too big."),
                Why("Do not stop at 2 solutions. The domain is two full periods.", "The domain is two full periods, so double the count.", kind="trap"),
                Ans("c", [r"4\ \mathrm{solutions}"], "So there are 4 solutions."),
            ],
            rule="Minimum is d minus a. Count solutions with the period and the converted domain.",
            say_rule="Pattern rule. The minimum is d minus eigh. Count solutions using the period and the converted domain."),
    ],
    outro=Outro(
        recap=[
            ("Amplitude, midline, period", "Half the range, the average, and 2 pi over b."),
            ("Transformations", "Read the numbers in order. Inside the bracket is reversed."),
            ("Solve in a domain", "Convert the domain of the bracket first, then list all angles."),
            ("Inverse trig", "Arcsine input in minus 1 to 1. The inverse swaps domain and range."),
            ("Modelling", "High and low give a and d. High to low is half a period."),
            ("Rate of change", "Rate of change means differentiate, chain rule gives b."),
        ],
        say_recap="Let's recap.",
        stuck=[("What are a, b, c and d?", "First, can I read the amplitude, period, shift and midline?"),
               ("Have I converted the domain?", "Second, have I converted the domain for the bracket, and listed every angle?"),
               ("Is it a rate, a time or a value?", "Third, is it a value to substitute, a time to solve, or a rate to differentiate?")],
        say_stuck="When you are stuck, ask three questions.",
        say_final="Now go do the past papers."),
)
