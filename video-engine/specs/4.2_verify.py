import numpy as np
def reg(x,y):
    a,b=np.polyfit(x,y,1);return a,b,np.corrcoef(x,y)[0,1]
# Q1
a,b,r=reg([4,7,9,12,15,18,21],[62,55,50,41,33,26,17]);print('Q1',a,b,r,a*10+b)
assert round(a,2)==-2.66 and round(b,1)==73.2 and round(r,3)==-0.999 and round(a*10+b,1)==46.6, (a*10+b)
# Q2
x=[2,3,5,6,8,9,11];y=[14,19,21,26,29,36,37]
a,b,r=reg(x,y);c,d,_=reg(y,x);print('Q2',a,b,r,a*7+b,c,d,c*30+d,(30-b)/a)
assert round(r,3)==0.979 and round(a,2)==2.60 and round(b,2)==9.65 and round(a*7+b,1)==27.9
assert round(c,3)==0.368 and round(d,2)==-3.29 and round(c*30+d,1)==7.8
# Q3 (no calc)
xb,yb=20,30
assert 0.4*xb+22==yb and 0.9*yb-7==xb
assert 0.9*40-7==29
q1,q3=14,26;assert q3+1.5*(q3-q1)==44 and q1-1.5*(q3-q1)==-4
# Q4
xs=np.array([2,4,5,7,8,10]);ys=np.array([4,7,11,16,21,22])
assert xs.mean()==6 and ys.mean()==13.5 and 36-(2+4+5+7+8)==10 and 81-(4+7+11+16+21)==22
a,b,r=reg(xs,ys);print('Q4',a,b,r);assert abs(a-2.5)<1e-9 and abs(b+1.5)<1e-9
w=2*ys+3;a2,b2,r2=reg(xs,w);print(a2,b2,r2,r);assert abs(a2-5)<1e-9 and abs(b2)<1e-9 and abs(r-r2)<1e-12
# Q5
t=np.array([1,2,4,5,8,10]);m=np.array([5.2,14,40.5,56,113,158])
a,b,r=reg(np.log(t),np.log(m));p=np.exp(b);print('Q5',a,b,r,p,p*6**a,(158/p)**(1/a))
assert round(a,2)==1.49 and round(b,2)==1.63 and round(p,2)==5.12 and round(p*6**a,1)==73.6, p*6**a
# Q6
g=[10,20,30,40,50,60,70];R=[95,205,290,410,495,610,700]
a,b,r=reg(g,R);print('Q6',a,b,r)
assert round(a,1)==10.1 and round(b,2)==-3.57
prof_a=a-4;prof_b=b-200;print(prof_a,prof_b,-prof_b/prof_a, a*45+b, a*100+b, (800-b)/a)
assert np.floor(-prof_b/prof_a)+1==34 and round(a*45+b)==451
assert round(prof_a,2)==6.11 and round(prof_b,1)==-203.6
print('ok')
