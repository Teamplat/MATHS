from engine.api import *
import math

def tri(pts, names, offs, sides):
    """pts: 3 points; names; offs: label offsets; sides: list of (x,y,text)."""
    L = [Poly(pts, color="c"),
         Pts([(p[0], p[1], n) for p, n in zip(pts, names)], color="y", size=7)]
    for (x, y, t) in sides:
        L.append(Label(x, y, t, color="g", ha="center"))
    return L

# ---- Q1: AB=7, BC=9, AC=12
A1, C1, B1 = (0, 0), (12, 0), (4.667, 5.217)
D1 = Diagram((-2, 14), (-2, 7.5), tri([A1, C1, B1], ["$A$", "$C$", "$B$"], None,
             [(2, 3.2, "$7$"), (9, 3.2, "$9$"), (6, -1.2, "$12$")]), axes=False, equal=True)

# ---- Q2: angle P=32, PR=10, QR=6
P2, R2 = (0, 0), (10, 0)
Qa = (11.294 * math.cos(math.radians(32)), 11.294 * math.sin(math.radians(32)))
Qb = (5.666 * math.cos(math.radians(32)), 5.666 * math.sin(math.radians(32)))
D2 = Diagram((-2, 13), (-2, 8), [Poly([P2, R2, Qa], color="c"), Pts([(0, 0, "$P$"), (10, 0, "$R$")], color="y", size=7),
                                 Pts([(Qa[0], Qa[1], "$Q$")], color="c", size=7),
                                 Poly([P2, R2, Qb], color="p"), Pts([(Qb[0], Qb[1], "$Q'$")], color="p", size=7),
                                 Label(5, -1.3, "$10$", color="g", ha="center"), Label(8.6, 2.2, "$6$", color="g")],
             axes=False, equal=True)

# ---- Q3: PQ=4, PR=6, cos P=7/8
cP = 7 / 8; sP = math.sqrt(1 - cP ** 2)
P3, Q3, R3 = (0, 0), (4, 0), (6 * cP, 6 * sP)
D3 = Diagram((-1, 8), (-1, 6), tri([P3, Q3, R3], ["$P$", "$Q$", "$R$"], None,
             [(2, -0.9, "$4$"), (2.3, 3.2, "$6$"), (6.2, 1.2, "$?$")]), axes=False, equal=True)

# ---- Q4: AB=6, AC=8, B=2theta, C=theta, BC=14/3
B4, C4, A4 = (0, 0), (14 / 3, 0), (-6 / 9, 6 * math.sqrt(80) / 9)
D4 = Diagram((-3, 7), (-1.5, 7.5), tri([B4, C4, A4], ["$B$", "$C$", "$A$"], None,
             [(-1.8, 3.2, "$6$"), (3.4, 3.7, "$8$"), (2.3, -1.2, "$BC$")]) +
             [Label(0.45, 0.3, "$2\\theta$", color="p"), Label(3.2, 0.25, "$\\theta$", color="p")], axes=False, equal=True)

# ---- Q5: bearings
r = math.radians
Ap = (12 * math.sin(r(50)), 12 * math.cos(r(50)))
Bp = (9 * math.sin(r(110)), 9 * math.cos(r(110)))
D5 = Diagram((-3, 13), (-5.5, 11), [Arrow((0, 0), (0, 4.5), color="w", label="$N$"),
                                   Poly([(0, 0), Ap, Bp], color="c"),
                                   Pts([(0, 0, "$O$"), (Ap[0], Ap[1], "$A$"), (Bp[0], Bp[1], "$B$")], color="y", size=7),
                                   Label(2.5, 1.2, "$60^\\circ$", color="p"),
                                   Label(3.2, 7.8, "$12$", color="g"), Label(7.2, -0.8, "$9$", color="g")],
             axes=False, equal=True)

# ---- Q6: AB=x, BC=x+3, B=120
A6, B6, C6 = (-1, 1.73), (0, 0), (5, 0)
D6 = Diagram((-3, 7), (-1.5, 3.5), tri([A6, B6, C6], ["$A$", "$B$", "$C$"], None,
             [(-0.9, 0.5, "$x$"), (2.5, -0.7, "$x+3$"), (2.6, 1.3, "$AC$")]) +
             [Label(0.25, 0.25, "$120^\\circ$", color="p", fs=11)], axes=False, equal=True)

VIDEO = Video(
    id="3.1", title="Triangle Geometry", chip="3.1 · Geometry & Trigonometry",
    hook=Hook("Triangle Geometry", "Sine rule, cosine rule, area, bearings and exact values",
              "Triangle geometry. The sine rule and the cosine rule show up in almost every paper, on Paper 1 and Paper 2. "
              "Sometimes it is a quick six marker, sometimes it is a long Section B question. By the end of this video the rules will feel automatic."),
    plan=Plan("What we'll cover", "Six questions, six types.", [
        ("Cosine rule, area, height", "First, three sides, an obtuse angle, area and height."),
        ("Ambiguous sine rule", "Second, the ambiguous case, where there are two triangles."),
        ("Exact values, no calculator", "Third, exact answers using cosine rule and sine squared plus cosine squared."),
        ("Double angle in a triangle", "Fourth, a hard no calculator question with an angle that is double another."),
        ("Bearings", "Fifth, bearings and a real world decision."),
        ("Algebra and cosine rule", "And last, a long Section B question where the sides are algebra."),
    ]),
    core=[
        Core("Which rule?", "Big idea one. Pick the right rule, and half the question is done.", [
            ("Sine rule: $\\frac{a}{\\sin A}=\\frac{b}{\\sin B}$", "Use the sine rule when you have a side and its opposite angle."),
            ("M:c^2=a^2+b^2-2ab\\cos C", "Use the cosine rule for two sides and the angle between them, or for all three sides."),
            ("Area $=\\frac{1}{2} ab\\sin C$", "And for area, use half a b sine C. The angle must sit between the two sides."),
        ]),
        Core("Two traps", "Big idea two. Two traps that cost marks.", [
            ("Sine rule can give two angles: $\\theta$ and $180^\\circ-\\theta$", "The sine rule can give two angles. The second one is 180 minus the first."),
            ("Cosine rule gives the sign: negative cosine means obtuse", "The cosine rule gives the sign for free. A negative cosine means an obtuse angle."),
        ]),
        Core("Exact values", "Big idea three. For no calculator questions.", [
            ("$\\sin^2\\theta+\\cos^2\\theta=1$", "Sine squared plus cosine squared is one. That turns a cosine into a sine."),
            ("$\\cos2\\theta=2\\cos^2\\theta-1$", "And the double angle formulas link an angle to its double."),
            ("Bearings: from north, clockwise, 3 digits", "Bearings are measured from north, clockwise, with 3 digits."),
        ]),
    ],
    questions=[
        # ------------------------------------------------------------------ Q1
        Question(num=1, kind="Cosine rule, area and height", calc=True,
            q_lines=["In triangle $ABC$, $AB=7$ cm, $BC=9$ cm and $AC=12$ cm.",
                     ("a", "Find angle $ABC$.", 3),
                     ("b", "Find the area of the triangle.", 2),
                     ("c", "Find the shortest distance from $B$ to $AC$.", 3)],
            say_q="In triangle A B C, A B is 7 centimetres, B C is 9 centimetres and A C is 12 centimetres. "
                  "Part a. Find angle A B C. Part b. Find the area of the triangle. Part c. Find the shortest distance from B to A C.",
            plan="Three sides: cosine rule for the angle. Then area from two sides and the angle between. Then area again, to get the height.",
            say_plan="We know three sides, so the cosine rule gives the angle. Then we use that angle in the area formula. And the area gives us the height.",
            diagram=D1,
            beats=[
                Diag("Let me draw it. B is the angle we want, and it faces the longest side.", n=9, focus="a"),
                Step(["\\cos B=\\frac{7^2+9^2-12^2}{2\\times7\\times9}"],
                     "Use the cosine rule. The side opposite the angle, 12, goes on its own with a minus."),
                Why("The side opposite $B$ is $AC$. It is the one that gets subtracted.", "The side opposite the angle is the one we subtract. That is where people mix up.", kind="trap"),
                Step(["=\\frac{-14}{126}=-\\frac{1}{9}"], "That is minus 14 over 126, which is minus one ninth."),
                Step(["B=\\cos^{-1}\\left(-\\frac{1}{9}\\right)"], "Now take the inverse cosine."),
                Why("Calculator in degrees. Press shift, cos, then minus 1 divided by 9.", "Check the calculator is in degrees. Press shift cos, then minus 1 over 9.", kind="gdc"),
                Ans("a", ["B=96.4^\\circ"], "Angle B is 96.4 degrees. It is obtuse, because the cosine was negative."),
                Step(["\\mathrm{Area}=\\frac{1}{2}\\times7\\times9\\times\\sin B"], "Part b. Area is half a b sine C. 7 and 9 are the two sides next to B.", clear=True, focus="b"),
                Why("The angle must be between the two sides you use. Use the unrounded value of $B$.", "The angle must sit between the two sides. And keep the unrounded value of B.", kind="tip"),
                Ans("b", ["\\mathrm{Area}=31.3\\ \\mathrm{cm^2}"], "The area is 31.3 square centimetres."),
                Step(["\\mathrm{Area}=\\frac{1}{2}\\times AC\\times h"], "Part c. Use the area formula again, this time with base A C and the height h.", clear=True, focus="c"),
                Step(["31.30=\\frac{1}{2}\\times12\\times h", "h=\\frac{31.30}{6}"], "Put in the area, and 12 for the base."),
                Why("Use the unrounded area from your calculator to keep the last digit right.", "Use the unrounded area from the calculator. That keeps the last digit safe.", kind="tip"),
                Ans("c", ["h=5.22\\ \\mathrm{cm}"], "The shortest distance is 5.22 centimetres."),
            ],
            rule="Three sides: cosine rule, with the opposite side alone. Area of a triangle: half a b sine C. Same area, different base gives the height.",
            say_rule="Pattern rule. Three sides means cosine rule, with the opposite side on its own. For the height, use the area twice."),

        # ------------------------------------------------------------------ Q2
        Question(num=2, kind="Ambiguous case", calc=True,
            q_lines=["In triangle $PQR$, angle $QPR=32^\\circ$, $PR=10$ cm and $QR=6$ cm.",
                     ("a", "Find the two possible sizes of angle $PQR$.", 4),
                     ("b", "Find the area of the smaller triangle.", 3)],
            say_q="In triangle P Q R, angle Q P R is 32 degrees, P R is 10 centimetres and Q R is 6 centimetres. "
                  "Part a. Find the two possible sizes of angle P Q R. Part b. Find the area of the smaller triangle.",
            plan="Side, opposite angle, and one more side: sine rule. Two answers, theta and 180 minus theta.",
            say_plan="We have a side and its opposite angle, and another side. That is the sine rule, and the word two tells us it is the ambiguous case.",
            diagram=D2,
            beats=[
                Diag("The side Q R swings round like a gate, and cuts the line in two places. So there are two triangles.", n=9, focus="a"),
                Step(["\\frac{\\sin Q}{10}=\\frac{\\sin32^\\circ}{6}"], "Use the sine rule. Angle Q faces 10. The known angle 32 faces 6."),
                Step(["\\sin Q=\\frac{10\\sin32^\\circ}{6}=0.8832"], "Rearrange, and work out the sine."),
                Step(["Q=\\sin^{-1}(0.8832)=62.0^\\circ"], "The calculator gives the acute angle first."),
                Why("Sine is positive in two quadrants. The second answer is $180^\\circ-62.0^\\circ$.", "Sine is positive twice between 0 and 180. The second answer is 180 minus the first.", kind="trap"),
                Step(["Q=180^\\circ-62.0^\\circ=118.0^\\circ"], "That is 118 degrees."),
                Ans("a", ["Q=62.0^\\circ\\ \\mathrm{or}\\ 118.0^\\circ"], "So angle P Q R is 62 degrees or 118 degrees."),
                Step(["R=180^\\circ-32^\\circ-118.0^\\circ=30.0^\\circ"], "Part b. The smaller triangle uses the bigger Q, because that leaves a small angle at R. Angles add to 180.", clear=True, focus="b"),
                Why("Bigger $Q$ means smaller third angle, so a shorter side $PQ$. Check by sketching.", "A bigger angle at Q leaves less angle at R, so P Q is shorter. That is the smaller triangle.", kind="tip"),
                Step(["\\frac{PQ}{\\sin30.0^\\circ}=\\frac{6}{\\sin32^\\circ}", "PQ=5.67"], "Sine rule again for P Q."),
                Step(["\\mathrm{Area}=\\frac{1}{2}\\times10\\times5.666\\times\\sin32^\\circ"], "Area is half a b sine C. The angle 32 sits between 10 and P Q."),
                Ans("b", ["\\mathrm{Area}=15.0\\ \\mathrm{cm^2}"], "The smaller area is 15.0 square centimetres."),
            ],
            rule="Sine rule with a side opposite a known angle, and a short side: two answers, theta and 180 minus theta. Test both.",
            say_rule="Pattern rule. If the word two appears, or the given side is short, use theta and 180 minus theta, and test both."),

        # ------------------------------------------------------------------ Q3
        Question(num=3, kind="Exact values, no calculator", calc=False,
            q_lines=["In triangle $PQR$, $PQ=4$, $PR=6$ and $\\cos\\hat{P}=\\frac{7}{8}$.",
                     ("a", "Find $QR$.", 3),
                     ("b", "Find the exact area of the triangle.", 3),
                     ("c", "Find the exact value of $\\sin\\hat{Q}$.", 3)],
            say_q="In triangle P Q R, P Q is 4, P R is 6, and cosine of angle P is 7 eighths. "
                  "Part a. Find Q R. Part b. Find the exact area of the triangle. Part c. Find the exact value of sine of angle Q.",
            plan="Cosine rule for the side. Sine squared plus cosine squared for sine P. Then area, then sine rule.",
            say_plan="The cosine is given, so the cosine rule gives the side. For the area we need sine, so we use sine squared plus cosine squared equals one.",
            diagram=D3,
            beats=[
                Diag("Here is the triangle.", n=9, focus="a"),
                Step(["QR^2=4^2+6^2-2(4)(6)\\left(\\frac{7}{8}\\right)"], "Cosine rule. The angle P is between 4 and 6, so the cosine goes in directly."),
                Step(["QR^2=16+36-42=10"], "That is 16 plus 36 minus 42. Two times 4 times 6 is 48, and 48 times 7 over 8 is 42."),
                Ans("a", ["QR=\\sqrt{10}"], "So Q R is the square root of 10."),
                Step(["\\sin^2P+\\cos^2P=1", "\\sin P=\\sqrt{1-\\frac{49}{64}}=\\frac{\\sqrt{15}}{8}"], "Part b. We need sine P. Use sine squared plus cosine squared equals one.", clear=True, focus="b"),
                Why("Sine is positive for any angle in a triangle, so take the positive root. Say this.", "Angles in a triangle are between 0 and 180, so sine is positive. Take the positive root.", kind="tip"),
                Step(["\\mathrm{Area}=\\frac{1}{2}\\times4\\times6\\times\\frac{\\sqrt{15}}{8}"], "Now the area formula."),
                Ans("b", ["\\mathrm{Area}=\\frac{3\\sqrt{15}}{2}"], "The area is 3 root 15 over 2."),
                Step(["\\frac{\\sin Q}{6}=\\frac{\\sin P}{\\sqrt{10}}"], "Part c. Sine rule. Q faces 6, and P faces root 10.", clear=True, focus="c"),
                Step(["\\sin Q=\\frac{6\\sqrt{15}}{8\\sqrt{10}}=\\frac{3\\sqrt{15}}{4\\sqrt{10}}", "=\\frac{3}{4}\\sqrt{\\frac{3}{2}}=\\frac{3\\sqrt{6}}{8}"],
                     "Cancel, and root 15 over root 10 is root of 3 over 2. Rationalise to get 3 root 6 over 8."),
                Why("Never write $\\sin^{-1}$ here. The question asks for the sine, not the angle.", "Do not find the angle. The question only asks for the sine.", kind="trap"),
                Ans("c", ["\\sin Q=\\frac{3\\sqrt{6}}{8}"], "So sine Q is 3 root 6 over 8."),
            ],
            rule="Exact answers: use sine squared plus cosine squared to swap cosine and sine. Keep surds, rationalise at the end.",
            say_rule="Pattern rule. For exact values, use sine squared plus cosine squared. Keep surds, and rationalise at the end."),

        # ------------------------------------------------------------------ Q4
        Question(num=4, kind="Double angle in a triangle", calc=False,
            q_lines=["In triangle $ABC$, $AB=6$, $AC=8$, angle $ABC=2\\theta$ and angle $ACB=\\theta$.",
                     ("a", "Show that $\\cos\\theta=\\frac{2}{3}$.", 4),
                     ("b", "Find the exact length of $BC$.", 5),
                     ("c", "Find the exact area of the triangle.", 3)],
            say_q="In triangle A B C, A B is 6, A C is 8, angle A B C is 2 theta and angle A C B is theta. "
                  "Part a. Show that cosine theta equals two thirds. Part b. Find the exact length of B C. Part c. Find the exact area of the triangle.",
            plan="Sine rule links the two angles. Then sin 2 theta equals 2 sin theta cos theta. Then cosine rule for the side.",
            say_plan="Two sides and two angles, theta and double theta. The sine rule will do it, and the double angle formula will help.",
            diagram=D4,
            beats=[
                Diag("The sides are opposite the angles. 6 faces theta, and 8 faces 2 theta.", n=9, focus="a"),
                Step(["\\frac{6}{\\sin\\theta}=\\frac{8}{\\sin2\\theta}"], "Use the sine rule. A B faces theta, and A C faces 2 theta."),
                Step(["6\\sin2\\theta=8\\sin\\theta", "6\\times2\\sin\\theta\\cos\\theta=8\\sin\\theta"], "Cross multiply, and replace sine 2 theta by 2 sine theta cosine theta."),
                Why("Do not cancel $\\sin\\theta$ without saying it is not zero. In a triangle, $\\sin\\theta>0$.", "You can divide by sine theta, because it is not zero in a triangle.", kind="tip"),
                Step(["12\\cos\\theta=8", "\\cos\\theta=\\frac{8}{12}=\\frac{2}{3}"], "Divide by sine theta, then by 12."),
                Ans("a", ["\\cos\\theta=\\frac{2}{3}\\ \\ \\mathrm{shown}"], "So cosine theta is two thirds. Shown."),
                Step(["\\cos2\\theta=2\\cos^2\\theta-1", "=2\\times\\frac{4}{9}-1=-\\frac{1}{9}"], "Part b. We need angle B, which is 2 theta. Use the double angle formula for cosine.", clear=True, focus="b"),
                Step(["8^2=6^2+BC^2-2(6)(BC)\\left(-\\frac{1}{9}\\right)"], "Cosine rule at B. The side 8 is opposite B."),
                Step(["64=36+BC^2+\\frac{4}{3}BC", "3BC^2+4BC-84=0"], "Simplify, and multiply by 3 to clear the fraction."),
                Step(["(3BC-14)(BC+6)=0"], "Factorise."),
                Why("Reject $BC=-6$. A length cannot be negative. Always say why.", "Reject minus 6. A length cannot be negative. This is a mark.", kind="trap"),
                Ans("b", ["BC=\\frac{14}{3}"], "So B C is 14 over 3."),
                Step(["\\sin\\theta=\\sqrt{1-\\frac{4}{9}}=\\frac{\\sqrt{5}}{3}", "\\sin2\\theta=2\\times\\frac{\\sqrt{5}}{3}\\times\\frac{2}{3}=\\frac{4\\sqrt{5}}{9}"],
                     "Part c. We need sine of angle B. First sine theta, then sine 2 theta.", clear=True, focus="c"),
                Step(["\\mathrm{Area}=\\frac{1}{2}\\times6\\times\\frac{14}{3}\\times\\frac{4\\sqrt{5}}{9}"], "Area is half A B times B C times sine B."),
                Ans("c", ["\\mathrm{Area}=\\frac{56\\sqrt{5}}{9}"], "The area is 56 root 5 over 9."),
            ],
            rule="Double angle in a triangle: sine rule, then sin 2 theta equals 2 sin theta cos theta. Reject negative lengths.",
            say_rule="Pattern rule. When one angle is double another, use the sine rule and the double angle formula. Reject negative lengths."),

        # ------------------------------------------------------------------ Q5
        Question(num=5, kind="Bearings", calc=True,
            q_lines=["Two ships leave port $O$. Ship $A$ sails $12$ km on a bearing of $050^\\circ$. Ship $B$ sails $9$ km on a bearing of $110^\\circ$.",
                     ("a", "Find the distance $AB$.", 3),
                     ("b", "Find the bearing of $B$ from $A$.", 4),
                     ("c", "A radar at $O$ has a range of $8$ km. Does the route $AB$ come within range? Justify your answer.", 3)],
            say_q="Two ships leave port O. Ship A sails 12 kilometres on a bearing of 050 degrees. Ship B sails 9 kilometres on a bearing of 110 degrees. "
                  "Part a. Find the distance A B. Part b. Find the bearing of B from A. "
                  "Part c. A radar at O has a range of 8 kilometres. Does the route A B come within range? Justify your answer.",
            plan="Draw the bearings, find the angle at O, then cosine rule, sine rule, and area for the height.",
            say_plan="First the angle at O. The bearings are 50 and 110, so the angle between them is 60 degrees. Then cosine rule, sine rule, and area.",
            diagram=D5,
            beats=[
                Diag("Draw north first. Bearings are measured clockwise from north. The angle between the ships is 110 minus 50, which is 60.", n=9, focus="a"),
                Step(["AB^2=[[c|12]]^2+[[c|9]]^2-2([[c|12]])([[c|9]])\\cos[[y|60^\\circ]]"], "Cosine rule. 12 and 9 are the sides around the 60 degree angle."),
                Step(["AB^2=225-108=117"], "That is 144 plus 81 minus 108."),
                Ans("a", ["AB=10.8\\ \\mathrm{km}"], "So A B is 10.8 kilometres."),
                Step(["\\frac{\\sin A}{9}=\\frac{\\sin60^\\circ}{10.817}", "A=46.1^\\circ"], "Part b. Sine rule for angle O A B. A faces 9.", clear=True, focus="b"),
                Why("Safe to take the acute angle: $OB=9$ is shorter than $AB$, so $A<60^\\circ$.", "This is safe. The side is shorter, so the angle is smaller than 60 and cannot be obtuse.", kind="tip"),
                Step(["\\mathrm{bearing\\ of\\ }O\\ \\mathrm{from}\\ A=050^\\circ+180^\\circ=230^\\circ"], "Now the bearing. From A back to O, it is 50 plus 180."),
                Why("A back bearing is plus or minus 180. Draw a north line at $A$ and mark the angle.", "A back bearing is plus or minus 180. Draw a north line at A.", kind="trap"),
                Step(["230^\\circ-46.1^\\circ=183.9^\\circ"], "B is to the south, so turn back from 230 by the angle 46.1."),
                Ans("b", ["\\mathrm{bearing}=184^\\circ"], "The bearing is 184 degrees, to 3 significant figures."),
                Step(["\\mathrm{Area}=\\frac{1}{2}\\times12\\times9\\times\\sin60^\\circ", "=46.77\\ \\mathrm{km^2}"], "Part c. The shortest distance is the height from O to A B. Start with the area.", clear=True, focus="c"),
                Step(["46.77=\\frac{1}{2}\\times10.817\\times h", "h=8.65\\ \\mathrm{km}"], "Area is half base times height, with base A B."),
                Ans("c", ["8.65>8", "\\mathrm{No,\\ the\\ route\\ stays\\ outside\\ the\\ range}"], "The nearest point is 8.65 kilometres, which is more than 8. So no, it stays out of range."),
            ],
            rule="Bearings: draw north at every point, find the angle, then cosine or sine rule. Back bearing is plus or minus 180.",
            say_rule="Pattern rule. Draw north at every point. A back bearing is plus or minus 180."),

        # ------------------------------------------------------------------ Q6
        Question(num=6, kind="Section B: algebra and cosine rule", calc=False,
            q_lines=["In triangle $ABC$, $AB=x$, $BC=x+3$ and angle $ABC=120^\\circ$.",
                     ("a", "Show that $AC^2=3x^2+9x+9$.", 3),
                     ("b", "Given that $AC=\\sqrt{39}$, find the value of $x$.", 4),
                     ("c", "Find the exact area of the triangle.", 3),
                     ("d", "Find the exact value of $\\sin\\hat{C}$.", 3)],
            say_q="In triangle A B C, A B is x, B C is x plus 3, and angle A B C is 120 degrees. "
                  "Part a. Show that A C squared equals 3 x squared plus 9 x plus 9. "
                  "Part b. Given that A C is the square root of 39, find the value of x. "
                  "Part c. Find the exact area of the triangle. Part d. Find the exact value of sine of angle C.",
            plan="Cosine rule with cosine 120 equal to minus a half. Then solve the quadratic, and reject.",
            say_plan="The sides are in x, so the cosine rule turns into algebra. Cosine of 120 is minus a half, which we must know without a calculator.",
            diagram=D6,
            beats=[
                Diag("Here is the triangle. The angle at B is between A B and B C.", n=9, focus="a"),
                Step(["AC^2=[[c|x]]^2+[[c|(x+3)]]^2-2([[c|x]])([[c|(x+3)]])\\cos[[y|120^\\circ]]"], "Cosine rule. The angle B sits between the two known sides."),
                Why("$\\cos120^\\circ=-\\frac{1}{2}$. Learn the exact values for $30^\\circ$, $45^\\circ$, $60^\\circ$, $120^\\circ$.", "Cosine 120 is minus one half. Know the exact values, because there is no calculator.", kind="tip"),
                Step(["=x^2+x^2+6x+9+x(x+3)", "=3x^2+9x+9"], "Minus 2 times minus a half is plus 1. So we add x times x plus 3. Expand, and collect."),
                Ans("a", ["AC^2=3x^2+9x+9\\ \\ \\mathrm{shown}"], "That is the result. Shown."),
                Step(["3x^2+9x+9=39", "x^2+3x-10=0"], "Part b. Replace A C squared by 39, and divide by 3.", clear=True, focus="b"),
                Step(["(x+5)(x-2)=0"], "Factorise."),
                Why("A length is positive. Write: reject $x=-5$ because $x>0$. That is an R mark.", "Reject minus 5, because a length cannot be negative. Write it, because it is an R mark.", kind="trap"),
                Ans("b", ["x=2"], "So x is 2."),
                Step(["AB=2,\\ \\ BC=5", "\\mathrm{Area}=\\frac{1}{2}\\times2\\times5\\times\\sin120^\\circ"], "Part c. The sides are 2 and 5. Area is half a b sine B.", clear=True, focus="c"),
                Ans("c", ["\\mathrm{Area}=\\frac{5\\sqrt{3}}{2}"], "Sine 120 is root 3 over 2. So the area is 5 root 3 over 2."),
                Step(["\\frac{\\sin C}{2}=\\frac{\\sin120^\\circ}{\\sqrt{39}}"], "Part d. Sine rule. C faces A B, which is 2.", clear=True, focus="d"),
                Step(["\\sin C=\\frac{2\\times\\frac{\\sqrt{3}}{2}}{\\sqrt{39}}=\\frac{\\sqrt{3}}{\\sqrt{39}}=\\frac{1}{\\sqrt{13}}"], "The 2s cancel, and root 3 over root 39 is 1 over root 13."),
                Ans("d", ["\\sin C=\\frac{1}{\\sqrt{13}}"], "So sine C is 1 over root 13."),
            ],
            rule="Sides in x: cosine rule gives a quadratic. Solve it, reject negative lengths, then use exact trig values.",
            say_rule="Pattern rule. Sides in x mean the cosine rule gives a quadratic. Solve it, and reject negative lengths."),
    ],
    outro=Outro(
        recap=[
            ("Cosine rule, area, height", "Three sides: cosine rule. Area is half a b sine C."),
            ("Ambiguous case", "Sine rule can give theta and 180 minus theta."),
            ("Exact values", "Sine squared plus cosine squared, and keep the surds."),
            ("Double angle", "Sine rule, then sine 2 theta, and reject negatives."),
            ("Bearings", "Draw north at every point. Back bearing is plus or minus 180."),
            ("Algebra and cosine rule", "Sides in x give a quadratic. Solve and reject."),
        ],
        say_recap="Let's recap.",
        stuck=[("Which rule: sine, cosine or area?", "First, which rule? Side and opposite angle is sine. Two sides and the angle between is cosine, or area."),
               ("Is there a second answer?", "Second, could there be two answers? Check theta and 180 minus theta, and negative lengths."),
               ("Do I need exact values?", "Third, no calculator? Then use the identities, and keep surds.")],
        say_stuck="When you are stuck, ask three questions.",
        say_final="Now go do the past papers."),
)
