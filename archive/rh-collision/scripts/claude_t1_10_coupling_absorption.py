"""T1.10: integral coupling absorption (exploratory; exact in Q(varpi), p = 3).
Full exponent Xi = sum_j Gamma^{p^j} (ordinary powers of Gamma = sum_t gamma_t, gamma_t = z_{tau,t}^p z_{g tau,t}) versus
pure-tooth exponent Xi_teeth = sum_j sum_t gamma_t^{p^j}. Claim (note): K_full = K_teeth . U, where U is multiplication by
E_cross = exp(c'(Xi - Xi_teeth)) = exp(p c' R), integral with constant term 1, so the elementary divisors agree.
Usage: python3 claude_t1_10_coupling_absorption.py            (2x1 layers, k = 3, 4: factorization + EDs, about 10 s)
       python3 claude_t1_10_coupling_absorption.py 3 3 3 2    (one 3x2 layer, k = 3: EDs only, long)"""
import sys, itertools, time
from fractions import Fraction as Fr
from math import factorial
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claude_t1_composite_inputs import F, sym_schur, elem_divisors, mono_list

def build(p, k, npr, n, mode):
    nv = npr*n; capT, capG = k*p, k
    cp = F.varpi_pow(p + 1).scale(Fr(1, p))
    def ok(m): return sum(m[:nv]) <= capT and sum(m[nv:]) <= capG
    def mul(A, B):
        R = {}
        for a, x in A.items():
            for b, y in B.items():
                m = tuple(i + j for i, j in zip(a, b))
                if ok(m): R[m] = R.get(m, F.const(0)) + x*y
        return {m: c for m, c in R.items() if not c.iszero()}
    gam = []
    for t in range(nv):
        m = [0]*(2*nv); m[t] = p; m[nv + t] = 1; gam.append(tuple(m))
    Xi = {}
    j = 0
    while p**(j + 1) <= capT and p**j <= capG:
        if mode == "full":
            G = {g: F.const(1) for g in gam}; Pw = {tuple([0]*(2*nv)): F.const(1)}
            for _ in range(p**j): Pw = mul(Pw, G)
        else:
            Pw = {}
            for g in gam:
                m = tuple(x*p**j for x in g)
                if ok(m): Pw[m] = F.const(1)
        for m, c in Pw.items(): Xi[m] = Xi.get(m, F.const(0)) + c
        j += 1
    X = {m: c*cp for m, c in Xi.items()}
    E = {tuple([0]*(2*nv)): F.const(1)}; term = dict(E); nn = 1
    while term:
        term = {m: c.scale(Fr(1, nn)) for m, c in mul(term, X).items()}
        for m, c in term.items(): E[m] = E.get(m, F.const(0)) + c
        nn += 1
    E = {m: c for m, c in E.items() if not c.iszero()}
    return E, Xi

def kernel(p, k, npr, n, E, colset=None):
    nv = npr*n
    S1, o1, i1 = sym_schur(npr, n, k*p); S2, o2, i2 = sym_schur(npr, n, k)
    rows = [(a, b) for a in o1 for b in o2]; ins = [(a, b) for a in i1 for b in i2]
    P = {}
    for (oa, ob) in rows:
        for (ia, ib) in ins:
            A, B = S1.get((oa, ia), {}), S2.get((ob, ib), {})
            if A and B: P[(oa, ob), (ia, ib)] = {ma + mb: ca*cb for ma, ca in A.items() for mb, cb in B.items()}
    if colset is None:
        colset = set()
        for (r, i), poly in P.items():
            for mu in poly:
                for m in E:
                    nu = tuple(a - b for a, b in zip(mu, m))
                    if min(nu) >= 0: colset.add((i, nu))
    cols = sorted(colset)
    base = F.varpi_pow(-k*(p + 1))
    K = {}
    for r in rows:
        for (i, nu) in cols:
            poly = P.get((r, i))
            if not poly: continue
            tot = F.const(0)
            for mu, c in poly.items():
                m = tuple(a - b for a, b in zip(mu, nu))
                if min(m) < 0 or m not in E: continue
                fact = 1
                for x in mu: fact *= factorial(x)
                tot = tot + E[m].scale(Fr(c*fact))
            if not tot.iszero(): K[(r, (i, nu))] = tot*base
    return K, rows, cols, ins

def tomat(K, rows, cols): return [[K.get((r, c), F.const(0)) for c in cols] for r in rows]

def compare(p, k, npr, n):
    F.p, F.m = p, p*p - 1
    t = time.time()
    Ef, Xf = build(p, k, npr, n, "full"); Et, Xt = build(p, k, npr, n, "teeth")
    cross = {m: c for m, c in Xf.items() if not (Xt.get(m, F.const(0)) - c).iszero()}
    print(f"p={p} k={k} {npr}x{n}: exponent terms full {len(Xf)}, teeth {len(Xt)}, differing {len(cross)}; cross coefficient valuations {sorted(set(c.val() for m, c in Xf.items() if m not in Xt))}")
    Kt, rows, cols, ins = kernel(p, k, npr, n, Et)
    Kf, rows2, cols2, _ = kernel(p, k, npr, n, Ef)
    allcols = sorted(set(cols) | set(cols2))
    Kt, _, _, _ = kernel(p, k, npr, n, Et, set(allcols)); Kf, _, _, _ = kernel(p, k, npr, n, Ef, set(allcols))
    st = elem_divisors(tomat(Kt, rows, allcols)); sf = elem_divisors(tomat(Kf, rows, allcols))
    from collections import Counter
    print(f"  {len(rows)}x{len(allcols)}: EDs teeth {sorted(Counter(st).items())}")
    print(f"  {len(rows)}x{len(allcols)}: EDs full  {sorted(Counter(sf).items())}")
    ndiff = sum(1 for key in set(Kt) | set(Kf) if not (Kt.get(key, F.const(0)) - Kf.get(key, F.const(0))).iszero())
    print(f"  equal: {Counter(st) == Counter(sf)}; entries that differ between K_full and K_teeth: {ndiff}  ({time.time()-t:.0f}s)")
    assert Counter(st) == Counter(sf)
    return st

def series_inv_mul(Ef, Et, nv2, ok):
    """E_cross = E_full * E_teeth^{-1}, truncated by ok()."""
    # invert Et (constant 1): inv = sum (1 - Et)^n
    one = tuple([0]*nv2)
    D = {m: F.const(0) - c for m, c in Et.items() if m != one}
    def mul(A, B):
        R = {}
        for a, x in A.items():
            for b, y in B.items():
                m = tuple(i + j for i, j in zip(a, b))
                if ok(m): R[m] = R.get(m, F.const(0)) + x*y
        return {m: c for m, c in R.items() if not c.iszero()}
    inv = {one: F.const(1)}; term = {one: F.const(1)}
    while term:
        term = mul(term, D)
        for m, c in term.items(): inv[m] = inv.get(m, F.const(0)) + c
    return mul(Ef, inv)

def check_factorization(p, k, npr, n):
    F.p, F.m = p, p*p - 1; nv = npr*n
    ok = lambda m: sum(m[:nv]) <= k*p and sum(m[nv:]) <= k
    Ef, _ = build(p, k, npr, n, "full"); Et, _ = build(p, k, npr, n, "teeth")
    Ec = series_inv_mul(Ef, Et, 2*nv, ok)
    one = tuple([0]*(2*nv))
    assert (Ec[one] - F.const(1)).iszero()
    vals = sorted(set(c.val() for m, c in Ec.items() if m != one))
    assert all(v > 0 for v in vals)
    Kt, rows, cols, ins = kernel(p, k, npr, n, Et); Kf, _, cols2, _ = kernel(p, k, npr, n, Ef)
    allc = sorted(set(cols) | set(cols2))
    Kt, _, _, _ = kernel(p, k, npr, n, Et, set(allc)); Kf, _, _, _ = kernel(p, k, npr, n, Ef, set(allc))
    # closure in the direction the factorization needs (nu -> nu + m): for every column (i, nu) and every monomial m of
    # E_cross, either (i, nu + m) is a column, or the extended pure-tooth entry K_teeth[r, (i, nu + m)] vanishes for all r
    # (no mu in the Schur support has mu - (nu + m) in supp E_teeth).
    S = set(allc)
    supp = {}
    nv2 = 2*nv
    Ssch = {}
    S1, o1, i1 = sym_schur(npr, n, k*p); S2, o2, i2 = sym_schur(npr, n, k)
    for (oa, ob) in rows:
        for (ia, ib) in [(a, b) for a in i1 for b in i2]:
            A, B = S1.get((oa, ia), {}), S2.get((ob, ib), {})
            for ma in A:
                for mb in B: supp.setdefault((ia, ib), set()).add(ma + mb)
    def extended_nonzero(i, nu2):
        return any(min(a - b for a, b in zip(mu, nu2)) >= 0 and tuple(a - b for a, b in zip(mu, nu2)) in Et for mu in supp.get(i, ()))
    closed = all(((i, tuple(a + b for a, b in zip(nu, m))) in S) or not extended_nonzero(i, tuple(a + b for a, b in zip(nu, m)))
                 for (i, nu) in allc for m in Ec)
    # K_full[r, (i,nu)] == sum_{nu''} K_teeth[r, (i,nu'')] * Ec[nu'' - nu]
    bad = 0
    for r in rows:
        for (i, nu) in allc:
            tot = F.const(0)
            for (i2, nu2) in allc:
                if i2 != i: continue
                m = tuple(a - b for a, b in zip(nu2, nu))
                if min(m) < 0 or m not in Ec: continue
                x = Kt.get((r, (i2, nu2)))
                if x is not None: tot = tot + x*Ec[m]
            if not (tot - Kf.get((r, (i, nu)), F.const(0))).iszero(): bad += 1
    print(f"  factorization p={p} k={k} {npr}x{n}: E_cross integral, constant 1, other valuations {vals[:4]}...; column set closed under nu -> nu + m (or the extended entry vanishes): {closed}; K_full == K_teeth . U entrywise: {bad == 0}")
    assert closed and bad == 0

if __name__ == "__main__":
    if len(sys.argv) > 1:
        compare(*map(int, sys.argv[1:5]))
    else:
        for k in (3, 4):
            compare(3, k, 2, 1)
            check_factorization(3, k, 2, 1)
    print("All checks passed.")
