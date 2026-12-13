"""Three translated parabolas S_A = {y = x^2 + c : c in A}, |A| = 3, in AG(2,p) subset PG(2,p).
A non-vertical line y = mx + b meets S_A in L(beta) = sum_{c in A} (1 + chi(beta - c)) points,
beta = b + m^2/4 (chi = Legendre symbol, chi(0) = 0); verticals meet S_A in 3 points.
 in-mode : S = S_A + {V}, V = (0:1:0): (1..6)-set iff min L >= 1; the p verticals through V have load 4
           and l_inf has load 1 (docstring corrected in review E7).
 out-mode: S = S_A + {(1:m0:0)}: (1..6)-set iff min L >= 1 and max L <= 5; V not in S,
           all p+1 lines through V have load 3 (l_inf has load 1).
This is the parabola-pencil family of W35-pseudorandom (Paley e.c. barrier), here with |A| = 3.
Prints, for each prime p, the number of 3-sets A = {0, a, b} that work (normalised: 0 in A)."""
import sys
def run(p):
    chi = [0] + [1 if pow(t, (p - 1) // 2, p) == 1 else -1 for t in range(1, p)]
    nin = nout = 0
    ex_in = ex_out = None
    for a in range(1, p):
        for b in range(a + 1, p):
            A = (0, a, b)
            L = [sum(1 + chi[(be - c) % p] for c in A) for be in range(p)]
            if min(L) >= 1:
                nin += 1
                ex_in = ex_in or A
                if max(L) <= 5:
                    nout += 1
                    ex_out = ex_out or A
    return nin, nout, ex_in, ex_out
for p in [int(t) for t in sys.argv[1:]]:
    print(p, *run(p))
