"""Synthetic control for Theorem P / Lemma 2: U = graph of f(x) = x^((p+1)/2) in
AG(2,p) (index a*p+b of point (a,b,1) in plane.py).  Its non-determined
directions are constant-load (load 1) directions; Redei/Lovasz-Schrijver
(prime p) says a non-linear graph has at most (p-1)/2 of them, and this f is
extremal.  Usage: python3 redei_graph.py p out"""
import sys
p = int(sys.argv[1])
U = [a * p + pow(a, (p + 1) // 2, p) for a in range(p)]
open(sys.argv[2], 'w').write(' '.join(map(str, U)) + '\n')
