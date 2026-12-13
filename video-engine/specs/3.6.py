from engine.api import *

D4 = Diagram(xlim=(-2, 10), ylim=(-6, 8), xticks=[0, 4, 8], yticks=[-4, 0, 4, 8], xlabel="x", ylabel="y", equal=True,
             layers=[Arrow((0, 0), (8, 6), color="c", label="$\\mathbf{a}$"),
                     Arrow((0, 0), (3, -4), color="y", label="$\\mathbf{c}$")])

VIDEO = Video(
    id="3.6", title="Vectors, Points and Lines", chip="3.6 · Geometry & Trigonometry",
    hook=Hook("Vectors, Points and Lines", "Scalar product, angles, vector lines, intersections and distances",
              "Vectors, points and lines. This is a favourite in both papers. Most years there is a vector line question worth eight to twenty marks, "
              "and it is often the last question on the paper. The tools are few, and by the end they will feel easy."),
    plan=Plan("What we'll cover", "Six questions, in five groups.", [
        ("Scalar product, perpendicular, unit vector", "First, the scalar product, perpendicular vectors and unit vectors."),
        ("Equations of a line, parallel lines", "Second, writing lines in vector form, and checking parallel lines."),
        ("Intersection, skew lines, angle", "Third, where two lines meet, when they miss, and the angle between them."),
        ("2D vectors, magnitude and angle", "Fourth, a calculator question on two dimensional vectors."),
        ("Moving objects, closest approach", "Fifth, two moving objects and their closest approach."),
        ("Shortest distance, point to line", "And last, a long question on a triangle in three dimensions."),
    ]),
    core=[
        Core("The scalar product", "Big idea one. One formula, three jobs.", [
            ("M:\\mathbf{a}\\cdot\\mathbf{b}=a_1b_1+a_2b_2+a_3b_3", "Multiply matching components, then add."),
            ("M:\\mathbf{a}\\cdot\\mathbf{b}=|\\mathbf{a}||\\mathbf{b}|\\cos\\theta", "It also equals the two lengths times cosine of the angle."),
            ("Perpendicular means $\\mathbf{a}\\cdot\\mathbf{b}=0$", "So perpendicular means the scalar product is zero."),
        ]),
        Core("Vector equation of a line", "Big idea two. A point, and a direction.", [
            ("M:\\mathbf{r}=\\mathbf{a}+\\lambda\\mathbf{d}", "A line is a point on it, plus any multiple of a direction."),
            ("Parallel lines: directions are multiples", "Parallel lines have directions that are multiples of each other."),
            ("The angle between lines uses the two directions", "The angle between two lines uses their direction vectors only."),
        ]),
        Core("Meeting and distance", "Big idea three.", [
            ("Intersect: equate, use different letters", "To find where lines meet, equate components, and use a different letter for each line."),
            ("Check the third equation. If it fails, the lines are skew.", "Two letters, three equations. Check the one you did not use. If it fails, the lines are skew."),
            ("Shortest distance: the join is perpendicular", "The shortest distance from a point to a line is along a perpendicular."),
        ]),
    ],
    questions=[
        # ---------------------------------------------------------------- Q1
        Question(num=1, kind="Scalar product and unit vectors", calc=False,
            q_lines=["The vectors $\\mathbf{p}=(2,-1,3)$, $\\mathbf{q}=(k,4,-2)$ and $\\mathbf{r}=(1,2,-2)$.",
                     ("a", "Given that $\\mathbf{p}$ and $\\mathbf{q}$ are perpendicular, find $k$.", 2),
                     ("b", "Find a unit vector in the direction of $\\mathbf{q}$.", 3),
                     ("c", "Find the exact value of $\\cos\\theta$, where $\\theta$ is the angle between $\\mathbf{p}$ and $\\mathbf{r}$.", 3)],
            say_q="The vectors p equals 2, minus 1, 3. q equals k, 4, minus 2. And r equals 1, 2, minus 2. "
                  "Part a. Given that p and q are perpendicular, find k. "
                  "Part b. Find a unit vector in the direction of q. "
                  "Part c. Find the exact value of cosine theta, where theta is the angle between p and r.",
            plan="Perpendicular means dot product zero. Unit vector means divide by the length. Angle means the cosine formula.",
            say_plan="Perpendicular means the dot product is zero. A unit vector means divide by the length. An angle means the cosine formula.",
            beats=[
                Step(["\\mathbf{p}\\cdot\\mathbf{q}=2[[c|k]]+(-1)(4)+3(-2)=0"], "Perpendicular means the scalar product is zero. Multiply matching components and add.", focus="a"),
                Step(["2k-4-6=0", "[[g:k|k=5]]"], "Simplify, and solve for k.", hl=["k"]),
                Why("Do not use the cosine formula here. Zero is the whole test for perpendicular.", "Do not reach for the angle formula. Zero is the whole test.", kind="tip"),
                Ans("a", ["k=5"], "So k is 5."),
                Step(["\\mathbf{q}=(5,4,-2)", "|\\mathbf{q}|=\\sqrt{25+16+4}=\\sqrt{45}=3\\sqrt{5}"], "Part b. Put k equals 5 into q, then find the length.", clear=True, focus="b"),
                Why("A unit vector has length 1. So divide every component by the length.", "A unit vector has length one. So divide every component by the length.", kind="why"),
                Step(["\\hat{\\mathbf{q}}=\\frac{1}{3\\sqrt{5}}(5,4,-2)"], "Divide q by its length."),
                Why("Use the new q, with k equals 5, not the old one with the letter k.", "Use the new q, with k equals 5.", kind="trap"),
                Ans("b", ["\\frac{1}{3\\sqrt{5}}(5,4,-2)"], "One over 3 root 5, times the vector 5, 4, minus 2."),
                Step(["\\mathbf{p}\\cdot\\mathbf{r}=2-2-6=-6"], "Part c. Start with the scalar product of p and r.", clear=True, focus="c"),
                Step(["|\\mathbf{p}|=\\sqrt{4+1+9}=\\sqrt{14}", "|\\mathbf{r}|=\\sqrt{1+4+4}=3"], "Now both lengths."),
                Step(["\\cos\\theta=\\frac{\\mathbf{p}\\cdot\\mathbf{r}}{|\\mathbf{p}||\\mathbf{r}|}=\\frac{-6}{3\\sqrt{14}}"], "Put them into the cosine formula."),
                Why("A negative cosine means the angle is obtuse. That is allowed. Do not drop the minus.", "A negative cosine just means the angle is obtuse. Keep the minus sign.", kind="trap"),
                Ans("c", ["\\cos\\theta=-\\frac{2}{\\sqrt{14}}"], "So cosine theta is minus 2 over root 14."),
            ],
            rule="Perpendicular: dot product zero. Unit vector: divide by the length. Angle: dot over the product of lengths.",
            say_rule="Pattern rule. Perpendicular means dot product zero. Unit vector means divide by the length. For an angle, dot over the product of the lengths."),

        # ---------------------------------------------------------------- Q2
        Question(num=2, kind="Vector equation of a line, parallel lines", calc=False,
            q_lines=["The line $l_1$ has equation $\\frac{x-1}{2}=3-y=\\frac{z+2}{3}$.",
                     ("a", "Write down a vector equation of $l_1$.", 3),
                     ("b", "Show that the point $P(5,1,4)$ lies on $l_1$.", 2),
                     "The line $l_2$ is $\\mathbf{r}=(0,4,1)+\\mu(-4,2,m)$, and $l_2$ is parallel to $l_1$.",
                     ("c", "Find $m$, and show that $l_1$ and $l_2$ are different lines.", 4)],
            say_q="The line l 1 has equation x minus 1 over 2, equals 3 minus y, equals z plus 2 over 3. "
                  "Part a. Write down a vector equation of l 1. "
                  "Part b. Show that the point P, 5, 1, 4 lies on l 1. "
                  "The line l 2 is r equals 0, 4, 1, plus mu times minus 4, 2, m, and l 2 is parallel to l 1. "
                  "Part c. Find m, and show that l 1 and l 2 are different lines.",
            plan="Set the whole thing equal to lambda to read off a point and a direction. Then test points, and compare directions.",
            say_plan="Set everything equal to lambda. That gives a point and a direction. Then test points, and compare directions.",
            beats=[
                Step(["\\frac{x-1}{2}=3-y=\\frac{z+2}{3}=[[y|\\lambda]]"], "Set all three parts equal to lambda.", focus="a"),
                Step(["x=1+2\\lambda", "y=3-\\lambda", "z=-2+3\\lambda"], "Now make x, y and z the subject, one at a time."),
                Why("For $3-y=\\lambda$, we get $y=3-\\lambda$. The direction is $-1$, not $+1$.", "For 3 minus y equals lambda, y is 3 minus lambda. The direction is minus 1, not plus 1.", kind="trap"),
                Step(["\\mathbf{r}=@col{1,3,-2}+\\lambda@col{2,-1,3}"], "Read off the point from the numbers, and the direction from the lambda terms.", clear=True),
                Ans("a", ["\\mathbf{r}=(1,3,-2)+\\lambda(2,-1,3)"], "So r equals 1, 3, minus 2, plus lambda times 2, minus 1, 3."),
                Step(["1+2\\lambda=5\\ \\Rightarrow\\ \\lambda=2"], "Part b. Match one coordinate to find lambda. The x coordinate is easiest.", clear=True, focus="b"),
                Step(["y=3-2=1\\ \\checkmark", "z=-2+3(2)=4\\ \\checkmark"], "Now check the other two with the same lambda."),
                Why("Check all three coordinates. Two out of three earns nothing.", "You must check all three coordinates. Two out of three is not enough.", kind="trap"),
                Ans("b", ["\\lambda=2\\ \\mathrm{gives}\\ (5,1,4),\\ \\mathrm{so\\ P\\ lies\\ on\\ }l_1"], "The same lambda gives all three, so P lies on l 1."),
                Step(["(-4,2,m)=k(2,-1,3)", "-4=2k\\ \\Rightarrow\\ k=-2"], "Part c. Parallel means a multiple. Compare the x parts first.", clear=True, focus="c"),
                Step(["2=-k\\ \\checkmark", "m=3k=3(-2)=-6"], "The y parts agree, and the z part gives m."),
                Ans("c", ["m=-6"], "So m is minus 6, for the first mark."),
                Step(["\\mathrm{Is\\ }(0,4,1)\\ \\mathrm{on\\ }l_1?", "1+2\\lambda=0\\ \\Rightarrow\\ \\lambda=-\\frac{1}{2}"], "Parallel lines could still be the same line. Test the point 0, 4, 1 on l 1.", clear=True),
                Step(["y=3-\\left(-\\frac{1}{2}\\right)=\\frac{7}{2}\\neq 4"], "The y coordinate comes out as 3.5, not 4."),
                Why("Directions parallel, but a point not on the other line. So distinct parallel lines.", "Same direction, but the point is not on the line. So they are different parallel lines.", kind="tip"),
                Ans("c", ["\\mathrm{Parallel\\ and\\ (0,4,1)\\ not\\ on\\ }l_1", "\\Rightarrow\\ \\mathrm{different\\ lines}"], "So the lines are parallel and different."),
            ],
            rule="Cartesian to vector: set equal to lambda. Parallel: multiples of directions. Same line: also test a point.",
            say_rule="Pattern rule. For a Cartesian line, set it equal to lambda. Parallel means the directions are multiples. For the same line, also test a point."),

        # ---------------------------------------------------------------- Q3
        Question(num=3, kind="Intersecting lines and angle between lines", calc=False,
            q_lines=["$L_1: \\mathbf{r}=(1,2,0)+s(1,-1,2)$ and $L_2: \\mathbf{r}=(1,-1,a)+t(2,1,-1)$.",
                     "The lines $L_1$ and $L_2$ intersect.",
                     ("a", "Find the values of $s$ and $t$ at the intersection.", 4),
                     ("b", "Find $a$, and the coordinates of the point of intersection.", 3),
                     ("c", "Find the exact value of the cosine of the acute angle between the lines.", 3)],
            say_q="Line L 1 is r equals 1, 2, 0, plus s times 1, minus 1, 2. Line L 2 is r equals 1, minus 1, eigh, plus t times 2, 1, minus 1. "
                  "The lines L 1 and L 2 intersect. "
                  "Part a. Find the values of s and t at the intersection. "
                  "Part b. Find eigh, and the coordinates of the point of intersection. "
                  "Part c. Find the exact value of the cosine of the acute angle between the lines.",
            plan="Equate the components. Use the two equations that have no unknown a. Then the third gives a.",
            say_plan="Equate components. Two equations have no unknown eigh, so solve those first. The third one then gives eigh.",
            beats=[
                Step(["1+s=1+2t", "2-s=-1+t", "2s=a-t"], "Equate x, y and z. We have three equations and three unknowns.", focus="a"),
                Why("Different letters for each line. The lines can reach the point at different parameter values.", "Always use different letters. The lines can reach the point at different parameter values.", kind="trap"),
                Step(["[[c:e1|s=2t]]", "2-s=-1+t"], "The x equation is simple. It says s equals 2 t.", clear=True, hl=["e1"]),
                Step(["2-[[c|2t]]=-1+t", "3=3t"], "Put that into the y equation.", ),
                Ans("a", ["t=1,\\quad s=2"], "So t is 1, and s is 2."),
                Step(["2s=a-t", "2(2)=a-1", "[[g|a=5]]"], "Part b. The z equation has the unknown a. Put in s and t.", clear=True, focus="b"),
                Why("The unused equation finds a. If $a$ were different, the lines would be skew.", "The leftover equation finds eigh. For any other value of eigh, the lines would be skew.", kind="tip"),
                Step(["\\mathrm{Use\\ }L_1,\\ s=2:", "(1+2,\\ 2-2,\\ 2(2))"], "Now the point. Put s equals 2 into L 1."),
                Ans("b", ["a=5,\\quad (3,0,4)"], "So eigh is 5, and the point is 3, 0, 4."),
                Step(["\\mathbf{d}_1=(1,-1,2),\\ \\ \\mathbf{d}_2=(2,1,-1)"], "Part c. Only the direction vectors matter for the angle.", clear=True, focus="c"),
                Step(["\\mathbf{d}_1\\cdot\\mathbf{d}_2=2-1-2=-1", "|\\mathbf{d}_1|=|\\mathbf{d}_2|=\\sqrt{6}"], "Scalar product, then both lengths."),
                Step(["\\cos\\theta=\\frac{|-1|}{\\sqrt{6}\\sqrt{6}}"], "Use the absolute value of the scalar product, because the angle is acute."),
                Why("Acute means positive cosine. Take the modulus on top, or you get minus one sixth.", "Acute means positive cosine. Put the modulus on the top.", kind="trap"),
                Ans("c", ["\\cos\\theta=\\frac{1}{6}"], "So cosine theta is one sixth."),
            ],
            rule="Intersect: equate, different letters, solve two equations, check the third. Angle: directions only, modulus for acute.",
            say_rule="Pattern rule. To intersect, equate, use different letters, solve two equations and check the third. For the angle, use directions only, with a modulus for acute."),

        # ---------------------------------------------------------------- Q4
        Question(num=4, kind="2D vectors: magnitude, direction, angle", calc=True,
            q_lines=["The vector $\\mathbf{a}=\\binom{8}{6}$. A vector $\\mathbf{b}$ has magnitude $4$.",
                     ("a", "Find the smallest and largest possible values of $|\\mathbf{a}+\\mathbf{b}|$.", 2),
                     ("b", "Given that $\\mathbf{b}$ points in the opposite direction to $\\mathbf{a}$, find $\\mathbf{a}+\\mathbf{b}$.", 2),
                     ("c", "The vector $\\mathbf{c}$ is perpendicular to $\\mathbf{a}$, has $|\\mathbf{c}|=5$ and a positive $x$ component. Find $\\mathbf{c}$.", 4),
                     ("d", "Find the angle between $\\mathbf{a}$ and $\\mathbf{d}=\\binom{1}{7}$.", 3)],
            say_q="The vector a is 8, 6. A vector b has magnitude 4. "
                  "Part a. Find the smallest and largest possible values of the magnitude of a plus b. "
                  "Part b. Given that b points in the opposite direction to a, find a plus b. "
                  "Part c. The vector c is perpendicular to a, has magnitude 5, and a positive x component. Find c. "
                  "Part d. Find the angle between a and d, where d is 1, 7.",
            plan="Length of a first. Then think about direction: same way, opposite way, or at right angles.",
            say_plan="Find the length of eigh first. Then think about direction: the same way, the opposite way, or at right angles.",
            diagram=D4,
            beats=[
                Step(["|\\mathbf{a}|=\\sqrt{8^2+6^2}=10"], "First, the length of a. It is a three four five triangle, scaled by two.", focus="a"),
                Why("Longest: b points the same way as a. Shortest: b points back against it.", "Longest when b points the same way as eigh. Shortest when it points back against it.", kind="why"),
                Step(["\\mathrm{max}=10+4=14", "\\mathrm{min}=10-4=6"], "So add the lengths for the largest, subtract for the smallest."),
                Ans("a", ["6\\leq|\\mathbf{a}+\\mathbf{b}|\\leq 14"], "The magnitude is between 6 and 14."),
                Diag("Here is a, and later the vector c.", n=1, focus="b"),
                Step(["\\mathbf{b}=-\\frac{4}{10}\\mathbf{a}=-\\frac{2}{5}\\binom{8}{6}"], "Part b. b is a negative multiple of a. Its length is 4, so we scale by minus 4 over 10.", clear=True),
                Step(["\\mathbf{a}+\\mathbf{b}=\\frac{3}{5}\\binom{8}{6}=\\binom{\\frac{24}{5}}{\\frac{18}{5}}"], "Add. We are left with three fifths of a."),
                Ans("b", ["\\mathbf{a}+\\mathbf{b}=\\binom{4.8}{3.6}"], "So a plus b is 4.8, 3.6. Its length is 6, as expected."),
                Diag("Part c. Vector c at right angles to a.", n=1, focus="c"),
                Step(["\\mathbf{c}=\\binom{x}{y},\\quad \\mathbf{a}\\cdot\\mathbf{c}=8x+6y=0", "y=-\\frac{4}{3}x"], "Perpendicular, so the scalar product is zero. That gives y in terms of x.", clear=True),
                Step(["x^2+y^2=25", "x^2+\\frac{16}{9}x^2=25\\ \\Rightarrow\\ x^2=9"], "Now use the length. Put y in. We get x squared equals 9."),
                Why("Two answers from the square root. Use the positive x component, as the question said.", "The square root gives two answers. The question asks for a positive x, so choose x equals 3.", kind="trap"),
                Ans("c", ["\\mathbf{c}=\\binom{3}{-4}"], "So c is 3, minus 4."),
                Step(["\\cos\\theta=\\frac{8(1)+6(7)}{10\\sqrt{50}}=\\frac{50}{10\\sqrt{50}}"], "Part d. Scalar product over the product of lengths.", clear=True, focus="d"),
                Why("Calculator in degree mode. Type cos inverse of 50 over, 10 times root 50.", "Make sure the calculator is in degree mode. Type cosine inverse of 50 over, 10 times root 50.", kind="gdc"),
                Ans("d", ["\\theta=45^\\circ"], "So the angle is 45 degrees."),
            ],
            rule="Longest: same way. Shortest: opposite. Perpendicular: dot zero, then use the length.",
            say_rule="Pattern rule. Longest when same way, shortest when opposite. Perpendicular means dot zero, then use the length."),

        # ---------------------------------------------------------------- Q5
        Question(num=5, kind="Moving objects: paths, collision, closest approach", calc=True,
            q_lines=["Two drones move, with positions in km and time $t$ in minutes.",
                     "Drone A: $\\mathbf{r}_A=(2,1,3)+t(3,-2,1)$. Drone B: $\\mathbf{r}_B=(14,-9,8)+t(-2,2,-1)$.",
                     ("a", "Find the speed of each drone.", 2),
                     ("b", "Show that the two paths cross, and find the point.", 4),
                     ("c", "Hence show that the drones do not collide.", 2),
                     ("d", "Find the least distance between the drones.", 4)],
            say_q="Two drones move, with positions in kilometres and time t in minutes. "
                  "Drone A is at 2, 1, 3, plus t times 3, minus 2, 1. Drone B is at 14, minus 9, 8, plus t times minus 2, 2, minus 1. "
                  "Part a. Find the speed of each drone. "
                  "Part b. Show that the two paths cross, and find the point. "
                  "Part c. Hence show that the drones do not collide. "
                  "Part d. Find the least distance between the drones.",
            plan="Speed is the length of the direction. Crossing paths need different letters. Collision needs the same time.",
            say_plan="Speed is the length of the direction vector. Paths need different letters. A collision needs the same time.",
            beats=[
                Step(["\\mathrm{speed}_A=\\sqrt{9+4+1}=\\sqrt{14}", "\\mathrm{speed}_B=\\sqrt{4+4+1}=3"], "Speed is the length of the direction vector.", focus="a"),
                Ans("a", ["A:\\ \\sqrt{14}=3.74\\ \\mathrm{km/min}", "B:\\ 3\\ \\mathrm{km/min}"], "A moves at root 14, which is 3.74. B moves at 3 kilometres per minute."),
                Step(["2+3s=14-2u", "1-2s=-9+2u", "3+s=8-u"], "Part b. Paths, so give them different letters, s and u. Equate the components.", clear=True, focus="b"),
                Why("Open the simultaneous equation solver. 3 by 3 is awkward, so use just the first two equations.", "On the calculator, open the simultaneous equation solver. Use the first two equations, with s and u.", kind="gdc"),
                Step(["3s+2u=12", "-2s-2u=-10"], "Rearranged, with the unknowns on the left."),
                Step(["s=2,\\quad u=3"], "Adding the two equations gives s equals 2. Then u equals 3."),
                Step(["\\mathrm{Third:}\\ 3+2=5,\\quad 8-3=5\\ \\checkmark"], "Check the third equation. Both sides are 5, so the paths do cross."),
                Ans("b", ["\\mathrm{Paths\\ cross\\ at\\ }(8,-3,5)"], "Put s equals 2 into A. The paths cross at 8, minus 3, 5."),
                Step(["\\mathrm{A\\ reaches\\ P\\ at\\ }t=2", "\\mathrm{B\\ reaches\\ P\\ at\\ }t=3"], "Part c. Here the letters were the times. A is there at 2 minutes, B at 3.", clear=True, focus="c"),
                Why("Crossing paths is not a collision. The times must match.", "Crossing paths is not a collision. The drones must arrive at the same time.", kind="trap"),
                Ans("c", ["2\\neq 3\\ \\Rightarrow\\ \\mathrm{no\\ collision}"], "Different times, so no collision."),
                Step(["\\mathbf{r}_A-\\mathbf{r}_B=(-12+5t,\\ 10-4t,\\ -5+2t)"], "Part d. Subtract the positions, with the same t now.", clear=True, focus="d"),
                Step(["D(t)=\\sqrt{(5t-12)^2+(10-4t)^2+(2t-5)^2}"], "The distance is the length of that vector."),
                Why("Graph D of t. Analyze Graph, Minimum. Read x and y.", "On the calculator, graph D of t. Choose Analyze Graph, then Minimum.", kind="gdc"),
                Ans("d", ["t=2.44\\ \\mathrm{min},\\quad D=0.333\\ \\mathrm{km}"], "The least distance is 0.333 kilometres, at 2.44 minutes."),
            ],
            rule="Crossing paths: different letters. Meeting: same time. Closest approach: minimise the distance.",
            say_rule="Pattern rule. Crossing paths use different letters. Meeting needs the same time. Closest approach means minimise the distance."),

        # ---------------------------------------------------------------- Q6
        Question(num=6, kind="Triangle in 3D: angle, area, shortest distance", calc=True,
            q_lines=["The points $A(2,1,-1)$, $B(5,5,-1)$ and $C(6,1,2)$.",
                     ("a", "Find $\\overrightarrow{AB}$ and $\\overrightarrow{AC}$, and the angle $B\\hat{A}C$.", 4),
                     ("b", "Find the area of triangle $ABC$.", 2),
                     ("c", "Find a vector equation of the line $BC$.", 2),
                     ("d", "The point $D$ lies on $BC$ and $AD$ is perpendicular to $BC$. Find $D$ and the shortest distance from $A$ to $BC$.", 5),
                     ("e", "Find the reflection of $A$ in the line $BC$.", 2)],
            say_q="The points are A, 2, 1, minus 1. B, 5, 5, minus 1. And C, 6, 1, 2. "
                  "Part a. Find vector A B and vector A C, and the angle B A C. "
                  "Part b. Find the area of triangle A B C. "
                  "Part c. Find a vector equation of the line B C. "
                  "Part d. The point D lies on B C, and A D is perpendicular to B C. Find D, and the shortest distance from A to B C. "
                  "Part e. Find the reflection of A in the line B C.",
            plan="Build vectors with end minus start. Use the dot product for angles. For shortest distance, make the join perpendicular.",
            say_plan="Build vectors as end minus start. Dot product for angles. For the shortest distance, make the join perpendicular.",
            beats=[
                Step(["\\overrightarrow{AB}=B-A=(3,4,0)", "\\overrightarrow{AC}=C-A=(4,0,3)"], "Part a. End point minus start point.", focus="a"),
                Why("A vector from A to B is B minus A. The order matters.", "The vector from A to B is B minus A. Do not swap the order.", kind="trap"),
                Step(["\\overrightarrow{AB}\\cdot\\overrightarrow{AC}=12+0+0=12", "|\\overrightarrow{AB}|=|\\overrightarrow{AC}|=5"], "Scalar product, and both lengths."),
                Step(["\\cos B\\hat{A}C=\\frac{12}{25}"], "Put these into the cosine formula."),
                Ans("a", ["B\\hat{A}C=61.3^\\circ"], "Cosine inverse of 12 over 25 is 61.3 degrees."),
                Step(["\\mathrm{Area}=\\frac{1}{2}(5)(5)\\sin 61.3^\\circ"], "Part b. The area formula, half a b sine C, with the two sides next to the angle.", clear=True, focus="b"),
                Why("Store the unrounded angle in your calculator. It avoids rounding errors.", "Use the unrounded angle from your calculator, to avoid rounding errors.", kind="tip"),
                Ans("b", ["\\mathrm{Area}=11.0"], "The area is 11.0 square units."),
                Step(["\\overrightarrow{BC}=C-B=(1,-4,3)"], "Part c. The direction is B to C.", clear=True, focus="c"),
                Ans("c", ["\\mathbf{r}=(5,5,-1)+\\lambda(1,-4,3)"], "Start at B, and add lambda lots of B C."),
                Step(["\\overrightarrow{AD}=(5+\\lambda-2,\\ 5-4\\lambda-1,\\ -1+3\\lambda+1)", "=(3+\\lambda,\\ 4-4\\lambda,\\ 3\\lambda)"], "Part d. D is on the line, so D is a general point. Then A to D is D minus A.", clear=True, focus="d"),
                Step(["\\overrightarrow{AD}\\cdot\\overrightarrow{BC}=0", "3+\\lambda-16+16\\lambda+9\\lambda=0"], "Perpendicular, so the scalar product with the direction is zero."),
                Why("Dot with the direction of the line, not with a point on it.", "Dot with the direction of the line, B C, not with a position vector.", kind="trap"),
                Step(["26\\lambda=13\\ \\Rightarrow\\ \\lambda=\\frac{1}{2}"], "Solve for lambda."),
                Step(["D=(5.5,\\ 3,\\ 0.5)"], "Put lambda equals one half into the line equation."),
                Step(["\\overrightarrow{AD}=(3.5,\\ 2,\\ 1.5)", "|\\overrightarrow{AD}|=\\sqrt{18.5}"], "The shortest distance is the length of A D."),
                Ans("d", ["D(5.5,3,0.5),\\quad \\mathrm{distance}=4.30"], "D is 5.5, 3, 0.5, and the shortest distance is 4.30."),
                Step(["A'=A+2\\overrightarrow{AD}=(2,1,-1)+(7,4,3)"], "Part e. The reflection is as far again past D. So add two lots of A D.", clear=True, focus="e"),
                Ans("e", ["A'=(9,5,2)"], "The reflection is 9, 5, 2."),
            ],
            rule="Shortest distance to a line: general point, dot with direction equals zero, then the length.",
            say_rule="Pattern rule. For shortest distance to a line, take a general point, set the dot product with the direction to zero, then find the length."),
    ],
    outro=Outro(
        recap=[
            ("Scalar product, perpendicular, unit vector", "Dot product zero means perpendicular. Divide by the length for a unit vector."),
            ("Vector line, parallel lines", "A point plus a direction. Parallel means multiples. Test a point for the same line."),
            ("Intersection and angle", "Equate with different letters, check the third equation, and angle uses directions."),
            ("2D vectors", "Length, scale, perpendicular with a dot product."),
            ("Moving objects", "Same time means collision. Closest approach means minimise."),
            ("Shortest distance", "General point, perpendicular to the direction, then the length."),
        ],
        say_recap="Let's recap.",
        stuck=[("Do I need a dot product, zero or an angle?", "First, is this about perpendicular or an angle? Then use the dot product."),
               ("Do I have a point and a direction?", "Second, do I have a point and a direction for each line?"),
               ("Different letters, and did I check the third equation?", "Third, did I use different letters for each line, and check the third equation?")],
        say_stuck="When you are stuck, ask three questions.",
        say_final="Now go do the past papers."),
)
