import sympy as sp
from sympy import symbols, solve, simplify, diff, integrate, log, sqrt, Rational as R, solveset, S, Interval
x,y,a,b,c,k = symbols('x y a b c k')
# Q1
f=(2*x+4)/(x-1)
assert sp.simplify(f-(2+6/(x-1)))==0
assert solve(2*x+4,x)==[-2] and f.subs(x,0)==-4
for t,v in [(-3,True),(0,False),(2,True),(-1,False)]: assert (f.subs(x,t)>0)==v
# Q2
s=solve([2-a, 0],[a]); 
fa=(a*x+b)/(x+c); assert solve(x+c,x)==[-c]; cc=-3; aa=2
bb=solve(((aa*x+b)/(x+cc)).subs(x,0)+4,b)[0]; assert bb==12
assert sp.simplify((2*x+12)/(x-3)-(2+18/(x-3)))==0
# Q3
f=(3*x+1)/(x-2)
inv=solve(sp.Eq(y,f),x)[0]; assert sp.simplify(inv-(2*y+1)/(y-3))==0
g=(k*x+4)/(x-3)
ginv=solve(sp.Eq(y,g),x)[0]; kk=solve(sp.simplify(ginv.subs(y,x)-g),k); print(kk)
assert (3*x+4)/(x-3)==g.subs(k,3) and sp.simplify(sp.simplify(g.subs(k,3).subs(x,g.subs(k,3)))-x)==0
# Q4
f=(2*x+1)/(x-1)
assert sp.simplify(f-(2+3/(x-1)))==0
r=solve(f-(x+1),x); assert set(r)=={1-sqrt(3),1+sqrt(3)}
print([sp.N(t) for t in r])
for t,v in [(-1,True),(0,False),(2,True),(3,False),(-0.5,False),(0.5,False),(4,False)]:
    assert (f.subs(x,t)>t+1)==v,t
# Q5
f=(3*x+1)/(x-1)
d=sp.simplify(diff(f,x)); assert d==-4/(x-1)**2
assert set(solve(d+1,x))=={3,-1} and f.subs(x,3)==5 and f.subs(x,-1)==1
A=integrate(3+4/(x-1),(x,2,4)); assert sp.simplify(A-(6+4*log(3)))==0
# Q6
f=(3*x**2-12)/(x**2-1)
assert sp.simplify(f-(3-9/(x**2-1)))==0 and f.subs(x,0)==12
assert sp.simplify(f.subs(x,-x)-f)==0
rng=sp.calculus.util.function_range(f,x,S.Reals); print(rng)
rs=solve(f+1,x); assert set(rs)=={-sqrt(13)/2,sqrt(13)/2}; print([sp.N(t) for t in rs])
assert f.subs(x,sp.Rational(1,2))>=12
print("ok")
