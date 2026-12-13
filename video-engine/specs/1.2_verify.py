from sympy import *
from math import ceil,log
import math
from math import log as _l
# Q1
a=12000*(1+0.036/12)**60; print("Q1a",a)
n=ceil(log(15000/12000)/log(1+0.036/12)); print("Q1b months",log(15000/12000)/log(1+0.036/12),n)
r=400*((15000/12000)**(1/24)-1); print("Q1c r",r)
# Q2
V=lambda t:32000*0.88**t
print("Q2a r from 21000 after 3y:", (1-(21000/32000)**(1/3))*100)
r=(1-(21000/32000)**(1/3)); print(V(4)); 
q=32000*(21000/32000)**(1/3)
print("annual factor",(21000/32000)**(1/3))
f=(21000/32000)**(1/3)
t=log(5000/32000)/log(f); print("Q2 t",t,"value after 4",32000*f**4)
# Q3
k=math.log(200/150)/3; print("Q3 k",k, "half-life",math.log(2)/k, "t for 40",math.log(200/40)/k, "after 8h",200*math.exp(-8*k))
# Q4
print("Q4",20000*1.042**8,25000*1.025**8, math.log(1.25)/math.log(1.042/1.025))
for n in (13,14): print(n,20000*1.042**n,25000*1.025**n)
# Q5
u=5000;r=0.92
print("Q5 S10",u*(1-r**10)/(1-r),"Sinf",u/(1-r),"90%",0.9*u/(1-r), math.log(0.1)/math.log(r))
for n in (27,28): print(n,u*(1-r**n)/(1-r))
# Q6
P=20000;i=0.005
pm=P*i/(1-(1+i)**-60); print("Q6 pm 5y",pm)
b=lambda n,pay:P*1.005**n-pay*(1.005**n-1)/0.005
print("bal after 12 pay 400",b(12,400)); 
nn=math.log(400/(400-P*i))/math.log(1.005); print("n for 400",nn, "total",400*nn)
print("pm 450", 450, "n",math.log(450/(450-100))/math.log(1.005))
print("bal24,pay400",b(24,400))
# asserts
x=symbols('x')
assert simplify(20000*x**symbols('n')-400*(x**symbols('n')-1)/(x-1)).subs(x,Rational(201,200)) .equals(80000-60000*Rational(201,200)**symbols('n'))
assert abs(80000-60000*1.005**12-16299.33)<0.01
assert round(math.log(4/3)/math.log(1.005),2)==57.68
assert abs(b(58,400))<400 and b(57,400)>0 and b(58,400)<0
assert abs(b(60,386.656)) <0.5
assert V(1)==28160.0
assert round(400*(1.25**(1/24)-1),2)==3.74
assert 32000*f**13>5000>32000*f**14
print("all asserts ok", b(57,400),b(58,400), 80000-60000*1.005**58)
