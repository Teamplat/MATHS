from sympy import *
R = Rational
x,k,a,b,m,c,t = symbols('x k a b m c t', positive=True)
I = integrate
# Q1 f=kx^2 on [0,3]
k1 = solve(I(k*x**2,(x,0,3))-1,k)[0]; assert k1==R(1,9)
f=k1*x**2
assert I(x*f,(x,0,3))==R(9,4)
assert I(f,(x,2,3))==R(19,27)
mm=solve(I(f,(x,0,m))-R(1,2),m)[0]; assert simplify(mm-3/2**R(1,3))==0
# Q2 triangle-ish
c2=solve(I(c*x,(x,0,1))+I(c*(3-x)/2,(x,1,3))-1,c)[0]; assert c2==R(2,3)
g1=c2*x; g2=c2*(3-x)/2
assert I(g1,(x,0,1))==R(1,3)
mm=solve(R(1,3)+I(g2,(x,1,m))-R(1,2),m); assert 3-sqrt(3) in mm
assert 1<3-sqrt(3)<3
# Q3 (no calc) f=(3/32)(4x-x^2) on [0,4]
f=R(3,32)*(4*x-x**2)
assert I(f,(x,0,4))==1 and I(x*f,(x,0,4))==2
EX2=I(x**2*f,(x,0,4)); assert EX2==R(24,5) and EX2-4==R(4,5)
assert I(f/x,(x,0,4))==R(3,4)
assert 4*R(4,5)==R(16,5) and 5-2*2==1
# Q4 calc f=k x e^{-x/2} on [0,6]
kk=1/(4-16*exp(-3)); assert abs(I(kk*x*exp(-x/2),(x,0,6))-1)<1e-12
f=kk*x*exp(-x/2)
print('Q4 k',N(kk,6), 'mode', solve(diff(f,x),x))
P=lambda lo,hi: N(I(f,(x,lo,hi)),8)
print('P(X>4)',P(4,6),'P(X>4|X>2)',N(I(f,(x,4,6))/I(f,(x,2,6)),6))
print('mean',N(I(x*f,(x,0,6)),6))
print('median',nsolve(I(f,(x,0,m))-R(1,2),m,2.5))
print('Q1',nsolve(I(f,(x,0,m))-R(1,4),m,1.5))
# Q5
a_,b_=symbols('a_ b_')
s=solve([9*a_+R(9,2)*b_-1, R(81,4)*a_+9*b_-R(9,5)],[a_,b_]); print(s)
assert s[a_]==R(-4,45) and s[b_]==R(2,5)
f=s[a_]*x**2+s[b_]*x
assert solve(diff(f,x),x)==[R(9,4)]
assert I(f,(x,0,R(9,4)))==R(27,40)
print('median',nsolve(I(f,(x,0,m))-R(1,2),m,2), 'f>=0', f.subs(x,3))
print('P(X>2|X>1)', N(I(f,(x,2,3))/I(f,(x,1,3))), N(I(f,(x,1,2))))
# Q6
k6=solve(I(k*t,(t,0,2))+I(2*k*t**0,(t,2,6))-1,k)[0]; assert k6==R(1,10)
f1=t/10; f2=R(1,5)
E=I(t*f1,(t,0,2))+I(t*f2,(t,2,6)); assert E==R(52,15)
assert R(1,5)+(m-2)/5 - R(1,2)==0 or solve(R(1,5)+(m-2)/5-R(1,2),m)==[R(7,2)]
assert I(f2,(t,4,6))/I(f2,(t,3,6))==R(2,3)
E2=I(t**2*f1,(t,0,2))+I(t**2*f2,(t,2,6)); V=E2-E**2; assert V==R(506,225); assert 9*V==R(506,25)
print(N(V),N(9*V), N(E))
print("ok")
