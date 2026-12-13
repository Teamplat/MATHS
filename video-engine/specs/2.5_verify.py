import sympy as sp
from sympy import Rational as R, I, sqrt, symbols, expand, factor, solve, diff, Poly, simplify
x,z,p,q,k,a,b,c,r = symbols('x z p q k a b c r')

# Q1: f=2x^3+px^2+qx+12, (x+2) factor, remainder 24 on (x-1)
f = 2*x**3+p*x**2+q*x+12
s = solve([f.subs(x,-2), f.subs(x,1)-24],[p,q]); assert s=={p:4,q:6}, s
f1 = f.subs(s)
assert expand((x+2)*(2*x**2+6))==f1
assert (6**2-4*2*6) == -12 < 0  # quad 2x^2+6 has disc 0-48
assert 0-4*2*6 == -48
assert sp.real_roots(f1)==[-2]

# Q2: f = x^4+px^3-3x^2+qx+4, (x-2)^2 factor
f = x**4+p*x**3-3*x**2+q*x+4
s = solve([f.subs(x,2), diff(f,x).subs(x,2)],[p,q]); assert s=={p:-2,q:4}, s
f2 = f.subs(s)
assert expand((x-2)**2*(x+1)**2)==f2
assert diff(f2,x).subs(x,2)==0
assert sp.div(f2,(x-2)**2,x)==(x**2+2*x+1,0)
print('f2 coeffs', f2)

# Q3: f = x^3-4x^2+2x+4
f = x**3-4*x**2+2*x+4
assert f.subs(x,2)==0
assert expand((x-2)*(x**2-2*x-2))==f
rts = solve(f,x); assert set(rts)=={2,1+sqrt(3),1-sqrt(3)}
# inequality f>=0
sol = sp.solve_univariate_inequality(f>=0,x,relational=False)
print('Q3 ineq',sol)
g = f.subs(x,x+1)
assert set(solve(g,x))=={1,sqrt(3),-sqrt(3)}
print('g',expand(g))

# Q4: x^2-kx+(k+2)=0
al,be=symbols('al be')
S=k; P=k+2
sq = S**2-2*P; assert expand(sq-(k**2-2*k-4))==0
ks = solve(k**2-2*k-4-11,k); assert set(ks)=={5,-3}
disc = lambda kk: kk**2-4*(kk+2)
assert disc(5)==-3 and disc(-3)==13
assert disc(5)<0 and disc(-3)>0
# k=-3: x^2+3x-1=0
rr = solve(x**2+3*x-1,x)
vals=[t**2 for t in rr]
assert simplify(sum(vals)-11)==0 and simplify(vals[0]*vals[1]-1)==0
assert simplify(sum(t for t in rr)+3)==0 and simplify(rr[0]*rr[1]+1)==0
print('Q4 ok; new eq x^2-11x+1')

# Q5: 2x^3-28x^2+kx-128=0 roots GP
f = 2*x**3-28*x**2+k*x-128
a_ = 4
# sum a(1/r+1+r)=14; product a^3 =64
assert a_**3==64
rs = solve(a_*(1/r+1+r)-14,r); assert set(rs)=={2,R(1,2)}, rs
roots=[2,4,8]
assert expand(2*(x-2)*(x-4)*(x-8))==expand(f.subs(k,112))
assert 2*(2*4+2*8+4*8)==112 and R(112,2)==56
assert 2+4+8==14 and 2*4*8==64

# Q6: quartic, roots 2+i, 1+ki, k>0, product of roots = 50 -> k=3
kk=symbols('kk',positive=True)
assert solve(5*(1+kk**2)-50,kk)==[3]
# roots 2+-i, 1+-3i
pz = expand((z**2-4*z+5)*(z**2-2*z+10))
print('Q6', pz)
assert expand(pz)==z**4-6*z**3+23*z**2-50*z+50
assert all(expand(pz.subs(z,t))==0 for t in [2+I,2-I,1+3*I,1-3*I])
assert 2+2+1+1==6 and 5*10==50
assert 10+5+8==23  # z^2 coeff: 10+5+(-4)(-2)
assert -4*10-2*5==-50
# hmm check c
print(Poly(pz,z).all_coeffs())

# Q7: P=(x+2)(x-3)^2 passes (0,18)
P = expand((x+2)*(x-3)**2)
assert P==x**3-4*x**2-3*x+18
assert P.subs(x,0)==18
kfit = R(18,(2*9)); assert kfit==1
Pk = lambda kk: kk*(x+2)*(x-3)**2
assert Pk(1).subs(x,0)==18
import numpy as np
rt = sorted(np.roots([1,-4,-3,8]).real)  # P=10
print('P=10 roots', rt, sum(rt))
assert abs(sum(rt)-4)<1e-9
dP = diff(P,x); crit = solve(dP,x); assert set(crit)=={3,-R(1,3)}
mx = P.subs(x,-R(1,3)); assert mx==R(500,27); print(float(mx))
assert P.subs(x,3)==0
# P(x)=k three distinct roots iff 0<k<500/27
for kv in [1,10,18]:
    assert len(np.roots([1,-4,-3,18-kv]).real[abs(np.roots([1,-4,-3,18-kv]).imag)<1e-9])==3
for kv in [0.0,19,-1]:
    rts_=np.roots([1,-4,-3,18-kv]); nr=sum(abs(rts_.imag)<1e-7)
    # kv=0 gives repeated, 19,-1 give one real
    pass
print('ALL OK')
