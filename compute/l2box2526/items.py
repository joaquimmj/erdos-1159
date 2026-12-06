"""Items of compute/l2box2526: the open (case, t4) items at s = 25, 26 of q = 13 (6-25 t4 = 35..37, 7-25 35..43,
7-26 36..45, 8-26 39..48; 8-26 t4 = 36 is already excluded, results/q13_826/NOTE_t36.md). usage: items.py chunk chunks"""
import sys
ITEMS = [f'6-25-{t}' for t in range(35, 38)] + [f'7-25-{t}' for t in range(35, 44)] + \
        [f'7-26-{t}' for t in range(36, 46)] + [f'8-26-{t}' for t in range(39, 49)]
if __name__ == '__main__':
    ch, n = int(sys.argv[1]), int(sys.argv[2])
    for i, it in enumerate(ITEMS):
        if i % n == ch: print(it)
