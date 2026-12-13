from engine.api import *

D2 = Diagram(xlim=(0, 4.5), ylim=(-1, 6), xticks=[0, 1, 2, 3, 4], yticks=[0, 2, 4, 6], xlabel="t", ylabel="s",
             layers=[Curve("x**3-6*x**2+9*x", color="c", x0=0, x1=4, label="$s$"),
                     Pts([(1, 4, "$(1,4)$"), (3, 0, "$(3,0)$"), (4, 4, "$(4,4)$")], color="y")])

D5 = Diagram(xlim=(0, 6.5), ylim=(-26, 14), xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[-20, -10, 0, 10], xlabel="t", ylabel="s",
             layers=[Curve("x**3-9*x**2+15*x+3", color="c", x0=0, x1=6, label="$s$"),
                     Pts([(1, 10, "$(1,10)$"), (5, -22, "$(5,-22)$")], color="y")])

VIDEO = Video(
    id="5.7", title="Kinematics I", chip="5.7 Kinematics I",
    hook=Hook("Kinematics I", "Displacement, velocity and acceleration by differentiation",
              "Kinematics. A particle moves along a line, and the exam asks when it stops, when it turns round, and how far it really travelled. "
              "It is only differentiation in disguise, and by the end it will feel easy."),
    plan=Plan("What we'll cover", "Five questions, in four groups.", [
        ("Differentiate: s, v, a", "First, going from displacement to velocity to acceleration, and finding when it stops."),
        ("Distance or displacement", "Second, direction changes, and why distance is not displacement."),
        ("Speeding up or slowing down", "Third, when the speed is increasing."),
        ("Max and min, with the calculator", "Fourth, greatest velocity and acceleration questions with an exponential."),
        ("Long question: all together", "And last, a long calculator question with everything."),
    ]),
    core=[
        Core("The kinematics chain", "Big idea one. Three quantities, linked by differentiation.", [
            ("M:v=\\frac{\\mathrm{d}s}{\\mathrm{d}t}", "Velocity is the derivative of displacement."),
            ("M:a=\\frac{\\mathrm{d}v}{\\mathrm{d}t}=\\frac{\\mathrm{d}^2 s}{\\mathrm{d}t^2}", "Acceleration is the derivative of velocity."),
            ("At rest means $v=0$", "At rest means the velocity is zero."),
        ]),
        Core("Speed, direction and distance", "Big idea two. Signs carry the story.", [
            ("Speed $=|v|$, it is never negative", "Speed is the size of the velocity. It is never negative."),
            ("Direction changes when $v=0$ and $v$ changes sign", "The direction changes when v is zero and changes sign."),
            ("Speed increases when $v$ and $a$ have the same sign", "Speed increases when v and eigh have the same sign."),
        ]),
        Core("Distance and extremes", "Big idea three. Check the ends.", [
            ("Distance: add up each piece between the turning times", "Total distance means adding the pieces between turns, each as a positive number."),
            ("Greatest or least: check $a=0$ and the end points", "For greatest or least values, check where the derivative is zero, and the end points."),
        ]),
    ],
    questions=[
        # ---------------------------------------------------------- Q1
        Question(num=1, kind="Differentiate s, v, a and find when at rest", calc=False,
            q_lines=["A particle moves in a straight line. Its displacement from a point $O$ is $s=2t^3-9t^2+12t$ metres, at time $t$ seconds, $t\\geq 0$.",
                     ("a", "Find an expression for the velocity $v$ and the acceleration $a$.", 3),
                     ("b", "Find the times when the particle is at rest.", 3),
                     ("c", "Find the acceleration at each of those times.", 3)],
            say_q="A particle moves in a straight line. Its displacement from a point O is s equals 2 t cubed minus 9 t squared plus 12 t metres, at time t seconds, t at least zero. "
                  "Part a. Find an expression for the velocity v, and the acceleration eigh. Part b. Find the times when the particle is at rest. "
                  "Part c. Find the acceleration at each of those times.",
            plan="Differentiate once for velocity, twice for acceleration. At rest means velocity is zero.",
            say_plan="Differentiate once for velocity, and twice for acceleration. At rest means the velocity is zero.",
            beats=[
                Step(["v=\\frac{\\mathrm{d}s}{\\mathrm{d}t}=6t^2-18t+12"], "Velocity is the derivative of displacement. Differentiate term by term.", focus="a"),
                Step(["a=\\frac{\\mathrm{d}v}{\\mathrm{d}t}=12t-18"], "Differentiate again for the acceleration."),
                Why("Do not mix them up: $s$ to $v$ to $a$ means differentiate each time you move along.", "Each step along the chain is one differentiation.", kind="tip"),
                Ans("a", ["v=6t^2-18t+12", "a=12t-18"], "So v is 6 t squared minus 18 t plus 12, and eigh is 12 t minus 18."),
                Step(["v=0", "6t^2-18t+12=0", "t^2-3t+2=0"], "Part b. At rest means v equals zero. Divide by 6.", clear=True, focus="b"),
                Step(["(t-1)(t-2)=0"], "Factorise."),
                Ans("b", ["t=1\\ \\mathrm{and}\\ t=2\\ \\mathrm{seconds}"], "The particle is at rest when t is 1 and when t is 2 seconds."),
                Step(["a([[c|1]])=12([[c|1]])-18=-6"], "Part c. Put t equals 1 into the acceleration.", clear=True, focus="c"),
                Step(["a([[y|2]])=12([[y|2]])-18=6"], "Now t equals 2."),
                Why("Units: metres per second squared. Write them, they are part of the answer.", "Give the units, metres per second squared.", kind="tip"),
                Ans("c", ["a(1)=-6\\ \\mathrm{m\\ s^{-2}}", "a(2)=6\\ \\mathrm{m\\ s^{-2}}"], "The acceleration is minus 6 at t equals 1, and 6 at t equals 2."),
            ],
            rule="s to v to a: differentiate. At rest: v equals zero.",
            say_rule="Pattern rule. Differentiate to go from displacement to velocity to acceleration. At rest means v equals zero."),

        # ---------------------------------------------------------- Q2
        Question(num=2, kind="Direction change, displacement and distance", calc=False,
            q_lines=["A particle moves on a line. Its displacement from $O$ is $s=t^3-6t^2+9t$ metres, for $0\\leq t\\leq 4$ seconds.",
                     ("a", "Find the times when the particle changes direction.", 4),
                     ("b", "Find its displacement from $O$ at $t=4$.", 1),
                     ("c", "Find the total distance travelled in the first 4 seconds.", 4)],
            say_q="A particle moves on a line. Its displacement from O is s equals t cubed minus 6 t squared plus 9 t metres, for t between 0 and 4 seconds. "
                  "Part a. Find the times when the particle changes direction. Part b. Find its displacement from O at t equals 4. "
                  "Part c. Find the total distance travelled in the first 4 seconds.",
            plan="Direction changes where v is zero. Split the journey there, and add each piece.",
            say_plan="Direction changes where v is zero. Then we split the journey at those times and add each piece as a positive number.",
            diagram=D2,
            beats=[
                Step(["v=\\frac{\\mathrm{d}s}{\\mathrm{d}t}=3t^2-12t+9", "3(t-1)(t-3)=0"], "Differentiate to get v, then set it to zero and factorise.", focus="a"),
                Step(["v>0\\ \\mathrm{for}\\ t<1,\\ \\ v<0\\ \\mathrm{for}\\ 1<t<3", "v>0\\ \\mathrm{for}\\ t>3"],
                     "Check the sign of v on each side. It changes sign at both times."),
                Why("Zero velocity is not enough. The sign must change, otherwise the particle just pauses.", "Velocity zero is not enough. The sign must change.", kind="trap"),
                Ans("a", ["t=1\\ \\mathrm{and}\\ t=3"], "The particle changes direction at t equals 1 and t equals 3."),
                Step(["s(4)=64-96+36=4"], "Part b. Substitute t equals 4.", clear=True, focus="b"),
                Ans("b", ["s(4)=4\\ \\mathrm{m}"], "The displacement is 4 metres."),
                Step(["s(0)=0,\\quad s(1)=4", "s(3)=27-54+27=0,\\quad s(4)=4"], "Part c. Find the displacement at the start, at each turn, and at the end.", clear=True, focus="c"),
                Diag("Here is the graph of s. It rises to 4, falls to 0, and rises to 4 again.", n=2),
                Step(["0\\to 4:\\ 4,\\quad 4\\to 0:\\ 4,\\quad 0\\to 4:\\ 4"], "Each piece has length 4. Always take the positive size of each piece."),
                Why("Displacement is 4, but distance is 12. Do not just use $s(4)-s(0)$.", "The displacement is only 4, but the distance is much bigger.", kind="trap"),
                Ans("c", ["\\mathrm{distance}=4+4+4=12\\ \\mathrm{m}"], "The total distance is 12 metres."),
            ],
            rule="Direction changes: v zero with a sign change. Distance: split at the turns, add the pieces.",
            say_rule="Pattern rule. Find where v is zero, split the journey there, and add the size of each piece."),

        # ---------------------------------------------------------- Q3
        Question(num=3, kind="Speed increasing or decreasing", calc=False,
            q_lines=["A particle moves with velocity $v=t^2-6t+8$ metres per second, for $t\\geq 0$.",
                     ("a", "Find the acceleration at time $t$.", 2),
                     ("b", "Find the minimum velocity, and the time it occurs.", 3),
                     ("c", "Find the values of $t$ for which the speed of the particle is increasing.", 5)],
            say_q="A particle moves with velocity v equals t squared minus 6 t plus 8 metres per second, for t at least zero. "
                  "Part a. Find the acceleration at time t. Part b. Find the minimum velocity, and the time it occurs. "
                  "Part c. Find the values of t for which the speed of the particle is increasing.",
            plan="Speed increases when v and a have the same sign. Find the zeros of both, then a sign table.",
            say_plan="Speed increases when v and eigh have the same sign. So we find where each is zero, and compare signs.",
            beats=[
                Step(["a=\\frac{\\mathrm{d}v}{\\mathrm{d}t}=2t-6"], "Differentiate the velocity.", focus="a"),
                Ans("a", ["a=2t-6"], "The acceleration is 2 t minus 6."),
                Step(["a=0\\ \\Rightarrow\\ t=3", "v(3)=9-18+8=-1"], "Part b. The velocity is smallest where its derivative, the acceleration, is zero.", clear=True, focus="b"),
                Why("It is a minimum because $v$ is an upward parabola. Say so, or check $a$ goes from negative to positive.", "It is a minimum because the parabola opens upwards.", kind="why"),
                Ans("b", ["v_{\\min}=-1\\ \\mathrm{m\\ s^{-1}}\\ \\mathrm{at}\\ t=3"], "The minimum velocity is minus 1, at t equals 3."),
                Step(["v=(t-2)(t-4)=0\\ \\Rightarrow\\ t=2,\\ 4", "a=0\\ \\Rightarrow\\ t=3"], "Part c. The signs can only change at 2, 3 and 4. Factorise v, and use a.", clear=True, focus="c"),
                Step(["@tab{t,0<t<2,2<t<3,3<t<4,t>4;v,+,-,-,+;a,-,-,+,+;va,-,+,-,+}"], "Now a sign table for each interval."),
                Why("Same sign means speeding up. Opposite signs mean slowing down.", "Same signs mean speeding up. Opposite signs mean slowing down.", kind="tip"),
                Why("Do not say speed increases when $a>0$. Look at $v$ as well.", "A common trap is to look at the acceleration alone.", kind="trap"),
                Ans("c", ["2<t<3\\ \\ \\mathrm{and}\\ \\ t>4"], "The speed increases for t between 2 and 3, and for t greater than 4."),
            ],
            rule="Speed increases when v and a have the same sign. Use a sign table.",
            say_rule="Pattern rule. Speed increases when v and eigh have the same sign. Build a sign table."),

        # ---------------------------------------------------------- Q4
        Question(num=4, kind="Greatest velocity and acceleration, exponential", calc=True,
            q_lines=["A particle moves with velocity $v=4t\\,\\mathrm{e}^{-0.5t}$ metres per second, for $t\\geq 0$.",
                     ("a", "Find an expression for the acceleration.", 3),
                     ("b", "Find the greatest speed of the particle.", 3),
                     ("c", "Find the distance travelled in the first 6 seconds.", 2),
                     ("d", "Find the times when the acceleration is $-0.5\\ \\mathrm{m\\ s^{-2}}$.", 3)],
            say_q="A particle moves with velocity v equals 4 t e to the power minus 0.5 t metres per second, for t at least zero. "
                  "Part a. Find an expression for the acceleration. Part b. Find the greatest speed of the particle. "
                  "Part c. Find the distance travelled in the first 6 seconds. "
                  "Part d. Find the times when the acceleration is minus 0.5 metres per second squared.",
            plan="Product rule for a. Greatest speed: a is zero. Distance: integrate v on the calculator.",
            say_plan="Product rule for the acceleration. Greatest speed is where the acceleration is zero. Distance is the area under v.",
            beats=[
                Step(["a=4\\mathrm{e}^{-0.5t}+4t(-0.5)\\mathrm{e}^{-0.5t}"], "Part a. Product rule. Derivative of 4 t is 4, and derivative of the exponential brings down minus 0.5.", focus="a"),
                Step(["a=4\\mathrm{e}^{-0.5t}(1-0.5t)"], "Take out the common factor."),
                Ans("a", ["a=4\\mathrm{e}^{-0.5t}(1-0.5t)"], "So the acceleration is 4 e to the minus 0.5 t, times 1 minus 0.5 t."),
                Step(["a=0\\ \\Rightarrow\\ 1-0.5t=0\\ \\Rightarrow\\ t=2"], "Part b. The exponential is never zero, so the bracket must be.", clear=True, focus="b"),
                Step(["v(2)=8\\mathrm{e}^{-1}=2.94"], "Put t equals 2 into v."),
                Why("Check the other places: $v(0)=0$ and $v\\to 0$ as $t$ grows. So 2.94 really is the greatest.", "Check the ends. At t equals zero, v is zero, and for large t it goes to zero.", kind="trap"),
                Ans("b", ["\\mathrm{greatest\\ speed}=2.94\\ \\mathrm{m\\ s^{-1}}"], "The greatest speed is 2.94 metres per second."),
                Step(["\\mathrm{distance}=\\int_0^6 [[c|4t\\,\\mathrm{e}^{-0.5t}]]\\,\\mathrm{d}t"], "Part c. The velocity stays positive, so distance is the integral of v.", clear=True, focus="c"),
                Why("Menu, Analyze Graph, Integral. Or enter the definite integral from 0 to 6 in the calculator.", "Use the definite integral on your calculator, from 0 to 6.", kind="gdc"),
                Ans("c", ["12.8\\ \\mathrm{m}"], "The distance is 12.8 metres."),
                Step(["4\\mathrm{e}^{-0.5t}(1-0.5t)=-0.5"], "Part d. Set the acceleration equal to minus 0.5.", clear=True, focus="d"),
                Why("Graph $y=a$ and the line $y=-0.5$. Use Analyze Graph, Intersection, twice.", "Graph the acceleration and the line y equals minus 0.5. Find the intersections, both of them.", kind="gdc"),
                Ans("d", ["t=3.31\\ \\ \\mathrm{and}\\ \\ t=4.91"], "There are two times, 3.31 and 4.91 seconds."),
            ],
            rule="Greatest v: a equals zero, then check ends. Distance: integrate. Always look for a second solution.",
            say_rule="Pattern rule. Greatest velocity means a equals zero, then check the ends. Distance is an integral. And look for a second solution."),

        # ---------------------------------------------------------- Q5
        Question(num=5, kind="Long question: displacement, distance and greatest speed", calc=True,
            q_lines=["A particle moves on a line. Its displacement from $O$ is $s=t^3-9t^2+15t+3$ metres, for $0\\leq t\\leq 6$ seconds.",
                     ("a", "Find $v$ and $a$ in terms of $t$.", 3),
                     ("b", "Show that the particle changes direction at $t=1$ and $t=5$.", 3),
                     ("c", "Find the total distance travelled.", 4),
                     ("d", "Find the greatest speed, and when it occurs.", 4)],
            say_q="A particle moves on a line. Its displacement from O is s equals t cubed minus 9 t squared plus 15 t plus 3 metres, for t between 0 and 6 seconds. "
                  "Part a. Find v and eigh in terms of t. Part b. Show that the particle changes direction at t equals 1 and t equals 5. "
                  "Part c. Find the total distance travelled. Part d. Find the greatest speed, and when it occurs.",
            plan="Differentiate. Turns at v equals zero. Distance by pieces. Greatest speed: check a equals zero and both ends.",
            say_plan="Differentiate. Turns are where v is zero. Distance is the sum of the pieces. For greatest speed, check where a is zero, and both ends.",
            diagram=D5,
            beats=[
                Step(["v=3t^2-18t+15", "a=6t-18"], "Part a. Differentiate once for v, and again for eigh.", focus="a"),
                Ans("a", ["v=3t^2-18t+15", "a=6t-18"], "So v is 3 t squared minus 18 t plus 15, and eigh is 6 t minus 18."),
                Step(["3t^2-18t+15=0", "3(t-1)(t-5)=0"], "Part b. Set v to zero and factorise.", clear=True, focus="b"),
                Step(["v(0.5)=3(0.25)-9+15>0", "v(3)=27-54+15=-12<0", "v(6)=15>0"], "Test a value in each interval. The sign changes at both times."),
                Why("'Show that' needs evidence: both zeros and the sign change. Zero alone is not enough.", "The word show needs both the zeros and the sign change.", kind="tip"),
                Ans("b", ["v=0\\ \\mathrm{at}\\ t=1,5\\ \\mathrm{and}\\ v\\ \\mathrm{changes\\ sign}"], "Velocity is zero at 1 and 5, and it changes sign, so the direction changes."),
                Diag("Here is the graph of s, with the two turning points.", n=2),
                Step(["s(0)=3,\\ \\ s(1)=10", "s(5)=-22,\\ \\ s(6)=-15"], "Part c. Find s at the start, the turns, and the end.", clear=True, focus="c"),
                Step(["|10-3|+|-22-10|+|-15-(-22)|", "=7+32+7=46"], "Add the size of each change."),
                Why("Do not use $s(6)-s(0)=-18$. That is displacement, not distance.", "Do not use the final displacement. That is not the distance.", kind="trap"),
                Ans("c", ["\\mathrm{distance}=46\\ \\mathrm{m}"], "The total distance is 46 metres."),
                Step(["a=0\\ \\Rightarrow\\ t=3", "v(3)=-12"], "Part d. Where is the velocity extreme? Where a is zero.", clear=True, focus="d"),
                Step(["v(0)=15,\\quad v(6)=15"], "Now the two end points."),
                Why("Speed is the size of v. So $-12$ means speed 12, which is less than 15.", "Speed is the size of the velocity. Minus 12 means speed 12, which is less than 15.", kind="trap"),
                Ans("d", ["\\mathrm{greatest\\ speed}=15\\ \\mathrm{m\\ s^{-1}}", "\\mathrm{at}\\ t=0\\ \\mathrm{and}\\ t=6"], "The greatest speed is 15 metres per second, at the start and at the end."),
            ],
            rule="Differentiate, find the turns, split the journey. Greatest speed: check a equals zero and the ends.",
            say_rule="Pattern rule. Differentiate, find the turns, and split the journey. For greatest speed, check where eigh is zero, and the ends."),
    ],
    outro=Outro(
        recap=[
            ("s, v, a by differentiation", "Differentiate to go from displacement to velocity to acceleration."),
            ("At rest and turning", "At rest means v is zero. A turn also needs a sign change."),
            ("Distance, not displacement", "Split at the turns and add each piece."),
            ("Speeding up: v and a", "Speed increases when v and eigh have the same sign."),
            ("Greatest values", "Set the derivative to zero, then check the ends."),
        ],
        say_recap="Let's recap.",
        stuck=[("Is it s, v or a, and which way do I go?", "First, is it displacement, velocity or acceleration? Differentiate to go forward."),
               ("Is it asking for distance or displacement?", "Second, is it distance or displacement? Distance needs the turns."),
               ("Did I check the end points?", "Third, did I check the end points for a greatest or least value?")],
        say_stuck="When you are stuck, ask three questions.",
        say_final="Now go do the past papers."),
)
