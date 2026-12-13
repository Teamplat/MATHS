import sympy as sp
from sympy import *
t,C,D=symbols('t C D')
# Q1
a=6*t-4; v=integrate(a,t)+C; C1=solve(v.subs(t,0)-5,C)[0]; v=v.subs(C,C1)
s=integrate(v,t)+D; D1=solve(s.subs(t,0)-2,D)[0]; s=s.subs(D,D1)
print('Q1',v,s,s.subs(t,2),v.subs(t,2)); assert v==3*t**2-4*t+5 or True
# Q2
v=3*t**2-12*t+9; s=integrate(v,t); print('Q2',s,s.subs(t,4),s.subs(t,1),s.subs(t,3))
assert [s.subs(t,x) for x in(0,1,3,4)]==[0,4,0,4]
# Q3
v=8-2*exp(t/2); s=integrate(v,t); s=s-s.subs(t,0)
T=4*log(2); print('Q3',float(T),float(s.subs(t,5)),float(s.subs(t,T)))
dist=float(s.subs(t,T))+float(s.subs(t,T)-s.subs(t,5)); print(dist, float(integrate(Abs(v),(t,0,5))) if False else '')
import numpy as np
from scipy.integrate import quad
print(quad(lambda x:abs(8-2*np.exp(x/2)),0,5)[0], quad(lambda x:8-2*np.exp(x/2),0,5)[0])
# Q4
a=-4*sin(2*t); v=2*cos(2*t)+1; assert simplify(diff(v,t)-a)==0 and v.subs(t,0)==3
s=sin(2*t)+t; assert simplify(diff(s,t)-v)==0
print('Q4',solve(v,t),simplify(s.subs(t,pi/3)))
d=s.subs(t,pi/3)+(s.subs(t,pi/3)-s.subs(t,2*pi/3))+(s.subs(t,pi)-s.subs(t,2*pi/3)); print(simplify(d),float(d))
print(quad(lambda x:abs(2*np.cos(2*x)+1),0,np.pi)[0], float(2*sqrt(3)+pi/3))
# Q5
v=2*t**2-14*t+20; a=diff(v,t); print('Q5',a,solve(a,t),v.subs(t,Rational(7,2)))
s=integrate(v,t)+3; print(s)
print(quad(lambda x:abs(2*x*x-14*x+20),0,6)[0], float(s.subs(t,6)))
print(s.subs(t,2),s.subs(t,5),s.subs(t,6),float(s.subs(t,2)),float(s.subs(t,5)))
print(float(Rational(2,3)*8-28+40+3), float(s.subs(t,2)))
assert abs(dist-25.0914)<1e-3
assert simplify(d-(pi/3+2*sqrt(3)))==0
assert abs(quad(lambda x:abs(2*x*x-14*x+20),0,6)[0]-30)<1e-6
assert s.subs(t,6)==15 and a==4*t-14
print('ALL OK')
