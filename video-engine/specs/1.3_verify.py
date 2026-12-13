import sympy as sp, math
from sympy import Rational as R, log, ln, sqrt, simplify, symbols, solve, Eq

x, y, u, s, t, n, k = symbols('x y u s t n k', positive=True)

# Q1
assert sp.nsimplify((R(27, 8))**R(-2, 3)) == R(4, 9)
xx = symbols('xx')
assert solve(Eq(2**(2*xx+2), 2**(3*xx-6-1)), xx) == [9]
assert simplify((2*x**3)**2*sqrt(x)/x**R(-1, 2) - 4*x**7) == 0

# Q2  p=ln2, q=ln5
p, q = math.log(2), math.log(5)
assert abs(math.log(20) - (2*p+q)) < 1e-12
assert abs(math.log(math.sqrt(12.5)) - (q - p/2)) < 1e-12
assert abs(math.log(50)/math.log(4) - (p+2*q)/(2*p)) < 1e-12
assert abs(math.log(10)/math.log(4) - (p+q)/(2*p)) < 1e-12

# Q3  3^(2x)+3^(x+1)=10
uu = symbols('uu')
assert sorted(solve(uu**2+3*uu-10, uu)) == [-5, 2]
xs = math.log(2, 3)
assert abs(3**(2*xs)+3**(xs+1)-10) < 1e-9

# Q4  log2(x+3) - log4(x) = 2
for xv in (1, 9):
    assert abs(math.log2(xv+3) - math.log(xv, 4) - 2) < 1e-12
ss = symbols('ss')
assert sorted(solve(ss**2-4*ss+3, ss)) == [1, 3]
# equivalence: (x+3)/sqrt(x)=4
assert sorted(solve(x+3-4*sqrt(x), x)) == [1, 9]

# Q5  log2 x + log4 y = 5 ; log8 y - log8 x = 1/3
X, Y = 8, 16
assert abs(math.log2(X) + math.log(Y, 4) - 5) < 1e-12
assert abs(math.log(Y, 8) - math.log(X, 8) - 1/3) < 1e-12
assert Y == 2*X
a = symbols('a')
assert solve(a + (a+1)/2 - 5, a) == [3]
assert abs(math.log(Y, X) - 4/3) < 1e-12

# Q6  log10 E = 4.8 + 1.5 M
E1 = 10**(4.8+1.5*6.4); print("Q6a", E1)
assert f"{E1:.3g}" == "2.51e+14"
M2 = (math.log10(3.2e15)-4.8)/1.5; print("Q6b", M2)
assert round(M2, 2) == 7.14
print("Q6c", 10**1.5)
assert round(10**1.5, 1) == 31.6

# Q7  N = A b^t, N(2)=360, N(5)=1215
b = (1215/360)**(1/3); A = 360/b**2
assert abs(b-1.5) < 1e-12 and abs(A-160) < 1e-9
tt = math.log(10000/160)/math.log(1.5); print("Q7b", tt)
assert round(tt, 1) == 10.2
print("Q7c", math.log(1.5), math.log(160))
assert round(math.log(1.5), 3) == 0.405 and round(math.log(160), 2) == 5.08
dbl = math.log(2)/math.log(1.5); print("Q7d", dbl)
assert round(dbl, 2) == 1.71
assert abs(160*1.5**dbl*1 - 2*160) < 1e-9

# Q8  u_n = ln 2 + (n-1) ln 3
nn = symbols('nn', positive=True, integer=True)
Sn = sp.summation(sp.log(2) + (sp.Symbol('i')-1)*sp.log(3), (sp.Symbol('i'), 1, nn))
Sn_claim = nn*sp.log(2) + nn*(nn-1)/2*sp.log(3)
assert simplify(sp.expand(Sn - Sn_claim)) == 0
assert [sp.log(2*3**(j-1)) for j in (1, 2, 3)] == [sp.log(2), sp.log(6), sp.log(18)]
assert sorted(solve(n*(n-1)/2-45, n)) == [10]
n2 = symbols('n2')
assert sorted(solve(n2**2-n2-90, n2)) == [-9, 10]
for N in (2, 5, 40, 99):
    prod = sp.prod([1-R(1, kk**2) for kk in range(2, N+1)])
    assert prod == R(N+1, 2*N), N
assert R(100, 198) == R(50, 99)
print("ALL OK")
