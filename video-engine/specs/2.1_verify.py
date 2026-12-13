import sympy as sp
from sympy import Rational as R, sqrt, symbols, expand, simplify, solve, exp, log, Eq
import numpy as np
x, t, k, a, b, p = symbols('x t k a b p', real=True)
yy = symbols('yy')

# ---------------- Q1: piecewise linear graph, f(-2)=7, f(1)=-2, f(5)=-4 (decreasing) ----------------
def f1(v):
    v = sp.nsimplify(v)
    return -3*v+1 if v <= 1 else -v/2 - R(3,2)
assert f1(-2) == 7 and f1(1) == -2 and f1(5) == -4
assert f1(-1) == 4 and f1(3) == -3
g1 = lambda v: 3*v-2
assert f1(g1(1)) == -2                     # (a) (f o g)(1)
sol = solve(Eq(g1(x), f1(-1)), x); assert sol == [2]   # (c) g(x)=4
finv_a = lambda v: (1-v)/3          # for v >= -2
finv_b = lambda v: -2*v-3           # for v <= -2
for v in [-4, -3, -2]:
    assert f1(finv_b(v)) == v and 1 <= finv_b(v) <= 5
for v in [-2, 0, 4, 7]:
    assert f1(finv_a(v)) == v and -2 <= finv_a(v) <= 1
assert finv_a(-2) == 1 and finv_b(-2) == 1

# ---------------- Q2: f=e^x+1, g=x^2-3x+k ----------------
f2 = lambda v: exp(v)+1
g2 = lambda v, kk: v**2-3*v+kk
gof = expand(g2(f2(x), k)); assert simplify(gof - (exp(2*x)-exp(x)+k-2)) == 0
assert solve(Eq(gof.subs(x, 0), -2), k) == [0]
u = symbols('u')
assert sp.factor(u**2-u-2) == (u-2)*(u+1)
assert solve(u**2-u-2, u) == [-1, 2]
assert simplify(exp(2*log(2)) - exp(log(2)) - 2) == 0
assert solve(u**2-3*u, u) == [0, 3]

# ---------------- Q3: g(x)=x^2-2x, f=ax+b integers, (g o f)(x)=9x^2+6x ----------------
g3 = lambda v: v**2-2*v
comp = expand(g3(a*x+b))
assert expand(comp - (a**2*x**2 + (2*a*b-2*a)*x + b**2-2*b)) == 0
sols = solve([Eq(a**2, 9), Eq(2*a*b-2*a, 6), Eq(b**2-2*b, 0)], [a, b], dict=True)
assert {(s[a], s[b]) for s in sols} == {(3, 2), (-3, 0)}, sols
assert expand(g3(3*x+2)) == 9*x**2+6*x and expand(g3(-3*x)) == 9*x**2+6*x

# ---------------- Q4: f=(3x+1)/(x-2), inverse, g with (f o g)(x)=x+1 ----------------
f4 = (3*x+1)/(x-2)
inv = solve(Eq(yy, f4), x)
assert len(inv) == 1 and simplify(inv[0].subs(yy, x) - (2*x+1)/(x-3)) == 0
finv4 = (2*x+1)/(x-3)
assert simplify(f4.subs(x, finv4) - x) == 0 and simplify(finv4.subs(x, f4) - x) == 0
assert simplify(f4 - (3 + 7/(x-2))) == 0
g4 = finv4.subs(x, x+1)
assert simplify(g4 - (2*x+3)/(x-2)) == 0
assert simplify(f4.subs(x, g4) - (x+1)) == 0

# ---------------- Q5: self-inverse f=(3x+k)/(x+p) ----------------
kk, pp = symbols('kk pp')
fa = (3*x+kk)/(x+pp)
ff = simplify(fa.subs(x, fa))
num, den = sp.fraction(sp.together(ff - x))
polyc = sp.Poly(sp.expand(num), x).all_coeffs()
s5 = solve(polyc, [pp, kk], dict=True)
print('Q5 raw', s5)
f5 = ((3*x+kk)/(x-3))
assert simplify(f5.subs(x, f5) - x) == 0
assert solve(Eq(f5.subs(x, 1), -4), kk) == [5]
f5k = (3*x+5)/(x-3)
assert simplify(f5k.subs(x, f5k) - x) == 0
assert f5k.subs(x, 1) == -4
assert simplify(f5k.subs(x, f5k.subs(x, 11))) == 11
assert sp.simplify(solve(Eq(yy, (3*x+kk)/(x+pp)), x)[0] - (kk-pp*yy)/(yy-3)) == 0

# ---------------- Q6: f=x^2-6x+10, x>=3 ----------------
f6 = x**2-6*x+10
assert expand((x-3)**2+1 - f6) == 0
assert sp.diff(f6, x).subs(x, 3) == 0 and f6.subs(x, 3) == 1
finv6 = 3 + sqrt(x-1)
assert simplify(f6.subs(x, finv6) - x) == 0
for v in [3, 4, 5, 7]:
    assert sp.simplify(finv6.subs(x, f6.subs(x, v)) - v) == 0
assert solve(f6-x, x) == [2, 5]
assert f6.subs(x, 5) == 5 and finv6.subs(x, 5) == 5
xs = np.linspace(3, 10, 70001)
d = (xs**2-6*xs+10) - (3+np.sqrt(xs-1))
assert np.all(d[xs<4.999]<0) and np.all(d[xs>5.001]>0)
assert solve(Eq(f6, 5), x) == [1, 5]

# ---------------- Q7: tea (calc) ----------------
T = lambda tt: 20+70*np.exp(-0.08*tt)
Tinv = lambda xx: 12.5*np.log(70/(xx-20))
assert abs(Tinv(T(7.3)) - 7.3) < 1e-9
assert abs(T(0)-90) < 1e-12
tt = sp.symbols('tt', real=True)
yp = sp.symbols('yp', positive=True)
sl = solve(Eq(yp+20, 20+70*exp(-R(2,25)*tt)), tt)[0]
assert abs(float((sl - R(25,2)*log(70/yp)).subs(yp, 3.7))) < 1e-9
t60 = 12.5*np.log(70/40); print('t60', t60); assert f"{t60:.2f}" == '7.00'
from scipy.optimize import brentq
h = lambda tt: T(tt)-(90-5*tt)
tg = np.linspace(0.001, 14, 140001); sgn = np.sign(h(tg)); assert np.sum(np.diff(sgn) != 0) == 1
r1 = brentq(h, 1, 14); print('crossing', r1, T(r1))
assert simplify(R(9,5)*(20+70*exp(-R(2,25)*tt))+32 - (68+126*exp(-R(2,25)*tt))) == 0
Finv130 = (130-32)/1.8
t130 = Tinv(Finv130); print('t130', t130)
assert abs(t130-12.5*np.log(126/62)) < 1e-9
assert abs(68+126*np.exp(-0.08*t130)-130) < 1e-9
print(f"t60={t60:.4g}, crossing={r1:.4g}, T(r1)={T(r1):.4g}, t130={t130:.4g}")
print("ALL VERIFIED")
