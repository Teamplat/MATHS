from sympy import Matrix, sqrt, Rational as R, symbols, solve, acos, asin, N, simplify, Eq, pi
import math

def deg(x): return float(N(x)) * 180 / math.pi
M = lambda *a: Matrix(a)
s, t, k, lam, mu = symbols("s t k lam mu")

# ---- Q1 plane through three points (no calc)
A, B, C = M(3, 2, -1), M(0, 0, 1), M(2, 1, -1)
AB, AC = B - A, C - A
assert AB == M(-3, -2, 2) and AC == M(-1, -1, 0)
n = AB.cross(AC); assert n == M(2, -2, 1)
assert n.norm() == 3 and R(1, 2) * n.norm() == R(3, 2)
d = n.dot(A); assert d == 1 and n.dot(B) == 1 and n.dot(C) == 1

# ---- Q2 line and plane (calc)
P0, d2 = M(1, -2, 3), M(2, -1, 2)
nP = M(3, -2, 1)
sol = solve(nP.dot(P0 + t * d2) - 20, t); assert sol == [1]
X = P0 + d2; assert X == M(3, -3, 5)
sinth = abs(d2.dot(nP)) / (d2.norm() * nP.norm())
assert sinth == R(10) / (3 * sqrt(14))
assert round(deg(asin(sinth)), 1) == 63.0, deg(asin(sinth))

# ---- Q3 lines intersect (no calc)
a1, d1 = M(1, 0, 4), M(2, 1, -2)
a2, e2 = M(3, -1, k), M(2, 3, 6)
sl = solve([1 + 2 * s - (3 + 2 * t), s - (-1 + 3 * t)], [s, t]); assert sl == {s: 2, t: 1}
kk = solve((a1 + 2 * d1)[2] - (k + 6 * 1), k); assert kk == [-6]
assert (a1 + 2 * d1) == M(5, 2, 0) and M(3, -1, -6) + e2 == M(5, 2, 0)
assert d1.dot(e2) == -5 and d1.norm() == 3 and e2.norm() == 7
cos3 = R(5, 21); assert abs(d1.dot(e2)) / (d1.norm() * e2.norm()) == cos3

# ---- Q4 closest point on line (no calc)
Pa, Pb = M(2, 1, 0), M(3, 3, 2)
dd = Pb - Pa; assert dd == M(1, 2, 2)
P = M(6, 3, 5)
Q = Pa + t * dd
PQ = Q - P; assert list(PQ) == [t - 4, 2 * t - 2, 2 * t - 5]
tt = solve(PQ.dot(dd), t); assert tt == [2]
Nn = Pa + 2 * dd; assert Nn == M(4, 5, 4)
PN = Nn - P; assert PN == M(-2, 2, -1) and PN.norm() == 3
Pp = 2 * Nn - P; assert Pp == M(2, 7, 3)
assert (Pp - Nn) == PN

# ---- Q5 three planes (calc)
n1, n2 = M(1, 2, -1), M(2, -1, 3)
dl = n1.cross(n2); assert dl == M(5, -5, -5)
pt = M(1, 1, 0); assert n1.dot(pt) == 3 and n2.dot(pt) == 1
L = pt + lam * M(1, -1, -1)
n3 = M(3, 1, 2)
assert simplify(n3.dot(L)) == 4          # constant 4 for every lam
assert (3 * 1 + 1 * 1 + 2 * 0) == 4
assert n1 + n2 == n3 and 3 + 1 == 4       # third plane is sum of first two when k = 4
assert 3 * 1 + 1 * 1 + 2 * 0 == 4
n4 = M(1, 1, 3)
lm = solve(n4.dot(L) - 6, lam); assert lm == [R(-4, 3)]
Xp = L.subs(lam, R(-4, 3)); assert Xp == M(R(-1, 3), R(7, 3), R(4, 3))
x_, y_, z_ = symbols("x y z")
sy = solve([x_ + 2*y_ - z_ - 3, 2*x_ - y_ + 3*z_ - 1, x_ + y_ + 3*z_ - 6], [x_, y_, z_])
assert sy == {x_: R(-1, 3), y_: R(7, 3), z_: R(4, 3)}
cos5 = R(3) / sqrt(84); assert abs(n1.dot(n2)) / (n1.norm() * n2.norm()) == cos5
print("Q5 angle planes", deg(acos(cos5)))
assert round(deg(acos(cos5)), 1) == 70.9
# non-existence for k != 4: system inconsistent
kq = symbols("kq")
assert solve([x_ + 2*y_ - z_ - 3, 2*x_ - y_ + 3*z_ - 1, 3*x_ + y_ + 2*z_ - 5], [x_, y_, z_]) == []

# ---- Q6 pyramid (calc)
A6, B6, C6, D6 = M(1, 2, 1), M(3, 3, 1), M(1, 4, 2), M(2, -2, 4)
AB6, AC6 = B6 - A6, C6 - A6
assert AB6 == M(2, 1, 0) and AC6 == M(0, 2, 1)
n6 = AB6.cross(AC6); assert n6 == M(1, -2, 4)
d6 = n6.dot(A6); assert d6 == 1 and n6.dot(B6) == 1 and n6.dot(C6) == 1
area6 = n6.norm() / 2; assert area6 == sqrt(21) / 2
print("Q6 area", float(area6))
assert n6.dot(D6) == 22
H = D6 + mu * n6
mm = solve(n6.dot(H) - 1, mu); assert mm == [-1]
H6 = H.subs(mu, -1); assert H6 == M(1, 0, 0)
h6 = (D6 - H6).norm(); assert h6 == sqrt(21)
vol = R(1, 3) * area6 * h6; assert vol == R(7, 2)
AD = D6 - A6; assert AD == M(1, -4, 3)
sin6 = abs(AD.dot(n6)) / (AD.norm() * n6.norm()); assert sin6 == 21 / (sqrt(26) * sqrt(21))
print("Q6 angle", deg(asin(sin6)))
assert round(deg(asin(sin6)), 1) == 64.0
Dr = 2 * H6 - D6; assert Dr == M(0, 2, -4)
assert n6.dot(Dr) - 1 == -21

cos6 = abs(n6.dot(M(0,0,1))) / n6.norm(); assert cos6 == 4 / sqrt(21)
print("Q6 plane angle", deg(acos(cos6))); assert round(deg(acos(cos6)),1) == 29.2
# ---- Q7 skew lines (no calc, Section B)
P1, e1 = M(1, 0, 2), M(1, 2, 2)
P2, e2b = M(3, 1, 9), M(2, 1, -2)
assert e1.cross(e2b) != M(0, 0, 0) and e1.dot(e2b) == 0
ss = solve([1 + s - (3 + 2*t), 2*s - (1 + t)], [s, t]); assert ss == {s: 0, t: -1}
assert (2 + 2 * 0) != (9 - 2 * (-1)) and 2 == 2 and 11 == 11 and 2 != 11
n7 = e1.cross(e2b); assert n7 == M(-6, 6, -3)
n7s = M(2, -2, 1); assert n7 == -3 * n7s
d7 = n7s.dot(P1); assert d7 == 4
assert n7s.dot(P1 + s * e1) == 4  # line lies in plane for all s
assert n7s.dot(e2b) == 0
assert n7s.dot(P2) == 13
muu = solve(n7s.dot(P2 + mu * n7s) - 4, mu); assert muu == [-1]
F = P2 - n7s; assert F == M(1, 3, 8)
assert n7s.norm() == 3
CD = (P2 + t * e2b) - (P1 + s * e1)
assert list(CD) == [2 + 2*t - s, 1 + t - 2*s, 7 - 2*t - 2*s]
r = solve([CD.dot(e1), CD.dot(e2b)], [s, t]); assert r == {s: 2, t: 1}
Cc, Dd = P1 + 2 * e1, P2 + e2b
assert Cc == M(3, 4, 6) and Dd == M(5, 2, 7)
assert (Dd - Cc) == M(2, -2, 1) and (Dd - Cc).norm() == 3

print("ALL VERIFIED")
