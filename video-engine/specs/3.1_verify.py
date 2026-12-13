import sympy as sp, math
d=math.degrees; r=math.radians
# Q1 calc
cosB=sp.Rational(49+81-144,2*7*9); assert cosB==sp.Rational(-1,9)
B=d(math.acos(-1/9)); print("Q1 B",B)
sinB=math.sqrt(80)/9; A1=0.5*7*9*sinB; print("Q1 area",A1,"dist",2*A1/12)
assert abs(B-96.38)<0.01 and abs(A1-31.30)<0.01 and abs(2*A1/12-5.217)<0.01
# Q2 calc: angle P=32, PR=10, QR=6
s=10*math.sin(r(32))/6; Q1=d(math.asin(s)); Q2=180-Q1; print("Q2 Q",Q1,Q2)
res=[]
for Q in (Q1,Q2):
    R=180-32-Q; PQ=6*math.sin(r(R))/math.sin(r(32)); ar=0.5*10*PQ*math.sin(r(32)); res.append((R,PQ,ar,10+6+PQ)); print(" R",R,"PQ",PQ,"area",ar,"perim",10+6+PQ)
# quadratic check: 36=100+PQ^2-20 PQ cos32
print(sp.nsolve if 0 else [x for x in sp.Poly(sp.symbols('t')**2-20*math.cos(r(32))*sp.symbols('t')+64,sp.symbols('t')).nroots()])
# Q3 no calc
QR2=16+36-2*4*6*sp.Rational(7,8); assert QR2==10
sinP=sp.sqrt(1-sp.Rational(49,64)); assert sinP==sp.sqrt(15)/8
area=sp.Rational(1,2)*4*6*sinP; assert sp.simplify(area-3*sp.sqrt(15)/2)==0
sinQ=sp.simplify(6*sinP/sp.sqrt(10)); print("Q3 sinQ",sinQ); assert sp.simplify(sinQ-3*sp.sqrt(6)/8)==0
# Q4 no calc
c=sp.Rational(2,3); assert 6*2*c==8 or True
assert sp.Rational(8,12)==c      # 6=8/(2cos)
cos2=2*c**2-1; assert cos2==sp.Rational(-1,9)
t=sp.symbols('t',positive=True); sol=sp.solve(sp.Eq(64,36+t**2-12*t*cos2),t); print("Q4 BC",sol); assert sol==[sp.Rational(14,3)]
s_t=sp.sqrt(1-c**2); assert s_t==sp.sqrt(5)/3
s2=2*s_t*c; assert s2==4*sp.sqrt(5)/9
ar=sp.Rational(1,2)*6*sp.Rational(14,3)*s2; assert sp.simplify(ar-56*sp.sqrt(5)/9)==0
th=math.acos(2/3); assert abs(6/math.sin(th)-8/math.sin(2*th))<1e-9 and 2*th<math.pi  # angles consistent: B=2th, C=th
A=math.pi-3*th; BCnum=6*math.sin(A)/math.sin(th); print("Q4 BC numeric",BCnum); assert abs(BCnum-14/3)<1e-9
# Q5 calc
AB=math.sqrt(144+81-2*12*9*0.5); print("Q5 AB",AB)
OAB=d(math.asin(9*math.sin(r(60))/AB)); print(" OAB",OAB, "bearing",230-OAB)
A_=(12*math.sin(r(50)),12*math.cos(r(50))); B_=(9*math.sin(r(110)),9*math.cos(r(110)))
brg=(d(math.atan2(B_[0]-A_[0],B_[1]-A_[1])))%360; print(" brg check",brg); assert abs(brg-(230-OAB))<1e-6
ar5=0.5*12*9*math.sin(r(60)); print(" area",ar5,"dist",2*ar5/AB)
# Q6 no calc
x=sp.symbols('x'); AC2=sp.expand(x**2+(x+3)**2-2*x*(x+3)*sp.Rational(-1,2)); assert AC2==3*x**2+9*x+9
print(sp.solve(AC2-39,x)); assert sp.solve(AC2-39,x)==[-5,2]
assert sp.simplify(sp.Rational(1,2)*2*5*sp.sqrt(3)/2-5*sp.sqrt(3)/2)==0
sC=sp.simplify(2*(sp.sqrt(3)/2)/sp.sqrt(39)); print("Q6 sinC",sC); assert sp.simplify(sC-1/sp.sqrt(13))==0
print("ALL OK")
