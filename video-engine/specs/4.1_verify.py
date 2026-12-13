import numpy as np, sympy as sp
def pq(d):
    d=sorted(d);n=len(d);h=n//2
    med=np.median(d);lo=d[:h];up=d[h+(n%2):]
    return med,np.median(lo),np.median(up)
# Q1
d=[3,5,6,6,8,9,11,12,13,14,15,29]
m,q1,q3=pq(d);assert (m,q1,q3)==(10,6,13.5);assert q3-q1==7.5
assert q3+1.5*(q3-q1)==24.75 and 29>24.75 and q1-1.5*7.5<0 and max(d)-min(d)==26
# Q2
xs=np.arange(1,7);f=np.array([2,5,9,8,4,2]);assert f.sum()==30
data=np.repeat(xs,f);print('Q2 mean',data.mean(),'sd',data.std())
assert abs(data.mean()-103/30)<1e-12
m,q1,q3=pq(list(data));assert (m,q1,q3)==(3,3,4)
y=2*data+1;print('y',y.mean(),y.std(),2*data.std())
# Q3
p,q=sp.symbols('p q');s=sp.solve([2+p+6+q+1-20,(2+2*p+18+4*q+5)-sp.Rational(305,100)*20],[p,q]);assert s=={p:4,q:7},s
d=np.repeat([1,2,3,4,5],[2,4,6,7,1]);assert len(d)==20 and d.mean()==3.05 and np.median(d)==3
assert (d>3.05).sum()==8
# Q4
f=np.array([6,14,22,12,6]);mid=np.array([5,15,25,35,50]);assert f.sum()==60
dd=np.repeat(mid,f);print('Q4',dd.mean(),dd.std(),np.cumsum(f));assert np.cumsum(f)[3]==54
print(20+10*10/22)
# Q5
assert 10*(36+4)==400
SA=400;SB=10*(64+6);assert (60+80)/20==7;assert (SA+SB)/20-49==6
# Q6
a,b=sp.symbols('a b');s=sp.solve([a+b-36,a**2+b**2-810],[a,b]);print(s)
assert 12*13==120+36 and 12*(169+26)==1530+810 and 10*(144+9)==1530
