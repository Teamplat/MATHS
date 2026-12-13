from sympy import *
t=symbols('t',real=True)
# Q1
s=2*t**3-9*t**2+12*t; v=diff(s,t); a=diff(v,t)
assert expand(v-(6*t**2-18*t+12))==0 and expand(a-(12*t-18))==0
assert solve(v,t)==[1,2]; assert a.subs(t,1)==-6 and a.subs(t,2)==6
assert s.subs(t,1)==5 and s.subs(t,2)==4
assert v.subs(t,0)==12 and a.subs(t,0)==-18
# Q2
s=t**3-6*t**2+9*t; v=diff(s,t)
assert expand(v-3*(t-1)*(t-3))==0
assert [s.subs(t,k) for k in (0,1,3,4)]==[0,4,0,4]
assert 4+4+4==12
# Q3
v=t**2-6*t+8; a=diff(v,t)
assert expand(v-(t-2)*(t-4))==0 and a==2*t-6
assert v.subs(t,3)==-1
for tt,sg in [(1,-1),(2.5,1),(3.5,-1),(5,1)]:
    assert sign(v.subs(t,tt)*a.subs(t,tt))==sg
# Q4
v=4*t*exp(-t/2); a=diff(v,t)
assert simplify(a-4*exp(-t/2)*(1-t/2))==0
assert solve(a,t)==[2]; print('vmax',N(v.subs(t,2)), 8/E)
S=integrate(v,t); d=S.subs(t,6)-S.subs(t,0); assert simplify(d-(16-64*exp(-3)))==0; print('dist',N(d))
r=nsolve(a+Rational(1,2),t,5); print('a=-0.5 at',r)
# check no other root
import numpy as np
f=lambda x:4*np.exp(-x/2)*(1-x/2)+0.5
print([f(x) for x in (3,4,5,6,8,10)])
print('v at 6',N(v.subs(t,6)))
# Q5
s=t**3-9*t**2+15*t+3; v=diff(s,t); a=diff(v,t)
assert expand(v-3*(t-1)*(t-5))==0 and a==6*t-18
assert [s.subs(t,k) for k in (0,1,5,6)]==[3,10,-22,-15]
assert 7+32+7==46
assert [v.subs(t,k) for k in (3,6)]==[-12,15]
assert a.subs(t,1)==-12 and a.subs(t,5)==12
print(Poly(s,t).nroots())
print('ok')
