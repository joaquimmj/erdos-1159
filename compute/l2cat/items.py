"""Items (k,s,t4) of the 24 open q=13 cases (t4 windows after results/counting level 1, the polynomial certificates
and the verified level-2 kills 6-24/33, 7-24/31,32, 10-33/73: lemma-free certificates and verifier outputs in
results/counting/l2kills/, paper Proposition prop:l2kills). usage: python3 items.py chunk chunks"""
import sys
W = {'6-24': '35,36', '7-24': '33,35-40', '6-25': '35-37', '7-25': '35-43', '8-25': '35-44', '7-26': '36-45',
     '8-26': '36,39-48', '6-27': '39-40', '7-27': '40-47', '8-27': '39-52', '7-28': '44-49', '8-28': '45-56', '9-28': '45-56',
     '8-29': '48-58', '9-29': '48-61', '8-30': '54-60', '9-30': '53-66', '8-31': '60-62', '9-31': '60-69', '10-31': '60-71',
     '9-32': '66-72', '10-32': '66-77', '10-33': '74-82', '11-34': '82-84'}
def tl(w):
    out = []
    for part in w.split(','):
        a, b = (part.split('-') + [part])[:2]; out += list(range(int(a), int(b)+1))
    return out
ITEMS = [f'{c}-{t4}' for c, w in W.items() for t4 in tl(w)]
assert len(W) == 24
if __name__ == '__main__':
    ch, n = int(sys.argv[1]), int(sys.argv[2])
    for i, it in enumerate(ITEMS):
        if i % n == ch: print(it)
