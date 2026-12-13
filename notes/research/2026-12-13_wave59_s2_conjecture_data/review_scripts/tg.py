import numpy as np
for p in (29, 101, 233):
    nu = next(a for a in range(2, p) if pow(a, (p-1)//2, p) == p-1)
    X = np.arange(p); L = np.zeros((p, p), int)
    for c in (1, nu):
        Y = c*X**3 % p
        for m in range(p): np.add.at(L[m], (Y - m*X) % p, 1)
    print(p, 'nu', nu, 'skew frac nonvertical', round((L == 0).mean(), 4), 'max', L.max())
from math import factorial
der = lambda d: round(factorial(d)*sum((-1)**j/factorial(j) for j in range(d+1)))
print([(d, der(d)/factorial(d)) for d in range(2, 9)])
