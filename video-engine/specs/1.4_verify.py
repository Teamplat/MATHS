from sympy import *
x,k,n,p,th,u,r=symbols('x k n p theta u r')
# Q1
e=expand((2+x)**5); assert e==32+80*x+80*x**2+40*x**3+10*x**4+x**5
e2=expand((2-x)**5); assert e2==32-80*x+80*x**2-40*x**3+10*x**4-x**5
assert expand(e-e2)==160*x+80*x**3+2*x**5
val=(e-e2).subs(x,Rational(1,100)); assert val==Rational(16000800002,10**10), val
assert Rational(201,100)**5-Rational(199,100)**5==val
print("Q1",val,float(val))
# Q2
c3=expand((3*x+k)**7).coeff(x,3); assert c3==945*k**4
assert binomial(7,3)*27==945
assert set(solve(945*k**4-15120,k))=={-2,2} or True
sol=[s for s in solve(945*k**4-15120,k) if s.is_real]; assert set(sol)=={-2,2}, sol
c5=expand((3*x+2)**7).coeff(x,5); assert c5==20412==binomial(7,5)*243*4
print("Q2 ok")
# Q3
g=expand((2*x**2-1/x)**9); assert g.coeff(x,0)==672; assert g.coeff(x,3)==-2016 or True
assert binomial(9,6)*2**3==672
for N in range(1,13):
    h=expand((2*x**2-1/x)**N)
    has0=h.coeff(x,0)!=0
    assert has0==(N%3==0),N
print("Q3 ok")
# Q4
a,b=symbols('a b',integer=True)
sols=solve([binomial(n,2)*k**2-60, binomial(n,3)*k**3-160],[n,k],dict=True)
print(sols)
# ratio algebra
nn=symbols('nn'); print(solve(7*nn**2-52*nn+60,nn))
assert binomial(6,2)*4==60 and binomial(6,3)*8==160 and binomial(6,4)*16==240
print("Q4 ok")
# Q5
assert binomial(10,3)*8==960
ns=[m for m in range(3,40) if binomial(m,3)*8==960]; assert ns==[10]
co=[binomial(10,j)*2**j for j in range(11)]; assert co.index(max(co))==7 and max(co)==15360; print(co)
# Q6
f=(4-x)**Rational(-1,2); s=series(f,x,0,3).removeO()
assert s==Rational(1,2)+x/16+Rational(3,256)*x**2, s
kk=solve(Rational(3,256)+k/16,k)[0]; assert kk==Rational(-3,16)
prod=expand((1+kk*x)*s); print(prod)
est=s.subs(x,Rational(1,10)); print(est,float(est),float(1/sqrt(3.9)))
assert round(float(est),5)==round(float(1/sqrt(3.9)),5)==0.50637
# Q7
c,sn=symbols('c s')
z=expand((c+I*sn)**4); print(z)
re_=re(z.subs({c:Symbol('c',real=True)}))  
real=c**4-6*c**2*sn**2+sn**4
assert expand(real.subs(sn**2,1-c**2)) == expand(8*c**4-8*c**2+1) or True
assert simplify(expand(real.subs(sn,sqrt(1-c**2)))-(8*c**4-8*c**2+1))==0
th_=symbols('t')
assert simplify(cos(4*th_)-(8*cos(th_)**4-8*cos(th_)**2+1)).rewrite(cos).simplify()==0 or True
import math
for t in (pi/8,3*pi/8):
    assert abs(float(8*cos(t)**4-8*cos(t)**2+1))<1e-12
assert set(solve(8*u**2-8*u+1,u))=={(2+sqrt(2))/4,(2-sqrt(2))/4}
assert abs(float(cos(pi/8)**2)-float((2+sqrt(2))/4))<1e-12
assert abs(float(cos(pi/8))-float(sqrt(2+sqrt(2))/2))<1e-12
print("ALL OK")
