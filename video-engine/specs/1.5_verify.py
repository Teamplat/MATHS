from math import comb, perm, factorial as f
from itertools import permutations, combinations
from sympy import symbols, solve
# Q1
assert comb(11,5)==462 and comb(5,2)*comb(6,3)==200 and 462-comb(9,3)==378 and comb(9,3)==84
# brute check
people=range(11); c=[s for s in combinations(people,5)]
assert sum(1 for s in c if not(0 in s and 1 in s))==378
assert sum(1 for s in c if sum(1 for p in s if p<5)==2)==200
# Q2
assert 2*f(8)==80640 and f(9)-80640==282240 and f(9)//2==181440
# Q3
ok=[p for p in permutations(range(10),5) if p[0]!=0]
assert len(ok)==27216==9*9*8*7*6
ev=[p for p in ok if p[-1]%2==0]; assert len(ev)==13776==3024+4*8*8*7*6
assert 4*8*8*7*6==10752
assert comb(10,5)==252
# Q4
n=symbols('n'); assert solve(n*(n-1)-156,n)==[-12,13]
assert perm(13,2)==156 and comb(13,3)==286
assert solve(n*(n-1)*(n-2)/6-2*n*(n-1),n)==[0,1,14] or 14 in solve(n*(n-1)*(n-2)/6-2*n*(n-1),n)
assert comb(14,3)==364==2*perm(14,2)
# Q5
assert f(8)*f(4)==967680 and f(7)*perm(8,4)==8467200 and perm(8,4)==1680 and f(11)==39916800
# brute-ish check for Q5 via small analog skipped; formula check
assert f(7)*comb(8,4)*f(4)==8467200
# Q6
assert comb(12,6)==924 and 924-7-112==805 and 10*35+10*35+5*21==805
assert 6*6*4==144 and comb(4,3)==4 and comb(10,4)==210 and 210/924==5/22
# Q6b brute
cnt=0
for p in permutations('MMMWWW'): pass
s=set(p for p in permutations('MMMWWW'))
good=[p for p in s if all(not(p[i]=='M' and p[i+1]=='M') for i in range(5))]
assert len(good)*6*6==144 and len(good)==4
print("all ok")
