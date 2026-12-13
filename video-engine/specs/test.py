from engine.api import *

D = Diagram(xlim=(-3, 4), ylim=(-6, 8), xticks=[-2, 0, 2, 4], yticks=[-4, 0, 4, 8],
            layers=[Curve("x**3-2*x**2-x+2", color="c", label="$f$"),
                    Pts([(-1, 0, "$-1$"), (1, 0, "$1$"), (2, 0, "$2$")], color="y"),
                    VLine(0, color="p")])

VIDEO = Video(
    id="T.0", title="Engine test", chip="Test",
    hook=Hook("Polynomials", "Factor theorem, remainder theorem and roots", "Welcome. This is a test of the video engine. Polynomials show up in almost every Paper 1."),
    plan=Plan("What we'll cover", "Here is the plan.", [("Factor theorem", "First, the factor theorem."), ("Remainder theorem", "Then the remainder theorem.")]),
    core=[Core("Factor theorem", "Big idea one.", [("If $f(a)=0$ then $(x-a)$ is a factor", "If f of eigh is zero, then x minus eigh is a factor."),
                                               ("M:f(x)=(x-a)\\,q(x)", "So we can always write it like this.")])],
    questions=[Question(num=1, kind="Factor theorem", calc=False,
        q_lines=["The polynomial $f(x)=x^3-2x^2-x+2$.", ("a", "Show that $(x-1)$ is a factor of $f(x)$.", 2), ("b", "Hence solve $f(x)=0$.", 4)],
        say_q="The polynomial f of x equals x cubed minus 2 x squared minus x plus 2. Part eigh. Show that x minus 1 is a factor. Part b. Hence solve f of x equals zero.",
        plan="Zero remainder means a factor, then divide and solve the quadratic.", say_plan="We want a factor, so we test x equals one.",
        diagram=D,
        beats=[
          Step(["f([[c:a|1]])=[[c|1]]^3-2([[c|1]])^2-[[c|1]]+2"], "Substitute x equals 1.", focus="a"),
          Step(["=1-2-1+2=[[g:z|0]]"], "That gives zero.", hl=["z"]),
          Why("A zero remainder means $(x-1)$ divides exactly, so it is a factor.", "Zero remainder means it divides exactly."),
          Ans("a", ["f(1)=0\\ \\Rightarrow\\ (x-1)\\ \\mathrm{is\\ a\\ factor}"], "So x minus 1 is a factor."),
          Diag("Here is the graph. It crosses the axis at the roots.", n=2, focus="b"),
          Step(["f(x)=(x-1)(x^2-x-2)", "[[:s|(x-2)(x+1)]]"], "Divide out the factor, then factorise the quadratic.", clear=True, hl=["s"]),
          Ans("b", ["x=-1,\\ 1,\\ 2"], "The roots are minus one, one and two."),
        ],
        rule="Zero remainder means factor. Then divide, factorise, solve.", say_rule="Pattern. Zero remainder means factor.")],
    outro=Outro([("Factor theorem", "Factor theorem.")], "Recap.", [("What is the unknown?", "What is the unknown?")], "Stuck?", "Now go do the past papers."),
)
