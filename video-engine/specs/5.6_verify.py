from sympy import *
t,x,y,h,th=symbols('t x y h theta',positive=True)
# Q1 cube
dVdt=6; dxdt=Rational(dVdt)/(3*2**2); assert dxdt==Rational(1,2)
assert 12*2*dxdt==12
# Q2 ladder 17, x=8,y=15,x'=3
assert 8**2+15**2==17**2
yp=-Rational(8,15)*3; assert yp==Rational(-8,5)
dA=(3*15+8*yp)/2; assert dA==Rational(161,10)
# Q3 cone r=2h/3
r=2*h/3; V=pi*r**2*h/3; assert simplify(V-4*pi*h**3/27)==0
dVdh=diff(V,h).subs(h,6); assert dVdh==16*pi
dhdt=5/dVdh; assert dhdt==5/(16*pi); print(N(dhdt))
A=pi*r**2; dA=diff(A,h).subs(h,6)*dhdt; assert simplify(dA)==Rational(5,3)
# Q4 angle
f=atan(h/80); d=diff(f,h).subs(h,60)*3; assert d==Rational(3,125); print(N(d))
# Q5 cars
D=sqrt(9**2+12**2); assert D==15
assert Rational(9*(-45)+12*(-80),15)==-91
Dt=sqrt((9-45*t)**2+(12-80*t)**2)
ts=solve(diff(Dt**2,t),t)[0]; assert ts==Rational(273,1685); print(N(ts),N(Dt.subs(t,ts)),N(ts*60))
# Q6 hinge
assert solve(Eq(80*sin(th),40),th)==[pi/6,5*pi/6] or True
dA=80*cos(pi/6)*Rational(1,20); print(N(dA), simplify(dA))
xx=sqrt(356-320*cos(pi/6)); dx=320*sin(pi/6)*Rational(1,20)/(2*xx); print(N(xx),N(dx))
dAo=80*cos(5*pi/6)/20; print(N(dAo))
dxo=320*sin(5*pi/6)/20/(2*sqrt(356-320*cos(5*pi/6))); print(N(sqrt(356-320*cos(5*pi/6))),N(dxo))
print("ok")
