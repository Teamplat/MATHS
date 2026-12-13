from sympy import *
# Q1 sphere r=6e3 km
r=6*10**3; V=Rational(4,3)*pi*r**3
assert simplify(V-Rational(288,100)*pi*10**11)==0   # 2.88 pi x10^11
assert abs(float(V)-9.0478e11)<1e8
# surface area 4 pi r^2 = 144e6 pi = 1.44 pi x 10^8
assert 4*r**2==144*10**6
# Q2 triangle CA=6 CB=8 area 12 sqrt3
C=symbols('C'); assert sin(pi/3)*Rational(1,2)*48==12*sqrt(3)
AB2=36+64-2*6*8*cos(pi/3); assert AB2==52
assert 2*pi+2+sqrt(52)==2*pi+2+2*sqrt(13)
assert 12*sqrt(3)-Rational(1,2)*36*pi/3==12*sqrt(3)-6*pi
# Q3 pyramid base 8, h 10
import math
ac=8*math.sqrt(2); ang=math.degrees(math.atan(10/(ac/2))); ang2=math.degrees(math.atan(10/4))
vol=64*10/3
print("Q3",ac,ang,ang2,vol, math.sqrt(100+32))
assert abs(ang-60.5)<0.1 and abs(ang2-68.2)<0.1 and abs(vol-213.3)<0.05
# Q4
import numpy as np
A=np.array([2,-1,5]);B=np.array([-2,3,1]);Vv=np.array([3,4,3]);M=(A+B)/2
assert list(M)==[0,1,3]
rad=np.linalg.norm(A-M); assert abs(rad-2*math.sqrt(3))<1e-9
assert np.dot(Vv-M,B-A)==0
h=np.linalg.norm(Vv-M); assert abs(h-3*math.sqrt(2))<1e-9
vol=math.pi*rad**2*h/3; print("Q4 vol",vol)
l=np.linalg.norm(Vv-A); assert abs(l-math.sqrt(30))<1e-9 and abs(np.linalg.norm(Vv-B)-l)<1e-9
csa=math.pi*rad*l; print("csa",csa, "total",csa+math.pi*rad**2)
cosang=np.dot(A-Vv,B-Vv)/l**2; assert abs(cosang-0.2)<1e-12
print("angle",math.degrees(math.acos(0.2)))
# Q5 tank
th=symbols('th'); r=2; L=6
Vt=L*Rational(1,2)*r**2*(th-sin(th))
assert simplify(Vt-12*(th-sin(th)))==0
V1=Vt.subs(th,2*pi/3); print("V1",N(V1), N(r-r*cos(pi/3)))
d=diff(Vt,th).subs(th,2*pi/3); assert simplify(d)==18
print("dtheta/dt",Rational(9,100)/18)
Vh=Vt.subs(th,pi); t=(Vh-V1)/Rational(9,100); print("V half",N(Vh),"t",N(t))
assert abs(N(t)-255.1)<0.1
print("seg area",N(V1/6))
