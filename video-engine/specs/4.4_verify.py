from sympy import *
R = Rational

# Q1: P(X=x)=k(5-x), x=1..4
k = symbols('k')
sol = solve(Eq(sum(k*(5-x) for x in range(1,5)),1),k)[0]; assert sol == R(1,10)
P1 = {x: sol*(5-x) for x in range(1,5)}
assert P1 == {1:R(4,10),2:R(3,10),3:R(2,10),4:R(1,10)}
E1 = sum(x*p for x,p in P1.items()); assert E1 == 2
assert (P1[2]+P1[3])/(P1[1]+P1[2]+P1[3]) == R(5,9)
assert P1[3]+P1[4] == R(3,10)   # P(X>E(X))

# Q2: 0.1, k, 3k^2, 0.3, k+2k^2
eq = Eq(Rational(1,10)+k+3*k**2+R(3,10)+k+2*k**2, 1)
assert expand(eq.lhs-eq.rhs) == 5*k**2+2*k-R(3,5)
assert solve(eq,k) == [R(-3,5), R(1,5)] or set(solve(eq,k)) == {R(-3,5),R(1,5)}
kk = R(1,5)
P2 = [R(1,10), kk, 3*kk**2, R(3,10), kk+2*kk**2]
assert P2 == [R(1,10),R(1,5),R(3,25),R(3,10),R(7,25)] and sum(P2)==1
assert all(p>0 for p in P2)
E2 = sum((i+1)*p for i,p in enumerate(P2)); assert E2 == R(173,50) and float(E2)==3.46
assert max(range(5), key=lambda i:P2[i])+1 == 4   # mode
# k=-0.6 gives P(X=2)<0
assert (-R(3,5)) < 0

# Q3: 3a, 0.5-2a, a, 0.5-2a on x=1..4
a = symbols('a')
Pa = [3*a, R(1,2)-2*a, a, R(1,2)-2*a]
assert simplify(sum(Pa)-1)==0
# range: a>=0, a<=1/4 (3a<=1 not binding)
Ea = sum((i+1)*p for i,p in enumerate(Pa)); assert simplify(Ea-(3-6*a))==0
aa = solve(Eq(Ea,R(12,5)),a)[0]; assert aa==R(1,10)
P3 = [p.subs(a,aa) for p in Pa]; assert P3==[R(3,10),R(3,10),R(1,10),R(3,10)]
E3 = sum((i+1)*p for i,p in enumerate(P3)); assert E3==R(12,5)
EX2 = sum((i+1)**2*p for i,p in enumerate(P3)); assert EX2==R(36,5)
V3 = EX2-E3**2; assert V3==R(36,25)      # 1.44
assert 4*V3 == R(144,25)                 # Var(3-2X)=5.76
assert 3-2*E3 == R(-9,5)
assert R(1,10)>=0 and 0.5-0.2>=0

# Q4: k, k^2, a, 2k^3 on x=1..4, E=2.168
k,a = symbols('k a', positive=True)
eqs = [Eq(k+k**2+a+2*k**3,1), Eq(k+2*k**2+3*a+8*k**3, R(2168,1000))]
s = solve(eqs,[k,a],dict=True)
s = [t for t in s if 0<t[k]<1 and t[a]>0]
assert len(s)==1 and s[0][k]==R(2,5) and s[0][a]==R(39,125), s
kk,aa = R(2,5),R(39,125)
P4=[kk,kk**2,aa,2*kk**3]; assert sum(P4)==1
assert P4==[R(2,5),R(4,25),R(39,125),R(16,125)]
E4=sum((i+1)*p for i,p in enumerate(P4)); assert E4==R(2168,1000)
EX2_4=sum((i+1)**2*p for i,p in enumerate(P4)); V4=EX2_4-E4**2
print("Q4 a=",float(aa),"E2",float(EX2_4),"Var",float(V4), "P(X>=3)",float(P4[2]+P4[3]))

# Q5: 6 white 4 black, draw 3 without replacement, X=black
from math import comb
P5=[R(comb(4,j)*comb(6,3-j),comb(10,3)) for j in range(4)]
assert P5==[R(1,6),R(1,2),R(3,10),R(1,30)]
assert R(4,10)*R(3,9)*R(6,8)*3==R(3,10)
assert R(6,10)*R(5,9)*R(4,8)==R(1,6)
E5=sum(j*p for j,p in enumerate(P5)); assert E5==R(6,5)
V5=sum(j*j*p for j,p in enumerate(P5))-E5**2; assert V5==R(14,25) and float(V5)==0.56
assert 5*E5==6      # fair entry fee
print("Q5 sd",float(sqrt(V5)))

# Q6: prizes 12 (1/8), k (1/4), 0 (5/8); stake 5
kq=symbols('kq')
E6=R(12,8)+kq/4; assert E6==R(3,2)+kq/4
assert solve(Eq(E6,5),kq)==[14]
assert (R(3,2)+R(6,4))==3 and 5-3==2 and 400*2==800
assert 1-R(5,8)**2==R(39,64)

# Q7
p=symbols('p'); s=symbols('s')
assert solve(Eq(3*p+2*p+p,1),p)==[R(1,6)]
PX=[R(1,2),R(1,3),R(1,6)]
EX=sum((i+1)*q for i,q in enumerate(PX)); assert EX==R(5,3)
PY=[s,2*s,1-3*s]
assert simplify(sum(PY)-1)==0
EY=sum((i+1)*q for i,q in enumerate(PY)); assert simplify(EY-(3-4*s))==0
# 0<=s<=1/3 -> E(Y) from 3 down to 5/3
assert 3-4*R(1,3)==R(5,3)
PXY=sum(PX[i]*PY[i] for i in range(3)); assert simplify(PXY-(R(2,3)*s+R(1,6)))==0
sv=solve(Eq(PXY,R(1,4)),s)[0]; assert sv==R(1,8)
PYv=[q.subs(s,sv) for q in PY]; assert PYv==[R(1,8),R(1,4),R(5,8)]
EYv=sum((i+1)*q for i,q in enumerate(PYv)); assert EYv==R(5,2)
VY=sum((i+1)**2*q for i,q in enumerate(PYv))-EYv**2; assert VY==R(1,2)
assert 4*VY==2
print("ALL OK")
