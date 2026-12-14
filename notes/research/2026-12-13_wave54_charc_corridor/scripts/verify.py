"""Independent verification of a set in the Singer model by FFT correlation (not using the search code).
usage: python3 verify.py Dfile setfile [fixfile]  -> loads histogram, tangent statistics, (1..C) check, subline check."""
import sys, numpy as np
def main():
    with open(sys.argv[1]) as f:
        q, N, R = map(int, f.readline().split()); D = np.array(f.read().split(), dtype=np.int64)
    assert len(D) == R == q + 1
    with open(sys.argv[2]) as f:
        S = np.array([t for line in f if not line.startswith('#') for t in line.split()], dtype=np.int64)
    assert len(set(S.tolist())) == len(S)
    x = np.zeros(N); x[S] = 1
    d = np.zeros(N); d[D] = 1
    # load[L] = sum_r x[L + D_r] = correlation
    load = np.rint(np.fft.irfft(np.fft.rfft(x) * np.conj(np.fft.rfft(d)), N)).astype(np.int64)
    assert load.sum() == len(S) * (q + 1)
    t = (load == 1).astype(float)
    # tangents through P: sum_r [load(P - D_r) == 1] = convolution
    k = np.rint(np.fft.irfft(np.fft.rfft(t) * np.fft.rfft(d), N)).astype(np.int64)
    kS = k[S]
    h = np.bincount(load)
    print(f"q={q} |S|={len(S)} |S|/q={len(S)/q:.3f} minload={load.min()} maxload={load.max()} hist={h.tolist()}")
    print(f"tangent lines={int(t.sum())} kmax={kS.max()} kmax/q={kS.max()/q:.3f} k(0)={k[0] if x[0] else None} "
          f"#points k>=q/10: {(10*kS>=q).sum()}  mean k={kS.mean():.2f}  essential={int((kS>0).sum())}")
    if len(sys.argv) > 3:
        with open(sys.argv[3]) as f:
            nf, _ = map(int, f.readline().split()); A = np.array(f.readline().split(), dtype=np.int64)
        assert x[A].all()
        e = int((k[A] >= 1).sum())
        print(f"fixed cubic points: {len(A)} (all in S); essential: {e} = {e/q:.3f}q; their tangent degree mean {k[A].mean():.2f} max {k[A].max()}")
main()
