"""Prop O' (conic repair, no bijective centre) outside characteristic 3: S_A with Q = p at q = p^2 (and 625),
random smooth Weierstrass cubic y^2 = x^3 + a x + b, centre O = best a1 in a sample and a random O.
Also checks the averaging lemma: mean a1(O)/(q+1) over sampled O, and max.
Usage: nice -n 19 python3 propo_general.py > ../out/propo_general.txt"""
import random
import sys

from w54 import *

rng = random.Random(77)


def smooth_ab(F, a, b):
    m, ad = F.mul, F.add
    a3 = m[m[a, a], a]
    b2 = m[b, b]
    four = 4 % F.p
    t27 = 27 % F.p
    return int(ad[m[four, a3], m[t27, b2]]) != 0


def main():
  for (p, r) in [(5, 2), (7, 2), (5, 4)]:
      F = GF(p, r)
      q = F.q
      P, T, nu = SA_family(F, 1)
      CO = all_coords(P)
      Tidx = P.index(P.normv(np.array(T, dtype=np.int64)))
      L = loads_idx(P, Tidx, CO)
      k = {int(t): int(np.sum(L[P.lines_through(tuple(CO[t]))] == 1)) for t in Tidx}
      tmax = max(k, key=lambda t: k[t])
      print('=== q=%d S_A (Q=%d): |T|=%d cap %d, k_max=%d (formula 1+(q-1)(Q-3)/(Q-1) = %d)' % (
          q, p, len(T), L.max(), k[tmax], 1 + (q - 1) * (p - 3) // (p - 1)))
      for rep in range(2):
          while True:
              a, b = rng.randrange(q), rng.randrange(q)
              if smooth_ab(F, a, b):
                  break
          E = weierstrass_points(P, CO, 0, a, b)
          Es = set(int(e) for e in E)
          outs = [i for i in rng.sample(range(P.N), 400) if i not in Es][:300]
          a0, a1 = a0_all(P, CO, E, outs)
          i = int(np.argmax(a1 * 1000 - a0))
          for cname, O in [('best-a1', outs[i]), ('random', outs[rng.randrange(len(outs))])]:
              st, S, L2, propO, gTs, R, Es2 = prop_o_gen(P, CO, F, rng, Tidx, tmax, E, O, trials=20)
              print('  E: y^2=x^3+%d x+%d |E|=%d  mean a1/(q+1)=%.3f max a1=%d | O %-7s a=%s: n1=%d n0=%d n3=%d |R|=%d,'
                    ' S\' loads %d..%d, essE=%d exactly-1=%d (%.3f q; k a1/(q+1)=%.1f)' % (
                        a, b, len(E), a1.mean() / (q + 1), a1.max(), cname, st['a'], st['n1'], st['n0'], st['n3'],
                        st['R'], st['minload'], st['cap'], st['essE'], st['essE1'], st['essE1'] / q,
                        st['k'] * st['a'][1] / (q + 1)))
              for row in prune_report(P, CO, rng, S, L2, propO, gTs, R, Es2, orders=('rand', 'E_first', 'nonE_first')):
                  print('      prune %-11s |Smin|=%4d loads %d..%d  essE=%4d  exactly-1=%4d  PropO-pts exactly-1=%4d' % (
                      row[0], row[1], row[3], row[2], row[4], row[5], row[6]))
              sys.stdout.flush()


if __name__ == '__main__':
    main()
