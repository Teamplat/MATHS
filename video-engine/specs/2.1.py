from engine.api import *

# ------------------------------------------------------------------ diagrams
D1 = Diagram(xlim=(-5, 8), ylim=(-5, 8), xticks=[-4, 0, 4, 8], yticks=[-4, 0, 4, 8], xlabel="x", ylabel="y",
             layers=[Curve("where(x<=1,-3*x+1,-x/2-1.5)", x0=-2, x1=5, color="c", label="$f$", label_at=-1.6),
                     Pts([(-2, 7, "$(-2,7)$"), (5, -4, "$(5,-4)$")], color="c"),
                     Curve("x", x0=-4.5, x1=7.5, color="w", dashed=True, lw=2),
                     Curve("where(x>=-2,(1-x)/3,-2*x-3)", x0=-4, x1=7, color="p", label="$f^{-1}$", label_at=5.5)])

D6 = Diagram(xlim=(-1, 9), ylim=(-1, 9), xticks=[0, 3, 6, 9], yticks=[0, 3, 6, 9], xlabel="x", ylabel="y",
             layers=[Curve("(x-3)**2+1", x0=0.2, x1=5.8, color="w", dashed=True, lw=2),
                     Curve("(x-3)**2+1", x0=3, x1=5.8, color="c", label="$f$", label_at=5.0),
                     Pts([(3, 1, "$(3,1)$")], color="y"),
                     Curve("x", x0=-0.5, x1=8.8, color="w", dashed=True, lw=2),
                     Curve("3+sqrt(x-1)", x0=1, x1=9, color="p", label="$f^{-1}$", label_at=7.5),
                     Pts([(5, 5, "$(5,5)$")], color="g")])

D7 = Diagram(xlim=(0, 15), ylim=(0, 100), xticks=[0, 5, 10, 14], yticks=[0, 25, 50, 75, 100], xlabel="t", ylabel="temp",
             layers=[Curve("20+70*exp(-0.08*x)", x0=0, x1=15, color="c", label="$T$", label_at=11),
                     Curve("90-5*x", x0=0, x1=14, color="y", label="$C$", label_at=8),
                     Pts([(2.889, 75.56, "$(2.89,\\ 75.6)$")], color="g")])

VIDEO = Video(
    id="2.1", title="Composite and Inverse Functions", chip="2.1 · Functions",
    hook=Hook("Composite and Inverse Functions", "Inside out, swap and solve, and restricted domains",
              "Composite and inverse functions. They show up in almost every Paper 1, and inside the long Section B questions too. "
              "The rules are short. Work inside out for a composite. Swap and rearrange for an inverse. By the end, this will feel easy."),
    plan=Plan("What we'll cover", "Seven questions.", [
        ("Values from a graph", "First, values from a graph."),
        ("Composite functions", "Second, composites with unknowns."),
        ("Inverse of a rational function", "Third, finding an inverse."),
        ("Self-inverse functions", "Fourth, self-inverse functions."),
        ("Restricted domains", "Fifth, restricted domains."),
        ("Calculator modelling", "And last, a long calculator question."),
    ]),
    core=[
        Core("Composite functions", "Big idea one.", [
            ("M:(f\\circ g)(x)=f(g(x))", "f after g means f of g of x."),
            ("Work from the inside out: $g$ first, then $f$", "Always work from the inside out. g goes first, then f."),
            ("$f\\circ g$ is usually not $g\\circ f$", "Order matters."),
        ]),
        Core("Inverse functions", "Big idea two.", [
            ("$f^{-1}$ undoes $f$: $f(f^{-1}(x))=x$", "The inverse undoes the function."),
            ("To find it: swap $x$ and $y$, then make $y$ the subject", "Swap x and y, then make y the subject."),
            ("Domain of $f^{-1}$ $=$ range of $f$. The graph is a reflection in $y=x$", "The domain of the inverse is the range of f. The graph is a reflection in y equals x."),
        ]),
        Core("One to one, and special cases", "Big idea three.", [
            ("Inverse exists only if $f$ is one to one: restrict the domain", "An inverse needs f to be one to one. If not, restrict the domain."),
            ("Self-inverse: $f^{-1}=f$, so $f(f(x))=x$", "Self-inverse means f of f of x is x."),
            ("$(f\\circ g)^{-1}=g^{-1}\\circ f^{-1}$", "For the inverse of a composite, reverse the order."),
        ]),
    ],
    questions=[
        # ------------------------------------------------------------------ Q1
        Question(num=1, kind="Values from a graph", calc=False,
            q_lines=[r"$f$ has domain $-2\leq x\leq 5$. Its graph is two straight lines joining $(-2,7)$, $(1,-2)$ and $(5,-4)$.",
                     r"The function $g$ is given by $g(x)=3x-2$, for all real $x$.",
                     ("a", r"Find $(f\circ g)(1)$.", 2),
                     ("b", r"State the domain of $f^{-1}$, and the end points of its graph.", 2),
                     ("c", r"Find the value of $x$ for which $(f^{-1}\circ g)(x)=-1$.", 3)],
            say_q="The function f has domain from minus 2 to 5. Its graph is two straight lines, joining the points minus 2, 7, then 1, minus 2, then 5, minus 4. "
                  "The function g is given by g of x equals 3 x minus 2, for all real x. "
                  "Part a. Find f after g, of 1. Part b. State the domain of f inverse, and the end points of its graph. "
                  "Part c. Find the value of x for which f inverse after g, of x, equals minus 1.",
            plan="Composite: inside first. Inverse: swap x and y. To undo an inverse, apply f.",
            say_plan="Composite means inside first. The inverse swaps x and y.",
            diagram=D1,
            beats=[
                Diag("Here is the graph of f.", n=1, focus="a"),
                Step([r"(f\circ g)(1)=f(g(1))", r"g(1)=3([[y|1]])-2=[[y|1]]", r"f(1)=-2\ \ \mathrm{(the\ corner)}"],
                     "Part a. g goes first. g of 1 is 1. Then f of 1 is minus 2, the corner."),
                Why(r"$f\circ g$ means $g$ first, then $f$. Work from the inside out.", "Trap. f after g means g goes first. Always work from the inside out.", kind="trap"),
                Ans("a", [r"(f\circ g)(1)=-2"], "So f after g, of 1, is minus 2."),
                Diag("Part b. The inverse swaps x and y. Here are the end points of f, the line y equals x, and the reflection.", n=3, focus="b"),
                Ans("b", [r"-4\leq x\leq 7", r"\mathrm{end\ points}\ (7,-2)\ \mathrm{and}\ (-4,5)"],
                    "The domain of the inverse is the range of f, so minus 4 to 7. Every point swaps, so the end points are 7, minus 2, and minus 4, 5."),
                Step([r"f^{-1}(g(x))=-1", r"g(x)=f(-1)"],
                     "Part c. Do not build f inverse. Just apply f to both sides. So g of x equals f of minus 1.", clear=True, focus="c"),
                Step([r"\mathrm{gradient}=\frac{-2-7}{1-(-2)}=-3", r"f(x)=-3x+1\ \Rightarrow\ f(-1)=4"],
                     "Minus 1 is not a corner, so use the line. The gradient is minus 3, so f of x is minus 3 x plus 1. That gives 4."),
                Step([r"3x-2=4", r"x=2"], "Set g of x equal to 4. So 3 x is 6, and x is 2."),
                Ans("c", [r"x=2"], "So x equals 2."),
            ],
            rule="Composite: inside first. Inverse: swap x and y. To remove f inverse, apply f to both sides.",
            say_rule="Pattern rule. Inside first. An inverse swaps x and y. To remove an inverse, apply f."),

        # ------------------------------------------------------------------ Q2
        Question(num=2, kind="Composite with an exponential", calc=False,
            q_lines=[r"$f(x)=\mathrm{e}^x+1$ and $g(x)=x^2-3x+k$, for real $x$, where $k$ is a constant.",
                     ("a", r"Show that $(g\circ f)(x)=\mathrm{e}^{2x}-\mathrm{e}^x+k-2$.", 3),
                     ("b", r"Given that $(g\circ f)(0)=-2$, find the value of $k$.", 2),
                     ("c", r"Hence, solve $(g\circ f)(x)=0$.", 4)],
            say_q="f of x equals e to the x plus 1, and g of x equals x squared minus 3 x plus k, for real x, where k is a constant. "
                  "Part a. Show that g after f, of x, equals e to the 2 x, minus e to the x, plus k minus 2. "
                  "Part b. Given that g after f, of 0, equals minus 2, find the value of k. "
                  "Part c. Hence, solve g after f, of x, equals zero.",
            plan="f goes inside g. Expand. For part c it is a quadratic in e to the x.",
            say_plan="Put f inside g, then expand. Part c is a quadratic in e to the x.",
            beats=[
                Step([r"(g\circ f)(x)=g([[c|\mathrm{e}^x+1]])", r"=([[c|\mathrm{e}^x+1]])^2-3([[c|\mathrm{e}^x+1]])+k"],
                     "Part a. Put f inside g. Wherever g has an x, write e to the x plus 1.", focus="a"),
                Why("Put brackets round the whole of $f(x)$. Then expand with care.", "Put brackets round all of f. Then expand with care.", kind="trap"),
                Step([r"=\mathrm{e}^{2x}+2\mathrm{e}^x+1-3\mathrm{e}^x-3+k", r"=\mathrm{e}^{2x}-\mathrm{e}^x+k-2"],
                     "Expand the square. e to the x, all squared, is e to the 2 x. Then collect the e to the x terms, and the numbers."),
                Ans("a", [r"(g\circ f)(x)=\mathrm{e}^{2x}-\mathrm{e}^x+k-2\ \ \mathrm{shown}"], "That is the result we had to show."),
                Step([r"(g\circ f)(0)=\mathrm{e}^{0}-\mathrm{e}^{0}+k-2=k-2", r"k-2=-2"],
                     "Part b. Put x equals zero. e to the zero is 1, so we get k minus 2. That equals minus 2.", clear=True, focus="b"),
                Ans("b", [r"k=0"], "So k is zero."),
                Step([r"\mathrm{e}^{2x}-\mathrm{e}^x-2=0", r"u=\mathrm{e}^x:\ \ u^2-u-2=0", r"(u-2)(u+1)=0"],
                     "Part c. Use k equals 0. It is a quadratic in e to the x, so let u be e to the x, and factorise.", clear=True, focus="c"),
                Step([r"\mathrm{e}^x=2\ \Rightarrow\ x=\ln 2", r"\mathrm{e}^x=-1\ \ \times"],
                     "So e to the x is 2 or minus 1. 2 gives x equals natural log of 2. And minus 1 gives nothing."),
                Why(r"$\mathrm{e}^x$ is always positive, so $\mathrm{e}^x=-1$ is impossible. Write that sentence, it earns a mark.",
                    "This is where people lose marks. e to the x is always positive. Write that sentence down, there is a mark for it.", kind="trap"),
                Ans("c", [r"x=\ln 2"], "So x equals the natural log of 2."),
            ],
            rule="Composite: put the inside function in brackets. Quadratic in e^x? Substitute, then reject any negative e^x.",
            say_rule="Pattern rule. Brackets round the inside function. Quadratic in e to the x? Reject negatives."),

        # ------------------------------------------------------------------ Q3
        Question(num=3, kind="Find a function from a composite", calc=False,
            q_lines=[r"$f(x)=ax+b$, where $a$ and $b$ are integers, and $g(x)=x^2-2x$, for real $x$.",
                     ("a", r"Show that $(g\circ f)(x)=a^2x^2+2a(b-1)x+b^2-2b$.", 2),
                     ("b", r"Given that $(g\circ f)(x)=9x^2+6x$ for all $x$, find the two possible functions $f$.", 5)],
            say_q="f of x equals eigh x plus b, where eigh and b are integers, and g of x equals x squared minus 2 x, for real x. "
                  "Part a. Show that g after f, of x, equals eigh squared x squared, plus 2 eigh, times b minus 1, times x, plus b squared minus 2 b. "
                  "Part b. Given that g after f, of x, equals 9 x squared plus 6 x for all x, find the two possible functions f.",
            plan="Build the composite with a and b in it. Then match coefficients.",
            say_plan="Build the composite, then match coefficients.",
            beats=[
                Step([r"(g\circ f)(x)=([[c|ax+b]])^2-2([[c|ax+b]])", r"=a^2x^2+2abx+b^2-2ax-2b"],
                     "Part a. Put f inside g. Square the bracket, take away 2 times the bracket, and expand.", focus="a"),
                Ans("a", [r"(g\circ f)(x)=a^2x^2+2a(b-1)x+b^2-2b\ \ \mathrm{shown}"], "Take out a common factor of 2 eigh from the x terms, and that is the form we had to show."),
                Step([r"a^2x^2+2a(b-1)x+b^2-2b\equiv 9x^2+6x"],
                     "Part b. This must equal 9 x squared plus 6 x for every x. So we match the coefficients.", clear=True, focus="b"),
                Step([r"x^2:\ \ a^2=9", r"a=3\ \ \mathrm{or}\ \ a=-3"], "The x squared terms give eigh squared equals 9."),
                Why("Two possible functions means two values of $a$. Do not forget the negative.", "Two possible functions means two values of eigh. Do not forget the negative one.", kind="trap"),
                Step([r"x:\ \ 2a(b-1)=6\ \Rightarrow\ a(b-1)=3", r"a=3:\ \ b=2", r"a=-3:\ \ b=0"],
                     "The x terms give eigh times b minus 1 equals 3. For eigh equals 3, b is 2. For eigh equals minus 3, b is 0."),
                Step([r"\mathrm{constant:}\ \ b^2-2b=0", r"b=2:\ 4-4=0\ \checkmark", r"b=0:\ 0-0=0\ \checkmark"],
                     "Now check both in the constant term. Both give zero. If one failed, we would reject it."),
                Ans("b", [r"f(x)=3x+2", r"f(x)=-3x"], "So f of x is 3 x plus 2, or f of x is minus 3 x."),
            ],
            rule="Unknown function in a composite: build the composite, then match coefficients and check the constant.",
            say_rule="Pattern rule. Build the composite, match coefficients, check the constant."),

        # ------------------------------------------------------------------ Q4
        Question(num=4, kind="Inverse of a rational function", calc=False,
            q_lines=[r"$f(x)=\frac{3x+1}{x-2}$, for real $x$, $x\neq 2$.",
                     ("a", r"Find an expression for $f^{-1}(x)$.", 3),
                     ("b", r"State the domain and the range of $f^{-1}$.", 2),
                     ("c", r"The function $g$ is such that $(f\circ g)(x)=x+1$. Find $g(x)$.", 3)],
            say_q="f of x equals 3 x plus 1, over x minus 2, for real x not equal to 2. "
                  "Part a. Find an expression for f inverse of x. "
                  "Part b. State the domain and the range of f inverse. "
                  "Part c. The function g is such that f after g, of x, equals x plus 1. Find g of x.",
            plan="Swap x and y, collect the y terms, factorise. Then use the inverse to undo f.",
            say_plan="Swap, collect the y terms, factorise. Then apply the inverse.",
            beats=[
                Step([r"x=\frac{3y+1}{y-2}", r"x(y-2)=3y+1\ \Rightarrow\ xy-2x=3y+1"],
                     "Part a. Swap x and y first. Then multiply by y minus 2, and expand.", focus="a"),
                Step([r"xy-3y=2x+1", r"y(x-3)=2x+1"], "Collect every y term on one side. Then factorise y out. This is the key move."),
                Ans("a", [r"f^{-1}(x)=\frac{2x+1}{x-3}"], "Divide by x minus 3. So f inverse of x is 2 x plus 1, over x minus 3."),
                Step([r"f(x)=3+\frac{7}{x-2}", r"\frac{7}{x-2}\neq0\ \Rightarrow\ f(x)\neq3"],
                     "Part b. Write f as 3 plus 7 over x minus 2. That fraction is never zero, so f is never 3.", clear=True, focus="b"),
                Ans("b", [r"\mathrm{domain:}\ \ x\neq3", r"\mathrm{range:}\ \ f^{-1}(x)\neq2"],
                    "Domain of the inverse is the range of f, so x is not 3. Range of the inverse is the domain of f, so not 2."),
                Step([r"f(g(x))=x+1", r"g(x)=f^{-1}(x+1)"],
                     "Part c. Apply f inverse to both sides. So g of x is f inverse of x plus 1.", clear=True, focus="c"),
                Step([r"g(x)=\frac{2(x+1)+1}{(x+1)-3}"], "Use part a. Replace every x with x plus 1."),
                Why("Put $x+1$ in brackets, in both places. Brackets stop sign errors.", "Put x plus 1 in brackets, in both places. That stops sign errors.", kind="trap"),
                Ans("c", [r"g(x)=\frac{2x+3}{x-2}"], "Tidy up the top and the bottom. So g of x is 2 x plus 3, over x minus 2."),
            ],
            rule="Inverse: swap, collect the y terms, factorise. Domain of f inverse is the range of f. To find g in f(g(x))=h(x), apply f inverse.",
            say_rule="Pattern rule. Swap, collect y, factorise. For a hidden function, apply the inverse."),

        # ------------------------------------------------------------------ Q5
        Question(num=5, kind="Self-inverse functions", calc=False,
            q_lines=[r"$f(x)=\frac{3x+k}{x+p}$, for $x\neq -p$, where $k$ and $p$ are constants. $f$ is self-inverse.",
                     ("a", r"Show that $p=-3$.", 5),
                     ("b", r"Given that $f(1)=-4$, find the value of $k$.", 2),
                     ("c", r"Find the value of $f(f(11))$.", 1)],
            say_q="f of x equals 3 x plus k, over x plus p, for x not equal to minus p, where k and p are constants. f is self-inverse. "
                  "Part a. Show that p equals minus 3. "
                  "Part b. Given that f of 1 equals minus 4, find the value of k. "
                  "Part c. Find the value of f of f of 11.",
            plan="Self-inverse means f inverse equals f. Find the inverse, set it equal to f, compare coefficients.",
            say_plan="Self-inverse means the inverse equals f. Then compare coefficients.",
            beats=[
                Step([r"x=\frac{3y+k}{y+p}\ \Rightarrow\ xy+px=3y+k", r"y(x-3)=k-px", r"f^{-1}(x)=\frac{k-px}{x-3}"],
                     "Part a. First find the inverse. Swap x and y, multiply out, put the y terms together, and factorise.", focus="a"),
                Why(r"Self-inverse means $f^{-1}(x)=f(x)$. This is the same as $f(f(x))=x$.", "Self-inverse means the inverse equals f. That is the same as f of f of x equals x.", kind="tip"),
                Step([r"\frac{k-px}{x-3}=\frac{3x+k}{x+p}", r"(k-px)(x+p)=(3x+k)(x-3)"], "Now set the inverse equal to f, and cross multiply.", clear=True),
                Step([r"x^2:\ \ -p=3\ \Rightarrow\ p=-3"], "They are equal for every x, so compare coefficients. The x squared terms give minus p equals 3."),
                Ans("a", [r"p=-3\ \ \mathrm{shown}"], "So p is minus 3, as we had to show. The x terms agree too, since p squared is 9."),
                Step([r"f(x)=\frac{3x+k}{x-3}", r"f(1)=\frac{3+k}{1-3}=-4", r"3+k=8\ \Rightarrow\ k=5"],
                     "Part b. Put p equals minus 3 in. Then put x equals 1. Multiply by minus 2, so 3 plus k is 8.", clear=True, focus="b"),
                Ans("b", [r"k=5"], "So k is 5."),
                Step([r"f(f(x))=x\ \Rightarrow\ f(f(11))=11"], "Part c. Self-inverse means f of f of x is x. So f of f of 11 is just 11.", clear=True, focus="c"),
                Ans("c", [r"f(f(11))=11"], "So the answer is 11."),
            ],
            rule="Self-inverse: f inverse equals f, so f of f of x is x. Find the inverse and compare coefficients.",
            say_rule="Pattern rule. Self-inverse means f of f of x is x."),

        # ------------------------------------------------------------------ Q6
        Question(num=6, kind="Restricted domain and composite domain", calc=False,
            q_lines=[r"$f(x)=x^2-6x+10$, for $x\geq k$, where $k$ is a constant.",
                     ("a", r"Write $f(x)$ as $(x-h)^2+c$. Hence find the smallest $k$ for which $f^{-1}$ exists.", 4),
                     ("b", r"For this $k$, find $f^{-1}(x)$ and state its domain.", 3),
                     ("c", r"Solve $f(x)=f^{-1}(x)$.", 4),
                     ("d", r"$h(x)=\frac{1}{x-5}$, $x\neq5$. Find the largest domain of $h\circ f$.", 3)],
            say_q="f of x equals x squared minus 6 x plus 10, for x greater than or equal to k, where k is a constant. "
                  "Part a. Write f of x as x minus h, all squared, plus c. Hence find the smallest k for which f inverse exists. "
                  "Part b. For this k, find f inverse of x, and state its domain. "
                  "Part c. Solve f of x equals f inverse of x. "
                  "Part d. h of x equals 1 over x minus 5, for x not equal to 5. Find the largest domain of h after f.",
            plan="Complete the square. Cut at the vertex so f is one to one. Swap, then check every answer against the domain.",
            say_plan="Complete the square, cut at the vertex, swap, and check the domain.",
            diagram=D6,
            beats=[
                Step([r"f(x)=x^2-6x+10=(x-3)^2-9+10", r"f(x)=(x-3)^2+1"],
                     "Part a. Complete the square. Half of minus 6 is minus 3, so x minus 3 squared, take away 9, add 10.", focus="a"),
                Diag("Here is the whole parabola, dashed. Our f is only the solid part.", n=3),
                Why(r"$f$ must be one to one. Cut at the turning point. $k=3$ is allowed, so do not write $k>3$.",
                    "For an inverse, f must be one to one, so cut at the turning point. Trap. k equals 3 is allowed.", kind="trap"),
                Ans("a", [r"f(x)=(x-3)^2+1", r"k=3"], "So f of x is x minus 3 squared plus 1, and the smallest k is 3."),
                Step([r"x=(y-3)^2+1", r"y-3=\pm\sqrt{x-1}", r"y=3+\sqrt{x-1}"],
                     "Part b. Swap x and y. Make y the subject. Choose the plus sign, because y must be 3 or more.", clear=True, focus="b"),
                Diag("Here is the inverse, a reflection in y equals x.", n=2),
                Step([r"\mathrm{domain\ of\ }f^{-1}=\mathrm{range\ of\ }f", r"x\geq1"], "The domain of the inverse is the range of f. f never goes below 1, so x is at least 1."),
                Ans("b", [r"f^{-1}(x)=3+\sqrt{x-1}", r"x\geq1"], "So f inverse of x is 3 plus the square root of x minus 1, and x is at least 1."),
                Step([r"f(x)=f^{-1}(x)\ \Rightarrow\ f(x)=x", r"x^2-7x+10=0", r"(x-2)(x-5)=0"],
                     "Part c. They meet on the line y equals x. So set f of x equal to x, and factorise. x is 2 or 5.", clear=True, focus="c"),
                Why(r"Check the domain. $f$ needs $x\geq3$, so $x=2$ is rejected.", "This is where people lose marks. f needs x of 3 or more. So x equals 2 is rejected.", kind="trap"),
                Ans("c", [r"x=5"], "So x equals 5."),
                Step([r"h(f(x))=\frac{1}{f(x)-5}", r"f(x)=5\ \Rightarrow\ (x-3)^2=4", r"x=5\ \ \mathrm{or}\ \ x=1"], "Part d. The bottom of h must not be zero, so f of x must not be 5. That gives x is 5 or 1.", clear=True, focus="d"),
                Why(r"$x=1$ is outside the domain $x\geq3$, so it does not matter. Only $x=5$ must be removed.", "x equals 1 is below 3, so it is not in the domain anyway. Only x equals 5 must be removed.", kind="trap"),
                Ans("d", [r"x\geq3,\ \ x\neq5"], "So the largest domain is x at least 3, but x not equal to 5."),
            ],
            rule="Restrict at the vertex. Swap for the inverse, choose the root that matches the domain. Always check answers against the domain.",
            say_rule="Pattern rule. Cut at the vertex. Pick the root that matches the domain. Check every answer."),

        # ------------------------------------------------------------------ Q7
        Question(num=7, kind="Modelling with inverse and composite", calc=True,
            q_lines=[r"A tea cools. After $t$ minutes, $T(t)=20+70\mathrm{e}^{-0.08t}$ degrees Celsius, for $t\geq0$.",
                     ("a", r"Find $T^{-1}(x)$ and state its domain.", 4),
                     ("b", r"Find the time to cool to $60^\circ$C, to 3 s.f.", 2),
                     ("c", r"Coffee: $C(t)=90-5t$, $0\leq t\leq14$. Both start at $90^\circ$C. Find the next time they match.", 3),
                     ("d", r"$F(x)=1.8x+32$ gives $^\circ$F. Find $(F\circ T)^{-1}(130)$.", 4)],
            say_q="A tea cools. After t minutes, its temperature is T of t equals 20 plus 70 e to the minus 0.08 t degrees, for t at least zero. "
                  "Part a. Find T inverse of x, and its domain. "
                  "Part b. Find the time to reach 60 degrees, to 3 significant figures. "
                  "Part c. A coffee has C of t equals 90 minus 5 t, for t from 0 to 14. Both start at 90 degrees. Find the next time they match. "
                  "Part d. F of x equals 1.8 x plus 32 gives degrees Fahrenheit. Find F after T, all inverse, of 130.",
            plan="Swap and use ln for the inverse. Use the GDC for the intersection. Reverse the order for the inverse of a composite.",
            say_plan="A natural log for the inverse. The calculator for the intersection. Reverse the order for a composite inverse.",
            diagram=D7,
            beats=[
                Step([r"x=20+70\mathrm{e}^{-0.08y}", r"\frac{x-20}{70}=\mathrm{e}^{-0.08y}", r"-0.08y=\ln\left(\frac{x-20}{70}\right)"],
                     "Part a. Swap x and y. Get the exponential alone. Then take natural logs.", focus="a"),
                Step([r"T^{-1}(x)=12.5\ln\left(\frac{70}{x-20}\right)", r"\mathrm{range\ of\ }T:\ 20<T\leq90"],
                     "Divide by minus 0.08, and flip the fraction. The domain of the inverse is the range of T, 20 to 90."),
                Ans("a", [r"T^{-1}(x)=12.5\ln\left(\frac{70}{x-20}\right)", r"20<x\leq90"],
                    "So T inverse is 12.5 ln of 70 over x minus 20, for x between 20 and 90."),
                Step([r"T^{-1}(60)=12.5\ln\left(\frac{70}{40}\right)"],
                     "Part b. The inverse gives a time. So put 60 into it.", clear=True, focus="b"),
                Why("Type 12.5, times, ln, open bracket, 70, divided by, 40, close bracket. It shows 6.9952. Write 7.00, not 7.", "Type 12.5 times ln of 70 over 40. Three significant figures, so write 7.00.", kind="gdc"),
                Ans("b", [r"t=7.00\ \mathrm{minutes}"], "So 7.00 minutes."),
                Diag("Part c. Both start at 90. Here are both graphs.", n=2, focus="c"),
                Why(r"Menu, Graph. Enter $y_1=20+70\mathrm{e}^{-0.08x}$ and $y_2=90-5x$. Then Analyze Graph, Intersection.",
                    "On the calculator, open Graph. Enter y1 and y2. Then choose Analyze Graph, then Intersection.", kind="gdc"),
                Step([r"\mathrm{intersection:}\ \ (2.89,\ 75.6)"], "The second intersection is at 2.89 minutes.", clear=True),
                Why("At $t=0$ both are $90$. That is not the answer. The question says the next time.", "At t equals 0, both are 90. That is not the answer. The question says the next time.", kind="trap"),
                Ans("c", [r"t=2.89\ \mathrm{minutes}"], "So 2.89 minutes."),
                Step([r"(F\circ T)^{-1}=T^{-1}\circ F^{-1}"],
                     "Part d. Reverse the order, like socks and shoes. It is T inverse after F inverse.", clear=True, focus="d"),
                Step([r"F^{-1}(130)=\frac{130-32}{1.8}=54.44\ldots", r"T^{-1}(54.44\ldots)=12.5\ln\left(\frac{70}{54.44\ldots-20}\right)"], "Undo F first. Subtract 32, divide by 1.8, giving 54.44. Then T inverse of that."),
                Why("Press the answer key, Ans, to carry the full number forward. Do not retype 54.4.", "Use the answer key to carry the full number forward. Do not retype 54.4.", kind="gdc"),
                Ans("d", [r"(F\circ T)^{-1}(130)=8.86"], "So the answer is 8.86 minutes."),
            ],
            rule="Exponential inverse: isolate, then ln. Inverse of a composite: reverse the order. GDC intersection: ignore the starting point.",
            say_rule="Pattern rule. Isolate, then ln. Reverse the order for a composite inverse."),
    ],
    outro=Outro(
        recap=[
            ("Values from a graph: inside first, swap for inverse", "Composites go inside first. Inverses swap x and y."),
            ("Composite with unknowns: brackets, expand, match", "Brackets, expand, match coefficients."),
            ("Inverse of a rational function: swap, collect y, factorise", "Swap, collect y, factorise. Apply the inverse to find a hidden function."),
            ("Self-inverse: f(f(x)) = x", "Self-inverse means f of f of x is x."),
            ("Restricted domain: cut at the vertex, check the domain", "Cut at the vertex, swap, check the domain."),
            ("Modelling: ln for the inverse, reverse the order", "Natural log for the inverse. Reverse the order for a composite inverse."),
        ],
        say_recap="Let's recap.",
        stuck=[("Which function goes first?", "First, which function goes first?"),
               ("Is it one to one, and what are the domain and range?", "Second, is it one to one, and what are the domain and range?"),
               ("Can I undo it with the inverse?", "Third, can I undo it with the inverse?")],
        say_stuck="When you are stuck, ask three questions.",
        say_final="Now go do the past papers."),
)
