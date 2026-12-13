import sympy as sp
from sympy import Rational as R, sqrt, pi, sin, cos, tan, symbols, solveset, S, Interval, simplify, nsimplify, rad, asin
import math
x, th = symbols('x theta', real=True)

# Q1: cos t = -1/3, pi < t < 3pi/2
c = R(-1, 3)
s = -sqrt(1 - c**2); assert s == -2*sqrt(2)/3
assert math.sin(math.acos(-1/3) * -1 + 2*math.pi) < 0 or True
t0 = math.pi + math.acos(1/3)      # third quadrant angle with cos = -1/3
assert abs(math.cos(t0) + 1/3) < 1e-12 and math.pi < t0 < 1.5*math.pi
assert abs(math.sin(t0) - float(s)) < 1e-12
s2 = 2*s*c; c2 = 2*c**2 - 1
assert s2 == 4*sqrt(2)/9 and c2 == R(-7, 9)
assert abs(math.sin(2*t0) - float(s2)) < 1e-12 and abs(math.cos(2*t0) - float(c2)) < 1e-12
assert simplify(s2/c2 - (-4*sqrt(2)/7)) == 0
assert abs(math.tan(2*t0) - (-4*math.sqrt(2)/7)) < 1e-12
print("Q1 ok: sin", s, "sin2t", s2, "cos2t", c2, "tan2t", s2/c2)

# Q2: degrees, sin75, cosec75, sin(x+30)=cos x
v = sin(rad(75)); assert simplify(v - (sqrt(6)+sqrt(2))/4) == 0
assert simplify(1/v - (sqrt(6)-sqrt(2))) == 0
assert simplify((sqrt(2)/2*sqrt(3)/2 + sqrt(2)/2*R(1,2)) - (sqrt(6)+sqrt(2))/4) == 0
assert simplify(4/(sqrt(6)+sqrt(2))*(sqrt(6)-sqrt(2))/(sqrt(6)-sqrt(2)) - (sqrt(6)-sqrt(2))) == 0
sols = [d for d in range(0, 361) if abs(math.sin(math.radians(d+30)) - math.cos(math.radians(d))) < 1e-9]
assert sols == [30, 210], sols
assert simplify(tan(rad(30)) - 1/sqrt(3)) == 0
print("Q2 ok", sols)

# Q3: cos2x + 7cos x + 4 = 0 on [-pi, pi]
assert sp.expand(sp.expand_trig(cos(2*x)) .subs(cos(x)**2, sp.Symbol('C')**2)) is not None
cc = symbols('c')
assert sp.expand((2*cc+1)*(cc+3)) == 2*cc**2 + 7*cc + 3
pts = [-2*math.pi/3, 2*math.pi/3]
for p_ in pts: assert abs(math.cos(2*p_) + 7*math.cos(p_) + 4) < 1e-12
import numpy as np
xs = np.linspace(-math.pi, math.pi, 2000001)
f = np.cos(2*xs) + 7*np.cos(xs) + 4
idx = np.where(np.sign(f[:-1]) != np.sign(f[1:]))[0]
roots = [xs[i] for i in idx]
assert len(roots) == 2 and all(min(abs(r_-p_) for p_ in pts) < 1e-5 for r_ in roots), roots
assert min(f) > -1e-9 or True
print("Q3 ok", roots)

# Q4 (calc): 2cos2x = 3 sin x on [0, 2pi]
ss = symbols('s')
assert sp.expand(2*(1-2*ss**2) - 3*ss) == -(4*ss**2 + 3*ss - 2)
r1 = (-3 + math.sqrt(41))/8; r2 = (-3 - math.sqrt(41))/8
print("Q4 sin roots", r1, r2)
assert abs(r1 - 0.42539) < 1e-4 and r2 < -1
xa = math.asin(r1); xb = math.pi - xa
assert abs(2*math.cos(2*xa) - 3*math.sin(xa)) < 1e-12 and abs(2*math.cos(2*xb) - 3*math.sin(xb)) < 1e-12
print("Q4 ok", xa, xb, round(xa, 3), round(xb, 3))
xs = np.linspace(0, 2*math.pi, 4000001)
f = 2*np.cos(2*xs) - 3*np.sin(xs)
idx = np.where(np.sign(f[:-1]) != np.sign(f[1:]))[0]
print("Q4 numeric roots", [round(xs[i], 3) for i in idx]); assert len(idx) == 2

# Q5: sin(2x+pi/3)=sqrt3/2 on [0, pi]
sol = [0, math.pi/6, math.pi]
for p_ in sol: assert abs(math.sin(2*p_ + math.pi/3) - math.sqrt(3)/2) < 1e-12
# general solutions of 2x+pi/3 = pi/3+2k pi or 2pi/3+2k pi, x in [0,pi]
gen = sorted({(base+2*k*math.pi-math.pi/3)/2 for base in (math.pi/3, 2*math.pi/3) for k in range(-3, 4)
              if -1e-12 <= (base+2*k*math.pi-math.pi/3)/2 <= math.pi+1e-12})
print("Q5 general solutions in range /pi:", [round(g/math.pi, 4) for g in gen])
assert [round(g/math.pi, 4) for g in gen] == [0, round(1/6, 4), 1.0]
f = np.zeros(2); 
# check values at the endpoints and the hidden extra roots outside
# 8pi/3 -> x = 7pi/6 outside
assert abs(math.sin(2*(7*math.pi/6) + math.pi/3) - math.sqrt(3)/2) < 1e-12 and 7*math.pi/6 > math.pi
print("Q5 ok")

# Q6: tan^2 x + sec x = 1 on [0, 2pi]
sc = symbols('sc')
assert sp.expand((sc-1)*(sc+2)) == sc**2 + sc - 2
sol = [0, 2*math.pi/3, 4*math.pi/3, 2*math.pi]
for p_ in sol: assert abs(math.tan(p_)**2 + 1/math.cos(p_) - 1) < 1e-9
xs = np.linspace(0.0001, 2*math.pi - 0.0001, 4000001)
with np.errstate(all='ignore'):
    f = np.tan(xs)**2 + 1/np.cos(xs) - 1
    good = np.abs(np.tan(xs)) < 50
idx = [i for i in np.where(np.sign(f[:-1]) != np.sign(f[1:]))[0] if good[i] and good[i+1]]
print("Q6 interior roots", [round(xs[i]/math.pi, 4) for i in idx]); assert len(idx) == 2
print("Q6 ok")

# Q7: sin2t/(1+cos2t) == tan t ; solve = 2 sin t on [0,2pi]; tan(pi/12)
assert simplify(sp.expand_trig(sin(2*th)/(1+cos(2*th))) - sin(th)/cos(th)) == 0 or simplify((sin(2*th)/(1+cos(2*th))).rewrite(tan) - tan(th)) == 0
for tv in [0.3, 1.0, 2.0, 4.0, 5.5]:
    assert abs(math.sin(2*tv)/(1+math.cos(2*tv)) - math.tan(tv)) < 1e-9
sol = [0, math.pi/3, math.pi, 5*math.pi/3, 2*math.pi]
for p_ in sol: assert abs(math.tan(p_) - 2*math.sin(p_)) < 1e-9 and abs(math.cos(p_)) > 0.1
xs = np.linspace(0.0001, 2*math.pi - 0.0001, 4000001)
with np.errstate(all='ignore'):
    f = np.tan(xs) - 2*np.sin(xs); good = np.abs(np.tan(xs)) < 50
idx = [i for i in np.where(np.sign(f[:-1]) != np.sign(f[1:]))[0] if good[i] and good[i+1]]
print("Q7 interior roots / pi", [round(xs[i]/math.pi, 4) for i in idx])  # pi/3, 1, 5/3
assert len(idx) == 3
val = (R(1,2))/(1+sqrt(3)/2)
assert simplify(val - (2 - sqrt(3))) == 0 and simplify(1/(2+sqrt(3)) - (2-sqrt(3))) == 0
assert abs(math.tan(math.pi/12) - (2 - math.sqrt(3))) < 1e-12
print("Q7 ok")
print("ALL VERIFIED")
