from sympy import *
x,t=symbols('x t',real=True)
# Q1
f=4*x-cos(2*x); assert simplify(diff(f,x)-(4+2*sin(2*x)))==0
assert diff(f,x).subs(x,pi/4)==6 and f.subs(x,pi/4)==pi
# Q2
g=x**2*sin(x); assert simplify(diff(g,x)-(2*x*sin(x)+x**2*cos(x)))==0; assert diff(g,x).subs(x,pi)==-pi**2
h=cos(x)/(1+sin(x)); assert simplify(diff(h,x)+1/(1+sin(x)))==0; assert h.diff(x).subs(x,pi/6)==Rational(-2,3)
# Q3
d=8+3*sin(pi*t/6); dd=diff(d,t); assert simplify(dd-pi/2*cos(pi*t/6))==0
print(dd.subs(t,2).evalf(), dd.subs(t,2)==pi/4)
a=acos(-2/pi).evalf(); print(a, 6*a/pi, 6*(2*pi-a)/pi)
for tt in (6*a/pi, 6*(2*pi-a)/pi): assert abs(dd.subs(t,tt)+1)<1e-9
print(d.subs(t,0), dd.subs(t,0).evalf())
# Q4
f4=x-2*sin(x); assert solve(diff(f4,x),x)  # pi/3, 5pi/3 in range
for r in (pi/3,5*pi/3): assert diff(f4,x).subs(x,r)==0
print(diff(f4,x,2).subs(x,pi/3), diff(f4,x,2).subs(x,5*pi/3))
print(simplify(f4.subs(x,pi/3)), simplify(f4.subs(x,5*pi/3)), diff(f4,x,2).subs(x,pi), f4.subs(x,pi))
# Q5
f5=tan(2*x); assert simplify(diff(f5,x)-2/cos(2*x)**2)==0
for r in (pi/6,pi/3): assert simplify(diff(f5,x).subs(x,r))==8
print(f5.subs(x,pi/6), f5.subs(x,pi/3))
# Q6
f6=exp(-x)*sin(x); assert simplify(diff(f6,x)-exp(-x)*(cos(x)-sin(x)))==0
assert simplify(diff(f6,x,2)+2*exp(-x)*cos(x))==0
for r in (pi/4,5*pi/4): assert simplify(diff(f6,x).subs(x,r))==0
print(f6.subs(x,pi/4).evalf(4), f6.subs(x,5*pi/4).evalf(4), diff(f6,x,2).subs(x,pi/4).evalf(3), diff(f6,x,2).subs(x,5*pi/4).evalf(3))
f1=diff(f6,x); print(f1.subs(x,pi/2).evalf(4), f1.subs(x,0), f1.subs(x,2*pi).evalf(3), f1.subs(x,3*pi/2).evalf(3), f1.subs(x,1).evalf(4))
print("ok")
