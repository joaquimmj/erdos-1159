#!/usr/bin/env python3
"""Extremal type laws of the central type LP (all constraints + LEW) at d = 3, 2.9, 2.8.
Usage: python3 -I lp_phantom_laws.py   (uses ../../2026-12-19_cap4_chain/scripts/lp_types.py)"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '2026-12-19_cap4_chain', 'scripts'))
import lp_types as L
C = L.LP(True)
ALL = {'C2', 'C3', 'C4', 'C5', 'C6', 'C7', 'C9'}
iz = C.idx((1, 1))
for d in (3.0, 2.9, 2.8):
    for b in (d/2, 1.2, 1.0, 0.8):
        for sgn, lab in ((1, 'zmin'), (-1, 'zmax')):
            o = np.zeros(C.nv); o[iz] = sgn
            r = C.solve(d-b, b, ALL, obj=o, lewko=True)
            if r is None: print(f"d={d} b={b:.2f} {lab} infeasible"); continue
            s = ' '.join(f"{C.types[i]}:{r.x[i]:.3f}" for i in np.argsort(-r.x[:C.nt])[:8] if r.x[i] > 1e-4)
            print(f"d={d} b={b:.2f} {lab}={r.x[iz]:.4f} rays={r.x[C.nt:].sum():.4f} | {s}", flush=True)
