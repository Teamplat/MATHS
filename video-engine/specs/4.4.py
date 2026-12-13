from engine.api import *

# ---------------------------------------------------------------- Q1: formula distribution, unknown k, E(X), conditional
Q1 = Question(
    num=1, kind="Find k, then E of X", calc=False,
    q_lines=[
        "The random variable $X$ has $\\mathrm{P}(X=x)=k(5-x)$ for $x=1,\\ 2,\\ 3,\\ 4$.",
        ("a", "Find the value of $k$.", 2),
        ("b", "Find $\\mathrm{E}(X)$.", 2),
        ("c", "Find $\\mathrm{P}(X\\geq 2\\mid X\\leq 3)$.", 3),
    ],
    say_q="The random variable X has probability of X equals x equal to k times, 5 minus x, for x equals 1, 2, 3 and 4. "
          "Part a. Find the value of k. Part b. Find the expected value of X. Part c. Find the probability that X is at least 2, given that X is at most 3.",
    plan="All probabilities add to 1. That gives k. Then E(X) is each value times its probability.",
    say_plan="We want k, hiding in a formula. So we build the table, then use the one rule every distribution has. It adds to 1.",
    beats=[
        Step(["@tab{x,1,2,3,4;\\mathrm{P}(X=x),4k,3k,2k,k}"],
             "First, turn the formula into a table. Put in x equals 1, 2, 3 and 4. We get 4 k, 3 k, 2 k, and k.", focus="a"),
        Step(["4k+3k+2k+k=1", "10k=1"],
             "Now the big rule. All the probabilities add up to 1. So 10 k equals 1. Write this line, it is the method mark."),
        Ans("a", ["k=\\frac{1}{10}"], "So k is one tenth."),
        Step(["@tab{x,1,2,3,4;\\mathrm{P}(X=x),0.4,0.3,0.2,0.1}", "\\mathrm{E}(X)=1(0.4)+2(0.3)+3(0.2)+4(0.1)"],
             "Now put k back in, to get real numbers. For the expected value, take each x times its own probability, and add.", clear=True, focus="b"),
        Step(["=0.4+0.6+0.6+0.4=[[g:z|2]]"], "That adds to 2.", hl=["z"]),
        Why("Multiply each $x$ by its OWN probability. Do not just average 1, 2, 3, 4.",
            "The trap is averaging the x values. Weight each one by its probability.", kind="trap"),
        Ans("b", ["\\mathrm{E}(X)=2"], "The expected value is 2."),
        Step(["\\mathrm{P}(X\\geq 2\\mid X\\leq 3)=\\frac{\\mathrm{P}(2\\leq X\\leq 3)}{\\mathrm{P}(X\\leq 3)}"],
             "This is conditional probability. The thing we are given, X at most 3, goes on the bottom.", clear=True, focus="c"),
        Step(["=\\frac{0.3+0.2}{0.4+0.3+0.2}=\\frac{0.5}{0.9}"],
             "On top, X is 2 or 3. On the bottom, X is 1, 2 or 3."),
        Ans("c", ["\\mathrm{P}=\\frac{5}{9}"], "The answer is five ninths."),
    ],
    rule="Unknown in a distribution? Sum of probabilities = 1. E(X) = add up x times P.",
    say_rule="Pattern rule. Unknown in a distribution? The probabilities add to 1. Then x times P.",
)

# ---------------------------------------------------------------- Q2: quadratic in k, reject, E(X)
Q2 = Question(
    num=2, kind="Quadratic in k, reject a root", calc=True,
    q_lines=[
        "$X=1,\\ 2,\\ 3,\\ 4,\\ 5$ with $\\mathrm{P}(X=x)=0.1,\\ k,\\ 3k^2,\\ 0.3,\\ k+2k^2$, where $k$ is a constant.",
        ("a", "Show that $5k^2+2k-0.6=0$.", 2),
        ("b", "Find $k$, giving a reason for your choice.", 3),
        ("c", "Find $\\mathrm{E}(X)$.", 2),
    ],
    say_q="The random variable X takes the values 1, 2, 3, 4 and 5. The probabilities are 0.1, then k, then 3 k squared, then 0.3, then k plus 2 k squared, where k is a constant. "
          "Part a. Show that 5 k squared plus 2 k minus 0.6 equals zero. Part b. Find k, giving a reason for your choice. Part c. Find the expected value of X.",
    plan="Sum to 1 gives a quadratic. Solve it, then reject any k that makes a probability negative.",
    say_plan="We want k, but it is stuck in a quadratic. The twist is that a quadratic gives two answers, and one must go.",
    beats=[
        Step(["0.1+k+3k^2+0.3+k+2k^2=1", "5k^2+2k-0.6=0"],
             "Add all five probabilities and set them equal to 1. Collect like terms, and take 1 from both sides.", focus="a"),
        Ans("a", ["5k^2+2k-0.6=0\\ \\ \\mathrm{(shown)}"], "That is exactly the equation we were asked to show."),
        Step(["5k^2+2k-0.6=0"], "Now solve it. This is a calculator job.", clear=True, focus="b"),
        Why("Open the polynomial solver, degree 2. Enter 5, 2 and minus 0.6.",
            "Open the polynomial root finder. Choose degree 2. Type 5, 2, and minus 0.6.", kind="gdc"),
        Step(["k=0.2", "\\mathrm{or}\\,\\,[[:r|k=-0.6]]"], "The calculator gives k equals 0.2, or k equals minus 0.6."),
        Fx("Now the twist. Minus 0.6 has to go.", strike=["r"]),
        Why("If $k=-0.6$ then $\\mathrm{P}(X=2)=k$ is negative. Probabilities are never negative.",
            "With k equal to minus 0.6, the probability of 2 is negative. That is impossible. Always give this reason.", kind="trap"),
        Ans("b", ["k=0.2", "\\mathrm{since\\ k=-0.6\\ gives\\ a\\ negative\\ probability}"], "So k is 0.2, because minus 0.6 would give a negative probability."),
        Step(["@tab{x,1,2,3,4,5;\\mathrm{P}(X=x),0.1,0.2,0.12,0.3,0.28}", "\\mathrm{E}(X)=0.1+0.4+0.36+1.2+1.4"],
             "Put k equals 0.2 into every probability. Then x times P, added up.", clear=True, focus="c"),
        Step(["=3.46"], "That adds to 3.46."),
        Why("Or: x in List 1, probabilities in List 2, then 1-variable stats. The mean is $\\mathrm{E}(X)$.",
            "Or put x in list 1, probabilities in list 2, and run one variable stats. The mean is the expected value.", kind="gdc"),
        Ans("c", ["\\mathrm{E}(X)=3.46"], "The expected value is 3.46."),
    ],
    rule="Quadratic in k? Solve it, then REJECT any root that makes a probability negative.",
    say_rule="Pattern rule. Quadratic in k? Solve, then reject any k that gives a negative probability.",
)

# ---------------------------------------------------------------- Q3: range of a, E(X), Var(X), Var(3-2X)
Q3 = Question(
    num=3, kind="Range of a, variance and linear change", calc=False,
    q_lines=[
        "$X=1,\\ 2,\\ 3,\\ 4$ with $\\mathrm{P}(X=x)=3a,\\ \\ 0.5-2a,\\ \\ a,\\ \\ 0.5-2a$.",
        ("a", "Find the possible values of $a$.", 2),
        ("b", "Given that $\\mathrm{E}(X)=2.4$, find $a$.", 3),
        ("c", "Find $\\mathrm{Var}(X)$ and $\\mathrm{Var}(3-2X)$.", 5),
    ],
    say_q="The random variable X takes the values 1, 2, 3 and 4. The probabilities are 3 eigh, then 0.5 minus 2 eigh, then eigh, then 0.5 minus 2 eigh. "
          "Part a. Find the possible values of eigh. Part b. Given that the expected value of X is 2.4, find eigh. "
          "Part c. Find the variance of X, and the variance of 3 minus 2 X.",
    plan="Every probability must be 0 or more. Then E(X), then E(X squared), then Var = E(X squared) minus mean squared.",
    say_plan="Three jobs. The range of eigh, then eigh itself, then the variance.",
    beats=[
        Step(["3a\\geq 0\\ \\Rightarrow\\ a\\geq 0", "0.5-2a\\geq 0\\ \\Rightarrow\\ a\\leq 0.25"],
             "Every probability must be zero or more. So eigh is at least zero. And 0.5 minus 2 eigh at least zero gives eigh at most 0.25.", focus="a"),
        Why("Check EVERY probability, not just the first one.",
            "Check every single probability. Here the second one sets the upper limit.", kind="trap"),
        Ans("a", ["0\\leq a\\leq 0.25"], "So eigh is between 0 and 0.25."),
        Step(["\\mathrm{E}(X)=3a+2(0.5-2a)+3a+4(0.5-2a)", "=3a+1-4a+3a+2-8a=3-6a"],
             "Expected value, with eigh still in it. Each x times its probability. Expand and collect. We get 3 minus 6 eigh.", clear=True, focus="b"),
        Step(["3-6a=2.4", "a=[[g:z|0.1]]"], "Now use the given value. 3 minus 6 eigh equals 2.4. So 6 eigh is 0.6, and eigh is 0.1.", hl=["z"]),
        Ans("b", ["a=0.1"], "So eigh is 0.1."),
        Step(["@tab{x,1,2,3,4;\\mathrm{P}(X=x),0.3,0.3,0.1,0.3}", "\\mathrm{E}(X^2)=0.3+1.2+0.9+4.8=7.2"],
             "Put eigh equals 0.1 into the table. For the variance we need E of X squared. Square each x, then times its probability.", clear=True, focus="c"),
        Why("Square the $x$ value, not the probability.", "Square the x value, not the probability.", kind="trap"),
        Step(["\\mathrm{Var}(X)=\\mathrm{E}(X^2)-[\\mathrm{E}(X)]^2", "=7.2-2.4^2=7.2-5.76=1.44"],
             "E of X squared, minus the mean squared. 2.4 squared is 5.76. So the variance is 1.44."),
        Step(["\\mathrm{Var}(3-2X)=(-2)^2\\,\\mathrm{Var}(X)", "=4\\times1.44=5.76"],
             "For 3 minus 2 X, the 3 disappears, and the minus 2 gets squared. So 4 times 1.44."),
        Why("Adding 3 does not change the spread. Minus 2 is squared, so variance is never negative.",
            "Shifting does not change the spread. And minus 2 is squared, so variance can never be negative.", kind="trap"),
        Ans("c", ["\\mathrm{Var}(X)=1.44", "\\mathrm{Var}(3-2X)=5.76"], "The variance of X is 1.44. The variance of 3 minus 2 X is 5.76."),
    ],
    rule="Var(X) = E(X squared) minus mean squared. Var(aX+b) = a squared times Var(X).",
    say_rule="Pattern rule. Variance is E of X squared minus the mean squared. For a X plus b, the b vanishes.",
)

# ---------------------------------------------------------------- Q4: k, k^2, a, 2k^3 with GDC
Q4 = Question(
    num=4, kind="Two unknowns, solve on the GDC", calc=True,
    q_lines=[
        "$X=1,\\ 2,\\ 3,\\ 4$ with $\\mathrm{P}(X=x)=k,\\ k^2,\\ a,\\ 2k^3$, where $0<k<1$ and $\\mathrm{E}(X)=2.168$.",
        ("a", "Find the value of $k$ and the value of $a$.", 5),
        ("b", "Find $\\mathrm{Var}(X)$.", 2),
        ("c", "Find $\\mathrm{P}(X>\\mathrm{E}(X))$.", 2),
    ],
    say_q="The random variable X takes the values 1, 2, 3 and 4. The probabilities are k, then k squared, then eigh, then 2 k cubed, where k is between 0 and 1, and the expected value of X is 2.168. "
          "Part a. Find the value of k and the value of eigh. Part b. Find the variance of X. Part c. Find the probability that X is greater than the expected value of X.",
    plan="Two unknowns need two equations: one from the sum, one from E(X). Then let the GDC solve them.",
    say_plan="Two unknowns, so we need two equations. One from the total, one from the mean.",
    beats=[
        Step(["k+k^2+a+2k^3=1"], "Equation one. The probabilities add to 1.", focus="a"),
        Step(["k+2k^2+3a+4([[y:e|2k^3]])=2.168", "k+2k^2+3a+[[y|8k^3]]=2.168"],
             "Equation two. x times P, added up, equals 2.168. The last term is 4 times 2 k cubed, which is 8 k cubed.", hl=["e"]),
        Why("Do not forget the $x$ value. $4\\times 2k^3=8k^3$.",
            "Do not forget to multiply by the x value. 4 times 2 k cubed.", kind="trap"),
        Why("Menu, Algebra, Numerical Solve. Both equations, unknowns $k$ and $a$. Guess $k$ near 0.5.",
            "Press menu, then algebra, then numerical solve. Type both equations, with unknowns k and eigh. Give a starting guess, like k equals 0.5.", kind="gdc"),
        Step(["k=0.4,\\ \\ a=0.312"], "The solver gives k equals 0.4 and eigh equals 0.312."),
        Ans("a", ["k=0.4", "a=0.312"], "Keep the answer with k between 0 and 1. So k is 0.4 and eigh is 0.312."),
        Step(["@tab{x,1,2,3,4;\\mathrm{P}(X=x),0.4,0.16,0.312,0.128}", "\\mathrm{E}(X^2)=0.4+0.64+2.808+2.048=5.896"],
             "Fill the table. Then for the variance, first E of X squared. That is 5.896.", clear=True, focus="b"),
        Step(["\\mathrm{Var}(X)=5.896-2.168^2", "=1.195776\\ldots"],
             "Subtract the mean squared. 2.168 squared, taken from 5.896."),
        Why("Or lists, then 1-variable stats. Use the POPULATION standard deviation $\\sigma_x$, then square it.",
            "Or use lists and one variable stats. Take the population standard deviation, sigma x, and square it.", kind="gdc"),
        Ans("b", ["\\mathrm{Var}(X)=1.20\\ \\ (3\\ \\mathrm{s.f.})"], "The variance is 1.20, to 3 significant figures."),
        Step(["\\mathrm{P}(X>2.168)=\\mathrm{P}(X=3)+\\mathrm{P}(X=4)", "=0.312+0.128"],
             "Now compare with the mean. X has to be bigger than 2.168, so X is 3 or 4. Add those two probabilities.", clear=True, focus="c"),
        Why("$\\mathrm{E}(X)=2.168$ is not a value $X$ can take. So think which values are bigger.",
            "The mean is not a possible value. So just ask which values of X are bigger than it.", kind="trap"),
        Ans("c", ["\\mathrm{P}=0.44"], "The answer is 0.44."),
    ],
    rule="Two unknowns: sum = 1 AND the given E(X). Solve on the GDC, keep the sensible answer.",
    say_rule="Pattern rule. Two unknowns need two equations. The sum, and the given mean.",
)

# ---------------------------------------------------------------- Q5: build distribution from draws, fair game
Q5 = Question(
    num=5, kind="Build the distribution, fair game", calc=True,
    q_lines=[
        "Draw 3 balls, no replacement, from 6 white and 4 black. $X$ = number of black.",
        ("a", "Show that $\\mathrm{P}(X=2)=\\frac{3}{10}$.", 3),
        ("b", "Find the distribution of $X$, and $\\mathrm{E}(X)$.", 4),
        ("c", "Pay $c$ dollars, win 5 dollars per black ball. Find $c$ for a fair game.", 2),
    ],
    say_q="Draw 3 balls, with no replacement, from a bag of 6 white and 4 black balls. X is the number of black balls. "
          "Part a. Show that the probability that X equals 2 is 3 over 10. Part b. Find the probability distribution of X, and the expected value of X. "
          "Part c. A player pays c dollars, then wins 5 dollars for each black ball. Find c for a fair game.",
    plan="List what X can be. Multiply along the draws, and get the last probability from the total of 1.",
    say_plan="Nobody gives us a table, so we build it. X can be 0, 1, 2 or 3.",
    beats=[
        Step(["X=2\\ \\Rightarrow\\ \\mathrm{BBW,\\ BWB,\\ WBB}"],
             "For X equals 2 we need two black and one white. There are three possible orders.", focus="a"),
        Step(["\\mathrm{P}(X=2)=[[y:t|3]]\\times\\frac{4}{10}\\times\\frac{3}{9}\\times\\frac{6}{8}=\\frac{3}{10}"],
             "Each order has the same probability. The bag shrinks as we draw, so the bottoms go 10, 9, 8. Then times 3 for the orders.", hl=["t"]),
        Why("Without replacement, the bottoms drop by 1. And do not forget the 3 orders.",
            "The bottoms drop by 1 each time. And the trap is forgetting the 3 orders.", kind="trap"),
        Why("Shortcut: $\\binom{4}{2}\\binom{6}{1}$ over $\\binom{10}{3}$. Use the nCr key.",
            "A shortcut is 4 choose 2, times 6 choose 1, over 10 choose 3. Use the n C r key.", kind="gdc"),
        Ans("a", ["\\mathrm{P}(X=2)=\\frac{3}{10}\\ \\ \\mathrm{(shown)}"], "That is three tenths, as we were asked to show."),
        Step(["\\mathrm{P}(X=0)=\\frac{6}{10}\\times\\frac{5}{9}\\times\\frac{4}{8}=\\frac{1}{6}", "\\mathrm{P}(X=3)=\\frac{4}{10}\\times\\frac{3}{9}\\times\\frac{2}{8}=\\frac{1}{30}"],
             "Now the others. For zero black, all three are white. That is one sixth. For three black, all three are black. That is one thirtieth.", clear=True, focus="b"),
        Step(["\\mathrm{P}(X=1)=1-\\frac{1}{6}-\\frac{3}{10}-\\frac{1}{30}=\\frac{1}{2}"],
             "For X equals 1, use the total. 1 minus the other three. That gives one half."),
        Step(["@tab{x,0,1,2,3;\\mathrm{P}(X=x),\\frac{1}{6},\\frac{1}{2},\\frac{3}{10},\\frac{1}{30}}", "\\mathrm{E}(X)=0+\\frac{1}{2}+\\frac{3}{5}+\\frac{1}{10}=1.2"],
             "Here is the distribution. For the expected value, x times P. It adds to 1.2.", clear=True),
        Ans("b", ["\\mathrm{E}(X)=1.2"], "The expected value is 1.2."),
        Step(["\\mathrm{gain}=5X-c", "\\mathrm{E}(5X-c)=5(1.2)-c=0"],
             "Now the fair game. The player's gain is 5 X minus c. Fair means the expected gain is zero.", clear=True, focus="c"),
        Why("Fair means expected GAIN is 0, not expected prize is 0.",
            "The trap is setting the expected prize to zero. It is the gain that is zero.", kind="trap"),
        Ans("c", ["c=6\\ \\mathrm{dollars}"], "So c is 6 dollars."),
    ],
    rule="No table? List values, multiply along the draws, last one from sum = 1. Fair game: E(gain) = 0.",
    say_rule="Pattern rule. No table? Multiply along the draws, and get the last one from the total. Fair game means zero expected gain.",
)

# ---------------------------------------------------------------- Q6: Section B, two variables
Q6 = Question(
    num=6, kind="Section B: two variables, range and equal scores", calc=False,
    q_lines=[
        "$X,Y$ independent. $\\mathrm{P}(X=x)=3p,\\ 2p,\\ p$ and $\\mathrm{P}(Y=y)=s,\\ 2s,\\ 1-3s$ for $x,y=1,2,3$.",
        ("a", "Find $p$, and show that $0\\leq s\\leq\\frac{1}{3}$.", 4),
        ("b", "Find $\\mathrm{E}(Y)$ in terms of $s$, and state its range.", 3),
        ("c", "Given $\\mathrm{P}(X=Y)=\\frac{1}{4}$, find $s$. Hence find $\\mathrm{Var}(3-2Y)$.", 9),
    ],
    say_q="X and Y are independent. The probabilities for X are 3 p, 2 p, and p. The probabilities for Y are s, 2 s, and 1 minus 3 s. Both can be 1, 2 or 3. "
          "Part a. Find p, and show that s is between 0 and one third. Part b. Find the expected value of Y in terms of s, and state its range. "
          "Part c. Given that the probability that X equals Y is one quarter, find s. Hence find the variance of 3 minus 2 Y.",
    plan="Sum to 1 for p. Probabilities of 0 or more for s. For X equals Y, multiply matching pairs and add.",
    say_plan="A long one, so go one part at a time. The new idea is equal scores: add up the matching pairs.",
    beats=[
        Step(["3p+2p+p=1\\ \\Rightarrow\\ p=\\frac{1}{6}"], "Spinner A adds to 1. 3 p plus 2 p plus p is 6 p. So p is one sixth.", focus="a"),
        Step(["s\\geq0,\\ \\ 2s\\geq0,\\ \\ 1-3s\\geq0", "\\Rightarrow\\ s\\leq\\frac{1}{3}"],
             "Now Y. Every probability must be at least zero. That gives s at least zero, and 3 s at most 1, so s is at most one third."),
        Ans("a", ["p=\\frac{1}{6}", "0\\leq s\\leq\\frac{1}{3}\\ \\ \\mathrm{(shown)}"], "So p is one sixth, and s is between 0 and one third."),
        Step(["\\mathrm{E}(Y)=1(s)+2(2s)+3(1-3s)", "=s+4s+3-9s=3-4s"], "Expected value of Y, x times P. Collect the s terms. We get 3 minus 4 s.", clear=True, focus="b"),
        Step(["s=0:\\ \\ \\mathrm{E}(Y)=3", "s=\\frac{1}{3}:\\ \\ \\mathrm{E}(Y)=\\frac{5}{3}"],
             "For the range, put in the two ends of s. When s is zero, we get 3. When s is one third, 3 minus four thirds is five thirds."),
        Why("As $s$ goes up, $\\mathrm{E}(Y)$ goes DOWN. Write the smaller number first.",
            "As s goes up, the mean goes down. So write the smaller number first.", kind="trap"),
        Ans("b", ["\\mathrm{E}(Y)=3-4s", "\\frac{5}{3}\\leq\\mathrm{E}(Y)\\leq3"], "The expected value is 3 minus 4 s, and it lies between five thirds and 3."),
        Step(["\\mathrm{P}(X=Y)=\\mathrm{P}(1,1)+\\mathrm{P}(2,2)+\\mathrm{P}(3,3)"],
             "Now equal scores. They match if both are 1, or both are 2, or both are 3. Add those three cases.", clear=True, focus="c"),
        Step(["=\\frac{1}{2}(s)+\\frac{1}{3}(2s)+\\frac{1}{6}(1-3s)", "=\\frac{2s}{3}+\\frac{1}{6}"],
             "The spins are independent, so multiply each pair. The two halves of s cancel."),
        Step(["\\frac{2s}{3}+\\frac{1}{6}=\\frac{1}{4}", "s=\\frac{1}{8}"], "Set that equal to one quarter. Then two thirds of s is one twelfth, so s is one eighth."),
        Ans("c", ["s=\\frac{1}{8}"], "So s is one eighth. That sits inside the range from part a."),
        Step(["@tab{y,1,2,3;\\mathrm{P}(Y=y),\\frac{1}{8},\\frac{1}{4},\\frac{5}{8}}", "\\mathrm{E}(Y)=3-4\\left(\\frac{1}{8}\\right)=\\frac{5}{2}"],
             "Now put s equals one eighth into the distribution of Y. The mean comes straight from part b. 3 minus a half is five halves.", clear=True),
        Step(["\\mathrm{E}(Y^2)=\\frac{1}{8}+4\\left(\\frac{1}{4}\\right)+9\\left(\\frac{5}{8}\\right)=\\frac{27}{4}"],
             "Now E of Y squared. One eighth, plus 1, plus 45 over 8. That is twenty seven quarters."),
        Step(["\\mathrm{Var}(Y)=\\frac{27}{4}-\\left(\\frac{5}{2}\\right)^2=\\frac{1}{2}"], "Subtract the mean squared. Twenty seven quarters minus twenty five quarters is one half."),
        Step(["\\mathrm{Var}(3-2Y)=(-2)^2\\times\\frac{1}{2}=2"], "Finally the linear change. The 3 vanishes. The minus 2 is squared. 4 times one half."),
        Why("Do not rebuild a table for $3-2Y$. Find $\\mathrm{Var}(Y)$ once, then use $a^2$.",
            "Do not rebuild a new table. Find the variance of Y, then multiply by eigh squared.", kind="tip"),
        Ans("c", ["\\mathrm{Var}(3-2Y)=2"], "The answer is 2."),
    ],
    rule="Equal scores: add the matching pairs, each one a product. Then use the E and Var rules.",
    say_rule="Pattern rule. For X equals Y, multiply each matching pair, then add.",
)

VIDEO = Video(
    id="4.4", title="Discrete Random Variables", chip="4.4 · Statistics & Probability",
    hook=Hook("Discrete Random Variables", "Distributions, expected value, variance and fair games",
              "Welcome. Discrete random variables shows up in almost every Paper 1 and Paper 2, usually worth about 6 marks. The same few moves earn nearly all of them."),
    plan=Plan("What we'll cover", "Here are the question types, from easier to Section B.", [
        ("Unknown k, E(X), quadratics", "One and two. Find k from the total, then the expected value, then a quadratic in k with a root to reject."),
        ("Range, Var(X), Var(aX+b)", "Three. Range of a constant, variance, and a linear change."),
        ("Two unknowns on the GDC", "Four. Two unknowns, solved on the calculator."),
        ("Build it from a context", "Five. Building the distribution from a story, then a fair game."),
        ("Section B: X and Y", "Six. A long Section B question with two variables."),
    ]),
    core=[
        Core("Probabilities add to 1", "Big idea one. Every question starts here.", [
            ("$\\sum \\mathrm{P}(X=x)=1$ and each $0\\leq \\mathrm{P}\\leq 1$", "All probabilities add to 1. And each one is between 0 and 1."),
            ("Unknown? Set the sum to 1", "That is how we find any unknown. And it is how we reject wrong answers."),
        ]),
        Core("Mean and variance", "Big idea two. The formulas you must know cold.", [
            ("M:\\mathrm{E}(X)=\\sum x\\,\\mathrm{P}(X=x)", "The expected value is x times P, added up."),
            ("M:\\mathrm{Var}(X)=\\mathrm{E}(X^2)-[\\mathrm{E}(X)]^2", "The variance is E of X squared, minus the mean squared."),
            ("M:\\mathrm{Var}(aX+b)=a^2\\mathrm{Var}(X)", "For a X plus b, the mean follows along, but the variance only feels the eigh, squared."),
        ]),
        Core("Fair game", "Big idea three. Games of chance.", [
            ("Fair game means $\\mathrm{E}(\\mathrm{gain})=0$", "A game is fair when the expected gain is zero."),
            ("gain = prize $-$ entry fee", "Gain is prize minus entry fee. So the expected prize equals the fee."),
        ]),
    ],
    questions=[Q1, Q2, Q3, Q4, Q5, Q6],
    outro=Outro(
        recap=[("Unknown k: sum to 1, reject bad roots", "Unknown k. Sum to 1, then the expected value, and reject any root that gives a negative probability."),
               ("Var = E(X squared) minus mean squared", "Variance. E of X squared minus the mean squared. And eigh squared for a X plus b."),
               ("Two unknowns: sum and E(X), GDC", "Two unknowns. Use the sum and the given mean, then the calculator."),
               ("Contexts and fair games", "Contexts. List the values, multiply along the draws. Fair game means zero expected gain."),
               ("Section B: matching pairs", "Section B. For equal scores, add the matching pairs, each one a product.")],
        say_recap="Let's recap.",
        stuck=[("Have I used: sum of probabilities = 1?", "One. Have I used the total of 1?"),
               ("Which formula: E(X), E(X squared) or Var?", "Two. Which formula do I need, the mean, E of X squared, or the variance?"),
               ("Does my answer make sense?", "Three. Does my answer make sense? Probabilities between 0 and 1, and variance never negative.")],
        say_stuck="And when you are stuck, ask yourself three questions.",
        say_final="Now go do the past papers."),
)
