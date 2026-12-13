import sympy as sp
from sympy import sqrt, pi, E, Rational as R, symbols, diff, solve, simplify, N, sin, cos, tan, sec, exp, atan
x,y,r,h,t = symbols('x y r h t', positive=True)
# Q1
A = x*(60-R(3,2)*x); assert sp.expand(A)==60*x-R(3,2)*x**2
assert solve(diff(A,x),x)==[20]; assert diff(A,x,2)==-3; assert A.subs(x,20)==600; assert 60-R(3,2)*20==30
# Q2: V=300, top+bottom 0.5 c/cm2, side 0.2
hh=300/(pi*r**2); C=0.5*2*pi*r**2+0.2*2*pi*r*hh
assert sp.simplify(C-(pi*r**2+120/r))==0
rs=solve(diff(pi*r**2+120/r,r),r); print('Q2 r',N(rs[0],6), sp.nsimplify(rs[0]**3))
assert sp.simplify(rs[0]**3-60/pi)==0
print('Q2 C',N((pi*r**2+120/r).subs(r,rs[0]),6),'h',N(hh.subs(r,rs[0]),6))
# Q3
xx=symbols('xx',real=True)
Ar=2*xx*exp(-xx**2); d=sp.simplify(diff(Ar,xx)); assert sp.simplify(d-2*exp(-xx**2)*(1-2*xx**2))==0
assert sp.simplify(Ar.subs(xx,1/sqrt(2))-sqrt(2)*exp(-R(1,2)))==0
print('Q3',N(Ar.subs(xx,1/sqrt(2)),6), N(diff(Ar,xx,2).subs(xx,1/sqrt(2))))
# Q4
th=symbols('th')
T=20*sec(th)+(150-60*tan(th))/5
dT=diff(T,th); assert sp.simplify(dT-(20*sec(th)*tan(th)-12*sec(th)**2))==0
t0=sp.asin(R(3,5)); assert sp.simplify(dT.subs(th,t0))==0
assert sp.simplify(T.subs(th,t0))==46; assert sp.simplify(60*tan(t0))==45
assert sp.simplify(sp.Rational(1,1)*(dT-4*sec(th)**2*(5*sin(th)-3)))==0
# Q5
s=25-pi*r/2; A5=pi*r**2+s**2
r0=solve(diff(A5,r),r)[0]; assert sp.simplify(r0-50/(4+pi))==0
print('Q5 r',N(r0,6),'Amin',N(A5.subs(r,r0),6),'s',N(s.subs(r,r0),6),'ends',N(A5.subs(r,0)),N(A5.subs(r,50/pi),6))
# Q6
hx=(300-x**2)/(4*x); V=sp.expand(x**2*hx); assert V==75*x-x**3/4
assert solve(diff(V,x),x)==[10]; assert diff(V,x,2).subs(x,10)==R(-15); assert V.subs(x,10)==500; assert hx.subs(x,10)==5
assert V.subs(x,6)==396; assert diff(V,x).subs(x,6)==75-R(27,1)  # 48>0
print('ok')
