import numpy as np, itertools, sys
sys.path.insert(0,'/home/user/erdos-1159/docs/dossier/erdos1159_dossier_2026-12-09/scripts')
from pg import build, incidence, index_of
def pg(p):
    N,C=build(p); L=incidence(p); return N,C,[list(map(int,l)) for l in L]
def aff_lines(p):
    """AG(2,p) as PG minus line z=0. returns point list (affine indices x*p+y) and lines (sets) excluding ell_inf"""
    N,C,L=pg(p)
    inf=set(range(p*p,N))
    lines=[ [x for x in l if x<p*p] for l in L if not set(l)<=inf]
    return p*p,lines
