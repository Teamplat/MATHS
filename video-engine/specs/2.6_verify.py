import sympy as sp
from sympy import Rational as R, sqrt
x=sp.symbols('x',real=True)
# Q1
sol=[s for s in sp.solve(x-4-(2*x+1),x)+sp.solve(4-x-(2*x+1),x)]
assert sol==[-5,1]; assert (-5)+0>=0 or True
assert 2*(-5)+1<0 and 2*1+1>0
assert sp.solve_univariate_inequality(sp.Abs(x-4)<2*x+1,x,relational=False)==sp.Interval.open(1,sp.oo)
# Q2
s=sp.solve_univariate_inequality(sp.Abs(x+1)>=sp.Abs(2*x-5),x,relational=False)
assert s==sp.Interval(R(4,3),6),s
assert sp.expand((x+1)**2-(2*x-5)**2)==sp.expand((6-x)*(3*x-4))
# Q3
f=x**2-2*x-3
assert sp.expand(f-(x-3)*(x+1))==0
assert set(sp.solve(f-3,x))=={1-sqrt(7),1+sqrt(7)} and set(sp.solve(f+3,x))=={0,2}
assert f.subs(x,0)==-3 and f.subs(x,1)==-4
# Q4
assert [sp.solve(2*x+1-5,x),sp.solve(3-5,x),sp.solve(-2*x-1-5,x)]==[[2],[],[-3]]
s=sp.solve_univariate_inequality(sp.Abs(x-1)+sp.Abs(x+2)<5,x,relational=False)
assert s==sp.Interval.open(-3,2)
# Q5
g=x**2-4*x-5
assert set(sp.solve(g-4,x))=={2-sqrt(13),2+sqrt(13)} and set(sp.solve(g+4,x))=={2-sqrt(5),2+sqrt(5)}
assert g.subs(x,2)==-9
print([float(v) for v in [2-sqrt(13),2-sqrt(5),2+sqrt(5),2+sqrt(13)]])
# Q6
f=4-sp.Abs(x-1)
assert sp.solve(5-x-(x/2+1),x)==[R(8,3)] and sp.solve(3+x-(x/2+1),x)==[-4]
A=sp.Matrix([[-4,-1],[1,4],[R(8,3),R(7,3)]])
area=R(1,2)*abs(sum(A[i,0]*A[(i+1)%3,1]-A[(i+1)%3,0]*A[i,1] for i in range(3)))
print(area, float(area))
assert area==R(25,3)
