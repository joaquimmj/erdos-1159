"""Items of compute/l2T24: the open s = 24 items of q = 13 after the TMAX = 4 exclusions. usage: items.py chunk chunks"""
import sys
ITEMS = ['6-24-36'] + [f'7-24-{t}' for t in range(35, 41)]
if __name__ == '__main__':
    ch, n = int(sys.argv[1]), int(sys.argv[2])
    for i, it in enumerate(ITEMS):
        if i % n == ch: print(it)
