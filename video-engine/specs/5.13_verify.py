import sympy as sp
x,t,C=sp.symbols('x t C'); y=sp.Function('y')
# Q1 separable
s=1/(1-x**3); assert sp.simplify(sp.diff(s,x)-3*x**2*s**2)==0 and s.subs(x,0)==1
# Q2 IF
s=2*x*sp.log(x)-sp.Rational(2,3)*x+1/x**2
assert sp.simplify(x*sp.diff(s,x)+2*s-6*x*sp.log(x))==0 and s.subs(x,1)==sp.Rational(1,3)
assert sp.simplify(sp.integrate(6*x**2*sp.log(x),x)-(2*x**3*sp.log(x)-sp.Rational(2,3)*x**3))==0
# Q3 homogeneous
s=sp.sqrt(2*x**2*(sp.log(x)+2)); assert sp.simplify(sp.diff(s,x)-(x**2+s**2)/(x*s)).subs(x,2).evalf()<1e-9
assert sp.simplify(s.subs(x,sp.E)-sp.E*sp.sqrt(6))==0 and s.subs(x,1)==2
# Q4 Euler
yv=1.0;xv=0.0
for i in range(4): yv+=0.25*2*xv*yv; xv+=0.25
print("Euler",yv,"exact",float(sp.E),"err",float(sp.E)-yv); assert abs(yv-1.93359375)<1e-9
# Q5 slope
s=x+1-sp.exp(x); assert sp.simplify(sp.diff(s,x)-(s-x))==0 and s.subs(x,0)==0
# Q6 tank
m=20*(1-sp.exp(-t/20)); assert sp.simplify(sp.diff(m,t)-(1-m/20))==0
print(sp.solve(sp.Eq(m,10),t),float(20*sp.log(2)), float(20*sp.log(20)))
assert abs(float(20*sp.log(2))-13.8629)<1e-3 and abs(float(20*sp.log(20))-59.9146)<1e-3
print("ok")
