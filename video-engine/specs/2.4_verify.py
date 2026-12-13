import sympy as sp
from sympy import symbols, log, exp, Rational as R, sqrt, solve, simplify, N
x,t,k,y,u=symbols('x t k y u',positive=True)
# Q1 T=22+68e^{-kt}
assert 22+68==90
kk=sp.log(R(17,7))/10; assert abs(N(kk)-0.08873)<1e-4, N(kk)
assert simplify((22+68*exp(-kk*10))-50)==0
tt=sp.log(R(17,2))/kk; print('Q1 t',N(tt)); assert abs(N(tt)-24.12)<0.05
assert abs(N(22+68*exp(-kk*60))-22.33)<0.01, N(22+68*exp(-kk*60))
# Q2
assert simplify(2*log(6)-log(4)-2*log(3))==0
assert solve(sp.log(x,2)+sp.log(x-2,2)-3,x)==[4]
assert abs(N(sp.log(4,2)+sp.log(2,2)-3))<1e-9
s=[v for v in sp.solve((x-2)**2-x,x)]; assert set(s)=={1,4}
# log_4 4 = 1 ; log_2 2 =1
# Q3
assert set(solve(2*u**2-5*u+2,u))=={2,R(1,2)}
assert 2*4**1-5*2**1+2==0 and R(2,1)*R(1,4)-R(5,2)+2==0
assert 2*4**0-5+2<0 and 2*4**R(1,2)-5*2**R(1,2)+2 < 0
# Q4 f=ln(2x-6)+1
X=symbols('X',real=True)
f=lambda v: sp.log(2*v-6)+1
finv=lambda v:(exp(v-1)+6)/2
assert simplify(f(finv(X))-X)==0
assert simplify(f(3+exp(-1)/2))==0
assert finv(0)==(exp(-1)+6)/2
# Q5 P=300*1.8^t
tt=sp.log(R(20,3))/sp.log(R(9,5)); print('Q5 t',N(tt))
kq=sp.log(R(9,5)); print(N(kq)); assert simplify(300*exp(kq*t)-300*R(9,5)**t).subs(t,2)==0
dbl=sp.log(2)/kq; print('dbl',N(dbl))
# Q6 f=ln(x^2+kx+9)
kk_=symbols('kk')
assert sp.solve(kk_**2-36,kk_)==[-6,6]
g=lambda v: v**2+2*v+9
assert min(g(v) for v in range(-5,5))==8 and g(-1)==8
assert solve(g(X)-12,X)==[-3,1]
inv=-1+sqrt(exp(X)-8)
assert simplify(g(inv)-exp(X))==0
print('ln8',N(log(8)))
print('ok')
