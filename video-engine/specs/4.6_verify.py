from scipy.stats import binom as B
from scipy.optimize import brentq
import sympy as sp
r=lambda x:round(float(x),4)
# Q1 n=12 p=0.85
n,p=12,0.85
print("Q1", r(B.pmf(10,n,p)), r(1-B.cdf(9,n,p)), n*p, r(n*p*(1-p)), r(B.pmf(12,n,p)))
# Q2 no calc
q=sp.symbols('q'); sol=sp.solve(sp.Eq(q**3,8*(1-q)**3),q); print("Q2",sol)
assert sol==[sp.Rational(2,3)] or [s for s in sol if s.is_real]==[sp.Rational(2,3)]
P=sp.Rational(2,3); assert 3*P**2*(1-P)==sp.Rational(4,9); assert 3*P*(1-P)==sp.Rational(2,3)
assert 9*sp.Rational(2,3)==6
# Q3 mean 12 var 7.2
n=12/0.4; print("Q3",n, 0.4*0.6*30, 1-B.cdf(12,30,0.4), r(B.pmf(12,30,0.4)), 9*7.2)
assert abs(30*0.4*0.6-7.2)<1e-9
import numpy as np
print("mode", np.argmax(B.pmf(range(31),30,0.4)))
# Q4 smallest n 1-0.8^n>0.99 ; and cond
n4=min(n for n in range(1,100) if 1-0.8**n>0.99); print("Q4",n4, 1-0.8**21, 1-0.8**22)
print(r(B.cdf(3,25,0.2)), r(B.pmf(5,25,0.2)), r(1-B.cdf(4,25,0.2)))
cond=(B.cdf(7,25,0.2)-B.cdf(4,25,0.2))/(1-B.cdf(4,25,0.2)); print("cond",r(cond))
# Q5: n=8, P(X=6)=0.2
f=lambda p:28*p**6*(1-p)**2-0.2
r1=brentq(f,0.3,0.75);r2=brentq(f,0.75,0.99);print("Q5",r1,r2)
print(r(B.pmf(8,8,r2)), r(1-B.cdf(5,8,r2)), r(B.pmf(6,8,r1)), np.argmax(B.pmf(range(9),8,r2)))
# Q6
from scipy.stats import binom
d=1-0.9**6  # prob at least one defective? design below
print("d",d)
r=1-B.cdf(1,6,0.1)
assert round(r,3)==0.114 and round(B.pmf(3,20,r),3)==0.216 and round(1-B.cdf(2,20,r),3)==0.405
assert min(n for n in range(1,99) if 1-(1-r)**n>0.95)==25
assert round(B.pmf(10,12,.85),3)==0.292 and round(1-B.cdf(9,12,.85),3)==0.736
assert round(B.cdf(7,25,.2)-B.cdf(4,25,.2),4)>0
print("ALL OK")
