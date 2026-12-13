import sympy as sp
x=sp.symbols('x'); 
# Q1
f=1/(1-x)
for n in range(1,7): assert sp.simplify(sp.diff(f,x,n)-sp.factorial(n)/(1-x)**(n+1))==0
assert sp.diff(f,x)==1/(1-x)**2
# Q2
g=sp.sin(2*x)
for n in range(1,8): assert sp.simplify(sp.diff(g,x,n)-2**n*sp.sin(2*x+n*sp.pi/2))==0
# Q3
h=sp.log(1+x)
for n in range(1,8): assert sp.simplify(sp.diff(h,x,n)-(-1)**(n-1)*sp.factorial(n-1)/(1+x)**n)==0
assert sp.diff(h,x,6).subs(x,0)==-120
# Q4
t=sp.symbols('t',positive=True)
for n in range(0,6):
    assert sp.integrate(t**n*sp.exp(-t),(t,0,sp.oo))==sp.factorial(n)
assert sp.integrate(t**3*sp.exp(-t),(t,0,sp.oo))==6
# Q5
G=x*sp.exp(2*x)
assert sp.simplify(sp.diff(G,x)-(1+2*x)*sp.exp(2*x))==0
assert sp.simplify(sp.diff(G,x,2)-(4+4*x)*sp.exp(2*x))==0
for n in range(1,8): assert sp.simplify(sp.diff(G,x,n)-2**(n-1)*(2*x+n)*sp.exp(2*x))==0
assert sp.solve(sp.diff(G,x,5),x)==[sp.Rational(-5,2)]
assert sp.simplify(sp.diff(G,x,4).subs(x,sp.Rational(-5,2))+8*sp.exp(-5))==0
k=sp.symbols('k',positive=True)
assert sp.simplify(sp.diff(2**(k-1)*(2*x+k)*sp.exp(2*x),x)-2**k*(2*x+k+1)*sp.exp(2*x))==0
print("all verified")
