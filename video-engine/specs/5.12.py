from engine.api import *

D2 = Diagram(xlim=(-0.5, 4.5), ylim=(-1, 6), xticks=[0, 1, 2, 3, 4], yticks=[0, 2, 4, 6], xlabel="t", ylabel="s",
             layers=[Curve("x**3-6*x**2+9*x", color="c", x0=0, x1=4, label="$s$"),
                     Pts([(1, 4, "$4$"), (3, 0, "$0$"), (4, 4, "$4$")], color="y")])

VIDEO = Video(
    id="5.12", title="Kinematics II", chip="5.12 Kinematics II",
    hook=Hook("Kinematics II", "Integration, constants, distance and mixed questions",
              "Kinematics, part two. Here we go backwards, from acceleration to velocity to displacement. "
              "This turns up in almost every Paper 2 and often in Paper 1, usually with a distance versus displacement trap. "
              "By the end it will feel easy."),
    plan=Plan("What we'll cover", "Five questions.", [
        ("Acceleration to velocity to displacement", "First, integrating with constants from conditions."),
        ("Distance versus displacement", "Second, why we split at the turning points."),
        ("Distance using the absolute value", "Third, using the calculator on the absolute value of v."),
        ("Trig kinematics, exact", "Fourth, an exact trig question without a calculator."),
        ("Long mixed question", "And last, a Section B style question that mixes everything."),
    ]),
    core=[
        Core("Going backwards: integrate", "Big idea one.", [
            ("M:a\\ \\to\\ v\\ \\to\\ s\\ \\ \\mathrm{by\\ integrating}", "Integrate acceleration to get velocity, and velocity to get displacement."),
            ("Every integral needs a $+C$", "Always add a constant. Then use a given condition to find it."),
            ("Conditions like $v(0)=5$ or $s(0)=2$", "Conditions such as v of 0 equals 5 give the constant."),
        ]),
        Core("Displacement or distance?", "Big idea two. Two different questions.", [
            ("Displacement $=\\int v\\,\\mathrm{d}t$", "Displacement is the plain integral of v. Backwards counts as negative."),
            ("Distance $=\\int |v|\\,\\mathrm{d}t$", "Distance is the integral of the absolute value of v. Everything counts as positive."),
            ("Find where $v=0$, split there", "Find where v is zero, and split the journey there."),
        ]),
        Core("Speed and rest", "Big idea three.", [
            ("At rest: $v=0$", "At rest means v is zero."),
            ("Speed increases when $v$ and $a$ have the same sign", "Speed increases when v and a have the same sign."),
        ]),
    ],
    questions=[
        # ------------------------------------------------------------ Q1
        Question(num=1, kind="Acceleration to velocity to displacement", calc=False,
            q_lines=["A particle moves in a straight line. Its acceleration is $a=6t-4$ m s$^{-2}$, for $t\\geq 0$.",
                     "When $t=0$, the velocity is $5$ m s$^{-1}$ and the displacement is $2$ m.",
                     ("a", "Find an expression for the velocity $v$.", 3),
                     ("b", "Find an expression for the displacement $s$.", 3),
                     ("c", "Show that the particle never comes to rest.", 3)],
            say_q="A particle moves in a straight line. Its acceleration is a equals 6 t minus 4 metres per second squared, for t at least 0. "
                  "When t equals 0, the velocity is 5 metres per second and the displacement is 2 metres. "
                  "Part a. Find an expression for the velocity v. Part b. Find an expression for the displacement s. "
                  "Part c. Show that the particle never comes to rest.",
            plan="Integrate a to get v, add C, use v of 0. Integrate again for s.",
            say_plan="Integrate twice. Each time add a constant, and use the condition to find it.",
            beats=[
                Step(["v=\\int a\\,\\mathrm{d}t=\\int(6t-4)\\,\\mathrm{d}t", "v=3t^2-4t+C"], "Part a. Integrate the acceleration. Add one to the power and divide.", focus="a"),
                Why("Never forget the $+C$. It is a mark.", "This is where people lose marks. Never forget the plus C.", kind="trap"),
                Step(["v(0)=5:\\quad 0-0+C=5", "C=5"], "Use v of 0 equals 5. Put t equals 0 in."),
                Ans("a", ["v=3t^2-4t+5"], "So v is 3 t squared minus 4 t plus 5."),
                Step(["s=\\int v\\,\\mathrm{d}t=t^3-2t^2+5t+D"], "Part b. Integrate again. A new constant, D.", clear=True, focus="b"),
                Step(["s(0)=2:\\quad D=2"], "Use s of 0 equals 2."),
                Ans("b", ["s=t^3-2t^2+5t+2"], "So s is t cubed minus 2 t squared plus 5 t plus 2."),
                Step(["v=0:\\quad 3t^2-4t+5=0", "\\Delta=(-4)^2-4(3)(5)=-44"], "Part c. At rest means v is zero. Check the discriminant.", clear=True, focus="c"),
                Why("Discriminant below zero means no real solutions. Write that sentence.", "A negative discriminant means no real solutions. Write that in words.", kind="tip"),
                Ans("c", ["\\Delta<0\\ \\Rightarrow\\ v\\neq 0", "\\mathrm{never\\ at\\ rest}"], "The discriminant is negative, so v is never zero. The particle never rests."),
            ],
            rule="a to v to s: integrate, add C, use the condition each time.",
            say_rule="Pattern rule. To go from a to v to s, integrate, add a constant, and use the condition each time."),

        # ------------------------------------------------------------ Q2
        Question(num=2, kind="Displacement versus distance", calc=False,
            q_lines=["A particle moves in a straight line for $0\\leq t\\leq 4$. Its velocity is $v=3t^2-12t+9$ m s$^{-1}$.",
                     "The particle starts at the origin, so $s(0)=0$.",
                     ("a", "Find the times when the particle is at rest.", 3),
                     ("b", "Find the displacement from the start when $t=4$.", 3),
                     ("c", "Find the total distance travelled in the 4 seconds.", 4)],
            say_q="A particle moves in a straight line for t from 0 to 4. Its velocity is v equals 3 t squared minus 12 t plus 9 metres per second. "
                  "The particle starts at the origin. "
                  "Part a. Find the times when the particle is at rest. Part b. Find the displacement from the start when t equals 4. "
                  "Part c. Find the total distance travelled in the 4 seconds.",
            plan="At rest: v is zero. Displacement: integrate. Distance: split at the rests and add the sizes.",
            say_plan="Rest means v is zero. Displacement is one integral. Distance means splitting at the rests.",
            diagram=D2,
            beats=[
                Step(["3t^2-12t+9=0", "t^2-4t+3=0", "(t-1)(t-3)=0"], "Part a. Set v to zero. Divide by 3 and factorise.", focus="a"),
                Ans("a", ["t=1\\ \\mathrm{and}\\ t=3"], "The particle is at rest when t is 1 and when t is 3."),
                Step(["s=\\int v\\,\\mathrm{d}t=t^3-6t^2+9t+C", "s(0)=0\\ \\Rightarrow\\ C=0"], "Part b. Integrate, and use s of 0 equals 0.", clear=True, focus="b"),
                Step(["s(4)=64-96+36=4"], "Put t equals 4 in."),
                Ans("b", ["s(4)=4\\ \\mathrm{m}"], "The displacement is 4 metres."),
                Diag("Here is the graph of s. The particle goes out, comes back to the start, and goes out again.", n=2, focus="c"),
                Step(["s(1)=1-6+9=4", "s(3)=27-54+27=0"], "Part c. Find the position at each rest.", clear=True),
                Why("Displacement 4 is not the distance. The particle turned round twice.", "Displacement is not distance. The particle turned round twice.", kind="trap"),
                Step(["0\\to 1:\\ \\ 4\\ \\mathrm{m}", "1\\to 3:\\ \\ |0-4|=4\\ \\mathrm{m}", "3\\to 4:\\ \\ 4-0=4\\ \\mathrm{m}"], "Add the size of each leg. First 4, then back 4, then out 4 again."),
                Ans("c", ["\\mathrm{distance}=4+4+4=12\\ \\mathrm{m}"], "Total distance is 12 metres."),
            ],
            rule="Distance: find where v=0, work out s at each, add the sizes of the legs.",
            say_rule="Pattern rule. For distance, find where v is zero, find s at each, and add the sizes of the legs."),

        # ------------------------------------------------------------ Q3
        Question(num=3, kind="Distance with the absolute value", calc=True,
            q_lines=["A particle moves in a straight line. For $0\\leq t\\leq 5$ its velocity is $v=8-2\\mathrm{e}^{t/2}$ m s$^{-1}$.",
                     "At $t=0$ the particle is at the origin.",
                     ("a", "Find the time when the particle is at rest.", 3),
                     ("b", "Find the displacement at $t=5$.", 3),
                     ("c", "Find the distance travelled in the first 5 seconds.", 3)],
            say_q="A particle moves in a straight line. For t from 0 to 5, its velocity is v equals 8 minus 2 e to the power t over 2 metres per second. "
                  "At t equals 0 the particle is at the origin. "
                  "Part a. Find the time when the particle is at rest. Part b. Find the displacement at t equals 5. "
                  "Part c. Find the distance travelled in the first 5 seconds.",
            plan="Calculator allowed: solve v equals 0, integrate v for displacement, integrate the absolute value for distance.",
            say_plan="With a calculator, every part is a quick menu job. Solve, integrate, then integrate the absolute value.",
            beats=[
                Step(["8-2\\mathrm{e}^{t/2}=0", "\\mathrm{e}^{t/2}=4"], "Part a. Set v to zero and rearrange.", focus="a"),
                Why("Menu, Solve, Numerical Solve. Type 8 minus 2 e to the power x over 2, equals 0. Or use logs: t is 2 ln 4.", "On the calculator, open numerical solve, and type the equation. Or use logs, t equals 2 natural log 4.", kind="gdc"),
                Ans("a", ["t=2\\ln 4=2.77\\ \\mathrm{s}\\ (3\\ \\mathrm{s.f.})"], "The particle is at rest at t equals 2.77 seconds."),
                Step(["s(5)=\\int_0^5(8-2\\mathrm{e}^{t/2})\\,\\mathrm{d}t"], "Part b. Displacement is the plain integral from 0 to 5.", clear=True, focus="b"),
                Why("Menu, Analysis, Integral. Lower 0, upper 5. Type the function. Result: minus 4.73.", "On the calculator, choose the definite integral. Lower 0, upper 5, type the function.", kind="gdc"),
                Ans("b", ["s(5)=-4.73\\ \\mathrm{m}"], "The displacement is minus 4.73 metres. It ended behind the start."),
                Step(["\\mathrm{distance}=\\int_0^5\\left|8-2\\mathrm{e}^{t/2}\\right|\\mathrm{d}t"], "Part c. For distance, put the absolute value inside the integral.", clear=True, focus="c"),
                Why("Distance is not 4.73. The velocity changed sign at 2.77, so the absolute value matters.", "The velocity changed sign, so the answer is not 4.73. The absolute value matters.", kind="trap"),
                Why("Type abs of the function, using the abs key in the integral. Result 25.1.", "Use the absolute value key inside the integral. Lower 0, upper 5.", kind="gdc"),
                Ans("c", ["\\mathrm{distance}=25.1\\ \\mathrm{m}"], "The distance is 25.1 metres."),
            ],
            rule="Distance = integral of |v|. Displacement = integral of v. Check the sign change.",
            say_rule="Pattern rule. Distance is the integral of the absolute value of v. Displacement is the integral of v."),

        # ------------------------------------------------------------ Q4
        Question(num=4, kind="Trig kinematics, exact", calc=False,
            q_lines=["A particle moves in a straight line. Its acceleration is $a=-4\\sin 2t$ m s$^{-2}$, for $t\\geq 0$.",
                     "At $t=0$, $v=3$ and $s=0$.",
                     ("a", "Show that $v=2\\cos 2t+1$.", 3),
                     ("b", "Find the first time that the particle is at rest.", 3),
                     ("c", "Find the exact distance travelled from $t=0$ to $t=\\pi$.", 5)],
            say_q="A particle moves in a straight line. Its acceleration is a equals minus 4 sine 2 t, for t at least 0. "
                  "At t equals 0, v equals 3 and s equals 0. "
                  "Part a. Show that v equals 2 cosine 2 t plus 1. Part b. Find the first time that the particle is at rest. "
                  "Part c. Find the exact distance travelled from t equals 0 to t equals pi.",
            plan="Integrate the trig, find C. Rest means v is zero. Distance: split at the rests.",
            say_plan="Integrate, use the condition, then solve for rest. Distance means we split where v is zero.",
            beats=[
                Step(["v=\\int-4\\sin 2t\\,\\mathrm{d}t=2\\cos 2t+C"], "Part a. Integrate. The integral of sine 2 t is minus a half cosine 2 t.", focus="a"),
                Why("Divide by the inside number 2. This is the chain rule backwards.", "Divide by the number inside, the 2. It is the chain rule in reverse.", kind="trap"),
                Step(["v(0)=3:\\quad 2\\cos 0+C=3", "2+C=3\\ \\Rightarrow\\ C=1"], "Use v of 0 equals 3. Cosine 0 is 1."),
                Ans("a", ["v=2\\cos 2t+1"], "So v is 2 cosine 2 t plus 1, as required."),
                Step(["2\\cos 2t+1=0", "\\cos 2t=-\\frac{1}{2}", "2t=\\frac{2\\pi}{3}\\ \\Rightarrow\\ t=\\frac{\\pi}{3}"], "Part b. Set v to zero. Cosine is minus a half at 2 pi over 3. Halve it.", clear=True, focus="b"),
                Ans("b", ["t=\\frac{\\pi}{3}"], "The first rest is at t equals pi over 3."),
                Step(["s=\\sin 2t+t+D,\\quad s(0)=0\\Rightarrow D=0"], "Part c. Integrate v to get s. The constant is zero.", clear=True, focus="c"),
                Step(["v=0:\\ t=\\frac{\\pi}{3},\\ \\frac{2\\pi}{3}"], "The other rest in range is at 4 pi over 3 divided by 2, which is 2 pi over 3."),
                Step(["s\\left(\\frac{\\pi}{3}\\right)=\\frac{\\sqrt{3}}{2}+\\frac{\\pi}{3}", "s\\left(\\frac{2\\pi}{3}\\right)=-\\frac{\\sqrt{3}}{2}+\\frac{2\\pi}{3}", "s(\\pi)=\\pi"], "Find s at each turning time, and at pi."),
                Why("Exact means surds and pi, not decimals. Use the exact values of sine.", "Exact means surds and pi, so no decimals.", kind="trap"),
                Step(["\\mathrm{leg\\ 1}=\\frac{\\sqrt{3}}{2}+\\frac{\\pi}{3}", "\\mathrm{leg\\ 2}=\\sqrt{3}-\\frac{\\pi}{3}", "\\mathrm{leg\\ 3}=\\frac{\\sqrt{3}}{2}+\\frac{\\pi}{3}"], "Leg sizes. Out, then back, then out again. Each is a positive size."),
                Ans("c", ["\\mathrm{distance}=2\\sqrt{3}+\\frac{\\pi}{3}"], "Add them. The surds make 2 root 3, and the pi terms give pi over 3."),
            ],
            rule="Integrate trig, divide by the inside number. Distance: split where v=0.",
            say_rule="Pattern rule. When you integrate trig, divide by the number inside. For distance, split where v is zero."),

        # ------------------------------------------------------------ Q5
        Question(num=5, kind="Long mixed question", calc=True,
            q_lines=["A particle P moves in a line with velocity $v=2t^2-14t+20$ m s$^{-1}$, $t\\geq 0$. When $t=0$, $s=3$ m.",
                     ("a", "Find $t$ when $a=0$, and $v$ then.", 4),
                     ("b", "Find an expression for $s$.", 3),
                     ("c", "Find the distance travelled in the first 6 s.", 3),
                     ("d", "Find when the speed of P is increasing.", 4)],
            say_q="A particle P moves in a straight line. Its velocity is v equals 2 t squared minus 14 t plus 20 metres per second, for t at least 0. "
                  "When t equals 0, P is 3 metres from the origin O, with s equals 3. "
                  "Part a. Find the time when the acceleration is zero, and the velocity then. "
                  "Part b. Find an expression for s. Part c. Find the distance travelled in the first 6 seconds. "
                  "Part d. Find the times when the speed of P is increasing.",
            plan="Differentiate for a, integrate for s, integrate the absolute value for distance, and compare signs of v and a.",
            say_plan="This one mixes everything. Differentiate for acceleration, integrate for s, and compare signs for speed.",
            beats=[
                Step(["a=\\frac{\\mathrm{d}v}{\\mathrm{d}t}=4t-14", "4t-14=0\\ \\Rightarrow\\ t=\\frac{7}{2}"], "Part a. Differentiate v to get acceleration, then set it to zero.", focus="a"),
                Step(["v\\left(\\frac{7}{2}\\right)=2(12.25)-14(3.5)+20", "=24.5-49+20=-4.5"], "Put t equals 3.5 into v."),
                Ans("a", ["t=3.5,\\quad v=-4.5\\ \\mathrm{m\\ s^{-1}}"], "Acceleration is zero at t equals 3.5, and the velocity there is minus 4.5."),
                Step(["s=\\int v\\,\\mathrm{d}t=\\frac{2}{3}t^3-7t^2+20t+C", "s(0)=3\\ \\Rightarrow\\ C=3"], "Part b. Integrate v, then use s of 0 equals 3.", clear=True, focus="b"),
                Ans("b", ["s=\\frac{2}{3}t^3-7t^2+20t+3"], "So s is two thirds t cubed, minus 7 t squared, plus 20 t, plus 3."),
                Step(["v=2(t-2)(t-5)", "v=0:\\ t=2,\\ t=5"], "Part c. Distance needs the rest times. Factorise v.", clear=True, focus="c"),
                Why("Menu, Analysis, Integral, with abs of v. Lower 0, upper 6. Result 30.", "On the calculator, integrate the absolute value of v from 0 to 6.", kind="gdc"),
                Step(["\\int_0^6\\left|2t^2-14t+20\\right|\\mathrm{d}t=30"], "The calculator gives 30."),
                Why("Check with legs: 17.3 out, 9.0 back, 3.7 out again. These add to 30.", "A quick check by legs gives the same answer. Out, back, then out again.", kind="tip"),
                Ans("c", ["\\mathrm{distance}=30\\ \\mathrm{m}"], "The distance is 30 metres."),
                Step(["v<0\\ \\mathrm{for}\\ 2<t<5,\\quad v>0\\ \\mathrm{otherwise}", "a<0\\ \\mathrm{for}\\ t<3.5,\\quad a>0\\ \\mathrm{for}\\ t>3.5"], "Part d. Speed increases when v and a have the same sign. Find the signs of each.", clear=True, focus="d"),
                Why("Same sign means speeding up. Opposite signs means slowing down.", "Same sign means speeding up. Opposite signs mean slowing down.", kind="tip"),
                Step(["2<t<3.5:\\ v<0,\\ a<0\\ \\checkmark", "t>5:\\ v>0,\\ a>0\\ \\checkmark"], "Check the overlaps. Both negative between 2 and 3.5. Both positive after 5."),
                Ans("d", ["2<t<3.5\\quad\\mathrm{and}\\quad t>5"], "The speed is increasing for t between 2 and 3.5, and for t above 5."),
            ],
            rule="Differentiate v for a, integrate for s. Speed increases when v and a have the same sign.",
            say_rule="Pattern rule. Differentiate for acceleration, integrate for displacement. Speed increases when v and a have the same sign."),
    ],
    outro=Outro(
        recap=[
            ("a to v to s with constants", "Integrate, add C, use the condition each time."),
            ("Displacement versus distance", "Displacement is the integral of v. Distance splits at the rests."),
            ("Distance by calculator", "Integrate the absolute value of v."),
            ("Exact trig kinematics", "Divide by the inside number, keep exact values."),
            ("Mixed long questions", "Rest means v zero. Speed up means v and a same sign."),
        ],
        say_recap="Let's recap.",
        stuck=[("Do I need displacement or distance?", "First, do I need displacement or distance?"),
               ("Where does v equal zero?", "Second, where does v equal zero, so I can split the journey?"),
               ("Did I use the condition to find C?", "Third, did I use the condition to find the constant?")],
        say_stuck="When you are stuck, ask three questions.",
        say_final="Now go do the past papers."),
)
