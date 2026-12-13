import sympy as sp
from sympy import *
x,k,a=symbols('x k a',positive=True)
assert limit((exp(3*x)-1)/sin(2*x),x,0)==Rational(3,2)
assert limit(x**2/exp(3*x),x,oo)==0
assert limit((1-cos(4*x))/x**2,x,0)==8
assert limit((x-sin(x))/x**3,x,0)==Rational(1,6)
# Q3
assert limit((exp(2*x)-1-2*x)/x**2,x,0)==2
assert limit((exp(2*x)-1-3*x)/x**2,x,0,'+')==-oo
# Q4
f=(exp(x)-1-x)/x**2
assert limit(f,x,0)==Rational(1,2)
print('f(0.01)',N(f.subs(x,0.01),8),'f(0.001)',N(f.subs(x,0.001),8))
r=nsolve(f-Rational(3,5),x,0.5); print('root f=0.6',r)
r2=nsolve(f-1,x,1.5); print('f=1 at',r2)
# Q5
assert limit(x**2*log(x),x,0,'+')==0
assert limit(x*(exp(1/x)-1),x,oo)==1
# Q6
g=(cos(a*x)-1+2*x**2)/x**4
assert limit(g.subs(a,2),x,0)==Rational(2,3)
assert simplify(diff(cos(a*x)-1+2*x**2,x,2).subs(x,0))==4-a**2
assert limit(((cos(2*x)-1+2*x**2)/x**4),x,0)==Rational(2,3)
print('ok')
