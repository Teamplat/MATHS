from sympy import Rational as R, symbols, solve, binomial, Eq, simplify
# Q1
PA,PB,PU=R(1,2),R(2,5),R(18,25)  # 0.5,0.4,0.72
I=PA+PB-PU; assert I==R(9,50)
assert PA*PB==R(1,5)!=I
assert (PA-I)/(1-PB)==R(8,15)
assert PA-I==R(8,25) and PB-I==R(11,50) and 1-PU==R(7,25)
# Q2 tree: walk .5 late .2 ; cycle .5 late .4
L=R(1,2)*R(1,5)+R(1,2)*R(2,5); assert L==R(3,10)
assert R(1,2)*R(1,5)/L==R(1,3)
assert 2*L*(1-L)==R(21,50)
# Q3 bag 5 red 3 blue
diff=2*R(5,8)*R(3,7); assert diff==R(15,28)
none=R(5,8)*R(4,7)*R(3,6); assert none==R(5,28); assert 1-none==R(23,28)
one=3*R(3,8)*R(5,7)*R(4,6); assert one==R(15,28); assert one/(1-none)==R(15,23)
# Q4: P(A)=.5 P(AuB)=.7 P(A|B)=.6
b=symbols('b'); s=solve(Eq(R(7,10),R(1,2)+b-R(3,5)*b),b); assert s==[R(1,2)]
PB=s[0]; I=R(3,5)*PB; assert I==R(3,10)
assert (PB-I)/(1-R(1,2))==R(2,5)
assert I!=0
# Q5: x^2-1.8x+.56=0
x=symbols('x'); assert solve(x**2-R(9,5)*x+R(14,25),x)==[R(2,5),R(7,5)]
assert expand if False else True
from sympy import expand
assert expand(1*(x)*(x+R(1,5)) - 0)  # placeholder
PAx,PBx=x,x+R(1,5)
assert expand(PAx+PBx-PAx*PBx-R(19,25)-(-(x**2)+R(9,5)*x+R(1,5)-R(19,25)))==0
assert 1-R(2,5)==R(3,5)
# Q6
n=symbols('n'); assert solve(Eq(n*(n-1)/((n+6)*(n+5)),R(3,8)),n)==[-R(9,5),10] or sorted(solve(Eq(n*(n-1)/((n+6)*(n+5)),R(3,8)),n))==[-R(9,5),10]
assert R(10*9,16*15)==R(3,8)
p=R(3,8); v=binomial(5,3)*p**3*(1-p)**2; print(float(v)); assert round(float(v),3)==0.206
print("ok")
