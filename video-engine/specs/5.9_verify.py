import sympy as sp
from sympy import pi, Rational as R, symbols, integrate, exp, log, sqrt, solve, sin, N
x,y,a,h=symbols('x y a h',positive=True)
# Q1
assert integrate(pi*(3/(x+1))**2,(x,0,2))==6*pi
assert solve(2*x-x**2,x)==[2]
assert integrate(pi*((2*x)**2-x**4),(x,0,2))==R(64,15)*pi
# Q2 y=3ln x, x=e^{y/3}
assert sp.simplify(3*log(sp.exp(y/3))-3*y/3)==0
V=integrate(pi*exp(2*y/3),(y,0,3)); assert sp.simplify(V-R(3,2)*pi*(exp(2)-1))==0
print(N(V,6)); assert abs(float(V)-30.1)<0.05
# Q3 y=a e^{-x}, 0..ln2
V=integrate(pi*a**2*exp(-2*x),(x,0,log(2))); assert sp.simplify(V-3*pi*a**2/8)==0
assert solve(sp.Eq(V,6*pi),a)==[4]
# Q4 y=x^2, y=6-x
t=symbols("t"); assert solve(t**2-(6-t),t)==[-3,2]
V=integrate(pi*((6-x)**2-x**4),(x,0,2)); assert V==R(664,15)*pi; print(N(V,6))
# Q5 y=x/sqrt(x^2+1)
V=integrate(pi*x**2/(x**2+1),(x,0,1)); assert sp.simplify(V-pi*(1-pi/4))==0
assert sp.simplify(x**2/(x**2+1)-(1-1/(x**2+1)))==0
# Q6 x^2=4y
V=integrate(pi*4*y,(y,0,h)); assert V==2*pi*h**2
assert V.subs(h,9)==162*pi
assert R(6)*pi/(4*pi*3)==R(1,2); assert 162*pi/(6*pi)==27
print("ok")
