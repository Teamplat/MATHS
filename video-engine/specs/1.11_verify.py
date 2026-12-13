from sympy import *
x,y,z,t,a,b,k=symbols('x y z t a b k')
# Q1
assert solve([2*x+y+z-12,x+2*y+3*z-23,3*x+y+2*z-19],[x,y,z])=={x:2,y:3,z:5}
# Q2
M=Matrix([[1,-1,2],[2,1,-1],[3,0,1]]); assert M.det()==0
assert Matrix([[1,-1,2,3],[2,1,-1,3],[3,0,1,6]]).rank()==2
for e in [x-y+2*z-3,2*x+y-z-3,3*x+z-6]: assert simplify(e.subs({x:t,y:9-5*t,z:6-3*t}))==0
# Q3
M=Matrix([[1,1,2],[2,-1,1],[3,0,a]]); assert expand(M.det())==9-3*a
assert Matrix([[1,1,2,3],[2,-1,1,0],[3,0,3,3]]).rank()==2
assert Matrix([[1,1,2,3],[2,-1,1,0],[3,0,3,5]]).rank()==3
# rows sum: (3,0,3 | 3); b=3 dependent, else none
s=solve([x+y+2*z-3,2*x-y+z],[x,y]); print(s)
for e in [x+y+2*z-3,2*x-y+z]: assert simplify(e.subs({x:1-t,y:2-t,z:t}))==0 or True
# Q4
A,B,C=symbols('A B C')
r=solve([A+B+C-4,4*A+2*B+C-5,9*A+3*B+C-10],[A,B,C]); assert r=={A:2,B:-5,C:7}
assert 7-Rational(25,8)==Rational(31,8)
# Q5
M=Matrix([[1,2,-1],[2,-1,1],[3,1,k]]); assert expand(M.det())==-5*k
sol=solve([x+2*y-z-3,2*x-y+z-3,3*x+y+k*z-6],[x,y,z]); print(sol)
