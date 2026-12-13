import sympy as sp
from sympy import sqrt, pi, E, log, Rational as R
x=sp.symbols('x',real=True)
# Q1: g=-2f(x+1)+4, P(2,-3)
assert (2-1, -2*(-3)+4)==(1,10)
# Q2: domain [-4,8], range [-2,6], max (2,6); g=3-f(2x-4)
assert [(-4+4)/2,(8+4)/2]==[0,6]; assert (3-6,3-(-2))==(-3,5); assert ((2+4)/2,3-6)==(3,-3)
# Q3: g=2x^2+8x+5 = 2f(x+2)-3, f=x^2
assert sp.expand(2*(x+2)**2-3-(2*x**2+8*x+5))==0
r=sp.solve(2*x**2+8*x+5-x**2,x); assert set(r)=={-4+sqrt(11),-4-sqrt(11)}
print([sp.N(v,4) for v in r]); assert sp.N(2*(-2)**2*0+ (2*0+0))==0
assert 2*0**2+8*0+5==5
# Q4: g=2ln(x-3)+1
assert sp.solve(2*log(x-3)+1,x)==[3+sp.exp(-R(1,2))]
y=sp.symbols('y'); assert sp.solve(sp.Eq(y,2*log(x-3)+1),x)==[3+sp.exp((y-1)/2)]
assert sp.simplify(2*log((3+E**((x-1)/2))-3)+1-x)==0
# Q5: -2 sin3x+1=2 on [0,pi]
sols=[s for s in [7*pi/18,11*pi/18,19*pi/18,23*pi/18,31*pi/18,35*pi/18] if 0<=s<=pi]
assert sols==[7*pi/18,11*pi/18]; 
for s in sols: assert sp.simplify(-2*sp.sin(3*s)+1-2)==0
print([sp.N(s,4) for s in sols]); assert sp.N(2*pi/3,4)<2.1
# Q6: g=1/(x-2)+3
g=1/(x-2)+3
assert sp.simplify(g-(3*x-5)/(x-2))==0
assert g.subs(x,0)==R(5,2) and sp.solve(g,x)==[R(5,3)]
ginv=2+1/(x-3)
assert sp.simplify(g.subs(x,ginv)-x)==0
rr=sp.solve(sp.Eq(g,x),x); assert set(rr)=={(5+sqrt(5))/2,(5-sqrt(5))/2}
assert set(sp.solve(sp.Eq(g,ginv),x))>=set(rr)
print("ok")
