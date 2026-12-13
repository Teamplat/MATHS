import sympy as sp
import numpy as np
from scipy.optimize import brentq
x, h, t = sp.symbols('x h t', real=True)

# ---- Q1 first principles, tangent, normal
f = x**3 - 4*x
dq = sp.expand((f.subs(x, x+h) - f)/h)
assert sp.simplify(dq - (3*x**2 + 3*x*h + h**2 - 4)) == 0
assert sp.limit(dq, h, 0) == 3*x**2 - 4
assert sp.diff(f, x) == 3*x**2 - 4
assert f.subs(x, 2) == 0 and sp.diff(f, x).subs(x, 2) == 8
# tangent y = 8(x-2); normal y = -(x-2)/8 -> y-intercept
assert (-sp.Rational(1, 8)*(0-2)) == sp.Rational(1, 4)

# ---- Q2 rules
y = 5*x**3 - 8*sp.sqrt(x) + 3/x**2
assert sp.simplify(sp.diff(y, x) - (15*x**2 - 4*x**sp.Rational(-1, 2) - 6*x**-3)) == 0
fb = x**3*sp.exp(2*x)
assert sp.simplify(sp.diff(fb, x) - x**2*(2*x+3)*sp.exp(2*x)) == 0
g = sp.sin(x)/(1+sp.cos(x))
assert sp.simplify(sp.diff(g, x) - 1/(1+sp.cos(x))) == 0
# numeric check of the algebra route
for v in [0.3, 1.1, 2.0]:
    d = sp.diff(g, x).subs(x, v)
    num = sp.cos(v)*(1+sp.cos(v)) + sp.sin(v)**2
    assert abs(float(d) - float(num/(1+sp.cos(v))**2)) < 1e-12
    assert abs(float(num) - float(1+sp.cos(v))) < 1e-12

# ---- Q3 table
F = {1: (3, 2), 2: (5, -4)}   # f, f'
G = {1: (2, -1), 2: (3, 4)}   # g, g'
hp1 = F[G[1][0]][1]*G[1][1]
assert hp1 == 4
p2 = F[2][1]*G[2][0] + F[2][0]*G[2][1]
assert p2 == 8
assert F[2][0]*G[2][0] == 15
# tangent y-15 = 8(x-2) -> y = 8x - 1
assert 15 - 8*2 == -1
q1 = sp.Rational(F[1][1]*G[1][0] - F[1][0]*G[1][1], G[1][0]**2)
assert q1 == sp.Rational(7, 4)
assert F[1][0] == 3 and G[1][0] == 2   # g(1)=2 so f(g(1)) = f(2) is on the table

# ---- Q4 graph of f'
fp = (x+1)*(x-3)
assert sp.expand(fp) == x**2 - 2*x - 3
assert fp.subs(x, 1) == -4
fpp = sp.diff(fp, x)
assert fpp == 2*x - 2
assert fp.subs(x, 0) == -3   # normal gradient 1/3
# sign of f' around -1 and 3
assert fp.subs(x, -2) > 0 and fp.subs(x, 0) < 0 and fp.subs(x, 4) > 0

# ---- Q5 line tangent to y = x^2 + k/x at x=2
k, c = sp.symbols('k c')
C = x**2 + k/x
sol = sp.solve([sp.diff(C, x).subs(x, 2) - 5, C.subs(x, 2) - (5*2 + c)], [k, c])
assert sol == {k: -4, c: -8}, sol
C = x**2 - 4/x
cub = sp.expand((C - (5*x - 8))*x)
assert cub == x**3 - 5*x**2 + 8*x - 4
assert sp.factor(cub) == (x-1)*(x-2)**2
assert C.subs(x, 1) == -3 and (5*1-8) == -3

# ---- Q6 V(t)
V = 40 + 2*sp.exp(t) - 5*t**2
Vp = sp.diff(V, t)
assert Vp == 2*sp.exp(t) - 10*t
vp1 = float(Vp.subs(t, 1))
assert abs(vp1 - (-4.5634)) < 1e-3, vp1
fn = sp.lambdify(t, Vp)
r1 = brentq(fn, 0, 1); r2 = brentq(fn, 2, 4)
print("roots", r1, r2)
assert round(r1, 3) == 0.259 and round(r2, 2) == 2.54
assert fn(0.1) > 0 and fn(1) < 0 and fn(3) > 0
Vpp = sp.diff(V, t)
Vpp = sp.diff(Vp, t)
assert Vpp == 2*sp.exp(t) - 10
assert sp.solve(Vpp, t) == [sp.log(5)]
mn = float(Vp.subs(t, sp.log(5)))
assert abs(mn - (10 - 10*np.log(5))) < 1e-9
print("fastest fall", mn, float(sp.log(5)))
assert round(mn, 2) == -6.09 and round(float(sp.log(5)), 2) == 1.61
ts = np.linspace(0, 4, 40001)
assert abs(ts[np.argmin(fn(ts))] - np.log(5)) < 1e-3
assert fn(0) > 0 and fn(4) > 0

# ---- Q7 Section B
a, b = sp.symbols('a b')
Fx = (a*x + b)*sp.exp(-x)
s = sp.solve([Fx.subs(x, 0) - 3, sp.diff(Fx, x).subs(x, 2)], [a, b])
assert s == {a: -3, b: 3}, s
Fx = (3 - 3*x)*sp.exp(-x)
d1 = sp.diff(Fx, x); d2 = sp.diff(Fx, x, 2)
assert sp.simplify(d1 - (3*x - 6)*sp.exp(-x)) == 0
assert sp.simplify(d2 - (9 - 3*x)*sp.exp(-x)) == 0
assert sp.solve(d1, x) == [2]
assert sp.simplify(Fx.subs(x, 2) + 3*sp.exp(-2)) == 0
assert sp.simplify(d2.subs(x, 2) - 3*sp.exp(-2)) == 0
assert sp.solve(d2, x) == [3]
assert sp.simplify(Fx.subs(x, 3) + 6*sp.exp(-3)) == 0
assert d2.subs(x, 2.5) > 0 and d2.subs(x, 3.5) < 0
# gradient at the inflexion
assert sp.simplify(d1.subs(x, 3) - 3*sp.exp(-3)) == 0
print("ALL VERIFIED")
