from engine.api import *

# ---------------------------------------------------------------- diagrams
# Q4: flat sketch of a point, its closest point on a line, and its reflection
D4 = Diagram(xlim=(0, 10), ylim=(0, 6.4), axes=False, layers=[
    Arrow((0.6, 3.2), (9.4, 3.2), color="c", label="$L$"),
    Pts([(5, 5.6, "$P$")], color="y"),
    VLine(5, 3.2, 5.6, color="y", dashed=True),
    Pts([(5, 3.2, "$Q$")], color="g"),
    VLine(5, 0.8, 3.2, color="p", dashed=True),
    Pts([(5, 0.8, "$P'$")], color="p"),
])

# Q6: pyramid (oblique 3D, x towards viewer)
D6 = Diagram((-4, 5), (-1.6, 4.4), axes=False, equal=True, layers=[
    Poly3([(1, 2, 1), (3, 3, 1), (1, 4, 2)], "c", 0.25, None),
    Pts3([(1, 2, 1, "$A$"), (3, 3, 1, "$B$"), (1, 4, 2, "$C$")], "c"),
    Pts3([(2, -2, 4, "$D$")], "y"),
    Vec3((2, -2, 4), (1, 2, 1), "y", None, 2, True),
    Vec3((2, -2, 4), (1, 0, 0), "g", None, 3, True),
    Pts3([(1, 0, 0, "$H$")], "g"),
])

# Q7: two skew lines and the common perpendicular
D7 = Diagram((-3, 7), (-1, 11.5), axes=False, equal=True, layers=[
    Vec3((0, -2, 0), (4.5, 7, 9), "c", "$L_1$", 3),
    Vec3((1, 0, 11), (7, 3, 5), "p", "$L_2$", 3),
    Pts3([(3, 4, 6, "$C$"), (5, 2, 7, "$D$")], "y"),
    Vec3((3, 4, 6), (5, 2, 7), "g", None, 3, True),
])

VIDEO = Video(
    id="3.7", title="Vectors and Planes", chip="3.7 · Geometry & Trigonometry",
    hook=Hook("Vectors and Planes", "Lines, planes, cross products and angles in 3D",
              "Vectors and planes. This is the big three D topic. It shows up in almost every Paper 1 and Paper 2, "
              "often as a long question worth up to twenty marks. But there are only a few moves. Learn them once."),
    plan=Plan("What we'll cover", "Here are the question types we will work through.", [
        ("Plane from three points, area", "One. A plane through three points, and the area of a triangle."),
        ("Line meets plane, angles", "Two and three. Where a line meets a plane, intersecting lines, and the angles."),
        ("Closest point, reflection", "Four. The closest point on a line, and a reflection."),
        ("Three planes", "Five. Three planes, and the line they share."),
        ("Pyramid, skew lines, distance", "Six and seven. A pyramid, then skew lines and the shortest distance."),
    ]),
    core=[
        Core("Lines and intersections", "Big idea one. A line is a point plus a direction.", [
            ("M:\\mathbf{r}=\\mathbf{a}+t\\,\\mathbf{d}", "A point eigh, plus t lots of a direction d."),
            ("Lines meet: equate coordinates, solve two, check the third", "To find where lines meet, equate coordinates. Solve two, then check the third."),
        ]),
        Core("Dot product and cross product", "Big idea two. Two products do most of the work.", [
            ("M:\\mathbf{a}\\cdot\\mathbf{b}=|\\mathbf{a}||\\mathbf{b}|\\cos\\theta", "The dot product gives angles. Zero means perpendicular."),
            ("The cross product is perpendicular to both: a normal", "The cross product is perpendicular to both vectors. That gives a normal, and areas."),
        ]),
        Core("Planes and angles", "Big idea three. A plane is a normal and a point.", [
            ("M:ax+by+cz=d,\\ \\ \\mathbf{n}=(a,b,c)", "In Cartesian form, the numbers in front of x, y, z are the normal."),
            ("Line with line, plane with plane: cos. Line with plane: sin", "Line and line, or plane and plane, use cosine. Line and plane uses sine."),
        ]),
    ],
    questions=[
        # ============================================================== Q1
        Question(num=1, kind="Plane through three points", calc=False,
            q_lines=[r"The points are $A(3,2,-1)$, $B(0,0,1)$ and $C(2,1,-1)$.",
                     ("a", r"Find $\overrightarrow{AB}\times\overrightarrow{AC}$.", 3),
                     ("b", r"Find the area of triangle $ABC$.", 2),
                     ("c", r"Find the Cartesian equation of plane $ABC$.", 3)],
            say_q="The points are eigh 3, 2, minus 1. B 0, 0, 1. And C 2, 1, minus 1. "
                  "Part a. Find the cross product of eigh B and eigh C. "
                  "Part b. Find the area of triangle eigh B C. "
                  "Part c. Find the Cartesian equation of plane eigh B C.",
            plan="Two edge vectors, cross product gives the normal, one point fixes the plane.",
            say_plan="We want a plane. So we need a normal. Two edge vectors, a cross product, then one point.",
            beats=[
                Step([r"\overrightarrow{AB}=@col{0,0,1}-@col{3,2,-1}=@col{-3,-2,2}"],
                     "Part a. First the edge vectors. Vector eigh B is B minus eigh.", focus="a"),
                Why("Always end point minus start point. Reversed, every sign flips.",
                    "This is where people lose a mark. End minus start, never the other way.", kind="trap"),
                Step([r"\overrightarrow{AC}=@col{2,1,-1}-@col{3,2,-1}=@col{-1,-1,0}"],
                     "Same for eigh C. Minus 1, minus 1, 0."),
                Step([r"@col{-3,-2,2}\times@col{-1,-1,0}=@col{2,-2,1}"],
                     "Now the cross product. Top is y z minus z y. Middle is z x minus x z. Bottom is x y minus y x.", clear=True),
                Why("Check: dot your answer with $\\overrightarrow{AB}$. It must be zero. Here: $-6+4+2=0$.",
                    "Free check. Dot it with eigh B. Minus 6 plus 4 plus 2 is zero. Good.", kind="tip"),
                Ans("a", [r"\overrightarrow{AB}\times\overrightarrow{AC}=@col{2,-2,1}"], "The cross product is 2, minus 2, 1."),
                Step([r"\mathrm{Area}=\frac{1}{2}\sqrt{4+4+1}=\frac{3}{2}"],
                     "Part b. A triangle is half the length of the cross product. Root 9 is 3. So three halves.", clear=True, focus="b"),
                Ans("b", [r"\mathrm{Area}=\frac{3}{2}"], "The area is three halves."),
                Step([r"2x-2y+z=d", r"A:\ \ 6-4-1=[[g|1]]"],
                     "Part c. The cross product is the normal, so 2, minus 2, 1 go in front of x, y, z. Put in point eigh to find d.", clear=True, focus="c"),
                Why("Check with B: $0-0+1=1$. If it fails, your normal or d is wrong.",
                    "Check with B. Zero minus zero plus 1 is 1. It matches.", kind="tip"),
                Ans("c", [r"2x-2y+z=1"], "The plane is 2 x minus 2 y plus z equals 1."),
            ],
            rule="Plane through 3 points: two edge vectors, cross product is the normal, substitute a point.",
            say_rule="Pattern rule. Plane through three points. Two edge vectors, cross product, then substitute a point."),

        # ============================================================== Q2
        Question(num=2, kind="Line meets plane, angle between them", calc=True,
            q_lines=[r"$L:\ \dfrac{x-1}{2}=\dfrac{y+2}{-1}=\dfrac{z-3}{2}$,   $\Pi:\ 3x-2y+z=20$",
                     ("a", r"Write down a vector equation of $L$.", 2),
                     ("b", r"Find where $L$ meets $\Pi$.", 3),
                     ("c", r"Find the acute angle between $L$ and $\Pi$.", 3)],
            say_q="The line L: x minus 1 over 2, equals y plus 2 over minus 1, equals z minus 3 over 2. The plane pi: 3 x minus 2 y plus z equals 20. "
                  "Part a. Write down a vector equation of L. "
                  "Part b. Find where L meets the plane. "
                  "Part c. Find the acute angle between the line and the plane.",
            plan="Cartesian line to vector line. Substitute into the plane. For the angle use sine.",
            say_plan="Turn the line into x, y, z in terms of t. Put that into the plane. And for the angle, remember it is sine.",
            beats=[
                Step([r"\frac{x-1}{2}=\frac{y+2}{-1}=\frac{z-3}{2}=[[c|t]]", r"x=1+2t,\ \ y=-2-t,\ \ z=3+2t"],
                     "Part a. Set everything equal to t, then rearrange for x, y and z.", focus="a"),
                Why("Bottoms are the direction. The point flips sign: $y+2$ means $y=-2$.",
                    "Trap. The bottoms are the direction. The point flips sign. Y plus 2 means y equals minus 2.", kind="trap"),
                Ans("a", [r"\mathbf{r}=@col{1,-2,3}+t@col{2,-1,2}"], "So r equals 1, minus 2, 3, plus t times 2, minus 1, 2."),
                Step([r"3(1+2t)-2(-2-t)+(3+2t)=20", r"10+10t=20\ \Rightarrow[[g|\ t=1]]"],
                     "Part b. Put the x, y, z of the line into the plane equation. Ten plus ten t equals 20. So t is 1.", clear=True, focus="b"),
                Why("GDC: menu, Algebra, Solve. Type the equation, comma t. It checks your arithmetic.",
                    "On the GDC, press menu, then Algebra, then Solve. Type the equation, comma t.", kind="gdc"),
                Ans("b", [r"t=1\ \Rightarrow\ (3,\ -3,\ 5)"], "Put t equals 1 back in. The point is 3, minus 3, 5."),
                Step([r"\sin\theta=\frac{|\mathbf{d}\cdot\mathbf{n}|}{|\mathbf{d}||\mathbf{n}|}"],
                     "Part c. Line and plane. Sine of the angle, using the line direction and the plane normal.", clear=True, focus="c"),
                Why("Sine, not cosine. Cosine gives $27^\\circ$, the angle to the normal. Wrong angle.",
                    "Trap. Cosine would give 27 degrees. That is the angle to the normal, not the plane.", kind="trap"),
                Step([r"\mathbf{d}\cdot\mathbf{n}=6+2+2=10,\ \ |\mathbf{d}|=3,\ \ |\mathbf{n}|=\sqrt{14}", r"\sin\theta=\frac{10}{3\sqrt{14}}"],
                     "Direction 2, minus 1, 2. Normal 3, minus 2, 1. Dot product 10. Lengths 3 and root 14."),
                Ans("c", [r"\theta=\sin^{-1}(0.8909)=63.0^\circ"], "Inverse sine, in degree mode. 63 degrees."),
            ],
            rule="Line meets plane: substitute the line into the plane. Line and plane angle: sine.",
            say_rule="Pattern rule. Line meets plane: put the line into the plane. Angle between line and plane: sine."),

        # ============================================================== Q3
        Question(num=3, kind="Intersecting lines with an unknown", calc=False,
            q_lines=[r"$L_1:\ \mathbf{r}=(1,0,4)+s(2,1,-2)$",
                     r"$L_2:\ \mathbf{r}=(3,-1,k)+t(2,3,6)$",
                     ("a", r"The lines intersect. Find $k$ and the point of intersection.", 6),
                     ("b", r"Find the acute angle between the lines.", 4)],
            say_q="L one: r equals the vector 1, 0, 4, plus s times the vector 2, 1, minus 2. "
                  "L two: r equals the vector 3, minus 1, k, plus t times the vector 2, 3, 6. "
                  "Part a. The lines intersect. Find k and the point of intersection. "
                  "Part b. Find the acute angle between the lines. Leave it as an inverse cosine.",
            plan="Equate coordinates. Solve x and y first, then z gives k.",
            say_plan="The unknown k is only in the z equation. So solve x and y first, then use z.",
            beats=[
                Step([r"x:\ \ 1+2s=3+2t", r"y:\ \ s=-1+3t", r"z:\ \ 4-2s=k+6t"],
                     "Part a. Intersect means one point on both lines. So make x, y and z equal.", focus="a"),
                Step([r"1+2(-1+3t)=3+2t\ \Rightarrow[[g|\ t=1]]", r"s=-1+3=[[g|2]]"],
                     "Put the y equation into x. We get t equals 1, so s equals 2."),
                Step([r"z:\ \ 4-2(2)=k+6(1)\ \Rightarrow[[g|\ k=-6]]"],
                     "Now z. Four minus four is zero, equals k plus 6. So k is minus 6."),
                Why("Any other k fails the z equation. Then the lines are skew: not parallel, never meeting.",
                    "Twist. Any other k fails the z equation. Then the lines are skew.", kind="tip"),
                Ans("a", [r"k=-6,\ \ \mathrm{point}\ (5,\ 2,\ 0)"], "So k is minus 6. Put s equals 2 into the first line, and the point of intersection is 5, 2, 0."),
                Step([r"\cos\theta=\frac{|\mathbf{d}_1\cdot\mathbf{d}_2|}{|\mathbf{d}_1||\mathbf{d}_2|}", r"\mathbf{d}_1\cdot\mathbf{d}_2=4+3-12=[[r|-5]]"],
                     "Part b. Cosine of the angle between the directions. The dot product is 4 plus 3 minus 12, which is minus 5.",
                     clear=True, focus="b"),
                Why("The question says acute, so use the positive 5. Negative gives the obtuse angle.",
                    "The question says acute. So use positive 5. A negative would give the obtuse angle.", kind="trap"),
                Step([r"|\mathbf{d}_1|=3,\ \ |\mathbf{d}_2|=\sqrt{4+9+36}=7", r"\cos\theta=\frac{5}{21}"],
                     "The lengths are 3 and 7. Both clean. So cosine theta is 5 over 21."),
                Ans("b", [r"\theta=\cos^{-1}\!\left(\frac{5}{21}\right)"], "The angle is inverse cosine of 5 over 21. No calculator, so leave it."),
            ],
            rule="Lines meet: equate coordinates, solve two, check the third. Angle between lines: cos, positive.",
            say_rule="Pattern rule. Lines meet: equate coordinates, solve two, check the third. Angle between lines: cosine, and keep it positive."),

        # ============================================================== Q4
        Question(num=4, kind="Closest point on a line, reflection", calc=False,
            q_lines=[("a", r"The line $L$ passes through $A(2,1,0)$ and $B(3,3,2)$. Find a vector equation of $L$.", 2),
                     ("b", r"The point $P$ is $(6,3,5)$. Find $Q$ on $L$ so $PQ$ is perpendicular to $L$.", 5),
                     ("c", r"Find the distance from $P$ to $L$, and the reflection of $P$ in $L$.", 4)],
            say_q="Part a. The line L passes through eigh 2, 1, 0 and B 3, 3, 2. Find a vector equation of L. "
                  "Part b. The point P is 6, 3, 5. Find Q on L so that P Q is perpendicular to L. "
                  "Part c. Find the distance from P to L, and the reflection of P in L.",
            plan="General point Q on the line, then PQ dot the direction equals zero.",
            say_plan="We want the closest point. So take a general point Q on the line and force P Q to be perpendicular to it.",
            diagram=D4,
            beats=[
                Step([r"\overrightarrow{AB}=@col{1,2,2}"],
                     "Part a. The direction is B minus eigh, which is 1, 2, 2. Start at eigh and add t lots of it.", focus="a"),
                Ans("a", [r"\mathbf{r}=@col{2,1,0}+t@col{1,2,2}"], "So r equals 2, 1, 0, plus t times 1, 2, 2."),
                Diag("Part b. Here is the picture. Q is where P drops straight down onto the line.", n=2, focus="b"),
                Step([r"Q=(2+t,\ 1+2t,\ 2t)", r"\overrightarrow{PQ}=(t-4,\ 2t-2,\ 2t-5)"],
                     "A general point Q has x, y, z in terms of t. P Q is Q minus P."),
                Step([r"\overrightarrow{PQ}\cdot(1,2,2)=0", r"(t-4)+2(2t-2)+2(2t-5)=0", r"9t-18=0\ \Rightarrow[[g|\ t=2]]"],
                     "Perpendicular means dot product zero. Dot with the direction of the line. That gives t equals 2."),
                Why("Dot with the direction of $L$. Not a position vector.",
                    "Trap. Use the direction of the line in the dot product. Not a position vector.", kind="trap"),
                Diag("Put t equals 2 in, and Q is on the picture.", n=2),
                Ans("b", [r"Q=(4,\ 5,\ 4)"], "So Q is 4, 5, 4."),
                Step([r"\overrightarrow{PQ}=(-2,\ 2,\ -1)", r"|\overrightarrow{PQ}|=\sqrt{4+4+1}=3"],
                     "Part c. The shortest distance is the length of P Q. Root 9 is 3.", clear=True, focus="c"),
                Diag("For the reflection, go the same distance on the other side.", n=2),
                Step([r"\overrightarrow{OP'}=\overrightarrow{OP}+2\overrightarrow{PQ}", r"=(6,3,5)+2(-2,2,-1)=(2,7,3)"],
                     "Q is the midpoint of P and P prime. So go from P to Q, and then once more.", clear=True),
                Ans("c", [r"\mathrm{distance}=3,\ \ P'=(2,\ 7,\ 3)"], "The distance is 3, and P prime is 2, 7, 3."),
            ],
            rule="Closest point on a line: general point Q, then PQ dot direction equals zero.",
            say_rule="Pattern rule. Closest point on a line. General point Q. Then P Q dot the direction is zero."),

        # ============================================================== Q5
        Question(num=5, kind="Three planes and their line of intersection", calc=True,
            q_lines=[r"$\Pi_1:\ x+2y-z=3$, $\Pi_2:\ 2x-y+3z=1$, $\Pi_3:\ 3x+y+2z=k$",
                     ("a", r"Find the line $L$ where $\Pi_1$ and $\Pi_2$ meet.", 4),
                     ("b", r"Find $k$ so $L$ lies in $\Pi_3$. Describe the planes if not.", 3),
                     ("c", r"For $\Pi_4:\ x+y+3z=6$, find where $\Pi_1$, $\Pi_2$, $\Pi_4$ meet.", 2)],
            say_q="Plane pi 1: x plus 2 y minus z equals 3. Plane pi 2: 2 x minus y plus 3 z equals 1. Plane pi 3: 3 x plus y plus 2 z equals k. "
                  "Part a. Find the line L where planes 1 and 2 meet. "
                  "Part b. Find k so that L lies in plane 3. Describe the planes if it does not. "
                  "Part c. For plane pi 4, x plus y plus 3 z equals 6, find where planes 1, 2 and 4 meet.",
            plan="Two planes meet in a line: cross the normals. Then test that line in the third plane.",
            say_plan="Two planes meet in a line, and its direction is perpendicular to both normals. So, a cross product. Then test the third plane.",
            beats=[
                Step([r"@col{1,2,-1}\times@col{2,-1,3}=@col{5,-5,-5}\ \sim@col{1,-1,-1}"],
                     "Part a. The line is perpendicular to both normals, so cross them. Then divide by 5.", focus="a"),
                Why("Divide by a common factor to keep numbers small. Any multiple of the direction works.",
                    "Divide by 5 to keep numbers small. Any multiple works.", kind="tip"),
                Step([r"[[c|z=0]]:\ x+2y=3,\ 2x-y=1", r"x=1,\ y=1"],
                     "We need one point on both planes. Set z equals 0, and solve the two equations left.", clear=True),
                Ans("a", [r"\mathbf{r}=@col{1,1,0}+\lambda@col{1,-1,-1}"], "The line is r equals 1, 1, 0, plus lambda times 1, minus 1, minus 1."),
                Step([r"3(1+\lambda)+(1-\lambda)+2(-\lambda)=k", r"3+3\lambda+1-\lambda-2\lambda=[[g|4]]"],
                     "Part b. Put the line into plane 3. Look. Every lambda cancels, and we get 4.", clear=True, focus="b"),
                Why("Because $\\mathbf{n}_3=\\mathbf{n}_1+\\mathbf{n}_2$. Plane 3 is parallel to $L$, and holds it only when $k=4$.",
                    "That is no accident. The third normal is the sum of the first two.", kind="why"),
                Ans("b", [r"k=4", r"k\neq4:\ \text{no common point}"],
                    "So k is 4. Any other k, and the three planes have no common point. They form a triangular prism."),
                Step([r"x+2y-z=3", r"2x-y+3z=1", r"x+y+3z=6"],
                     "Part c. Three equations, three unknowns. GDC time.", clear=True, focus="c"),
                Why("Menu, Algebra, Solve System of Equations. Pick 3 equations, type them in, read x, y, z.",
                    "On the GDC press menu, Algebra, Solve System of Equations. Choose 3 equations and type them in.", kind="gdc"),
                Ans("c", [r"\left(-\frac{1}{3},\ \frac{7}{3},\ \frac{4}{3}\right)"], "The point is minus one third, seven thirds, four thirds."),
            ],
            rule="Two planes: cross the normals for the line. Third plane: substitute that line in.",
            say_rule="Pattern rule. Two planes give a line, direction is the cross product of the normals. For a third plane, substitute the line."),

        # ============================================================== Q6
        Question(num=6, kind="Pyramid: plane, foot, volume, angle", calc=True,
            q_lines=[r"Pyramid with $A(1,2,1)$, $B(3,3,1)$, $C(1,4,2)$, $D(2,-2,4)$.",
                     ("a", r"Show that plane $ABC$ is $x-2y+4z=1$.", 4),
                     ("b", r"Find the volume of the pyramid.", 6),
                     ("c", r"Find the angle between plane $ABC$ and $z=0$.", 3)],
            say_q="A pyramid has vertices eigh 1, 2, 1. B 3, 3, 1. C 1, 4, 2. And D 2, minus 2, 4. "
                  "Part a. Show that plane eigh B C is x minus 2 y plus 4 z equals 1. "
                  "Part b. Find the volume of the pyramid. "
                  "Part c. Find the angle between plane eigh B C and the plane z equals 0.",
            plan="Cross product for the plane and base. Foot H gives the height. Volume is a third base times height.",
            say_plan="Long one, so break it up. The cross product gives the plane and the base area. The foot H gives the height. Then the volume.",
            diagram=D6,
            beats=[
                Diag("Here is the pyramid. The base is the triangle, and D is the apex.", n=3, focus="a"),
                Step([r"\overrightarrow{AB}=(2,1,0),\ \ \overrightarrow{AC}=(0,2,1)"],
                     "Part a. Two edge vectors in the base."),
                Step([r"@col{2,1,0}\times@col{0,2,1}=@col{1,-2,4}"],
                     "Cross product. That gives the normal, 1, minus 2, 4.", clear=True),
                Why("GDC: menu, Matrix and Vector, Vector, Cross Product. Use it to check your hand working.",
                    "On the GDC, menu, Matrix and Vector, Vector, Cross Product. Use it to check.", kind="gdc"),
                Step([r"x-2y+4z=d", r"A:\ \ 1-4+4=[[g|1]]"],
                     "The numbers go in front of x, y, z. Point eigh gives d equals 1."),
                Ans("a", [r"x-2y+4z=1"], "So the plane is x minus 2 y plus 4 z equals 1. As given."),
                Diag("Part b. We need the height. The dashed green line goes from D straight down to the plane, meeting it at H.", n=2, focus="b"),
                Step([r"\mathbf{r}=(2,-2,4)+\mu(1,-2,4)", r"(2+\mu)-2(-2-2\mu)+4(4+4\mu)=1", r"22+21\mu=1\ \Rightarrow[[g|\ \mu=-1]]"],
                     "Perpendicular to the plane means the direction is the normal. Put the line into the plane. Mew is minus 1.", clear=True),
                Step([r"H=(2-1,\ -2+2,\ 4-4)=(1,0,0)", r"h=|\overrightarrow{DH}|=|(-1,2,-4)|=\sqrt{21}"],
                     "Put mew equals minus 1 in. H is 1, 0, 0. The height is the length of D H, root 21.", clear=True),
                Step([r"\mathrm{base}=\frac{1}{2}\sqrt{1+4+16}=\frac{\sqrt{21}}{2}"],
                     "The base is half the length of the cross product."),
                Why("Height is the perpendicular D to H. Not the slanted edge D to A.",
                    "Trap. Use D H as the height, not the slanted edge.", kind="trap"),
                Step([r"V=\frac{1}{3}\times\frac{\sqrt{21}}{2}\times\sqrt{21}=\frac{7}{2}"],
                     "A third, times base, times height. Root 21 times root 21 is 21. So seven halves."),
                Ans("b", [r"V=\frac{7}{2}=3.5"], "The volume is three and a half."),
                Step([r"\cos\theta=\frac{|(1,-2,4)\cdot(0,0,1)|}{\sqrt{21}\times 1}=\frac{4}{\sqrt{21}}", r"\theta=\cos^{-1}(0.8729)"],
                     "Part c. Plane and plane, so cosine of the normals. The normal of z equals 0 is 0, 0, 1.", clear=True, focus="c"),
                Ans("c", [r"\theta=29.2^\circ"], "The angle is 29.2 degrees."),
            ],
            rule="Pyramid: cross product for base and plane, foot of perpendicular for height, then one third base times height.",
            say_rule="Pattern rule. Pyramid. Cross product for the base and plane. Perpendicular foot for the height. Volume is a third, base, height."),

        # ============================================================== Q7
        Question(num=7, kind="Skew lines and shortest distance", calc=False,
            q_lines=[r"$L_1:\ \mathbf{r}=(1,0,2)+s(1,2,2)$,  $L_2:\ \mathbf{r}=(3,1,9)+t(2,1,-2)$",
                     ("a", r"Show that $L_1$ and $L_2$ are skew.", 5),
                     ("b", r"Find the plane containing $L_1$, parallel to $L_2$.", 4),
                     ("c", r"Hence find the distance between the lines.", 5)],
            say_q="L one: r equals the vector 1, 0, 2, plus s times the vector 1, 2, 2. "
                  "L two: r equals the vector 3, 1, 9, plus t times the vector 2, 1, minus 2. "
                  "Part a. Show that L one and L two are skew. "
                  "Part b. Find the plane containing L one, parallel to L two. "
                  "Part c. Hence find the distance between the lines.",
            plan="Skew: not parallel and never meet. A plane through one line, parallel to the other, measures the gap.",
            say_plan="Skew lines are not parallel and never meet. To measure the gap, use a plane through one line, parallel to the other.",
            diagram=D7,
            beats=[
                Step([r"\mathbf{d}_1=(1,2,2),\ \ \mathbf{d}_2=(2,1,-2)", r"\mathrm{not\ multiples}\ \Rightarrow\ \mathrm{not\ parallel}"],
                     "Part a. Skew needs two things. First, not parallel. The directions are not multiples.", focus="a"),
                Step([r"1+s=3+2t", r"2s=1+t", r"2+2s=9-2t"],
                     "Second, no intersection. Equate x, y and z."),
                Step([r"s=2+2t\ \Rightarrow\ 4+4t=1+t", r"t=-1,\ \ s=0"],
                     "Solve the first two. We get t equals minus 1, and s equals 0."),
                Step([r"z:\ \ 2+2(0)=2,\ \ 9-2(-1)=11", r"2\neq11"],
                     "Now check the third. Left side 2, right side 11. Not equal.", clear=True),
                Why("Write the conclusion: not parallel and no intersection, so skew. That is the reasoning mark.",
                    "Always write the conclusion. Not parallel, no intersection, so skew.", kind="tip"),
                Ans("a", [r"\mathrm{not\ parallel,\ no\ intersection}\ \Rightarrow\ \mathrm{skew}"], "So the lines are skew."),
                Diag("Part b. Here are the two skew lines. We want the gap between them.", n=2, focus="b"),
                Step([r"@col{1,2,2}\times@col{2,1,-2}=@col{-6,6,-3}\ \sim@col{2,-2,1}"],
                     "The plane holds both directions, so its normal is the cross product. Divide by minus 3.", clear=True),
                Step([r"2x-2y+z=2(1)-0+2=4"],
                     "Use a point from L one, because the plane must contain L one. That gives 4."),
                Why("The plane contains $L_1$, so take the point from $L_1$, not $L_2$.",
                    "Trap. The plane contains the first line, so use a point from it.", kind="trap"),
                Ans("b", [r"2x-2y+z=4"], "The plane is 2 x minus 2 y plus z equals 4."),
                Step([r"(3,1,9)+\mu(2,-2,1)\ \mathrm{in}\ \Pi:", r"13+9\mu=4\ \Rightarrow[[g|\ \mu=-1]]"],
                     "Part c. L two is parallel to the plane, so one point on it measures the gap. Go from 3, 1, 9 along the normal until we hit the plane.",
                     clear=True, focus="c"),
                Why("Distance is $|\\mu|\\times|\\mathbf{n}|$. Do not forget to multiply by the length of the normal.",
                    "Trap. The distance is mew times the length of the normal. Not just mew.", kind="trap"),
                Ans("c", [r"d=|\mu|\,|\mathbf{n}|=1\times3=3"], "The normal has length 3, so the distance between the lines is 3."),
            ],
            rule="Skew: not parallel, no intersection. Distance: plane through one line, parallel to the other.",
            say_rule="Pattern rule. Skew lines: not parallel and no intersection. For the distance, use a plane through one line, parallel to the other."),
    ],
    outro=Outro(
        recap=[("Planes: cross product gives the normal", "Planes. The cross product gives the normal."),
               ("Lines: equate coordinates, solve two, check the third", "Lines. Equate coordinates, solve two, check the third."),
               ("Angles: cos for like, sin for line and plane", "Angles. Cosine for like with like. Sine for line and plane."),
               ("Closest point: dot product equals zero", "Closest point. Perpendicular means dot product zero."),
               ("Pyramids and skew lines: perpendicular foot", "Pyramids and skew lines. Use the perpendicular foot.")],
        say_recap="Let's recap.",
        stuck=[("Point, line or plane?", "One. Is it a point, a line or a plane?"),
               ("Dot product or cross product?", "Two. Dot product for angles and perpendicular. Cross product for a normal or an area."),
               ("One equation, one unknown?", "Three. Can I substitute to get one equation in one unknown?")],
        say_stuck="When you are stuck, ask three questions.",
        say_final="Now go do the past papers."),
)
