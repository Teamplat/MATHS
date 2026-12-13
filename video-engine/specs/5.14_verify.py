import sympy as sp
x,t=sp.symbols('x t')
def ser(f,n): return sp.series(f,x,0,n).removeO()
# Q1 e^{2x}cos x
f=sp.exp(2*x)*sp.cos(x)
d=[sp.diff(f,x,k).subs(x,0) for k in range(4)]; print("Q1",d)
assert d==[1,2,3,2]
assert sp.expand(ser(f,4)-(1+2*x+sp.Rational(3,2)*x**2+sp.Rational(1,3)*x**3))==0
v=1+0.2+0.03+0.008/3; print(v,float(f.subs(x,0.1)))   # 1.2327 etc at x=0.1
v=1+0.2+1.5*0.01+0.001/3; print("Q1 est",v,float(f.subs(x,0.1)))
# Q2 sin2x/(1+x)
g=sp.sin(2*x)/(1+x); print("Q2",ser(g,4))
assert sp.expand(ser(g,4)-(2*x-2*x**2+sp.Rational(2,3)*x**3))==0
assert sp.expand(ser(sp.sin(2*x),4)-(2*x-sp.Rational(4,3)*x**3))==0
# Q3 limit
a=sp.symbols('a'); e=sp.series(sp.sin(x)-a*x*sp.cos(x),x,0,5).removeO(); print("Q3",sp.expand(e))
assert sp.limit((sp.sin(x)-x*sp.cos(x))/x**3,x,0)==sp.Rational(1,3)
assert sp.expand(e).coeff(x,1)==1-a and sp.expand(e).coeff(x,3)==a/2-sp.Rational(1,6)
# Q4 ODE
y=1;y1=0+1;y2=1+2*y*y1;y3=2*y1**2+2*y*y2; print("Q4",y,y1,y2,y3)
assert (y1,y2,y3)==(1,3,8)
est=1+0.1+1.5*0.01+4/3*0.001; print(est)
# numeric check ODE
from scipy.integrate import solve_ivp
s=solve_ivp(lambda xx,yy:xx+yy**2,[0,0.1],[1],rtol=1e-12,atol=1e-12); print("exact",s.y[0,-1])
# Q5 integral
h=sp.series(sp.log(1+x**2),x,0,8).removeO(); print(h)
assert sp.expand(h-(x**2-x**4/2+x**6/3))==0
I=sp.integrate(h,(x,0,sp.Rational(1,2))); print(I,float(I))
ex=sp.Integral(sp.log(1+x**2),(x,0,sp.Rational(1,2))).evalf(10); print(ex)
assert I==sp.Rational(1,24)-sp.Rational(1,320)+sp.Rational(1,2688)
nxt=sp.Rational(1,2)**9/36  # next term -x^8/4 integrates to -x^9/36
print("next",float(nxt), float(ex-I))
# Q6
F=sp.exp(-x)*sp.cos(x)
assert sp.simplify(sp.diff(F,x,2)+2*sp.diff(F,x)+2*F)==0
dd=[sp.diff(F,x,k).subs(x,0) for k in range(5)]; print("Q6",dd)
assert dd==[1,-1,0,2,-4]
assert sp.expand(ser(F,5)-(1-x+x**3/3-x**4/6))==0
assert sp.limit((F-1+x)/x**3,x,0)==sp.Rational(1,3)
print("ok")
# Q5 extra: terms
tk=lambda k: sp.Rational(1,2)**(2*k+1)/(k*(2*k+1))
print([float(tk(k)) for k in range(1,9)])
assert tk(7)<1e-6<tk(6)
print(float(I))
