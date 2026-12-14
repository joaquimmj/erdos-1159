"""Polynomials over GF (lists, low -> high) and distinct-degree factorisation (cycle type of Frobenius)."""
def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a

def pmod(F, a, m):
    a = trim(list(a)); m = trim(list(m))
    inv_lead = F.inv(m[-1])
    while len(a) >= len(m):
        c = F.mul(a[-1], inv_lead); sh = len(a) - len(m)
        for i, x in enumerate(m):
            a[sh + i] = F.sub(a[sh + i], F.mul(c, x))
        trim(a)
    return a

def pmul(F, a, b):
    if not a or not b:
        return []
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    res[i + j] = F.add(res[i + j], F.mul(x, y))
    return trim(res)

def psub(F, a, b):
    n = max(len(a), len(b))
    return trim([F.sub(a[i] if i < len(a) else 0, b[i] if i < len(b) else 0) for i in range(n)])

def pgcd(F, a, b):
    a = trim(list(a)); b = trim(list(b))
    while b:
        a, b = b, pmod(F, a, b)
    if a:
        il = F.inv(a[-1]); a = [F.mul(il, x) for x in a]
    return a

def pdiv(F, a, m):
    a = trim(list(a)); m = trim(list(m)); qd = [0] * max(1, len(a) - len(m) + 1)
    il = F.inv(m[-1])
    while len(a) >= len(m) and a:
        c = F.mul(a[-1], il); sh = len(a) - len(m); qd[sh] = c
        for i, x in enumerate(m):
            a[sh + i] = F.sub(a[sh + i], F.mul(c, x))
        trim(a)
    return trim(qd)

def ppowmod(F, base, e, m):
    res = [1]; b = pmod(F, base, m)
    while e:
        if e & 1:
            res = pmod(F, pmul(F, res, b), m)
        b = pmod(F, pmul(F, b, b), m); e >>= 1
    return res

def cycle_type(F, P):
    """P squarefree over F_q.  Returns sorted tuple of degrees of irreducible factors."""
    P = trim(list(P)); il = F.inv(P[-1]); P = [F.mul(il, x) for x in P]
    out = []; i = 0; X = [0, 1]; h = X
    while len(P) > 1:
        i += 1
        if 2 * i > len(P) - 1:
            out.append(len(P) - 1); break
        h = ppowmod(F, h, F.q, P)
        g = pgcd(F, P, psub(F, h, X))
        dg = len(g) - 1
        if dg > 0:
            out += [i] * (dg // i)
            P = pdiv(F, P, g); h = pmod(F, h, P)
    return tuple(sorted(out))
