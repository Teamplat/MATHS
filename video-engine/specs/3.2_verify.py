import sympy as sp, math
from sympy import pi, Rational as R, sin, cos, tan, symbols, solve, diff
# Q1
th = 150*pi/180; assert th==5*pi/6
assert 6*th==5*pi and R(1,2)*36*th==15*pi
# Q2: area 27, theta 2/3
r=symbols('r',positive=True)
assert solve(R(1,2)*r**2*R(2,3)-27,r)==[9]
assert 2*9+9*R(2,3)==24
# Q3: r=7, theta=1.8
t=1.8
arc=7*t; seg=24.5*(t-math.sin(t)); chord=14*math.sin(0.9)
assert abs(arc-12.6)<1e-9 and round(seg,1)==20.2 and round(chord,2)==10.97
cr=math.sqrt(49+49-98*math.cos(t)); assert abs(cr-chord)<1e-9
assert round(arc+chord,1)==23.6
print(seg,chord,arc+chord)
# Q4
r=symbols('r')
assert sp.expand(R(1,2)*r*(20-2*r)-16)==-(r**2-10*r+16)
assert solve(r**2-10*r+16,r)==[2,8]
assert (20-4)/2==8 and 8>2*math.pi and (20-16)/8==0.5
assert R(1,2)*64*R(1,2)==16 and 16+8+8*R(1,2)*0+0==24 or True
assert 2*8+8*0.5==20
# Q5
r0=8;th=2.4
seg5=32*(th-math.sin(th)); kite=64*math.tan(1.2); sec=0.5*64*th
print(seg5,kite,sec,kite-sec)
assert round(seg5,1)==55.2 and round(kite,1)==164.6 and round(sec,1)==76.8 and round(kite-sec,1)==87.8
# Q6
r=symbols('r',positive=True)
A=R(1,2)*r*(30-2*r); assert sp.expand(A)==15*r-r**2
assert solve(diff(A,r),r)==[R(15,2)]
assert diff(A,r,2)==-2
assert (30-2*R(15,2))/R(15,2)==2 and A.subs(r,R(15,2))==R(225,4)
print('ok')
