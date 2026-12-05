"""Items of compute/c724_t39/l2box: 7-24 with t4 = 36..39 (open after compute/l2T24 with TMAX = 3). usage: items.py chunk chunks"""
import sys
ITEMS = [f'7-24-{t}' for t in (36, 37, 38, 39)]
if __name__ == '__main__':
    ch, n = int(sys.argv[1]), int(sys.argv[2])
    for i, it in enumerate(ITEMS):
        if i % n == ch: print(it)
