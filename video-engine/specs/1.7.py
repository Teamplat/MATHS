from engine.api import *

D2 = Diagram(xlim=(-1, 6), ylim=(-2, 4), xticks=[0, 2, 4], yticks=[-2, 0, 2, 4], xlabel="Re", ylabel="Im", equal=True,
             layers=[Arrow((0, 0), (2, 3), "y", label="$z$"), Arrow((0, 0), (5, -1), "c", label="$w$"),
                     Arrow((0, 0), (13, 13), "g", label=""), Poly([(0, 0), (2, 3), (5, -1)], color="p")])
D2 = Diagram(xlim=(-1, 6), ylim=(-2, 4), xticks=[0, 2, 4], yticks=[-2, 0, 2, 4], xlabel="Re", ylabel="Im", equal=True,
             layers=[Arrow((0, 0), (2, 3), "y", label="$z$"), Arrow((0, 0), (5, -1), "c", label="$w$"),
                     Poly([(0, 0), (2, 3), (5, -1)], color="p")])

L = "(2-sqrt(4-(x-2)**2))"
U = "(2+sqrt(4-(x-2)**2))"
MN = "((x+%s-abs(x-%s))/2)" % (U, U)
TOP = "((%s+%s+abs(%s-%s))/2)" % (L, MN, L, MN)
D3 = Diagram(xlim=(-1, 5), ylim=(-1, 5), xticks=[0, 2, 4], yticks=[0, 2, 4], xlabel="Re", ylabel="Im", equal=True,
             layers=[Circle(2, 2, 2, color="c"), Curve("x", color="y", x0=-1, x1=5), Shade(TOP, 0, 4, f2=L, color="g"),
                     Pts([(0.586, 0.586, ""), (3.414, 3.414, "")], color="p")])

D4 = Diagram(xlim=(-3, 3), ylim=(-3, 3), xticks=[-2, 0, 2], yticks=[-2, 0, 2], xlabel="Re", ylabel="Im", equal=True,
             layers=[Circle(0, 0, 2, color="c"),
                     Pts([(1.932, -0.518, "$z_0$"), (0.518, 1.932, "$z_1$"), (-1.932, 0.518, "$z_2$"), (-0.518, -1.932, "$z_3$")], color="y"),
                     Poly([(1.932, -0.518), (0.518, 1.932), (-1.932, 0.518), (-0.518, -1.932)], color="g")])

import math
P = [(math.cos(2 * math.pi * k / 5), math.sin(2 * math.pi * k / 5)) for k in range(5)]
D6 = Diagram(xlim=(-1.6, 1.6), ylim=(-1.6, 1.6), xticks=[-1, 0, 1], yticks=[-1, 0, 1], xlabel="Re", ylabel="Im", equal=True,
             layers=[Circle(0, 0, 1, color="c"),
                     Pts([(P[0][0], P[0][1], "$1$"), (P[1][0], P[1][1], "$\\omega$"), (P[2][0], P[2][1], "$\\omega^2$"),
                          (P[3][0], P[3][1], "$\\omega^3$"), (P[4][0], P[4][1], "$\\omega^4$")], color="y"),
                     Poly(P, color="g")])

VIDEO = Video(
    id="1.7", title="Complex Numbers Geometric Representations", chip="1.7 · Number & Algebra",
    hook=Hook("Complex numbers in pictures", "Argand diagrams, polar form, de Moivre, roots and loci",
              "Complex numbers as pictures. This is a Paper 1 favourite, and it is the long Section B question in many years. "
              "You get modulus and argument, powers and roots, trig identities and loci. Every idea is a rotation or a stretch, and by the end it will feel easy."),
    plan=Plan("What we'll cover", "Six questions, in five groups.", [
        ("Polar form, products, quotients", "First, polar and Euler form, with products and quotients."),
        ("Argand diagram, angle and area", "Second, a calculator question on the diagram, the angle and the area."),
        ("Loci and regions", "Third, loci and regions in the Argand plane."),
        ("nth roots of a number", "Fourth, finding roots of a complex number."),
        ("de Moivre and trig identities", "Fifth, trig identities from de Moivre."),
        ("Roots of unity", "And last, a long roots of unity question."),
    ]),
    core=[
        Core("Modulus and argument", "Big idea one. Every complex number is a point, and an arrow from the origin.", [
            ("$|z|=\\sqrt{a^2+b^2}$ and $\\arg z=\\theta$", "The modulus is the length. The argument is the angle from the positive real axis."),
            ("M:z=r(\\cos\\theta+\\mathrm{i}\\sin\\theta)=r\\mathrm{e}^{\\mathrm{i}\\theta}", "So z has three forms, and the Euler form is the shortest."),
            ("Check the quadrant before you trust $\\arctan$", "Always sketch the point first. The calculator gives the wrong angle in two quadrants."),
        ]),
        Core("Multiply, divide, power", "Big idea two. Euler form turns hard algebra into easy rules.", [
            ("$zw$: multiply moduli, add arguments", "Multiply, and the lengths multiply and the angles add."),
            ("$\\frac{z}{w}$: divide moduli, subtract arguments", "Divide, and the lengths divide and the angles subtract."),
            ("M:(r\\mathrm{e}^{\\mathrm{i}\\theta})^n=r^n\\mathrm{e}^{\\mathrm{i}n\\theta}", "That is de Moivre. Power the length, multiply the angle."),
        ]),
        Core("Roots and loci", "Big idea three. Roots make regular polygons, and loci make lines and circles.", [
            ("$z^n=r\\mathrm{e}^{\\mathrm{i}\\theta}$: modulus $r^{1/n}$, arguments $\\frac{\\theta+2k\\pi}{n}$", "The n roots share one modulus, and their angles are spaced evenly."),
            ("$|z-c|=r$ is a circle, centre $c$, radius $r$", "Distance from a fixed point is a circle."),
            ("$|z-p|=|z-q|$ is the perpendicular bisector", "Equal distance from two points is the perpendicular bisector."),
        ]),
    ],
    questions=[
        # ------------------------------------------------------------ Q1
        Question(num=1, kind="Polar form, products and quotients", calc=False,
            q_lines=["The complex numbers $z=-\\sqrt{3}+\\mathrm{i}$ and $w=1-\\mathrm{i}$.",
                     ("a", "Write $z$ and $w$ in the form $r\\mathrm{e}^{\\mathrm{i}\\theta}$, where $-\\pi<\\theta\\leq\\pi$.", 4),
                     ("b", "Find $zw$ and $\\frac{z}{w}$ in the same form.", 3),
                     ("c", "Find the smallest positive integer $n$ such that $\\left(\\frac{z}{w}\\right)^n$ is a positive real number.", 3)],
            say_q="The complex numbers z equals minus root 3 plus i, and w equals 1 minus i. "
                  "Part a. Write z and w in the form r e to the i theta, where theta is greater than minus pi, and at most pi. "
                  "Part b. Find z w, and z over w, in the same form. "
                  "Part c. Find the smallest positive integer n such that z over w, all to the power n, is a positive real number.",
            plan="Find the length and the angle of each. Then multiply or divide the lengths, and add or subtract the angles.",
            say_plan="Get the length and angle of each number. Then products and quotients are just arithmetic on those two things.",
            beats=[
                Step(["|z|=\\sqrt{(-\\sqrt{3})^2+1^2}=\\sqrt{4}=2"], "Part a. The modulus of z. Square both parts, add, and take the square root.", focus="a"),
                Step(["\\tan\\alpha=\\frac{1}{\\sqrt{3}}\\ \\Rightarrow\\ \\alpha=\\frac{\\pi}{6}"], "For the angle, first find the acute angle with the real axis."),
                Why("z is in the second quadrant, since the real part is negative. So $\\arg z=\\pi-\\frac{\\pi}{6}$, not $\\frac{\\pi}{6}$.",
                    "This is where people lose marks. The point is in the second quadrant, so the angle is pi minus pi over 6.", kind="trap"),
                Ans("a", ["z=2\\mathrm{e}^{\\mathrm{i}\\frac{5\\pi}{6}}"], "So z is 2 e to the i 5 pi over 6."),
                Step(["|w|=\\sqrt{1+1}=\\sqrt{2}", "\\arg w=-\\frac{\\pi}{4}"], "For w the modulus is root 2. It is in the fourth quadrant, so the angle is minus pi over 4.", clear=True),
                Ans("a", ["w=\\sqrt{2}\\,\\mathrm{e}^{-\\mathrm{i}\\frac{\\pi}{4}}"], "So w is root 2 e to the minus i pi over 4."),
                Step(["zw=2\\sqrt{2}\\,\\mathrm{e}^{\\mathrm{i}\\left(\\frac{5\\pi}{6}-\\frac{\\pi}{4}\\right)}", "=2\\sqrt{2}\\,\\mathrm{e}^{\\mathrm{i}\\frac{7\\pi}{12}}"],
                     "Part b. Multiply the moduli, and add the angles. 5 pi over 6 minus pi over 4 is 7 pi over 12.", clear=True, focus="b"),
                Step(["\\frac{z}{w}=\\frac{2}{\\sqrt{2}}\\,\\mathrm{e}^{\\mathrm{i}\\left(\\frac{5\\pi}{6}+\\frac{\\pi}{4}\\right)}", "=\\sqrt{2}\\,\\mathrm{e}^{\\mathrm{i}\\frac{13\\pi}{12}}"],
                     "Divide the moduli, and subtract the angles. Minus a minus is a plus, so we get 13 pi over 12."),
                Why("13 pi over 12 is bigger than pi. Take off $2\\pi$ to get $-\\frac{11\\pi}{12}$, to match the required range.",
                    "That angle is bigger than pi, so subtract 2 pi. We get minus 11 pi over 12.", kind="trap"),
                Ans("b", ["zw=2\\sqrt{2}\\,\\mathrm{e}^{\\mathrm{i}\\frac{7\\pi}{12}}", "\\frac{z}{w}=\\sqrt{2}\\,\\mathrm{e}^{-\\mathrm{i}\\frac{11\\pi}{12}}"],
                    "So z w is 2 root 2 e to the i 7 pi over 12, and z over w is root 2 e to the minus i 11 pi over 12."),
                Step(["\\left(\\frac{z}{w}\\right)^n=(\\sqrt{2})^n\\,\\mathrm{e}^{-\\mathrm{i}\\frac{11n\\pi}{12}}"], "Part c. Use de Moivre. Power the modulus, and multiply the angle by n.", clear=True, focus="c"),
                Step(["-\\frac{11n\\pi}{12}=2k\\pi", "11n=-24k"], "Positive real means the angle is a multiple of 2 pi. Not just pi."),
                Why("An angle of $\\pi$ gives a negative real number. Positive real needs a multiple of $2\\pi$.",
                    "A multiple of pi alone also gives negative reals. That is the trap. We need a multiple of 2 pi.", kind="trap"),
                Step(["11\\ \\mathrm{and}\\ 24\\ \\mathrm{share\\ no\\ factor}", "\\Rightarrow\\ n=24"], "11 and 24 share no factor, so n must be a multiple of 24. The smallest is 24."),
                Ans("c", ["n=24"], "So n is 24."),
            ],
            rule="Length and angle first, and check the quadrant. Multiply: lengths multiply, angles add. Positive real means angle is a multiple of 2 pi.",
            say_rule="Pattern rule. Find length and angle, and check the quadrant. Multiply means lengths multiply and angles add. Positive real needs an angle that is a multiple of 2 pi."),

        # ------------------------------------------------------------ Q2
        Question(num=2, kind="Argand diagram, angle and area", calc=True,
            q_lines=["The complex numbers $z=2+3\\mathrm{i}$ and $w=5-\\mathrm{i}$ are represented by points $A$ and $B$ on an Argand diagram. $O$ is the origin.",
                     ("a", "Find $|z|$, $\\arg z$, $|w|$ and $\\arg w$, to 3 significant figures.", 4),
                     ("b", "Find $zw$. Hence show that $\\arg z+\\arg w=\\frac{\\pi}{4}$.", 3),
                     ("c", "Find the size of angle $AOB$, and the area of triangle $OAB$.", 4)],
            say_q="The complex numbers z equals 2 plus 3 i, and w equals 5 minus i, are represented by points A and B on an Argand diagram. O is the origin. "
                  "Part a. Find the modulus and argument of z, and of w, to 3 significant figures. "
                  "Part b. Find z w. Hence show that arg z plus arg w equals pi over 4. "
                  "Part c. Find the size of angle A O B, and the area of triangle O A B.",
            plan="Sketch the points. Angle AOB is the gap between the two arguments. Area is half times the two lengths times sine of the angle.",
            say_plan="Sketch first. The angle at the origin is the difference of the arguments, and the area uses half a b sine C.",
            diagram=D2,
            beats=[
                Diag("Here are z and w as arrows from the origin. The triangle sits between them.", n=3, focus="a"),
                Step(["|z|=\\sqrt{2^2+3^2}=\\sqrt{13}=3.61", "\\arg z=\\arctan\\frac{3}{2}=0.983"], "Part a. Modulus of z, root 13. The argument is inverse tan of 3 over 2.", clear=True),
                Why("Set the calculator to radians. Press shift, then menu, then Angle, then Radian. IB expects radians for arguments.",
                    "Make sure the calculator is in radians. Press shift, menu, Angle, and choose Radian.", kind="gdc"),
                Step(["|w|=\\sqrt{25+1}=\\sqrt{26}=5.10", "\\arg w=\\arctan\\frac{-1}{5}=-0.197"], "For w the modulus is root 26. The argument is negative, because w is below the real axis."),
                Ans("a", ["|z|=3.61,\\ \\arg z=0.983", "|w|=5.10,\\ \\arg w=-0.197"], "So z has modulus 3.61 and argument 0.983. w has modulus 5.10 and argument minus 0.197."),
                Step(["zw=(2+3\\mathrm{i})(5-\\mathrm{i})", "=10-2\\mathrm{i}+15\\mathrm{i}-3\\mathrm{i}^2", "=13+13\\mathrm{i}"], "Part b. Expand the brackets. i squared is minus 1.", clear=True, focus="b"),
                Step(["\\arg(zw)=\\arctan\\frac{13}{13}=\\frac{\\pi}{4}", "\\arg z+\\arg w=\\arg(zw)=\\frac{\\pi}{4}"], "The point 13 plus 13 i sits on the line at 45 degrees. Arguments add when we multiply, so the sum is pi over 4."),
                Why("Do not just add 0.983 and minus 0.197. That gives 0.786, which only approximates the answer. Use the product to show it exactly.",
                    "A decimal sum only approximates the answer. Use the product to get exactly pi over 4.", kind="trap"),
                Ans("b", ["zw=13+13\\mathrm{i}", "\\arg z+\\arg w=\\frac{\\pi}{4}"], "So z w is 13 plus 13 i, and the arguments add to pi over 4."),
                Step(["A\\hat{O}B=\\arg z-\\arg w", "=0.983-(-0.197)=1.18"], "Part c. The angle at O is the gap between the arguments. Subtract, and watch the minus sign.", clear=True, focus="c"),
                Step(["\\mathrm{Area}=\\frac{1}{2}|z||w|\\sin A\\hat{O}B", "=\\frac{1}{2}(3.606)(5.099)\\sin 1.18=8.50"], "Area is half times the two sides times sine of the included angle."),
                Why("Store the full values on the calculator, not rounded ones. Rounded values can give 8.49 instead of 8.50.",
                    "Use the full values stored on the calculator. Rounding early can change the third figure.", kind="tip"),
                Ans("c", ["A\\hat{O}B=1.18", "\\mathrm{Area}=8.50"], "So the angle is 1.18 radians, and the area is 8.50."),
            ],
            rule="Sketch first. Angle between two arrows is the difference of arguments. Area is half times two lengths times sine of the angle.",
            say_rule="Pattern rule. Sketch first. The angle between two arrows is the difference of the arguments. Area is half times two lengths times sine of the angle."),

        # ------------------------------------------------------------ Q3
        Question(num=3, kind="Loci and regions", calc=True,
            q_lines=["The region $R$ in the Argand plane is defined by $|z-2-2\\mathrm{i}|\\leq 2$ and $|z-4\\mathrm{i}|\\geq|z-4|$.",
                     ("a", "Sketch and shade $R$.", 4),
                     ("b", "Find the two complex numbers where the line $|z-4\\mathrm{i}|=|z-4|$ meets the circle $|z-2-2\\mathrm{i}|=2$.", 3),
                     ("c", "Find the least value of $|z|$ for $z$ in $R$, to 3 significant figures.", 2),
                     ("d", "Find the area of $R$.", 2)],
            say_q="The region R in the Argand plane is defined by modulus of z minus 2 minus 2 i is at most 2, and modulus of z minus 4 i is at least modulus of z minus 4. "
                  "Part a. Sketch and shade R. "
                  "Part b. Find the two complex numbers where the line modulus z minus 4 i equals modulus z minus 4 meets the circle modulus z minus 2 minus 2 i equals 2. "
                  "Part c. Find the least value of modulus z, for z in R, to 3 significant figures. Part d. Find the area of R.",
            plan="Read each inequality as a distance. The first is a circle. The second is a perpendicular bisector.",
            say_plan="Turn each inequality into a distance. One is a circle, and the other is a perpendicular bisector.",
            diagram=D3,
            beats=[
                Step(["|z-([[c|2+2\\mathrm{i}]])|\\leq[[y|2]]"], "Part a. Distance from the point 2 plus 2 i is at most 2.", focus="a"),
                Why("Read $|z-c|$ as the distance from $c$. The sign flips: $z-(2+2\\mathrm{i})$ means the centre is $+2+2\\mathrm{i}$.",
                    "Read modulus z minus c as the distance from c. The centre is 2 plus 2 i, and the sign flips.", kind="trap"),
                Diag("So that is a disc, centre 2 comma 2, radius 2. It touches both axes.", n=1),
                Step(["|z-4\\mathrm{i}|\\geq|z-4|"], "The second says z is at least as far from 4 i as from 4."),
                Step(["x^2+(y-4)^2\\geq(x-4)^2+y^2", "-8y\\geq-8x\\ \\Rightarrow\\ y\\leq x"], "Square both sides, write z as x plus y i, and expand. The squares cancel, leaving y at most x."),
                Diag("The boundary is the line y equals x. We keep the part below it.", n=2),
                Ans("a", ["\\mathrm{Half\\ of\\ the\\ disc\\ below\\ the\\ line}\\ y=x"], "So R is the half of the disc below the line y equals x."),
                Step(["y=x:\\ (x-2)^2+(x-2)^2=4", "(x-2)^2=2\\ \\Rightarrow\\ x=2\\pm\\sqrt{2}"], "Part b. Put y equals x into the circle, with centre 2 comma 2.", clear=True, focus="b"),
                Ans("b", ["z=(2+\\sqrt{2})(1+\\mathrm{i})", "z=(2-\\sqrt{2})(1+\\mathrm{i})"], "The numbers are 2 plus root 2, times 1 plus i, and 2 minus root 2, times 1 plus i."),
                Step(["|z|=(2-\\sqrt{2})\\sqrt{2}", "=2\\sqrt{2}-2=0.828"], "Part c. The closest point to the origin is the lower intersection, which is in R. Its modulus is root 2 times 2 minus root 2.", clear=True, focus="c"),
                Why("The nearest point on a disc lies on the line from the origin to the centre. That line is $y=x$, which is the boundary, so it is in $R$.",
                    "The nearest point lies on the line through the origin and the centre. That is y equals x, which is in R.", kind="why"),
                Ans("c", ["0.828"], "So the least modulus is 0.828."),
                Step(["\\mathrm{Area}=\\frac{1}{2}\\pi(2)^2=2\\pi"], "Part d. The line goes through the centre, so it cuts the disc in half.", clear=True, focus="d"),
                Ans("d", ["2\\pi"], "The area is 2 pi."),
            ],
            rule="Modulus of z minus c is a distance. Fixed distance gives a circle. Equal distances give a perpendicular bisector.",
            say_rule="Pattern rule. Modulus of z minus c is a distance. A fixed distance is a circle. Equal distances give a perpendicular bisector."),

        # ------------------------------------------------------------ Q4
        Question(num=4, kind="nth roots of a complex number", calc=False,
            q_lines=["Consider the equation $z^4=8-8\\sqrt{3}\\,\\mathrm{i}$.",
                     ("a", "Write $8-8\\sqrt{3}\\,\\mathrm{i}$ in the form $r\\mathrm{e}^{\\mathrm{i}\\theta}$.", 3),
                     ("b", "Hence solve the equation, giving the four roots in the form $r\\mathrm{e}^{\\mathrm{i}\\theta}$, with $-\\pi<\\theta\\leq\\pi$.", 4),
                     ("c", "The four roots are the vertices of a square. Find its area.", 2),
                     ("d", "Show that the sum of the four roots is zero.", 2)],
            say_q="Consider the equation z to the power 4 equals 8 minus 8 root 3 i. "
                  "Part a. Write 8 minus 8 root 3 i in the form r e to the i theta. "
                  "Part b. Hence solve the equation, giving the four roots in the form r e to the i theta, with theta greater than minus pi and at most pi. "
                  "Part c. The four roots are the vertices of a square. Find its area. "
                  "Part d. Show that the sum of the four roots is zero.",
            plan="Write the right side in polar form. Take the fourth root of the length, and divide the angle by 4, adding a full turn each time.",
            say_plan="Put the right side in polar form. Fourth root the length, divide the angle by 4, and add a full turn for each new root.",
            diagram=D4,
            beats=[
                Step(["r=\\sqrt{8^2+(8\\sqrt{3})^2}=\\sqrt{256}=16", "\\tan\\alpha=\\sqrt{3}\\ \\Rightarrow\\ \\alpha=\\frac{\\pi}{3}"], "Part a. The modulus is 16. The acute angle has tan equal to root 3, so it is pi over 3.", focus="a"),
                Why("The point is in the fourth quadrant, since the imaginary part is negative. So $\\theta=-\\frac{\\pi}{3}$.",
                    "The imaginary part is negative, so we are below the axis. The angle is minus pi over 3.", kind="trap"),
                Ans("a", ["8-8\\sqrt{3}\\,\\mathrm{i}=16\\,\\mathrm{e}^{-\\mathrm{i}\\frac{\\pi}{3}}"], "So it is 16 e to the minus i pi over 3."),
                Step(["z^4=16\\,\\mathrm{e}^{\\mathrm{i}\\left(-\\frac{\\pi}{3}+2k\\pi\\right)}"], "Part b. Add 2 k pi to the angle. Without it we lose three of the four roots.", clear=True, focus="b"),
                Step(["z=16^{\\frac{1}{4}}\\,\\mathrm{e}^{\\mathrm{i}\\left(-\\frac{\\pi}{12}+\\frac{k\\pi}{2}\\right)}", "=2\\,\\mathrm{e}^{\\mathrm{i}\\left(-\\frac{\\pi}{12}+\\frac{k\\pi}{2}\\right)}"], "Take the fourth root of 16, which is 2, and divide the whole angle by 4."),
                Why("Roots are always spaced by $\\frac{2\\pi}{n}$. Here that is $\\frac{\\pi}{2}$, so each root is a quarter turn from the last.",
                    "Roots are spaced evenly. Here, a quarter turn apart.", kind="tip"),
                Step(["k=0:\\ -\\frac{\\pi}{12}\\quad k=1:\\ \\frac{5\\pi}{12}", "k=2:\\ \\frac{11\\pi}{12}\\quad k=3:\\ \\frac{17\\pi}{12}\\to-\\frac{7\\pi}{12}"], "Now k equals 0 to 3. The last angle is over pi, so subtract 2 pi to get minus 7 pi over 12."),
                Ans("b", ["z=2\\mathrm{e}^{-\\mathrm{i}\\frac{\\pi}{12}},\\ 2\\mathrm{e}^{\\mathrm{i}\\frac{5\\pi}{12}}", "2\\mathrm{e}^{\\mathrm{i}\\frac{11\\pi}{12}},\\ 2\\mathrm{e}^{-\\mathrm{i}\\frac{7\\pi}{12}}"], "The four roots are 2 e to the minus i pi over 12, 2 e to the i 5 pi over 12, 2 e to the i 11 pi over 12, and 2 e to the minus i 7 pi over 12."),
                Diag("Here they are on a circle of radius 2. They form a square.", n=3, focus="c"),
                Step(["\\mathrm{Diagonal}=2r=4", "\\mathrm{Area}=\\frac{1}{2}d^2=\\frac{1}{2}(4)^2=8"], "Part c. The diagonal of the square is the diameter, which is 4. Area is half the diagonal squared.", clear=True),
                Ans("c", ["8"], "The area is 8."),
                Step(["z_2=2\\mathrm{e}^{\\mathrm{i}\\left(\\theta_0+\\pi\\right)}=-z_0"], "Part d. Opposite roots are a half turn apart. Adding pi to the angle flips the sign.", clear=True, focus="d"),
                Step(["z_0+z_2=0,\\quad z_1+z_3=0", "\\Rightarrow\\ z_0+z_1+z_2+z_3=0"], "So the roots cancel in pairs, and the sum is zero."),
                Ans("d", ["\\mathrm{Sum\\ of\\ the\\ roots}=0"], "The sum is zero."),
            ],
            rule="For z to the n: root the modulus, divide the angle by n, and add 2 pi over n each time. The roots form a regular polygon and sum to zero.",
            say_rule="Pattern rule. For z to the n, root the length, divide the angle by n, and add 2 pi over n each time. The roots make a regular polygon, and they sum to zero."),

        # ------------------------------------------------------------ Q5
        Question(num=5, kind="de Moivre and trig identities", calc=False,
            q_lines=["Let $z=\\cos\\theta+\\mathrm{i}\\sin\\theta$.",
                     ("a", "Use de Moivre's theorem and the binomial theorem to show that $\\cos4\\theta=8\\cos^4\\theta-8\\cos^2\\theta+1$.", 5),
                     ("b", "Hence solve $8\\cos^4\\theta-8\\cos^2\\theta+1=0$ for $0<\\theta<\\pi$.", 3),
                     ("c", "Hence show that $\\cos^2\\frac{\\pi}{8}=\\frac{2+\\sqrt{2}}{4}$.", 4)],
            say_q="Let z equal cos theta plus i sin theta. "
                  "Part a. Use de Moivre's theorem and the binomial theorem to show that cos 4 theta equals 8 cos to the 4 theta, minus 8 cos squared theta, plus 1. "
                  "Part b. Hence solve 8 cos to the 4 theta, minus 8 cos squared theta, plus 1 equals zero, for theta between 0 and pi. "
                  "Part c. Hence show that cos squared of pi over 8 equals 2 plus root 2, over 4.",
            plan="Expand z to the 4 two ways. De Moivre gives cos 4 theta. The binomial theorem gives powers of cos and sin. Match real parts.",
            say_plan="Expand z to the 4 in two ways, and match the real parts. After that, the identity does the rest.",
            beats=[
                Step(["z^4=\\cos4\\theta+\\mathrm{i}\\sin4\\theta"], "Part a. First way, de Moivre. Multiply the angle by 4.", focus="a"),
                Step(["z^4=(c+\\mathrm{i}s)^4", "=c^4+4c^3(\\mathrm{i}s)+6c^2(\\mathrm{i}s)^2+4c(\\mathrm{i}s)^3+(\\mathrm{i}s)^4"], "Second way, the binomial theorem. Write c for cos theta and s for sin theta. The coefficients are 1, 4, 6, 4, 1."),
                Why("Use $\\mathrm{i}^2=-1$, $\\mathrm{i}^3=-\\mathrm{i}$, $\\mathrm{i}^4=1$. Sign errors here are the common slip.",
                    "i squared is minus 1, i cubed is minus i, and i to the 4 is 1. Watch the signs.", kind="trap"),
                Step(["\\mathrm{Re}:\\ \\cos4\\theta=c^4-6c^2s^2+s^4"], "Take real parts of both. Only the even powers of i survive.", clear=True),
                Step(["s^2=1-c^2:", "c^4-6c^2(1-c^2)+(1-c^2)^2"], "We need everything in cos. So replace s squared with 1 minus c squared."),
                Step(["=c^4-6c^2+6c^4+1-2c^2+c^4"], "Expand each part."),
                Ans("a", ["\\cos4\\theta=8\\cos^4\\theta-8\\cos^2\\theta+1"], "Collect terms, and we get 8 c to the 4, minus 8 c squared, plus 1. That is the result."),
                Step(["8\\cos^4\\theta-8\\cos^2\\theta+1=\\cos4\\theta=0"], "Part b. The left side is exactly cos 4 theta, from part a. So we solve cos 4 theta equals zero.", clear=True, focus="b"),
                Step(["4\\theta=\\frac{\\pi}{2},\\frac{3\\pi}{2},\\frac{5\\pi}{2},\\frac{7\\pi}{2}"], "Cos is zero at odd multiples of pi over 2. For theta between 0 and pi, 4 theta runs from 0 to 4 pi."),
                Why("The range for $4\\theta$ is $0$ to $4\\pi$. Divide by 4 only at the end, or you will lose solutions.",
                    "The range for 4 theta is 0 to 4 pi. Find all of those first, then divide by 4.", kind="trap"),
                Ans("b", ["\\theta=\\frac{\\pi}{8},\\frac{3\\pi}{8},\\frac{5\\pi}{8},\\frac{7\\pi}{8}"], "So theta is pi over 8, 3 pi over 8, 5 pi over 8, and 7 pi over 8."),
                Step(["u=\\cos^2\\theta:\\ 8u^2-8u+1=0", "u=\\frac{8\\pm\\sqrt{64-32}}{16}=\\frac{2\\pm\\sqrt{2}}{4}"], "Part c. Treat cos squared theta as u. It is a quadratic. Use the formula.", clear=True, focus="c"),
                Step(["\\cos^2\\frac{\\pi}{8}\\ \\mathrm{and}\\ \\cos^2\\frac{3\\pi}{8}\\ \\mathrm{are\\ the\\ two\\ values}"], "Pi over 8 and 3 pi over 8 give the two values of u. Which is which?"),
                Why("Pi over 8 is a small angle, so cos is close to 1. Cos squared is the bigger value, which is the one with the plus.",
                    "Pi over 8 is small, so cosine is near 1. That is the bigger value, the one with the plus.", kind="why"),
                Ans("c", ["\\cos^2\\frac{\\pi}{8}=\\frac{2+\\sqrt{2}}{4}"], "So cos squared of pi over 8 is 2 plus root 2, over 4."),
            ],
            rule="Expand z to the n two ways: de Moivre, and the binomial theorem. Match real or imaginary parts. Then use hence to solve and get exact values.",
            say_rule="Pattern rule. Expand z to the n in two ways, de Moivre and the binomial theorem. Match real or imaginary parts. Then use hence to solve and find exact values."),

        # ------------------------------------------------------------ Q6
        Question(num=6, kind="Roots of unity (long question)", calc=True,
            q_lines=["Let $\\omega=\\mathrm{e}^{\\mathrm{i}\\frac{2\\pi}{5}}$.",
                     ("a", "Show that $1+\\omega+\\omega^2+\\omega^3+\\omega^4=0$.", 3),
                     ("b", "Hence show that $\\cos\\frac{2\\pi}{5}+\\cos\\frac{4\\pi}{5}=-\\frac{1}{2}$.", 4),
                     ("c", "Show that $1+\\omega=2\\cos\\frac{\\pi}{5}\\,\\mathrm{e}^{\\mathrm{i}\\frac{\\pi}{5}}$.", 3),
                     ("d", "The points $1,\\omega,\\dots,\\omega^4$ form a regular pentagon. Find its area.", 3)],
            say_q="Let omega equal e to the i 2 pi over 5. "
                  "Part a. Show that 1 plus omega plus omega squared plus omega cubed plus omega to the 4 equals zero. "
                  "Part b. Hence show that cos 2 pi over 5, plus cos 4 pi over 5, equals minus a half. "
                  "Part c. Show that 1 plus omega equals 2 cos pi over 5, times e to the i pi over 5. "
                  "Part d. The points 1, omega, up to omega to the 4, form a regular pentagon. Find its area.",
            plan="Omega is a fifth root of 1. Powers of omega are equally spaced on the unit circle, and they add to zero.",
            say_plan="Omega is a fifth root of one. Its powers sit evenly on the unit circle, and the sum of them is zero.",
            diagram=D6,
            beats=[
                Step(["\\omega^5=\\mathrm{e}^{\\mathrm{i}2\\pi}=1"], "Part a. Omega to the 5 is e to the 2 pi i, which is 1.", focus="a"),
                Step(["S=1+\\omega+\\omega^2+\\omega^3+\\omega^4", "=\\frac{1-\\omega^5}{1-\\omega}=\\frac{0}{1-\\omega}=0"], "This is a geometric series with ratio omega. The sum formula gives 1 minus omega to the 5, over 1 minus omega."),
                Why("Omega is not 1, so $1-\\omega\\neq0$. Say that, and the division is allowed.",
                    "Omega is not 1, so we are not dividing by zero. Write that down for the mark.", kind="tip"),
                Ans("a", ["1+\\omega+\\omega^2+\\omega^3+\\omega^4=0"], "So the sum is zero."),
                Diag("Here are the five points on the unit circle. They form a regular pentagon.", n=3, focus="b"),
                Step(["\\omega^4=\\overline{\\omega},\\quad \\omega^3=\\overline{\\omega^2}"], "Part b. Look at the diagram. Omega to the 4 is the reflection of omega, so it is the conjugate. Omega cubed is the conjugate of omega squared.", clear=True),
                Step(["\\mathrm{Re}(\\omega)=\\mathrm{Re}(\\omega^4)=\\cos\\frac{2\\pi}{5}", "\\mathrm{Re}(\\omega^2)=\\mathrm{Re}(\\omega^3)=\\cos\\frac{4\\pi}{5}"], "Conjugates share the same real part."),
                Step(["1+2\\cos\\frac{2\\pi}{5}+2\\cos\\frac{4\\pi}{5}=0"], "Take real parts of the zero sum from part a."),
                Ans("b", ["\\cos\\frac{2\\pi}{5}+\\cos\\frac{4\\pi}{5}=-\\frac{1}{2}"], "Move the 1 across and divide by 2. The result is minus a half."),
                Step(["1+\\omega=\\mathrm{e}^{\\mathrm{i}\\frac{\\pi}{5}}\\left(\\mathrm{e}^{-\\mathrm{i}\\frac{\\pi}{5}}+\\mathrm{e}^{\\mathrm{i}\\frac{\\pi}{5}}\\right)"], "Part c. Take out the half angle, e to the i pi over 5. Check: the powers give 1 and omega.", clear=True, focus="c"),
                Step(["\\mathrm{e}^{-\\mathrm{i}\\phi}+\\mathrm{e}^{\\mathrm{i}\\phi}=2\\cos\\phi", "\\Rightarrow\\ 1+\\omega=2\\cos\\frac{\\pi}{5}\\,\\mathrm{e}^{\\mathrm{i}\\frac{\\pi}{5}}"], "The two exponentials are conjugates, so the imaginary parts cancel and we get 2 cos."),
                Why("Factoring out the half angle is the standard trick for any sum of two unit complex numbers.",
                    "Factor out the half angle. This works for the sum of any two unit complex numbers.", kind="tip"),
                Ans("c", ["1+\\omega=2\\cos\\frac{\\pi}{5}\\,\\mathrm{e}^{\\mathrm{i}\\frac{\\pi}{5}}"], "So that is shown."),
                Step(["\\mathrm{Triangle}:\\ \\frac{1}{2}(1)(1)\\sin\\frac{2\\pi}{5}"], "Part d. Split the pentagon into 5 triangles from the origin. Each has two sides of 1, and an angle of 2 pi over 5.", clear=True, focus="d"),
                Step(["\\mathrm{Area}=5\\times\\frac{1}{2}\\sin\\frac{2\\pi}{5}=2.38"], "Multiply by 5. Radians on the calculator."),
                Ans("d", ["\\mathrm{Area}=\\frac{5}{2}\\sin\\frac{2\\pi}{5}=2.38"], "The area is 5 over 2 sin 2 pi over 5, which is 2.38."),
            ],
            rule="Roots of unity add to zero and sit evenly on the unit circle. Take real parts to get trig results. Factor the half angle for a sum of two.",
            say_rule="Pattern rule. Roots of unity add to zero, and sit evenly on the unit circle. Take real parts for trig results. Factor out the half angle for a sum of two."),
    ],
    outro=Outro(
        recap=[("Polar form, products, quotients", "Length and angle, and check the quadrant. Multiply lengths and add angles."),
               ("Argand diagram, angle and area", "Angle between arrows is a difference. Area is half a b sine C."),
               ("Loci and regions", "Modulus is a distance. Circle or perpendicular bisector."),
               ("nth roots", "Root the length, divide the angle, add a full turn over n."),
               ("de Moivre and trig identities", "Expand two ways and match real or imaginary parts."),
               ("Roots of unity", "They sum to zero, and make a regular polygon.")],
        say_recap="Here is the recap.",
        stuck=[("Can I sketch it, and which quadrant?", "First. Can you sketch the point, and which quadrant is it in?"),
               ("Is it an angle thing? Use Euler form.", "Second. Is it about angles and lengths? Then use Euler form."),
               ("Is it a distance? Then it is a circle or a line.", "Third. Is it a distance? Then think circle, or perpendicular bisector.")],
        say_stuck="If you get stuck, ask yourself three questions.",
        say_final="Now go do the past papers."),
)
