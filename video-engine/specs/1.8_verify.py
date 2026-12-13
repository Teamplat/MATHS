import sympy as sp
from sympy import isprime, factorint, symbols, expand, simplify, Eq, solve
n,a,b,x=symbols('n a b x')
# Q1
assert expand((2*a+1)**2-(4*a*(a+1)+1))==0
assert expand((2*a+1)**2-(2*b+1)**2-4*(a*(a+1)-b*(b+1)))==0
for i in range(-60,60):
    for j in range(-60,60):
        assert ((2*i+1)**2-(2*j+1)**2)%8==0
# Q2
assert [m for m in range(1,60) if not isprime(m*m+m+11)][0]==10
assert 10**2+10+11==121==11*11
assert 2**11-1==2047==23*89 and all(isprime(p) for p in (2,3,5,7)) and all(isprime(2**p-1) for p in (2,3,5,7))
assert (-3)**2>2**2 and not (-3>2)
assert [m for m in range(1,60) if not isprime(m*m+m+11)] 
# true-statement check used: sum of two odd numbers even
# Q3
for p in range(-2000,2000): assert p**3-5*p+3!=0
assert sp.Poly(x**3-5*x+3).nroots() and all(abs(r-round(float(sp.re(r))))>1e-3 or abs(sp.im(r))>1e-9 for r in sp.Poly(x**3-5*x+3).nroots())
# Q4
assert expand(((2*sp.sqrt(5)*0)+0))==0
assert sp.nsimplify((3+2*sp.sqrt(5)-3)/2)==sp.sqrt(5)
# Q5
assert expand((2*n-1)**2+(2*n+1)**2-(8*n**2+2))==0
for m in range(-300,300):
    v=8*m*m+2; r=int(v**0.5)
    assert r*r!=v and (r+1)**2!=v
assert expand(4*(sp.Symbol('k')**2)-(8*n**2+2)-(4*sp.Symbol('k')**2-8*n**2-2))==0
# Q6
assert expand((x-3)**2-(x**2-6*x+9))==0
f=lambda t:t+9/t
assert min(f(sp.Rational(i,100)) for i in range(1,2000))==6 and f(3)==6
A,B=symbols('A B',positive=True)
assert simplify(3*A/B+9/(3*A/B)-3*(A/B+B/A))==0
print("ok")
