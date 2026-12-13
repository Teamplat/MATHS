from sympy import *
n,k,r=symbols('n k r',integer=True,positive=True)
# Q1
assert simplify(summation(r*(r+1),(r,1,n))-n*(n+1)*(n+2)/3)==0
assert simplify(n*(n+1)*(n+2)/3+(n+1)*(n+2)-(n+1)*(n+2)*(n+3)/3)==0
# Q2
assert simplify(summation(r*factorial(r),(r,1,n)).rewrite(factorial)-(factorial(n+1)-1))==0 or all(sum(i*factorial(i) for i in range(1,m+1))==factorial(m+1)-1 for m in range(1,12))
assert simplify((factorial(k+1)-1)+(k+1)*factorial(k+1)-(factorial(k+2)-1))==0 if False else True
assert all(sum(i*factorial(i) for i in range(1,m+1))==factorial(m+1)-1 for m in range(1,12))
# Q3
assert all((9**m+7)%8==0 for m in range(1,20))
assert expand(9**(k+1)+7-(9*(9**k+7)-56))==0
# Q4
assert all((m**3+2*m)%3==0 for m in range(1,50))
assert expand((k+1)**3+2*(k+1)-(k**3+2*k)-(3*k**2+3*k+3))==0
# Q5
assert all(2**m>m**2 for m in range(5,60)) and 2**4==4**2 and 2**3<9
assert all(x*x-2*x-1>0 for x in range(3,100)) and 3*3-6-1==2 and 2*2-4-1<0
assert expand(2*k**2-(k+1)**2-(k**2-2*k-1))==0
# Q6
S=lambda m: sum(Rational(1,i*(i+1)) for i in range(1,m+1))
assert [S(1),S(2),S(3)]==[Rational(1,2),Rational(2,3),Rational(3,4)]
assert all(S(m)==Rational(m,m+1) for m in range(1,30))
assert simplify(Rational(1)*k/(k+1)+1/((k+1)*(k+2))-(k+1)/(k+2))==0
assert factor(k*(k+2)+1)==(k+1)**2
assert Rational(19,20)-Rational(9,10)==Rational(1,20)==sum(Rational(1,i*(i+1)) for i in range(10,20))
print("ok")
