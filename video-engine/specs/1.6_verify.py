from sympy import *
I_=I
z=(11+2*I)/(2-I); assert simplify(z-(4+3*I))==0
assert expand((4+3*I)**2)==7+24*I
p,q=symbols('p q'); assert solve([24+3*p,7+4*p+q],[p,q])=={p:-8,q:25}
assert expand((4+3*I)**2-8*(4+3*I)+25)==0
x,y=symbols('x y',real=True); zz=x+I*y
e=expand(2*zz+I*conjugate(zz)-(4-I)); assert solve([re(e),im(e)],[x,y])=={x:3,y:-2}
assert expand((3-2*I)**2)==5-12*I
assert expand((1+I)**2)==2*I
assert expand((3+I)**2-4*(2+I))==2*I
for r in (2+I,1): assert expand(r**2-(3+I)*r+2+I)==0
# Q4
z_=symbols('z'); P=expand((z_-1)*(z_**2-4*z_+13)); assert P==z_**3-5*z_**2+17*z_-13
assert expand(P.subs(z_,2-3*I))==0 and expand(P.subs(z_,2+3*I))==0
# Q5
a=symbols("a",real=True); w=expand((a+2*I)*(1+I))/2
assert simplify(re(w)-(a-2)/2)==0 and simplify(im(w)-(a+2)/2)==0
assert solve(re(w),a)==[2] and solve(im(w),a)==[-2]
assert solve(Eq(re(w)**2+im(w)**2,10),a) in ([-4,4],[4,-4])
assert simplify(((4+2*I)/(1-I)) - (1+3*I))==0
print(N(atan(3),5))
# Q6
a,b=symbols('a b',real=True)
Pz=z_**3+a*z_**2+b*z_+10; e=expand(Pz.subs(z_,1+3*I)); 
assert solve([re(e),im(e)],[a,b])=={a:-1,b:8}
print(e, roots(Poly(z_**3-z_**2+8*z_+10)), N(sqrt(10),4), N(atan(3),4))
assert expand((z_+1)*(z_**2-2*z_+10))==z_**3-z_**2+8*z_+10
print("ok")
