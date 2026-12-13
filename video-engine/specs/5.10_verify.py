import sympy as sp
from sympy import pi, Rational as R, symbols, integrate, exp, log, sqrt, sin, cos, N, E, nsolve, diff
x,k,C=symbols('x k C',positive=True)
# Q1 f'=6x^2/(x^3+2), f(0)=3
f=2*log(x**3+2)+3-2*log(2)
assert sp.simplify(diff(f,x)-6*x**2/(x**3+2))==0 and sp.simplify(f.subs(x,0)-3)==0
# Q2
V=integrate(cos(x)/sqrt(1+3*sin(x)),(x,0,pi/2)); assert sp.simplify(V-R(2,3))==0
# Q3
assert sp.simplify(integrate(x*exp(2*x),(x,0,1))-(E**2+1)/4)==0
# Q4
assert sp.simplify(integrate(x**2*exp(-x),(x,0,1))-(2-5/E))==0
assert sp.simplify(integrate(x**2*exp(-x),x)+exp(-x)*(x**2+2*x+2))==0
# Q5
assert sp.simplify(integrate(exp(x)*sin(x),(x,0,pi))-(exp(pi)+1)/2)==0
print(N((exp(pi)+1)/2))
# Q6
g=x*exp(-x)
assert sp.solve(diff(g,x),x)==[1]
assert sp.simplify(integrate(g,(x,0,k))-(1-(k+1)*exp(-k)))==0
assert sp.simplify(integrate(g,(x,0,2))-(1-3*exp(-2)))==0
s=nsolve(1-(k+1)*exp(-k)-R(1,2),k,1.7); print(s)
assert abs(float(s)-1.678)<0.001
assert sp.simplify(integrate(x*exp(-x**2),(x,0,2))-(1-exp(-4))/2)==0
print(N(1-3*exp(-2)), N((1-exp(-4))/2))
print("ok")
