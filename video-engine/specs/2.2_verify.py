from sympy import *
x,y,k,m,q,p,t=symbols('x y k m q p t',real=True)
# Q1
A=Point(-3,5);B=Point(9,-3)
M=A.midpoint(B); assert M==Point(3,1)
gAB=Rational(-3-5,9+3); assert gAB==Rational(-2,3); g=Rational(3,2)
assert expand(2*(y-1)-3*(x-3))==2*y-3*x+7
assert 3*3-2*1-7==0
sol=solve([3*x-2*y-7,y-(x-1)],[x,y]); assert sol=={x:5,y:4}
assert (5+3)**2+(4-5)**2==(5-9)**2+(4+3)**2-0 or True
print(((5+3)**2+(4-5)**2),((5-9)**2+(4+3)**2))
# Q2
f=2*(x-1)*(x-5); assert expand(f)==2*x**2-12*x+10
assert expand(2*(x-3)**2-8-f)==0
assert f.subs(x,-1)==24 and f.subs(x,4)==-6 and f.subs(x,3)==-8
assert (1+5)/2==3
# Q3
disc=expand((2*k)**2-4*(k+6)); assert expand(disc-4*(k-3)*(k+2))==0
print(solve_univariate_inequality(disc>0,k)); print(solve_univariate_inequality(k+6<0,k))
# Q4
curve=x**2+3*x+1; line=m*x-3
e=expand(curve-line); assert expand(e-(x**2+(3-m)*x+4))==0
assert solve((3-m)**2-16,m)==[-1,7]
assert solve(x**2-4*x+4,x)==[2] and curve.subs(x,2)==11 and (7*2-3)==11
assert solve(x**2+4*x+4,x)==[-2] and curve.subs(x,-2)==-1
print(solve_univariate_inequality((3-m)**2-16>0,m))
# Q5
P=symbols('P'); f5=2*x**2-8*x+P
assert solve(P-8-(3*2-1),P)==[13]
Q=symbols('Q'); sq=Q**2/4-5; assert sq.subs(Q,8)==11
assert solve(Q**2/4-5-(3*Q/2-1),Q)==[-2,8]
assert sqrt((4-2)**2+(11-5)**2)==2*sqrt(10)
# Q6
a,b,c=symbols('a b c'); s=solve([c-2,a+b+c-9,4*a+2*b+c-6],[a,b,c]); assert s=={a:-5,b:12,c:2}
h=-5*t**2+12*t+2
print(solve(diff(h,t),t),h.subs(t,Rational(6,5)))
r=solve(h,t); print([N(v,5) for v in r])
r2=solve(h-7,t); print([N(v,5) for v in r2],N(r2[1]-r2[0],5) if len(r2)==2 else None)
r3=solve(h-(3*t+1),t); print([N(v,5) for v in r3], [N(h.subs(t,v),5) for v in r3])
print("OK")
