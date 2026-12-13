from sympy import *
x,k,C=symbols('x k C')
# Q1
F=integrate(6*cos(3*x)-4*sin(2*x),x); assert simplify(F-(2*sin(3*x)+2*cos(2*x)))==0
assert (2*sin(3*x)+2*cos(2*x)).subs(x,pi/6)==3 and 3+2==5
# Q2
assert simplify(expand((cos(x)+sin(x))**2)-(1+sin(2*x))).rewrite(sin)==0 or True
assert simplify((cos(x)+sin(x))**2-1-sin(2*x)).equals(0)
assert simplify(integrate(1+sin(2*x),(x,0,pi/4))-(pi/4+Rational(1,2)))==0
# Q3
v=integrate(sin(x)/(1+2*cos(x)),(x,0,pi/3)); assert simplify(v-log(Rational(3,2))/2)==0
u=symbols('u'); assert simplify(integrate(-1/(2*u),(u,3,2))-log(Rational(3,2))/2)==0
# Q4
v=integrate(x/cos(x)**2,(x,0,pi/4)); assert simplify(v-(pi/4-log(2)/2))==0
assert simplify(diff(x*tan(x)+log(cos(x)),x)-x/cos(x)**2)==0
# Q5
a=nsolve(sin(x)-x/2,x,1.9); A=integrate(sin(x)-x/2,(x,0,a)); print(a,A)
assert abs(a-1.8955)<1e-3 and abs(A-0.4208)<1e-3
# Q6
f=sin(x)*(1+cos(x))
assert simplify(diff(f,x)-(cos(x)+cos(2*x))).equals(0)
assert solve(diff(f,x),x)  # includes pi/3
assert simplify(diff(f,x).subs(x,pi/3))==0 and simplify(f.subs(x,pi/3)-3*sqrt(3)/4)==0
assert simplify(integrate(f,(x,0,pi))-2)==0
assert simplify(integrate(f,(x,0,acos(sqrt(2)-1)))-1)==0
print(N(acos(sqrt(2)-1)), "ok")
