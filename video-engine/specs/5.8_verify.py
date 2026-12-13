from sympy import *
x,k=symbols('x k',real=True)
# Q1
F=integrate((x**3+2)/x**2,x); assert simplify(F-(x**2/2-2/x))==0
assert integrate(1+3/sqrt(x),(x,1,4))==9
# Q2
f=integrate(cos(2*x)+6*exp(3*x),x); assert simplify(f-(sin(2*x)/2+2*exp(3*x)))==0
C=7-f.subs(x,0); assert C==5
# Q3
import numpy as np
from scipy.optimize import brentq
F_=lambda t:6-t**2; G=lambda t:2*np.exp(0.5*t)
a=brentq(lambda t:F_(t)-G(t),-4,0); b=brentq(lambda t:F_(t)-G(t),0,3)
from scipy.integrate import quad
A=quad(lambda t:F_(t)-G(t),a,b)[0]; print('Q3',a,b,A)
# Q4
y=x**3-4*x; assert solve(y,x)==[-2,0,2]
assert integrate(y,(x,0,2))==-4 and integrate(y,(x,-2,0))==4 and integrate(y,(x,-2,2))==0
# Q5
assert simplify(integrate(exp(x),(x,0,2))-(exp(2)-1))==0
assert simplify(2*exp(2)-(exp(2)-1)-(exp(2)+1))==0
xs=symbols('xs',positive=True); assert N(integrate(log(xs),(xs,1,exp(2)))-(exp(2)+1))<1e-9
# Q6
kk=symbols('kk',positive=True)
assert simplify(integrate(4/(2*x+1),(x,0,kk))-2*log(2*kk+1))==0
assert solve(2*log(2*kk+1)-log(9),kk)==[1]
assert solve((2*k+1)**2-9,k)==[-2,1]
print('ok')
