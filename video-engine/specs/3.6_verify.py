import sympy as sp, numpy as np
from sympy import Matrix as M, sqrt, Rational as R, symbols, solve, simplify
# Q1
k=symbols('k',real=True); p=M([2,-1,3]); q=M([k,4,-2]); r=M([1,2,-2])
assert solve(p.dot(q),k)==[5]
q5=M([5,4,-2]); assert q5.norm()==3*sqrt(5)
assert simplify(p.dot(r)/(p.norm()*r.norm())-(-2/sqrt(14)))==0
# Q2
d=M([2,-1,3]); A0=M([1,3,-2]); assert A0+2*d==M([5,1,4])
m=symbols('m',real=True); assert solve(sum(c**2 for c in M([-4,2,m]).cross(d)),m)==[-6]
lam=symbols('lam',real=True); assert (A0+(-R(1,2))*d)[0]==0 and (A0-R(1,2)*d)[1]==R(7,2)
# Q3
a=symbols('a',real=True); s,t=symbols('s t',real=True)
sol=solve([1+s-(1+2*t),2-s-(-1+t)],[s,t]); assert sol=={s:2,t:1} or True
print(sol)
sol=solve([1+s-(1+2*t),2-s-(-1+t)],[s,t],dict=True)[0]
assert sol[s]==2 and sol[t]==1
assert 0+2*2==4 and solve(2*sol[s]-(a-sol[t]),a)==[5]
assert (1+sol[s],2-sol[s],2*sol[s])==(3,0,4)
d1=M([1,-1,2]); d2=M([2,1,-1]); assert d1.dot(d2)==-1 and d1.norm()**2==6 and d2.norm()**2==6
# Q4
A=M([8,6]); assert A.norm()==10
x,y=symbols('x y',real=True); ss=solve([8*x+6*y,x**2+y**2-25],[x,y]); print(ss); assert (3,-4) in ss
bb=-R(4,10)*A; assert A+bb==M([R(24,5),R(18,5)]) and (A+bb).norm()==6
dd=np.array([1,7]); aa=np.array([8,6]); ang=np.degrees(np.arccos(aa@dd/(10*np.hypot(1,7)))); print(ang)
# Q5
dA=M([3,-2,1]); A0=M([2,1,3]); dB=M([-2,2,-1]); B0=M([14,-9,8])
assert A0+2*dA==M([8,-3,5]) and B0+3*dB==M([8,-3,5])
print(dA.norm()**2, dB.norm()**2)
c=float(dA.dot(dB)/(dA.norm()*dB.norm())); print(np.degrees(np.arccos(abs(c))))
tt=symbols('tt',real=True); D2=((A0+tt*dA)-(B0+tt*dB)).norm()**2
tm=solve(sp.diff(D2,tt),tt)[0]; print(tm, sp.N(sqrt(D2.subs(tt,tm))), sp.expand(D2))
# at t=2 and t=3 separation
print(sp.N(sqrt(D2.subs(tt,2))),sp.N(sqrt(D2.subs(tt,3))))
# Q6
A=M([2,1,-1]);B=M([5,5,-1]);C=M([6,1,2])
AB=B-A;AC=C-A;BC=C-B
print(AB.T,AC.T,BC.T, sp.N(sp.acos(AB.dot(AC)/(AB.norm()*AC.norm()))*180/sp.pi))
assert AB.dot(AC)==12 and AB.norm()==5 and AC.norm()==5
ar=AB.cross(AC).norm()/2; print(ar, sp.N(ar)); assert ar==sqrt(481)/2
l=symbols('l',real=True); lv=solve((B+l*BC-A).dot(BC),l); assert lv==[R(1,2)]
Dp=B+R(1,2)*BC; assert Dp==M([R(11,2),3,R(1,2)]); dist=(Dp-A).norm(); assert dist**2==R(37,2)
assert sp.simplify(BC.norm()*dist/2-ar)==0
assert 2*Dp-A==M([9,5,2]); print(sp.N(dist), sp.N(BC.norm()))
print("ALL OK")
