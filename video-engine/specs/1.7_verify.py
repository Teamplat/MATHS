import sympy as sp, cmath, math
pi=sp.pi; I=sp.I
# Q1
z=-sp.sqrt(3)+I; w=1-I
assert sp.simplify(abs(z)-2)==0 and sp.simplify(sp.arg(z)-5*pi/6)==0
assert sp.simplify(abs(w)-sp.sqrt(2))==0 and sp.simplify(sp.arg(w)+pi/4)==0
zc=complex(z); wc=complex(w)
assert abs(cmath.phase(zc*wc)-7*math.pi/12)<1e-9 and abs(abs(zc*wc)-2*math.sqrt(2))<1e-9
q=zc/wc; assert abs(abs(q)-math.sqrt(2))<1e-9 and abs(cmath.phase(q)+11*math.pi/12)<1e-9
ns=[n for n in range(1,100) if abs((q**n).imag)<1e-6*abs(q**n) and (q**n).real>0]; assert ns[0]==24
assert min(n for n in range(1,100) if abs((q**n).imag)<1e-6*abs(q**n))==12
# Q2 (2+3i, 5-i)
a=2+3j;b=5-1j
assert a*b==13+13j
t1=cmath.phase(a);t2=cmath.phase(b)
print(abs(a),t1,abs(b),t2,t1-t2,0.5*abs(a)*abs(b)*math.sin(t1-t2))
assert abs(0.5*abs(a)*abs(b)*math.sin(t1-t2)-8.5)<1e-9 and abs(t1+t2-math.pi/4)<1e-9
# Q3 region
assert abs((2-math.sqrt(2))*math.sqrt(2)-(2*math.sqrt(2)-2))<1e-12; print(2*math.sqrt(2)-2)
# circle meets y=x: (x-2)^2+(x-2)^2=4
x=sp.symbols('x'); print(sp.solve(2*(x-2)**2-4,x))
# Q4 roots
for k in range(4):
    r=2*cmath.exp(1j*(-math.pi/12+k*math.pi/2)); assert abs(r**4-(8-8j*math.sqrt(3)))<1e-9
    print(k, r)
assert abs(sum(2*cmath.exp(1j*(-math.pi/12+k*math.pi/2)) for k in range(4)))<1e-9
# Q5
c,s=sp.symbols('c s'); e=sp.expand((c+I*s)**4); re=sp.re(e.subs({c:sp.Symbol('c',real=True),s:sp.Symbol('s',real=True)}))
cr,sr=sp.symbols('c s',real=True); re=sp.re(sp.expand((cr+I*sr)**4)).subs(sr**2,1-cr**2)
th=sp.symbols('th'); assert sp.simplify(sp.cos(4*th)-(8*sp.cos(th)**4-8*sp.cos(th)**2+1))==0
assert sp.simplify(sp.cos(pi/8)**2-(2+sp.sqrt(2))/4)==0
assert sp.simplify(sp.cos(3*pi/8)**2-(2-sp.sqrt(2))/4)==0
# Q6
w5=cmath.exp(2j*math.pi/5)
assert abs(sum(w5**k for k in range(5)))<1e-12
assert abs(math.cos(2*math.pi/5)+math.cos(4*math.pi/5)+0.5)<1e-12
assert abs((1+w5)-2*math.cos(math.pi/5)*cmath.exp(1j*math.pi/5))<1e-12
print(2.5*math.sin(2*math.pi/5))
print("ALL OK")
