from sympy import *
x,y,m=symbols('x y m')
def dydx(F):
    return simplify(-diff(F,x)/diff(F,y))
# Q1
F=x**2+x*y+y**2-7
assert F.subs({x:1,y:2})==0
d=dydx(F); assert simplify(d+(2*x+y)/(x+2*y))==0
g=d.subs({x:1,y:2}); assert g==Rational(-4,5)
# normal slope 5/4: y-2=5/4(x-1) -> 5x-4y+3=0
assert simplify((2+Rational(5,4)*(x-1))-y - (5*x-4*y+3)/4)==0
# Q2
F=exp(2*x)*y+y**3-2
assert F.subs({x:0,y:1})==0
d=dydx(F); assert simplify(d+2*exp(2*x)*y/(exp(2*x)+3*y**2))==0
g=d.subs({x:0,y:1}); assert g==Rational(-1,2)
assert (1+g*x).subs(x,2)==0
# Q3
F=x**2-x*y+y**2-3
d=dydx(F); assert simplify(d-(y-2*x)/(2*y-x))==0
sol=solve([F,y-2*x],[x,y]); assert set(sol)=={(1,2),(-1,-2)}
yp=symbols('yp'); ypp=symbols('ypp')
# second derivative via d/dx of y' = (y-2x)/(2y-x)
Y=Function('Y')
expr=(Y(x)-2*x)/(2*Y(x)-x)
d2=diff(expr,x).subs(Derivative(Y(x),x),expr)
v=simplify(d2.subs(Y(x),2).subs(x,1)); assert v==Rational(-2,3),v
v2=simplify(d2.subs(Y(x),-2).subs(x,-1)); assert v2==Rational(2,3)
# Q4
F=x**2+y**2-exp(x-y)
d=dydx(F); assert simplify(d-(exp(x-y)-2*x)/(2*y+exp(x-y)))==0
h=lambda t: t**2+(t-log(2*t))**2-2*t
for g0 in (0.3,1.0,1.8):
    try: r=nsolve(h(x),x,g0); print('root',r, r-log(2*r))
    except Exception as e: print('fail',g0,e)
yy=nsolve(1+y**2-exp(1-y),y,1); print('x=1 y=',yy, d.subs({x:1,y:yy}).evalf())
yy2=nsolve(1+y**2-exp(1-y),y,-1); print('x=1 y neg',yy2)
# Q5
F=x**3+y**3-9*x*y
assert F.subs({x:2,y:4})==0
d=dydx(F); assert simplify(d-(3*y-x**2)/(y**2-3*x))==0
assert d.subs({x:2,y:4})==Rational(4,5)
assert (4*x-5*y+12).subs({x:2,y:4})==0
sol=solve([F,3*y-x**2],[x,y],dict=True); print(sol)
c=cbrt(2)
assert simplify(((3*c)**3+(3*c**2)**3-9*(3*c)*(3*c**2)))==0 and simplify(3*c**2-(3*c)**2/3)==0
# Q6
C1=x**2+y**2-20; C2=x*y-8
assert solve([C1,C2],[x,y])  # intersections
print(solve([C1,C2],[x,y]))
assert dydx(C1)==-x/y and dydx(C2)==-y/x
m1=Rational(-1,2); m2=-2
t=abs((m1-m2)/(1+m1*m2)); assert t==Rational(3,4)
print(N(atan(Rational(3,4))*180/pi,5))
assert Rational(1,2)*4*8==16
print('ok')
yy=nsolve(1+y**2-exp(1-y),y,1); gm=(exp(1-yy)-2)/(2*yy+exp(1-yy))
assert abs(yy-0.649)<5e-4 and abs(gm+0.213)<5e-4 and abs(-1/gm-4.69)<5e-3
print('normal: y = %.3f + %.2f(x-1)'%(yy,-1/gm), 'c=',yy+1/gm)
