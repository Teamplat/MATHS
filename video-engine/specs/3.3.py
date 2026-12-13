from engine.api import *

D5 = Diagram(xlim=(-3, 3), ylim=(-3, 3), axes=False, equal=True,
             layers=[Circle(0, 0, 2, color="c"),
                     Poly([(0, 0), (-1.7320508, -1), (1.7320508, -1)], color="y"),
                     Label(0, -0.45, "$\\theta$", color="y"),
                     Label(0, -1.5, "water", color="w")])

VIDEO = Video(
    id="3.3", title="Mixed geometry", chip="3.3 · Mixed geometry",
    hook=Hook("Mixed geometry", "Volumes, arcs and sectors, 3D shapes and coordinates",
              "Mixed geometry. This is the toolbox of areas, volumes, arcs, sectors and 3D triangles. "
              "It turns up in Paper 1 and Paper 2 almost every session, as a short five mark question or as the start of a long Section B. "
              "The formulas are simple. The trick is knowing which triangle to draw."),
    plan=Plan("What we'll cover", "Five questions.", [
        ("Sphere volume, standard form", "First, the volume of a sphere, standard form, and scale factors."),
        ("Triangle area, sector, arc", "Second, a triangle and a sector together, with exact answers."),
        ("Pyramid: lines and angles in 3D", "Third, a pyramid, and the right angled triangles hiding inside."),
        ("Cone from coordinates", "Fourth, a cone given by coordinates."),
        ("Section B: segment and rates", "And last, a long question, with a segment and a rate of change."),
    ]),
    core=[
        Core("Formulas to know cold", "Big idea one. Most of these are in the formula booklet, but you must know when to use them.", [
            ("$V_{\\mathrm{sphere}}=\\frac{4}{3}\\pi r^3,\\ A=4\\pi r^2$", "Sphere volume is four thirds pi r cubed. Surface area is four pi r squared."),
            ("$V_{\\mathrm{cone}}=\\frac{1}{3}\\pi r^2h,\\ V_{\\mathrm{pyramid}}=\\frac{1}{3}Ah$", "Cone and pyramid are one third base times height."),
            ("curved area of cone $=\\pi r l$", "The curved surface of a cone is pi r l, where l is the slant height."),
        ]),
        Core("Arcs and sectors (radians)", "Big idea two. Use radians, and the formulas get short.", [
            ("$l=r\\theta$", "Arc length is r theta."),
            ("sector $=\\frac{1}{2}r^2\\theta$", "Sector area is half r squared theta."),
            ("segment $=\\frac{1}{2}r^2(\\theta-\\sin\\theta)$", "A segment is a sector minus a triangle."),
        ]),
        Core("Draw the right triangle", "Big idea three. Every 3D question breaks into flat triangles.", [
            ("Find the foot of the height", "Find the point directly under the top. It is the centre of the base."),
            ("Pythagoras, then $\\tan$, $\\sin$ or $\\cos$", "Use Pythagoras for lengths, then sine, cosine or tangent for angles."),
            ("Scale factor $k$: length $k$, area $k^2$, volume $k^3$", "A scale factor k means areas scale by k squared, and volumes by k cubed."),
        ]),
    ],
    questions=[
        # ------------------------------------------------------------ Q1
        Question(num=1, kind="Sphere volume and standard form", calc=False,
            q_lines=["A planet is a sphere with radius $6\\times10^{3}$ km.",
                     ("a", "Find the volume. Give your answer in the form $a\\pi\\times10^{k}$, where $1\\leq a<10$ and $k\\in\\mathbb{Z}$.", 3),
                     ("b", "Find the surface area in the form $b\\pi\\times10^{m}$.", 2),
                     ("c", "A moon has radius one quarter of the planet. Find the ratio of the volume of the moon to the volume of the planet.", 2)],
            say_q="A planet is a sphere with radius 6 times 10 to the power 3 kilometres. "
                  "Part a. Find the volume. Give your answer in the form a pi times 10 to the power k, where a is at least 1 and less than 10, and k is an integer. "
                  "Part b. Find the surface area in the form b pi times 10 to the power m. "
                  "Part c. A moon has radius one quarter of the planet. Find the ratio of the volume of the moon to the volume of the planet.",
            plan="Cube the radius carefully, split numbers from powers of ten, then fix the standard form.",
            say_plan="Cube the radius, keep the numbers and the powers of ten apart, then fix the standard form at the end.",
            beats=[
                Step(["V=\\frac{4}{3}\\pi r^3", "V=\\frac{4}{3}\\pi([[c|6]]\\times10^3)^3"], "Part a. Sphere volume, four thirds pi r cubed.", focus="a"),
                Step(["([[c|6]]\\times10^3)^3=216\\times10^9"], "Cube the six, and cube the power of ten by multiplying the powers. 3 times 3 is 9."),
                Why("Cube BOTH parts: $6^3=216$ and $(10^3)^3=10^9$. Not $10^6$.", "This is where people lose marks. Cube both parts of the radius.", kind="trap"),
                Step(["V=\\frac{4}{3}\\times216\\,\\pi\\times10^9=288\\pi\\times10^9"], "A third of 216 is 72, times 4 is 288."),
                Step(["288\\times10^9=2.88\\times10^{11}"], "Standard form needs a number between 1 and 10. Move the point two places, so the power goes up by 2."),
                Ans("a", ["V=2.88\\pi\\times10^{11}\\ \\mathrm{km}^3"], "So the volume is 2.88 pi times 10 to the 11."),
                Step(["A=4\\pi r^2=4\\pi(6\\times10^3)^2", "=4\\pi\\times36\\times10^6=144\\pi\\times10^6"], "Part b. Surface area is 4 pi r squared. Square both parts.", clear=True, focus="b"),
                Ans("b", ["A=1.44\\pi\\times10^{8}\\ \\mathrm{km}^2"], "Move the point two places again. 1.44 pi times 10 to the 8."),
                Step(["\\mathrm{scale\\ factor}\\ k=\\frac{1}{4}", "\\mathrm{volume\\ ratio}=k^3=\\frac{1}{64}"], "Part c. The radius is a quarter, so the scale factor is one quarter. Volume scales by k cubed.", clear=True, focus="c"),
                Why("Lengths use $k$, areas $k^2$, volumes $k^3$. No need to work out the moon volume.", "Volume uses k cubed. You do not need the moon's volume at all.", kind="tip"),
                Ans("c", ["1:64"], "So the ratio is 1 to 64."),
            ],
            rule="Cube or square BOTH the number and the power of ten. Volume scales by k cubed.",
            say_rule="Pattern rule. Cube or square both the number and the power of ten. And volume scales by k cubed."),

        # ------------------------------------------------------------ Q2
        Question(num=2, kind="Triangle area, sector and arc", calc=False,
            q_lines=["Triangle ABC has $\\mathrm{CA}=6$, $\\mathrm{CB}=8$, area $12\\sqrt{3}$ cm$^2$, and $\\hat{C}$ acute.",
                     ("a", "Find the exact size of angle $\\hat{C}$, in radians.", 3),
                     "A sector, centre C, radius 6, joins A to D on CB. Region ABD is outside it.",
                     ("b", "Find the exact area of the region ABD.", 2),
                     ("c", "Find the exact perimeter of the region ABD.", 3)],
            say_q="In triangle A B C, C A is 6 centimetres, C B is 8 centimetres, and the area is 12 root 3 square centimetres. Angle C is acute. "
                  "Part a. Find the exact size of angle C, in radians. "
                  "A sector of a circle with centre C and radius 6 centimetres goes from A to the point D on C B. The region A B D lies outside the sector. "
                  "Part b. Find the exact area of the region A B D. "
                  "Part c. Find the exact perimeter of the region A B D.",
            plan="Area formula gives the angle. Then sector and arc with radians. The region is triangle minus sector.",
            say_plan="The area formula gives the angle. Then use radians for the sector and the arc. The region is triangle minus sector.",
            beats=[
                Step(["\\frac{1}{2}(6)(8)\\sin C=12\\sqrt{3}"], "Part a. Area of a triangle is half a b sine C. The two sides next to C are 6 and 8.", focus="a"),
                Step(["24\\sin C=12\\sqrt{3}", "\\sin C=\\frac{\\sqrt{3}}{2}"], "Half of 6 times 8 is 24. Divide, and sine C is root 3 over 2."),
                Why("Sine of 60 degrees. But the question asks for radians. Write $\\frac{\\pi}{3}$.", "That is 60 degrees. The question wants radians, so write pi over 3.", kind="trap"),
                Why("Two angles have this sine: $\\frac{\\pi}{3}$ and $\\frac{2\\pi}{3}$. The word acute picks the first.", "Two angles have this sine. The word acute picks pi over 3.", kind="tip"),
                Ans("a", ["\\hat{C}=\\frac{\\pi}{3}"], "So angle C is pi over 3."),
                Step(["\\mathrm{triangle}=12\\sqrt{3}", "\\mathrm{sector}=\\frac{1}{2}(6)^2\\left(\\frac{\\pi}{3}\\right)=6\\pi"], "Part b. The triangle is given. The sector is half r squared theta, with r equal to 6.", clear=True, focus="b"),
                Ans("b", ["\\mathrm{ABD}=12\\sqrt{3}-6\\pi\\ \\mathrm{cm}^2"], "Triangle minus sector. 12 root 3 minus 6 pi."),
                Step(["\\mathrm{arc\\ AD}=r\\theta=6\\times\\frac{\\pi}{3}=2\\pi"], "Part c. Three sides. First the curved side, the arc. Arc length is r theta.", clear=True, focus="c"),
                Step(["\\mathrm{DB}=8-6=2"], "D is on CB with CD equal to the radius 6. So DB is 2."),
                Step(["\\mathrm{AB}^2=6^2+8^2-2(6)(8)\\cos\\frac{\\pi}{3}", "=36+64-48=52"], "AB is the third side, so use the cosine rule. Cosine of pi over 3 is one half."),
                Why("Do not use Pythagoras. The angle at C is not a right angle.", "Do not use Pythagoras. The angle is not 90 degrees.", kind="trap"),
                Ans("c", ["P=2\\pi+2+2\\sqrt{13}\\ \\mathrm{cm}"], "Root 52 is 2 root 13. So the perimeter is 2 pi plus 2 plus 2 root 13."),
            ],
            rule="Area is half a b sine C. Radians: arc is r theta, sector is half r squared theta. Region = triangle minus sector.",
            say_rule="Pattern rule. Half a b sine C for triangle area. In radians, arc is r theta and sector is half r squared theta. Then take the pieces away."),

        # ------------------------------------------------------------ Q3
        Question(num=3, kind="Pyramid: lengths and angles in 3D", calc=True,
            q_lines=["A right pyramid has square base ABCD of side 8 cm. Apex V is above the centre X, $\\mathrm{VX}=10$ cm.",
                     ("a", "Find the length of AC.", 2),
                     ("b", "Find the angle between the edge VC and the base.", 2),
                     ("c", "Find the angle between the face VBC and the base.", 3),
                     ("d", "Find the volume of the pyramid.", 2)],
            say_q="A right pyramid has a square base A B C D with side 8 centimetres. The apex V is vertically above the centre X of the base, and V X is 10 centimetres. "
                  "Part a. Find the length of A C. Part b. Find the angle between the edge V C and the base. "
                  "Part c. Find the angle between the face V B C and the base. Part d. Find the volume of the pyramid.",
            plan="Find X, the foot of the height. Then draw the right triangle with VX in it, every time.",
            say_plan="Find X, the foot of the height. Then draw the right angled triangle with V X in it.",
            beats=[
                Step(["\\mathrm{AC}^2=8^2+8^2=128"], "Part a. AC is the diagonal of the square base. Use Pythagoras.", focus="a"),
                Ans("a", ["\\mathrm{AC}=8\\sqrt{2}=11.3\\ \\mathrm{cm}"], "AC is root 128, which is 11.3 centimetres."),
                Step(["\\mathrm{XC}=\\frac{1}{2}\\mathrm{AC}=4\\sqrt{2}"], "Part b. X is the middle of the square. So XC is half of AC.", clear=True, focus="b"),
                Step(["\\tan\\theta=\\frac{\\mathrm{VX}}{\\mathrm{XC}}=\\frac{10}{4\\sqrt{2}}"], "Triangle VXC has a right angle at X. The angle at C is opposite VX and next to XC. So use tangent."),
                Why("The angle between a line and a plane is measured with the foot of the perpendicular. So use X, not the midpoint of an edge.", "The angle with the base uses the point straight below V. That is X.", kind="trap"),
                Ans("b", ["\\theta=60.5^\\circ"], "Inverse tangent gives 60.5 degrees."),
                Step(["\\mathrm{M\\ is\\ the\\ midpoint\\ of\\ BC}", "\\mathrm{XM}=4"], "Part c. For a face, we need the line up the middle of the face. M is the midpoint of BC. XM is half the side, so 4.", clear=True, focus="c"),
                Step(["\\tan\\alpha=\\frac{\\mathrm{VX}}{\\mathrm{XM}}=\\frac{10}{4}"], "Triangle VXM has a right angle at X. Tangent again, 10 over 4."),
                Why("GDC: make sure it is in degrees. Type $\\tan^{-1}(2.5)$. Do not use the 4 root 2 here.", "On the calculator, check degrees mode. Then inverse tangent of 2.5.", kind="gdc"),
                Ans("c", ["\\alpha=68.2^\\circ"], "That is 68.2 degrees."),
                Step(["V=\\frac{1}{3}\\times\\mathrm{base\\ area}\\times h", "=\\frac{1}{3}(8^2)(10)=\\frac{640}{3}"], "Part d. Pyramid volume is a third of base area times height.", clear=True, focus="d"),
                Ans("d", ["V=213\\ \\mathrm{cm}^3"], "That is 213 cubic centimetres, to 3 significant figures."),
            ],
            rule="3D: find the foot of the height, draw the right triangle, then Pythagoras or tan.",
            say_rule="Pattern rule. In 3D, find the foot of the height, draw the right angled triangle, then use Pythagoras or tangent."),

        # ------------------------------------------------------------ Q4
        Question(num=4, kind="Cone from coordinates", calc=True,
            q_lines=["A cone has apex V$(3,4,3)$. The base is a circle with diameter AB, where A is $(2,-1,5)$ and B is $(-2,3,1)$. The line from V to the centre M of the base is perpendicular to the base.",
                     ("a", "Find the coordinates of M and the radius of the base.", 3),
                     ("b", "Find the volume of the cone.", 3),
                     ("c", "Find angle AVB.", 4)],
            say_q="A cone has apex V at 3, 4, 3. The base is a circle with diameter A B, where A is 2, minus 1, 5, and B is minus 2, 3, 1. "
                  "The line from V to the centre M of the base is perpendicular to the base. "
                  "Part a. Find the coordinates of M and the radius of the base. Part b. Find the volume of the cone. Part c. Find angle A V B.",
            plan="M is the midpoint of AB. Vectors give the radius and the height. Angle AVB is a dot product, or the cosine rule.",
            say_plan="M is the midpoint of A B. Vectors give the radius and the height. Angle A V B comes from the dot product.",
            beats=[
                Step(["\\mathrm{M}=\\left(\\frac{2+(-2)}{2},\\ \\frac{-1+3}{2},\\ \\frac{5+1}{2}\\right)", "\\mathrm{M}=(0,1,3)"], "Part a. The centre is the midpoint of the diameter. Average each coordinate.", focus="a"),
                Step(["\\overrightarrow{\\mathrm{MA}}=(2,-2,2)", "r=\\sqrt{4+4+4}=\\sqrt{12}=2\\sqrt{3}"], "The radius is the length of M A. Subtract M from A, then take the length."),
                Ans("a", ["\\mathrm{M}=(0,1,3),\\ \\ r=2\\sqrt{3}"], "M is 0, 1, 3, and the radius is 2 root 3."),
                Step(["\\overrightarrow{\\mathrm{MV}}=(3,3,0)", "h=\\sqrt{9+9}=3\\sqrt{2}"], "Part b. The height is the length M V, because V M is perpendicular to the base.", clear=True, focus="b"),
                Step(["V=\\frac{1}{3}\\pi r^2h=\\frac{1}{3}\\pi(12)(3\\sqrt{2})"], "Cone volume. r squared is 12."),
                Why("$r^2=(2\\sqrt{3})^2=12$. Square the root, do not square the 2 only.", "Square the whole radius. Two root 3 squared is 12.", kind="trap"),
                Ans("b", ["V=12\\sqrt{2}\\,\\pi=53.3\\ \\mathrm{units}^3"], "That is 12 root 2 pi, which is 53.3."),
                Step(["\\overrightarrow{\\mathrm{VA}}=(-1,-5,2)", "\\overrightarrow{\\mathrm{VB}}=(-5,-1,-2)"], "Part c. Both vectors start at V. Subtract V from each point.", clear=True, focus="c"),
                Why("Start at V: end minus start. So it is $\\mathrm{A}-\\mathrm{V}$, not $\\mathrm{V}-\\mathrm{A}$.", "The angle is at V, so both vectors must start at V.", kind="tip"),
                Step(["\\overrightarrow{\\mathrm{VA}}\\cdot\\overrightarrow{\\mathrm{VB}}=5+5-4=6", "|\\mathrm{VA}|=|\\mathrm{VB}|=\\sqrt{30}"], "Dot product is 5 plus 5 minus 4, which is 6. Both lengths are root 30."),
                Step(["\\cos\\theta=\\frac{6}{\\sqrt{30}\\sqrt{30}}=\\frac{1}{5}"], "Cosine of the angle is the dot product over the product of the lengths."),
                Ans("c", ["\\mathrm{A\\hat{V}B}=78.5^\\circ"], "Inverse cosine of one fifth is 78.5 degrees."),
            ],
            rule="Midpoint gives the centre. Height and radius are vector lengths. An angle at a point uses vectors that both start there.",
            say_rule="Pattern rule. The midpoint gives the centre. Height and radius are lengths of vectors. For an angle at a point, both vectors start at that point."),

        # ------------------------------------------------------------ Q5
        Question(num=5, kind="Section B: segment, volume and rate", calc=True,
            q_lines=["A horizontal cylindrical tank has radius 2 m, length 6 m. Water surface is chord PQ, $\\mathrm{P\\hat{O}Q}=\\theta$, water below.",
                     ("a", "Show that the volume of water is $V=12(\\theta-\\sin\\theta)$ m$^3$.", 3),
                     ("b", "When $\\theta=\\frac{2\\pi}{3}$, find the depth of the water, and the volume in litres.", 4),
                     ("c", "Water flows in at $0.09$ m$^3$ per minute. Find $\\frac{\\mathrm{d}\\theta}{\\mathrm{d}t}$ when $\\theta=\\frac{2\\pi}{3}$.", 4),
                     ("d", "Find the time for the tank to go from $\\theta=\\frac{2\\pi}{3}$ to half full.", 3)],
            say_q="A horizontal cylindrical tank has radius 2 metres and length 6 metres. Its circular cross-section has centre O. "
                  "The water surface is the chord P Q, and angle P O Q equals theta radians, with the water below P Q. "
                  "Part a. Show that the volume of water is V equals 12 times, theta minus sine theta, cubic metres. "
                  "Part b. When theta equals 2 pi over 3, find the depth of the water, and the volume in litres. "
                  "Part c. Water flows in at 0.09 cubic metres per minute. Find d theta by d t when theta equals 2 pi over 3. "
                  "Part d. Find the time for the tank to go from theta equals 2 pi over 3 to half full.",
            plan="Water cross-section is a segment, so sector minus triangle, times the length. Then use the chain rule for the rate.",
            say_plan="The water is a segment: sector minus triangle, then times the length. For the rate, use the chain rule.",
            diagram=D5,
            beats=[
                Diag("Here is the cross-section. The water is the part below the chord.", n=2),
                Step(["\\mathrm{sector}=\\frac{1}{2}r^2\\theta=\\frac{1}{2}(4)\\theta=2\\theta"], "Part a. Segment means sector minus triangle. The sector first, with r equal to 2.", focus="a"),
                Step(["\\mathrm{triangle}=\\frac{1}{2}r^2\\sin\\theta=2\\sin\\theta"], "Triangle O P Q has two sides of 2 and the angle theta between them. Half a b sine C."),
                Step(["\\mathrm{segment}=2\\theta-2\\sin\\theta", "V=6\\times2(\\theta-\\sin\\theta)"], "Subtract. Then multiply the cross-section by the length 6, as the tank is a prism."),
                Ans("a", ["V=12(\\theta-\\sin\\theta)"], "That is the result we were told to show. Always write the multiplication by 6 on its own line."),
                Step(["\\theta=\\frac{2\\pi}{3}\\Rightarrow\\frac{\\theta}{2}=\\frac{\\pi}{3}", "\\mathrm{depth}=2-2\\cos\\frac{\\pi}{3}=1"], "Part b. Drop a line from O to the middle of the chord. Half the angle is pi over 3, and the distance down is 2 cosine of that. The depth is 2 minus that.", clear=True, focus="b"),
                Step(["V=12\\left(\\frac{2\\pi}{3}-\\sin\\frac{2\\pi}{3}\\right)=14.74\\ \\mathrm{m}^3"], "Now the volume, with the calculator in radians."),
                Why("GDC: radian mode! Type $12(2\\pi/3-\\sin(2\\pi/3))$. Then multiply by 1000 for litres.", "Check the calculator is in radian mode. One cubic metre is 1000 litres.", kind="gdc"),
                Ans("b", ["\\mathrm{depth}=1\\ \\mathrm{m}", "V=14\\,700\\ \\mathrm{litres}"], "The depth is 1 metre, and the volume is about 14 700 litres."),
                Step(["\\frac{\\mathrm{d}V}{\\mathrm{d}\\theta}=12(1-\\cos\\theta)"], "Part c. Differentiate V with respect to theta.", clear=True, focus="c"),
                Step(["\\frac{\\mathrm{d}V}{\\mathrm{d}\\theta}=12\\left(1+\\frac{1}{2}\\right)=18"], "At theta equals 2 pi over 3, cosine is minus one half. So 1 minus minus a half is one and a half."),
                Step(["\\frac{\\mathrm{d}\\theta}{\\mathrm{d}t}=\\frac{\\mathrm{d}V}{\\mathrm{d}t}\\div\\frac{\\mathrm{d}V}{\\mathrm{d}\\theta}=\\frac{0.09}{18}"], "Chain rule: d V by d t equals d V by d theta times d theta by d t. Rearrange to get d theta by d t."),
                Ans("c", ["\\frac{\\mathrm{d}\\theta}{\\mathrm{d}t}=0.005\\ \\mathrm{rad\\ per\\ min}"], "That is 0.005 radians per minute."),
                Step(["\\mathrm{half\\ full}:\\ \\theta=\\pi", "V=12(\\pi-0)=12\\pi=37.70"], "Part d. Half full means the surface goes through O, so theta is pi. Sine pi is zero.", clear=True, focus="d"),
                Step(["37.70-14.74=22.96", "t=\\frac{22.96}{0.09}"], "Extra volume needed, divided by the rate."),
                Ans("d", ["t=255\\ \\mathrm{minutes}"], "That is 255 minutes."),
            ],
            rule="Segment = sector minus triangle. Rates: chain rule. Check radian mode on the GDC.",
            say_rule="Pattern rule. A segment is sector minus triangle. For rates, use the chain rule. And always check radian mode."),
    ],
    outro=Outro(
        recap=[
            ("Sphere volume and scale factors", "Cube both parts of the radius, and volume scales by k cubed."),
            ("Triangle area, sector, arc", "Half a b sine C, then r theta and half r squared theta."),
            ("Pyramid lengths and angles", "Find the foot of the height, and draw the right triangle."),
            ("Cone from coordinates", "Midpoint, vector lengths, and the dot product."),
            ("Segment, volume and rates", "Sector minus triangle, times the length, then the chain rule."),
        ],
        say_recap="Let's recap.",
        stuck=[("Can I find a right angled triangle?", "First, can I draw a right angled triangle, especially one with the height in it?"),
               ("Radians or degrees?", "Second, am I in radians or degrees, for the formula and for the calculator?"),
               ("Which shape is this made of?", "Third, can I split the shape into a sector, a triangle, or a prism?")],
        say_stuck="When you are stuck, ask three questions.",
        say_final="Now go do the past papers."),
)
