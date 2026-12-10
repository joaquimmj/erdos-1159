import itertools
def line_implied(clause, LS, pl, allowed, units, extra=None):
    """True if clause is implied by the constraint of a single line containing all its points:
    |l ∩ S| in allowed(l), plus unit assignments (dict point->bool). extra(l) may override allowed set."""
    K=[abs(x)-1 for x in clause]
    if len(K)==1:
        cands=list(pl[K[0]])
    else:
        cands=[(set(pl[K[0]])&set(pl[K[1]])).pop()]
        if not all(cands[0] in pl[k] for k in K): return False
    for l in cands:
        L=LS[l]
        forced={abs(x)-1:(x<0) for x in clause}   # falsify clause: neg lit -> point in S
        # combine with units on L
        ok=True; fin=0; fout=0; freecnt=0
        for P in L:
            v=forced.get(P); u=units.get(P)
            if v is not None and u is not None and v!=u: ok=False;break
            w=v if v is not None else u
            if w is None: freecnt+=1
            elif w: fin+=1
        if not ok: return True   # falsification contradicts units: implied by units
        al=allowed(l)
        if not any(fin<=a<=fin+freecnt for a in al): return True
    return False
