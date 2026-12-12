"""Bethe/annealed at larger q: max over sizes, thresholds, values at known witnesses, pure-blocking threshold."""
from bethe import SB, SA, maxB, lbin
from math import log
import sys
def thr_table():
    print('max_s S_B(q,C) (sign decides the Bethe/annealed prediction)')
    qs = [7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31, 37, 41, 49, 61, 79, 101, 181, 233, 373, 461]
    for C in range(4, 10):
        row = []
        for q in qs:
            v, s = maxB(q, C); row.append(f'{q}:{v:.0f}@{s}')
        print(f'C={C}: ' + ' '.join(row))
def first_neg():
    print('q_B(C) = first q (scan) with max_s S_B < 0 ; and annealed analogue')
    for C in range(3, 11):
        qB = None
        # NOTE: steps q by 7 above 200, so values there are grid upper bounds (exact: 339 for C=7, 603 for C=8)
        for q in list(range(3, 200))+list(range(200, 20000, 7)):
            N = q*q+q+1
            if maxB(q, C)[0] < 0: qB = q; break
        print(f'C={C}: q_B={qB}')
def blocking():
    print('pure blocking (C=q+1): smallest s with S_B>=0, ratio s/q, and S_B at s=2q, 3q')
    for q in [7, 9, 11, 13, 27, 31, 61, 101, 211, 461, 1009]:
        C = q+1; N = q*q+q+1
        s0 = next(s for s in range(q+1, N) if SB(q, C, s) >= 0)
        print(f'q={q}: s_B={s0} (={s0/q:.2f} q, ln q={log(q):.2f}); S_B(q+1)={SB(q,C,q+1):.1f} vs log N={log(N):.2f}; S_B(2q)={SB(q,C,2*q):.1f}')
def witnesses():
    print('Bethe/annealed log-counts at known witness sizes (true count >= 1, i.e. log >= 0)')
    for q, C, s, note in [(9, 4, 13, 'Baer PG(2,3): 7560 copies, log=8.93'), (9, 4, 18, 'cap-4 18-set'),
                          (27, 4, 54, 'two-graph 54-set'), (27, 6, 77, 'cap-6 77-set'),
                          (11, 4, 21, 'repo cap-4 set'), (13, 5, 26, 'cap-5 (size guess 2p)'),
                          (13, 5, 39, 'cap-5 (size guess 3p)')]:
        print(f'q={q} C={C} s={s}: S_B={SB(q,C,s):.1f}  S_A={SA(q,C,s):.1f}   [{note}]')
if __name__ == '__main__':
    for a in sys.argv[1:]: globals()[a]()
