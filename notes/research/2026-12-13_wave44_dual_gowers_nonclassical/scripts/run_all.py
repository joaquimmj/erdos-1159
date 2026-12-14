"""All experiments of the memo. Usage: nice -n 19 python3 run_all.py [section ...]
Sections: controls twograph q9 primes symrand. Output appended to ../data/run_all_out.txt"""
import os
import sys
import time
import numpy as np
sys.dont_write_bytecode = True
from gf import GF, set_from_homog, read_triples, twograph, baer9, unital9
import dualgowers as D

OUT = os.path.join(D.HERE, os.pardir, 'data', 'run_all_out.txt')
rng = np.random.default_rng(20261213)


def log(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True)
    with open(OUT, 'a') as fh:
        fh.write(s + '\n')


def wt3(e):
    w = 0
    while e:
        w += e % 3
        e //= 3
    return w


def controls():
    log('== controls: row-hyperplane functions g_e(m,b) = 1[Tr(m^e b) = 0] on F_27^2 ==')
    F = GF(3, 3)
    q = F.q
    for e in [1, 3, 2, 4, 5, 13, 7, 17]:
        g = np.zeros((q, q))
        for m in range(q):
            be = F.pw(m, e)
            for b in range(q):
                g[m, b] = 1.0 if F.tr[F.mul[be, b]] == 0 else 0.0
        w, v = D.N_stats(D.group_array(F, g), d_max=4, nsamp=4000, rng=rng)
        log(f'e={e:3d} wt3(e)={wt3(e)} F3-degree of Tr(m^e b) = {wt3(e)+1}:  N2={w["N2"]:.3f}  N3={w["N3"]:.3f}  N4~{w["N4"]:.3f}   (|G| = {q*q})')
    log('two-graph exponent: beta_m = (+-m)^e, e = -3(q+1)/4 mod (q-1); wt3(e) by r:')
    log('  ' + '  '.join(f'r={r}:wt={wt3((-3 * (3**r + 1) // 4) % (3**r - 1))}' for r in range(3, 22, 2)))


def twographs():
    log('== two-graph family (1..4)-sets, q = 27 (exact N3) and q = 243 (sampled N3) ==')
    F = GF(3, 3)
    A, I = twograph(F)
    D.compare('q27 two-graph', F, A, I, rng, nrand=4, d_max=4, nsamp=10000, log=log)
    t = time.time()
    F = GF(3, 5)
    A, I = twograph(F)
    f = D.dual_load(F, A, I)
    w, v = D.N_stats(f, d_max=4, nsamp=2000, rng=rng, n3samp=2500)
    nc, nt = D.symmetries(f)
    log(f'q243 two-graph s={int(A.sum()+I.sum())} var={v:.3f} nu_c={nc} nu_t={nt}: N2={w["N2"]:.3f} N3={w["N3"]:.3f}+-{w["N3_se"]:.3f} N4~{w["N4"]:.3f}  ({time.time()-t:.0f}s)')
    for k in range(2):
        f = D.dual_load(F, *D.random_set(F, int(A.sum() + I.sum()), rng))
        w, v = D.N_stats(f, d_max=4, nsamp=2000, rng=rng, n3samp=2500)
        log(f'q243 random  #{k}: N2={w["N2"]:.3f} N3={w["N3"]:.3f}+-{w["N3_se"]:.3f} N4~{w["N4"]:.3f}')


def q9():
    log('== q = 9 ==')
    F = GF(3, 2)
    D.compare('q9 Baer PG(2,3)', F, *set_from_homog(F, baer9(F)), rng, nrand=4, d_max=4, log=log)
    D.compare('q9 Hermitian unital', F, *set_from_homog(F, unital9(F)), rng, nrand=4, d_max=4, log=log)


def primes():
    log('== prime witnesses (exact N3; nrand = 3) ==')
    R = D.REPO
    W16 = os.path.join(R, 'notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit')
    SW = os.path.join(R, 'notes/research/2026-12-11_sweep_p41_151/witnesses')
    L = [(os.path.join(R, 'results/q11_cap4.txt'), 11), (os.path.join(R, 'results/q13_cap5.txt'), 13)]
    for p, s in [(17, 33), (17, 53), (19, 33), (19, 56), (23, 53), (23, 69), (29, 78), (31, 75), (31, 77),
                 (37, 77), (37, 84), (37, 93), (43, 101)]:
        L.append((os.path.join(W16, f'PG2_{p}_cap5_s{s}_1.txt'), p))
    L += [(os.path.join(SW, 'p41_K5.txt'), 41), (os.path.join(SW, 'p59_K7.txt'), 59)]
    for path, p in L:
        F = GF(p)
        A, I = set_from_homog(F, read_triples(path))
        pr, _ = __import__('gf').loads(F, A, I)
        D.compare(f'p{p} {os.path.basename(path)[:20]} [{pr.min()}..{pr.max()}]', F, A, I, rng, nrand=3, log=log)


def symrand():
    log('== random sets invariant under one involution (s ~ 2.5p, loads unconstrained) ==')
    for p in [31, 43]:
        F = GF(p)
        q = p
        maps = {'(x,y)->(x,-y)   centre V_inf (vertical pt)': lambda x, y: (x, (-y) % q),
                '(x,y)->(-x,y)   centre horizontal pt': lambda x, y: ((-x) % q, y),
                '(x,y)->(-x,-y)  centre origin, axis l_inf': lambda x, y: ((-x) % q, (-y) % q),
                '(x,y)->(x,-y+x+1) centre V_inf, other axis': lambda x, y: (x, (-y + x + 1) % q)}
        for name, tau in maps.items():
            vals = []
            for _ in range(2):
                A = np.zeros((q, q), bool)
                orbits = {}
                for x in range(q):
                    for y in range(q):
                        o = frozenset([(x, y), tau(x, y)])
                        orbits[o] = 1
                orbs = list(orbits)
                rng.shuffle(orbs)
                n = 0
                for o in orbs:
                    if n >= int(2.5 * p):
                        break
                    for (x, y) in o:
                        A[x, y] = True
                    n += len(o)
                f = D.dual_load(F, A, np.zeros(q + 1, bool))
                w, v = D.N_stats(f, d_max=3)
                nc, nt = D.symmetries(f)
                vals.append((w['N2'], w['N3'], nc, nt))
            log(f'p={p} {name:46s} ' + ' ; '.join(f'N2={a:.3f} N3={b:.3f} nu_c={c} nu_t={d}' for a, b, c, d in vals))


def controls243():
    log('== controls at q = 243: g_e = 1[Tr(m^e b) = 0], sampled N3 (1500 shifts) and N4 (1500 pairs) ==')
    F = GF(3, 5)
    q = F.q
    for e in [1, 2, 59]:
        t = time.time()
        g = np.zeros((q, q))
        for m in range(q):
            be = F.pw(m, e)
            g[m] = (F.tr[F.mul[be, np.arange(q)]] == 0)
        w, v = D.N_stats(D.group_array(F, g), d_max=4, nsamp=1500, rng=rng, n3samp=1500)
        log(f'e={e:3d} wt3={wt3(e)} degree {wt3(e)+1}: N2={w["N2"]:.3f} N3={w["N3"]:.3f}+-{w["N3_se"]:.3f} N4~{w["N4"]:.3f}  ({time.time()-t:.0f}s)')


if __name__ == '__main__':
    secs = sys.argv[1:] or ['controls', 'q9', 'symrand', 'primes', 'twograph']
    for s in secs:
        t = time.time()
        {'controls': controls, 'twograph': twographs, 'q9': q9, 'primes': primes, 'symrand': symrand, 'controls243': controls243}[s]()
        log(f'[{s}: {time.time()-t:.0f}s]')
