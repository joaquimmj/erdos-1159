"""Exact check of Swan's trinomial discriminant formula (gcd(s,t)=1):
disc_a(A a^t + B a^s + C) = (-1)^{t(t-1)/2} A^{t-s-1} C^{s-1} [t^t A^s C^{t-s} - (-1)^t (t-s)^{t-s} s^s B^t]."""
import math, sympy as sp
a, A, B, C = sp.symbols('a A B C')
bad = 0; n = 0
for t in range(2, 10):
    for s in range(1, t):
        if math.gcd(s, t) != 1: continue
        lhs = sp.discriminant(A*a**t + B*a**s + C, a)
        rhs = (-1)**(t*(t-1)//2) * A**(t-s-1) * C**(s-1) * (t**t*A**s*C**(t-s) - (-1)**t*(t-s)**(t-s)*s**s*B**t)
        n += 1
        if sp.expand(lhs - rhs) != 0: bad += 1; print("MISMATCH", s, t)
print(f"Swan formula checked for {n} coprime pairs (s,t), t<=9: mismatches = {bad}")
