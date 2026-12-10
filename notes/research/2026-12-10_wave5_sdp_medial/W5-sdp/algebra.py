"""Symmetry reduction of group-invariant matrices via the regular *-representation of the centralizer algebra.
Index set X, orbitals R_k (k=0..d-1). For each orbital: rep pair (x_k, y_k), size |R_k|.
label(x, y) -> orbital index.  p_{ij}^k = #{z : label(x_k,z)=i, label(z,y_k)=j}.
Then for symmetric X = sum_i c_i A_i,  X psd  <=>  Lmat(c) psd, Lmat(c)[k,j] = sum_i c_i p_{ij}^k sqrt(|R_k|/|R_j|).
"""
import numpy as np

def structure_constants(X, reps, label, sizes):
    """X: list of elements; reps: list of (x_k, y_k); label: function; sizes: |R_k|.
    returns P[i,j,k]"""
    d = len(reps)
    P = np.zeros((d, d, d), dtype=np.int64)
    for k, (xk, yk) in enumerate(reps):
        for z in X:
            i = label(xk, z)
            j = label(z, yk)
            P[i, j, k] += 1
    return P

def Lmats(P, sizes):
    """returns list over i of d x d matrices Li with L(c) = sum_i c_i Li."""
    d = P.shape[0]
    s = np.sqrt(np.array(sizes, dtype=float))
    out = []
    for i in range(d):
        Li = P[i].T.astype(float)  # Li[k, j] = P[i, j, k]
        Li = Li * (s[:, None] / s[None, :])
        out.append(Li)
    return out

def Rmats(P, sizes):
    d = P.shape[0]
    s = np.sqrt(np.array(sizes, dtype=float))
    out = []
    for j in range(d):
        Rj = P[:, j, :].T.astype(float)  # Rj[k, i] = P[i, j, k]
        Rj = Rj * (s[:, None] / s[None, :])
        out.append(Rj)
    return out

def orth(V, tol=1e-8):
    U, S, _ = np.linalg.svd(V, full_matrices=False)
    r = int((S > tol * max(1.0, S[0] if len(S) else 1)).sum())
    return U[:, :r]

def blockdiag(P, sizes, seed=0, tol=1e-7):
    """returns list of orthonormal bases U (d x m) of one irreducible submodule per isotypic component
    of the regular *-representation."""
    L = Lmats(P, sizes); R = Rmats(P, sizes)
    d = P.shape[0]
    rng = np.random.default_rng(seed)
    Asym = sum(rng.normal() * (Li + Li.T) for Li in L)
    R = np.array(R)
    covered = np.zeros((d, 0))
    Us = []
    while covered.shape[1] < d:
        # restrict Asym to complement of covered
        if covered.shape[1]:
            Q = orth(np.eye(d) - covered @ covered.T)
        else:
            Q = np.eye(d)
        w, V = np.linalg.eigh(Q.T @ Asym @ Q)
        v = Q @ V[:, 0]
        W = orth(np.column_stack([Li @ v for Li in L]), tol)
        Us.append(W)
        m_ = W.shape[1]
        cols = [W]
        for _ in range(m_ + 4):
            Rr = np.tensordot(rng.normal(size=len(R)), R, axes=1)
            cols.append(Rr @ W)
        iso = orth(np.column_stack(cols), tol)
        covered = orth(np.column_stack([covered, iso]), tol)
    return Us
