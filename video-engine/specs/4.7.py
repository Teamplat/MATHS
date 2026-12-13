from engine.api import *

def pdf(m, s): return f"1/({s}*sqrt(2*pi))*exp(-0.5*((x-{m})/{s})**2)"

D1 = Diagram(xlim=(130, 230), ylim=(0, 0.04), xticks=[156, 168, 180, 192, 204], yticks=[0], xlabel="mass", ylabel="",
             layers=[Curve(pdf(180, 12), color="c"), Shade(pdf(180, 12), 168, 204, f2=0, color="c"),
                     Pts([(168, 0, "$168$"), (204, 0, "$204$")], color="y")])
D2 = Diagram(xlim=(30, 110), ylim=(0, 0.04), xticks=[46, 58, 70, 82, 94], yticks=[0], xlabel="mark", ylabel="",
             layers=[Curve(pdf(70, 12), color="c"), VLine(70, color="w", dashed=True),
                     Shade(pdf(70, 12), 82, 110, f2=0, color="p"), Pts([(82, 0, "$82$")], color="y")])
D6 = Diagram(xlim=(25, 65), ylim=(0, 0.08), xticks=[35, 45, 55], yticks=[0], xlabel="time", ylabel="",
             layers=[Curve(pdf(45, 6), color="c"), Shade(pdf(45, 6), 50, 65, f2=0, color="p"),
                     Pts([(50, 0, "$50$")], color="y"),
                     Shade(pdf(45, 6), 35.13, 54.87, f2=0, color="g")])

VIDEO = Video(
    id="4.7", title="The Normal Distribution", chip="4.7 · Statistics & Probability",
    hook=Hook("The Normal Distribution", "Probabilities, inverse normal, unknown mean and spread",
              "The normal distribution. It appears on almost every Paper 2, and it is often a Section B question worth up to 17 marks. "
              "The calculator does the hard part. Your job is to know which button, and when. By the end it will feel easy."),
    plan=Plan("What we'll cover", "Six questions, in five groups.", [
        ("Probabilities and inverse normal", "First, finding a probability, then working backwards with inverse normal."),
        ("Standard deviations, no calculator", "Second, a no calculator question using symmetry and standard deviations."),
        ("Find the mean and the spread", "Third, finding mu and sigma from two probabilities."),
        ("Normal with binomial", "Fourth, normal probabilities feeding a binomial, and conditional probability."),
        ("Two machines, then reverse", "Fifth, two sources mixed together, and a reverse conditional question."),
        ("A long Section B question", "And last, a long exam style question that puts everything together."),
    ]),
    core=[
        Core("Draw it, then use symmetry", "Big idea one. Always draw the bell first.", [
            ("Total area under the curve is $1$", "The total area under the bell is 1, and the area is the probability."),
            ("$P(X<\\mu)=0.5$ and the curve is symmetric", "The bell is symmetric about the mean, so half the area is on each side."),
            ("$P(X>a)=1-P(X<a)$", "For the right tail, take the left tail away from 1."),
        ]),
        Core("Standardise", "Big idea two. Any normal can become the standard one.", [
            ("M:Z=\\frac{X-\\mu}{\\sigma}", "Subtract the mean, divide by the standard deviation."),
            ("$P(\\mu-\\sigma<X<\\mu+\\sigma)\\approx 0.68$", "About 68 percent lie within one standard deviation of the mean."),
            ("$P(\\mu-2\\sigma<X<\\mu+2\\sigma)\\approx 0.95$", "About 95 percent lie within two."),
        ]),
        Core("Forward or backward?", "Big idea three. Two calculator tools.", [
            ("Know the value, want the area: normal CDF", "If you know the value and want the probability, use normal c d f."),
            ("Know the area, want the value: inverse normal", "If you know the probability and want the value, use inverse normal. It always uses the area on the left."),
            ("Two unknowns $\\mu,\\sigma$: two standardised equations", "If mu and sigma are both unknown, write two standardised equations and solve them together."),
        ]),
    ],
    questions=[
        # ---------------------------------------------------------------- Q1
        Question(num=1, kind="Probability and inverse normal", calc=True,
            q_lines=["The mass $M$ grams of an apple is normally distributed with mean $180$ and standard deviation $12$.",
                     ("a", "Find the probability that an apple has mass between $168$ and $204$ grams.", 2),
                     ("b", "The heaviest $10\\%$ of apples are sold as premium. Find the least mass of a premium apple.", 2),
                     ("c", "In a crate of $500$ apples, find the expected number with mass less than $168$ grams.", 2)],
            say_q="The mass M grams of an apple is normally distributed with mean 180 and standard deviation 12. "
                  "Part a. Find the probability that an apple has mass between 168 and 204 grams. "
                  "Part b. The heaviest 10 percent of apples are sold as premium. Find the least mass of a premium apple. "
                  "Part c. In a crate of 500 apples, find the expected number with mass less than 168 grams.",
            plan="Value to probability: normal CDF. Probability to value: inverse normal.",
            say_plan="Part a gives values and wants a probability, so normal CDF. Part b gives a probability and wants a value, so inverse normal.",
            diagram=D1,
            beats=[
                Diag("First, sketch the bell and shade the area we want.", n=3, focus="a"),
                Step(["P(168<M<204)"], "Write the probability you want. This earns the method mark."),
                Why("Menu, Statistics, Distributions, Normal CDF. Lower 168, upper 204, mean 180, standard deviation 12.",
                    "On the calculator: menu, statistics, distributions, normal C D F. Lower 168, upper 204, mean 180, standard deviation 12.", kind="gdc"),
                Ans("a", ["P(168<M<204)=0.819"], "The probability is 0.819. Give three significant figures."),
                Step(["P(M>m)=0.1", "P(M<m)=[[g|0.9]]"], "Part b. The heaviest 10 percent means 10 percent above. Inverse normal uses the area on the left, so use 0.9.", clear=True, focus="b"),
                Why("Inverse Normal: area $0.9$, mean $180$, standard deviation $12$.", "Choose inverse normal. Area 0.9, mean 180, standard deviation 12.", kind="gdc"),
                Why("Inverse normal always uses area to the LEFT. A right tail needs 1 minus.", "This is where people lose marks. Inverse normal always uses the area on the left.", kind="trap"),
                Ans("b", ["m=195\\ \\mathrm{grams}"], "The least mass is 195 grams."),
                Step(["P(M<168)=0.1587"], "Part c. First the probability of being under 168. Use normal CDF with lower limit minus a big number, like minus 1000.", clear=True, focus="c"),
                Step(["500\\times 0.1587=79.3"], "Expected number is the number of apples times the probability."),
                Ans("c", ["\\approx 79\\ \\mathrm{apples}"], "About 79 apples."),
            ],
            rule="Value known, probability wanted: normal CDF. Probability known, value wanted: inverse normal, area on the left.",
            say_rule="Pattern rule. Value to probability is normal CDF. Probability to value is inverse normal, and it always uses the left area."),

        # ---------------------------------------------------------------- Q2
        Question(num=2, kind="Symmetry and standard deviations", calc=False,
            q_lines=["The mark $X$ in a test is normally distributed with mean $70$. It is given that $P(X>82)=0.16$.",
                     "You may use $Z\\sim N(0,1)$ with $P(Z<1)=0.84$.",
                     ("a", "Find the standard deviation of $X$.", 2),
                     ("b", "Find $P(58<X<82)$.", 2),
                     ("c", "Find $P(X>70\\mid X>58)$.", 3)],
            say_q="The mark X in a test is normally distributed with mean 70. It is given that the probability that X is more than 82 is 0.16. "
                  "You may use Z, a standard normal, where the probability that Z is less than 1 is 0.84. "
                  "Part a. Find the standard deviation of X. Part b. Find the probability that X is between 58 and 82. "
                  "Part c. Find the probability that X is more than 70, given that X is more than 58.",
            plan="No calculator: turn 82 into a z value, then use symmetry about 70.",
            say_plan="No calculator, so no buttons. We turn 82 into a z value, and use symmetry about the mean.",
            diagram=D2,
            beats=[
                Diag("Sketch the bell, with the mean at 70 and the right tail shaded.", n=3, focus="a"),
                Step(["P(X>82)=0.16", "P(X<82)=[[g|0.84]]"], "The right tail is 0.16, so the area to its left is 0.84."),
                Step(["P(Z<1)=0.84", "\\frac{82-70}{\\sigma}=1"], "That matches P of Z less than 1. So 82 is exactly one standard deviation above the mean."),
                Ans("a", ["\\sigma=12"], "So sigma is 12."),
                Step(["58=70-12", "P(X<58)=P(X>82)=0.16"], "Part b. 58 is one standard deviation below the mean. By symmetry its left tail is also 0.16.", clear=True, focus="b"),
                Step(["P(58<X<82)=1-0.16-0.16", "=0.68"], "Take both tails from 1."),
                Why("This is the 68 percent rule. Drawing the sketch makes it obvious.", "That is the 68 percent rule from earlier.", kind="tip"),
                Ans("b", ["0.68"], "The answer is 0.68."),
                Step(["P(X>70\\mid X>58)=\\frac{P(X>70\\ \\mathrm{and}\\ X>58)}{P(X>58)}"], "Part c. Conditional probability. Divide the overlap by the given event.", clear=True, focus="c"),
                Step(["=\\frac{P(X>70)}{P(X>58)}=\\frac{0.5}{0.84}"], "Being above 70 already means being above 58, so the overlap is just X above 70. That is 0.5, and X above 58 is 0.84."),
                Why("Do not use the 0.68 here. The given event is $X>58$, so the bottom is $0.84$.", "The bottom is 0.84, not 0.68. Read what is given.", kind="trap"),
                Ans("c", ["\\frac{0.5}{0.84}=\\frac{25}{42}"], "That is 25 over 42."),
            ],
            rule="No calculator: convert to z, use symmetry about the mean, and use the 0.68 and 0.95 facts.",
            say_rule="Pattern rule. No calculator means z values and symmetry. Draw the bell every time."),

        # ---------------------------------------------------------------- Q3
        Question(num=3, kind="Find mean and standard deviation", calc=True,
            q_lines=["The length $L$ cm of a metal rod is normally distributed. It is given that $P(L<47)=0.0228$ and $P(L>51.5)=0.159$.",
                     ("a", "Find the mean and the standard deviation of $L$.", 5),
                     ("b", "Hence find $P(L>49)$.", 2)],
            say_q="The length L centimetres of a metal rod is normally distributed. It is given that the probability that L is less than 47 is 0.0228, "
                  "and the probability that L is more than 51.5 is 0.159. "
                  "Part a. Find the mean and the standard deviation of L. Part b. Hence find the probability that L is more than 49.",
            plan="Two unknowns, so two equations. Inverse normal on the standard normal gives each z value.",
            say_plan="Two unknowns need two equations. Each probability becomes a z value, using inverse normal on the standard normal.",
            beats=[
                Step(["P(L<47)=0.0228", "\\frac{47-\\mu}{\\sigma}=\\mathrm{invNorm}(0.0228)=-1.999"], "First probability is already a left tail. Inverse normal with mean 0 and standard deviation 1 gives the z value.", focus="a"),
                Why("Use mean $0$, standard deviation $1$. Left tail $0.0228$ gives a negative z.", "Use mean 0 and standard deviation 1. A small left tail means a negative z.", kind="gdc"),
                Step(["P(L>51.5)=0.159", "P(L<51.5)=[[g|0.841]]"], "The second one is a right tail, so flip it. The left area is 0.841.", clear=True),
                Why("Flip the right tail first. Using $0.159$ directly gives a wrong sign.", "Trap. Inverse normal needs the left area. Flip the tail first.", kind="trap"),
                Step(["\\frac{51.5-\\mu}{\\sigma}=\\mathrm{invNorm}(0.841)=0.999"], "Now inverse normal of 0.841."),
                Step(["\\mu-1.999\\sigma=47", "\\mu+0.999\\sigma=51.5"], "Rearrange both equations to the same form.", clear=True),
                Why("Open the simultaneous equation solver. Row one: $1$, $-1.999$, $47$. Row two: $1$, $0.999$, $51.5$.",
                    "On the calculator, open the simultaneous equation solver. Enter 1, minus 1.999, 47, then 1, 0.999, 51.5.", kind="gdc"),
                Ans("a", ["\\mu=50.0,\\quad \\sigma=1.50"], "The mean is 50 and the standard deviation is 1.5."),
                Step(["L\\sim N(50,\\ 1.5^2)", "P(L>49)=0.748"], "Part b. Now we know both, so use normal CDF with lower 49, upper a big number, mean 50, standard deviation 1.5.", clear=True, focus="b"),
                Why("Use the stored values, not rounded ones, if your calculator keeps them.", "If you can, use the unrounded values from part a.", kind="tip"),
                Ans("b", ["P(L>49)=0.748"], "The probability is 0.748."),
            ],
            rule="Unknown mean and spread: standardise twice, left areas only, then solve the pair together.",
            say_rule="Pattern rule. Unknown mean and spread means two standardised equations, with left areas, solved together."),

        # ---------------------------------------------------------------- Q4
        Question(num=4, kind="Normal with binomial and conditional", calc=True,
            q_lines=["A bag of flour has mass $X$ grams, where $X\\sim N(500,\\ 3^2)$. A bag is underweight if $X<496$.",
                     ("a", "Find the probability that a bag is underweight.", 2),
                     ("b", "A box has $12$ bags. Find the probability that at least $2$ are underweight.", 3),
                     ("c", "A bag is accepted if $496\\leq X\\leq 506$. Given a bag is accepted, find the probability that $X>503$.", 4)],
            say_q="A bag of flour has mass X grams, where X is normal with mean 500 and standard deviation 3. A bag is underweight if X is less than 496. "
                  "Part a. Find the probability that a bag is underweight. "
                  "Part b. A box has 12 bags. Find the probability that at least 2 are underweight. "
                  "Part c. A bag is accepted if X is between 496 and 506. Given a bag is accepted, find the probability that X is more than 503.",
            plan="Normal gives p. Then counting bags is binomial. 'Given' means conditional.",
            say_plan="The normal gives us a probability p. Counting bags is then binomial. And the word given means a conditional fraction.",
            beats=[
                Step(["p=P(X<496)=0.0912"], "Part a. Normal CDF, lower minus 1000, upper 496, mean 500, standard deviation 3.", focus="a"),
                Ans("a", ["p=0.0912"], "The probability is 0.0912."),
                Step(["Y\\sim B(12,\\ 0.0912)"], "Part b. Counting underweight bags out of 12 is binomial. Say it, because it earns a method mark.", clear=True, focus="b"),
                Why("Keep the full value of $p$ in the calculator. Do not type the rounded $0.0912$.", "Keep the full value of p in the calculator, and do not type the rounded one.", kind="tip"),
                Step(["P(Y\\geq 2)=1-P(Y\\leq 1)"], "At least 2 is 1 minus the probability of at most 1."),
                Why("Binomial CDF: trials $12$, probability $p$, lower $0$, upper $1$. Then take it from $1$.", "Binomial C D F, with 12 trials, probability p, lower 0, upper 1. Then take the answer from 1.", kind="gdc"),
                Why("At least 2 is NOT 1 minus P(Y at most 2). That removes one value too many.", "Trap. At least 2 means take away 0 and 1 only.", kind="trap"),
                Ans("b", ["P(Y\\geq 2)=0.300"], "The probability is 0.300."),
                Step(["P(X>503\\mid 496\\leq X\\leq 506)"], "Part c. Given means conditional. Write it down first.", clear=True, focus="c"),
                Step(["=\\frac{P(503<X<506)}{P(496\\leq X\\leq 506)}"], "Top: both conditions together. Bottom: the given event."),
                Step(["=\\frac{0.1359}{0.8860}"], "Two normal CDF calculations. Top is 503 to 506, bottom is 496 to 506."),
                Ans("c", ["=0.153"], "The answer is 0.153."),
            ],
            rule="Normal gives p. Then 'out of n' is binomial. 'Given' is a fraction: both over the given.",
            say_rule="Pattern rule. Normal gives p, then out of n is binomial. Given means both events over the given event."),

        # ---------------------------------------------------------------- Q5
        Question(num=5, kind="Two sources, then work backwards", calc=True,
            q_lines=["Machine A makes $60\\%$ of tins of beans, and machine B makes the rest. A tin is underweight if its mass is under $392$ g. "
                     "Mass from A: $N(400,\\ 5^2)$. Mass from B: $N(398,\\ 4^2)$.",
                     ("a", "Find the probability that a tin from A is underweight.", 2),
                     ("b", "Find the probability that a random tin is underweight.", 3),
                     ("c", "Given a tin is underweight, find the probability it came from A.", 3),
                     ("d", "A is adjusted to a new standard deviation $\\sigma$, so $5\\%$ of all tins are underweight. Find $\\sigma$.", 4)],
            say_q="Machine A makes 60 percent of tins of beans, and machine B makes the rest. A tin is underweight if its mass is under 392 grams. "
                  "The mass of a tin from A is normal, mean 400, standard deviation 5. From B it is normal, mean 398, standard deviation 4. "
                  "Part a. Find the probability that a tin from A is underweight. Part b. Find the probability that a random tin is underweight. "
                  "Part c. Given a tin is underweight, find the probability it came from A. "
                  "Part d. A is adjusted to a new standard deviation sigma, so that 5 percent of all tins are underweight. Find sigma.",
            plan="Draw a tree: machine, then underweight. Add the branches for b, divide for c, reverse for d.",
            say_plan="Draw a tree. Machine first, then underweight. Add branches for part b, divide for part c, and run it backwards for part d.",
            beats=[
                Step(["P(U\\mid A)=P(M<392)=0.0548"], "Part a. Normal CDF for machine A, with mean 400 and standard deviation 5.", focus="a"),
                Ans("a", ["P(U\\mid A)=0.0548"], "The probability is 0.0548."),
                Step(["P(U\\mid B)=0.0668"], "Part b. Same again for machine B, with mean 398 and standard deviation 4.", clear=True, focus="b"),
                Step(["P(U)=[[c|0.6]](0.0548)+[[p|0.4]](0.0668)", "=0.0596"], "A tin can be underweight from A or from B. Multiply along each branch and add."),
                Why("Branches add. The weights are $0.6$ and $0.4$, not the probabilities of A and B alone.", "Add the two branches, using the 60 and 40 percent weights.", kind="tip"),
                Ans("b", ["P(U)=0.0596"], "The probability is 0.0596."),
                Step(["P(A\\mid U)=\\frac{P(A\\cap U)}{P(U)}", "=\\frac{0.6(0.0548)}{0.0596}"], "Part c. Given underweight, so divide the A branch by the total from part b.", clear=True, focus="c"),
                Ans("c", ["P(A\\mid U)=0.552"], "The answer is 0.552."),
                Step(["0.6\\,p_A+0.4(0.0668)=0.05", "p_A=0.0388"], "Part d. The new probability from A is unknown. Set the total equal to 0.05 and solve for it.", clear=True, focus="d"),
                Step(["\\frac{392-400}{\\sigma}=\\mathrm{invNorm}(0.0388)=-1.766"], "Now standardise. Inverse normal of 0.0388 on the standard normal."),
                Why("The z value is negative because $392$ is below the mean $400$. Check the sign.", "The z value is negative, since 392 is below the mean. Check the sign.", kind="trap"),
                Ans("d", ["\\sigma=\\frac{8}{1.766}=4.53"], "So sigma is 4.53."),
            ],
            rule="Two sources: branches add. Given: divide by the total. Unknown sigma: solve for the probability first, then standardise.",
            say_rule="Pattern rule. Two sources, branches add. Given means divide by the total. Unknown sigma, find the probability first, then standardise."),

        # ---------------------------------------------------------------- Q6
        Question(num=6, kind="Section B: journey times", calc=True,
            q_lines=["The time $T$ minutes of a train journey is normally distributed with mean $45$ and standard deviation $6$. A journey is late if $T>50$.",
                     ("a", "Find the probability that a journey is late.", 2),
                     ("b", "The middle $90\\%$ of journey times lie between $45-k$ and $45+k$. Find $k$.", 3),
                     ("c", "In $20$ journeys, find the probability that at least $3$ are late.", 3),
                     ("d", "Given at least one of the $20$ is late, find the probability that exactly $3$ are late.", 4),
                     ("e", "After an upgrade, $T\\sim N(\\mu,\\ 6^2)$ and only $5\\%$ of journeys are late. Find $\\mu$.", 3)],
            say_q="The time T minutes of a train journey is normally distributed with mean 45 and standard deviation 6. A journey is late if T is more than 50. "
                  "Part a. Find the probability that a journey is late. "
                  "Part b. The middle 90 percent of journey times lie between 45 minus k and 45 plus k. Find k. "
                  "Part c. In 20 journeys, find the probability that at least 3 are late. "
                  "Part d. Given at least one of the 20 is late, find the probability that exactly 3 are late. "
                  "Part e. After an upgrade, T is normal with mean mu and standard deviation 6, and only 5 percent of journeys are late. Find mu.",
            plan="Normal for one journey, binomial for 20 journeys, inverse normal to work back.",
            say_plan="Normal for one journey, binomial for twenty journeys, and inverse normal to work backwards.",
            diagram=D6,
            beats=[
                Step(["p=P(T>50)=0.202"], "Part a. Normal CDF, lower 50, upper a big number, mean 45, standard deviation 6.", focus="a"),
                Ans("a", ["p=0.202"], "The probability of a late journey is 0.202."),
                Diag("Part b. The middle 90 percent leaves 5 percent in each tail.", n=4, focus="b"),
                Step(["P(T<45+k)=0.05+0.90=0.95"], "The left tail is 5 percent, plus the middle 90. So the area to the left of 45 plus k is 0.95.", clear=True),
                Step(["45+k=\\mathrm{invNorm}(0.95,\\ 45,\\ 6)=54.87", "k=9.87"], "Inverse normal with area 0.95, mean 45, standard deviation 6. Then subtract 45."),
                Why("The tails must be equal and each is $5\\%$. Do not use $0.90$ in inverse normal.", "Do not type 0.9. The area on the left is 0.95.", kind="trap"),
                Ans("b", ["k=9.87"], "So k is 9.87."),
                Step(["Y\\sim B(20,\\ 0.202)", "P(Y\\geq 3)=1-P(Y\\leq 2)"], "Part c. Twenty journeys, late or not late, so binomial. At least 3 is 1 minus at most 2.", clear=True, focus="c"),
                Ans("c", ["P(Y\\geq 3)=0.801"], "Using binomial CDF, the answer is 0.801."),
                Step(["P(Y=3\\mid Y\\geq 1)=\\frac{P(Y=3)}{P(Y\\geq 1)}"], "Part d. Given at least one late. Exactly 3 is already inside at least 1, so the top is just P of Y equals 3.", clear=True, focus="d"),
                Step(["=\\frac{0.2023}{1-0.0109}"], "Binomial PDF for the top. For the bottom, 1 minus the chance of none."),
                Ans("d", ["=0.205"], "The answer is 0.205."),
                Step(["P(T>50)=0.05", "P(T<50)=0.95"], "Part e. The right tail is 0.05, so the left area is 0.95. The mean is the unknown now.", clear=True, focus="e"),
                Step(["\\frac{50-\\mu}{6}=\\mathrm{invNorm}(0.95)=1.645"], "Standardise with the new mean, and use inverse normal on the standard normal."),
                Step(["\\mu=50-6(1.645)"], "Solve for mu."),
                Ans("e", ["\\mu=40.1"], "The new mean is 40.1 minutes."),
            ],
            rule="Long question: one step at a time. Normal first, binomial for counts, inverse normal to work back, and keep full values.",
            say_rule="Pattern rule. In a long question, take one part at a time. Normal first, binomial for counts, inverse normal to work back."),
    ],
    outro=Outro(
        recap=[
            ("Probability and inverse normal", "Normal CDF for probabilities. Inverse normal for values, with the left area."),
            ("Symmetry, no calculator", "No calculator: z values, symmetry, and the 0.68 rule."),
            ("Find mean and spread", "Two unknowns: two standardised equations."),
            ("Normal with binomial, conditional", "Normal gives p. Binomial counts. Given means divide."),
            ("Two sources, reverse", "Branches add, and work backwards from the probability."),
            ("Long Section B", "Take one part at a time, and keep full values."),
        ],
        say_recap="Let's recap.",
        stuck=[("Have I drawn the bell and shaded the area?", "First, have I drawn the bell and shaded the area I want?"),
               ("Do I know the value, or the probability?", "Second, do I know the value, or do I know the probability? That decides normal CDF or inverse normal."),
               ("Is the area on the left, and is anything unknown?", "Third, is my area on the left? And if mu or sigma is unknown, have I written one equation for each?")],
        say_stuck="When you are stuck, ask three questions.",
        say_final="Now go do the past papers."),
)
