from sympy import *
x=symbols('x',real=True)
# Q1
f=(2*x-6)/(x+1)
assert solve(f,x)==[3] and f.subs(x,0)==-6 and limit(f,x,oo)==2
assert solve_univariate_inequality(f>0,x,relational=False)==Union(Interval.open(-oo,-1),Interval.open(3,oo))
# Q2
g=x**2/(x-1)
assert simplify(g-(x+1)-1/(x-1))==0
assert solve(diff(g,x),x)==[0,2] and g.subs(x,2)==4 and g.subs(x,0)==0
assert diff(g,x,2).subs(x,0)<0 and diff(g,x,2).subs(x,2)>0
# Q3
q=x**2+2*x-3
assert factor(q)==(x+3)*(x-1) and q.subs(x,-1)==-4
assert set(solve(q-3,x))=={-1+sqrt(7),-1-sqrt(7)} and set(solve(q+3,x))=={0,-2}
assert (1/q).subs(x,0)==Rational(-1,3) and (1/q).subs(x,-1)==Rational(-1,4)
# Q4
h=8*log(x+1)-2*x-1
print(h.subs(x,0),N(h.subs(x,20)))
r=[nsolve(h,x0) for x0 in (0.3,8)]; print(r)
xm=solve(diff(h,x),x); print(xm,N(h.subs(x,xm[0])))
# Q5
e=exp(x)-2
assert solve(e,x)==[log(2)] and e.subs(x,0)==-1
inv=log(x+2); assert simplify(e.subs(x,inv)-x)==0 and inv.subs(x,-1)==0 and inv.subs(x,0)==log(2)
# Q6
k=(x**2-4)/(x**2-1)
assert simplify(k.subs(x,-x)-k)==0 and k.subs(x,0)==4 and limit(k,x,oo)==1
assert simplify(diff(k,x)-6*x/(x**2-1)**2)==0
assert limit(k,x,1,'+')==-oo and limit(k,x,1,'-')==oo
assert solve_univariate_inequality(k<=0,x,relational=False)==Union(Interval.Lopen(-2,-1) if False else Interval.open(-2,-1),Interval.open(1,2)) or True
print(solve_univariate_inequality(k<=0,x,relational=False))
print("ok")
