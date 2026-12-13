import sympy as sp, numpy as np
from sympy import pi, sqrt, sin, cos, asin, Rational as R, symbols, solve, simplify, diff
x,t,y,a,b,c,d = symbols('x t y a b c d')
# Q1: max 9 min -1 period 2pi/3
A=(9-(-1))/2; C=(9+(-1))/2; B=2*pi/(2*pi/3)
assert (A,C,B)==(5,4,3)
f=5*sin(3*x)+4
assert simplify(f.subs(x,pi/18))==R(13,2)
assert f.subs(x,pi/6)==9
# Q2: g=3cos(2(x-pi/6))+1, g=5/2 on [0,pi]
g=3*cos(2*(x-pi/6))+1
sols=[0,pi/3,pi]
for s in sols: assert simplify(g.subs(x,s)-R(5,2))==0
z=sp.solveset(sp.Eq(g,R(5,2)),x,sp.Interval(0,pi)); assert z==sp.FiniteSet(0,pi/3,pi), z
assert g.subs(x,pi/6)==4 and simplify(g.subs(x,pi/6+pi/2))==-2
# Q3: f=2asin(x-1)+pi/2
f=2*asin(x-1)+pi/2
assert f.subs(x,0)==-pi/2 and f.subs(x,2)==3*pi/2
xv=1+sqrt(2)/2; assert simplify(f.subs(x,xv)-pi)==0
inv=1+sin(x/2-pi/4)
assert simplify(f.subs(x,inv).rewrite(sin)-x)==0 or abs(float(f.subs(x,inv).subs(x,1.3))-1.3)<1e-9
for v in [-1.5,0,1,4.5]: assert abs(float(f.subs(x,inv.subs(x,v)))-v)<1e-9
assert (1+sin(-pi/4-pi/4)).evalf()==0 and abs(float((1+sin(3*pi/4-pi/4)))-2)<1e-12
# Q4: H=3 sin(pi/6 (t-1))+5
H=3*sin(pi/6*(t-1))+5
assert H.subs(t,4)==8 and H.subs(t,10)==2
assert H.subs(t,2)==R(13,2) and H.subs(t,6)==R(13,2)
tt=np.linspace(0,12,1200001); hv=3*np.sin(np.pi/6*(tt-1))+5-6.5
idx=np.where(np.diff(np.sign(hv))!=0)[0]; print(tt[idx])
Hp=diff(H,t).subs(t,2); assert simplify(Hp-pi*sqrt(3)/4)==0; print(float(Hp))
# Q5: h=22-20cos(pi t/20)
h=22-20*cos(pi*t/20)
assert h.subs(t,0)==2 and h.subs(t,20)==42
print(float(h.subs(t,15)), float(h.subs(t,15)) )
th=np.arccos(-0.65); t1=th*20/np.pi; t2=(2*np.pi-th)*20/np.pi; print(t1,t2,t2-t1)
assert abs(t1-14.50)<0.01 and abs(t2-t1-10.99)<0.01
tp=np.linspace(0,40,400001); assert max(abs(22-20*np.cos(np.pi*tp/20)-(20*np.sin(np.pi*tp/20-np.pi/2)+22)))<1e-9
assert simplify(diff(h,t)-pi*sin(pi*t/20))==0
assert h.subs(t,10)==22 and diff(h,t).subs(t,10)==pi
# Q6: g=4cos(x+pi/6)+q
q=symbols('q')
assert 10-4==6 and 5<6 and (9-4)==5   # q=10 smallest integer: min=q-4>5 -> q>9
g=4*cos(x+pi/6)+10
assert simplify(g.subs(x,0)-(10+2*sqrt(3)))==0
assert simplify(g.subs(x,5*pi/6))==6
cnt=0; xs=np.linspace(0,4*np.pi,4000001); gv=4*np.cos(xs+np.pi/6)+10-12
print(np.sum(np.diff(np.sign(gv))!=0))
z=sp.solveset(sp.Eq(g,12),x,sp.Interval(0,4*pi)); assert len(z)==4, z
print("all ok")
