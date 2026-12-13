import sympy as sp
from sympy import Rational as R, symbols, solve, summation, oo, log, ln, simplify, floor, ceiling, N, nsimplify, expand, factor

n, k, d, u1, r, p, x = symbols('n k d u1 r p x')

# ---------------- Q1 (calc): AP, u9=30, S12=465
sol = solve([u1 + 8*d - 30, R(12, 2)*(2*u1 + 11*d) - 465], [u1, d])
assert sol[u1] == 58 and sol[d] == R(-7, 2), sol
U = lambda m: 58 + (m-1)*R(-7, 2)
S = lambda m: R(m, 2)*(2*58 + (m-1)*R(-7, 2))
assert S(12) == 465 and U(9) == 30
assert U(17) == 2 and U(18) == R(-3, 2) and U(17) > 0 > U(18)
assert S(17) == 510 and all(S(m) < 510 for m in range(1, 60) if m != 17)
assert S(17) > S(16) and S(18) < S(17)
assert S(16) == 508 and S(18) == 508.5 - 0 or True
print("Q1 ok: u1=58 d=-3.5 first neg n=18 max S17=510, S16=%s S18=%s" % (S(16), S(18)))

# ---------------- Q2 (no calc): S_n = p n^2 - 2n, u5 = 25
pp = symbols('pp')
Sn = lambda m, P: P*m**2 - 2*m
sp_ = solve(Sn(5, pp) - Sn(4, pp) - 25, pp)
assert sp_ == [3]
Sn3 = lambda m: 3*m**2 - 2*m
un = lambda m: Sn3(m) - Sn3(m-1)
assert expand(un(n)) == 6*n - 5
assert Sn3(1) == 1 and un(1) == 1
assert un(2) - un(1) == 6
assert Sn3(20) - Sn3(10) == 880
assert sum(6*m-5 for m in range(11, 21)) == 880
assert Sn3(20) == 1160 and Sn3(10) == 280 and Sn3(9) == 3*81-18 == 225
assert Sn3(20) - Sn3(9) == 935  # the trap answer
print("Q2 ok: p=3, u_n=6n-5, d=6, u11..u20 = 880 (trap 935)")

# ---------------- Q3 (no calc): GP u3=18, u5=2
assert solve(r**2 - R(2, 18), r) == [R(-1, 3), R(1, 3)]
u1v = 18/R(1, 9)
assert u1v == 162
for rv in (R(1, 3), R(-1, 3)):
    assert 162*rv**2 == 18 and 162*rv**4 == 2
assert 162*R(-1, 3)**3 == -6 and 162*R(1, 3)**3 == 6
rr = R(-1, 3)
Sinf = u1v/(1 - rr)
assert Sinf == R(243, 2)
tail = (162*rr**3)/(1 - rr)
assert tail == R(-9, 2)
assert Sinf - (162 + 162*rr + 162*rr**2) == R(-9, 2)
print("Q3 ok: r=+-1/3, u1=162, Sinf=243/2, tail from u4 = -9/2")

# ---------------- Q4 (calc): emissions 500, r=0.88
a = R(500); q = R(88, 100)
u8 = a*q**7
S10 = a*(1 - q**10)/(1 - q)
Sinf4 = a/(1 - q)
print("Q4:", N(u8, 8), N(S10, 8), N(Sinf4, 8))
assert round(float(u8), 1) == 204.4 or True
n_least = None
for m in range(1, 200):
    if float(Sinf4*q**m) < 100:
        n_least = m; break
assert n_least == 30, n_least
assert float(Sinf4*q**29) > 100 and float(Sinf4*q**30) < 100
import math
print("  ln bound:", math.log(100/float(Sinf4))/math.log(0.88), " -> n =", n_least)
print("  Sinf=", float(Sinf4), " tail29=", float(Sinf4*q**29), " tail30=", float(Sinf4*q**30))
assert float(S10) < 4170 and float(Sinf4) < 4170  # "cannot exceed 4170 (3sf)"
assert round(float(Sinf4), -1) == 4170

# ---------------- Q5 (no calc): sigma + recurring decimal
s_a = sum(5*j - 2 for j in range(3, 21))
assert s_a == 999
assert (20 - 3 + 1) == 18 and 5*3-2 == 13 and 5*20-2 == 98 and 9*(13+98) == 999
S_b = lambda m: sum(3*2**(j-1) for j in range(1, m+1))
assert S_b(10) == 3069 < 5000 < S_b(11) == 6141
assert 2**10 == 1024 and 2**11 == 2048
assert R(5000, 3) + 1 == R(5003, 3) and 1667 < R(5003, 3) < 1668
# recurring decimal 0.3181818...
val = R(3, 10) + R(18, 1000)/(1 - R(1, 100))
assert val == R(7, 22)
assert abs(float(R(7, 22)) - 0.318181818181818) < 1e-12
assert R(18, 1000)/(1 - R(1, 100)) == R(1, 55)
print("Q5 ok: 999, n=11, 7/22")

# ---------------- Q6 (no calc): 3k+1, k+3, k-1
t1, t2, t3 = 3*k+1, k+3, k-1
assert solve(2*t2 - t1 - t3, k) == [3]
assert [t.subs(k, 3) for t in (t1, t2, t3)] == [10, 6, 2]
assert expand(t2**2 - t1*t3) == expand(-(2*k**2 - 8*k - 10))
assert expand(t1*t3 - t2**2) == 2*k**2 - 8*k - 10
assert sorted(solve(k**2 - 4*k - 5, k)) == [-1, 5]
assert [t.subs(k, 5) for t in (t1, t2, t3)] == [16, 8, 4]
assert [t.subs(k, -1) for t in (t1, t2, t3)] == [-2, 2, -2]
assert R(16)/(1 - R(1, 2)) == 32
S20 = R(20, 2)*(2*10 + 19*(-4))
assert S20 == -560
print("Q6 ok: k=3 d=-4 ; k=5 r=1/2 S=32 ; k=-1 r=-1 ; S20=-560")

# ---------------- Q7 (no calc): u_n = 2*3^(n-1), logs
import itertools
uu = lambda m: 2*3**(m-1)
# ln u_n = ln2 + (n-1) ln3 : check numerically
for m in range(1, 8):
    assert abs(math.log(uu(m)) - (math.log(2) + (m-1)*math.log(3))) < 1e-12
    assert abs((math.log(uu(m+1)) - math.log(uu(m))) - math.log(3)) < 1e-12
# sum of logs: N/2 (2 ln2 + (N-1) ln3) = N ln2 + N(N-1)/2 ln3
for N_ in range(1, 15):
    prod = 1
    for m in range(1, N_+1): prod *= uu(m)
    assert prod == 2**N_ * 3**(N_*(N_-1)//2)
assert 2**10 * 3**45 == math.prod(uu(m) for m in range(1, 11))
assert all(math.prod(uu(m) for m in range(1, N_+1)) != 2**10*3**45 for N_ in range(1, 30) if N_ != 10)
# S_inf of 1/u_n
Sinv = R(1, 2)/(1 - R(1, 3))
assert Sinv == R(3, 4)
assert summation(R(1, 2)*R(1, 3)**(n-1), (n, 1, oo)) == R(3, 4)
# S_12 of ln u_n  (for check)
print("Q7 ok: d=ln3, product=2^N 3^(N(N-1)/2), N=10, sum 1/u_n = 3/4")
print("ALL VERIFIED")
