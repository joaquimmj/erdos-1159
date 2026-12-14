#!/bin/bash
# (1) random control for k = 3 (Frobenius-invariant random D, seeds 1, 2), primes 199..701, cap <= 9
# (2) family frontier beyond 2003: k = 1, 2 Singer-orbit unions, cap <= 11, primes 2003..4001
RANDD=1 python3 runall.py 199 701 3 9 2 6 60 ../out/k3_rand1_199_701.jsonl
RANDD=2 python3 runall.py 199 701 3 9 2 6 60 ../out/k3_rand2_199_701.jsonl
