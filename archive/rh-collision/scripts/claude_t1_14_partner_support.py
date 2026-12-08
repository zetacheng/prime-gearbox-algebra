"""T1.14: effect of the reverse partner coupling (partner -> tau teeth) on the T1.10-T1.13 toy spectra.
The T1.10 toy exponential contains only the teeth z_tau^{p^{j+1}} z_partner^{p^j}. For a two-place swap the pinned
coupling Gamma_e sums over both places, so z_partner^{p^{e+j}} z_tau^{p^j} also occurs; it fits in degree only when B >= p."""
import sys, os
from fractions import Fraction as Fr
from math import factorial
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claude_t1_composite_inputs import F, sym_schur, elem_divisors
from claude_t1_14_structural_divisibility import floor_log

def kernel_ab2(p, A, Bd, npr, n, both):
    nv = npr*n; cp = F.varpi_pow(p + 1).scale(Fr(1, p))
    def ok(m): return sum(m[:nv]) <= A and sum(m[nv:]) <= Bd
    def mul(X, Y):
        R = {}
        for a_, x in X.items():
            for b_, y in Y.items():
                m = tuple(i + j for i, j in zip(a_, b_))
                if ok(m): R[m] = R.get(m, F.const(0)) + x*y
        return {m: c for m, c in R.items() if not c.iszero()}
    one = tuple([0]*(2*nv)); E = {one: F.const(1)}; Xi = {}; L = floor_log(max(A + Bd, 1), p)
    for e in range(1, 2*L + 3, 2):
        for j in range(L + 1):
            for t in range(nv):
                m = [0]*(2*nv); m[t] = p**(e + j); m[nv + t] = p**j
                if ok(m): Xi[tuple(m)] = F.const(1)
                if both:
                    m = [0]*(2*nv); m[nv + t] = p**(e + j); m[t] = p**j
                    if ok(m): Xi[tuple(m)] = F.const(1)
    X = {m: c*cp for m, c in Xi.items()}; term = dict(E); nn = 1
    while term:
        term = {m: c.scale(Fr(1, nn)) for m, c in mul(term, X).items()}
        for m, c in term.items(): E[m] = E.get(m, F.const(0)) + c
        nn += 1
    S1, o1, i1 = sym_schur(npr, n, A); S2, o2, i2 = sym_schur(npr, n, Bd)
    rows = [(a_, b_) for a_ in o1 for b_ in o2]; ins = [(a_, b_) for a_ in i1 for b_ in i2]
    P = {}
    for (oa, ob) in rows:
        for (ia, ib) in ins:
            X1, X2 = S1.get((oa, ia), {}), S2.get((ob, ib), {})
            if X1 and X2: P[(oa, ob), (ia, ib)] = {ma + mb: ca*cb for ma, ca in X1.items() for mb, cb in X2.items()}
    return P, E, rows

def spectrum(p, A, Bd, npr, n, both, colset=None):
    P, E, rows = kernel_ab2(p, A, Bd, npr, n, both)
    if colset is None:
        colset = set()
        for (r, i), poly in P.items():
            for mu in poly:
                for m in E:
                    nu = tuple(x - y for x, y in zip(mu, m))
                    if min(nu) >= 0: colset.add((i, nu))
    cols = sorted(colset); base = F.varpi_pow(-(A + Bd)); M = []
    for r in rows:
        row = []
        for (i, nu) in cols:
            poly = P.get((r, i)); tot = F.const(0)
            if poly:
                for mu, c in poly.items():
                    m = tuple(x - y for x, y in zip(mu, nu))
                    if min(m) < 0 or m not in E: continue
                    f = 1
                    for x in mu: f *= factorial(x)
                    tot = tot + E[m].scale(Fr(c*f))
            row.append(tot*base if not tot.iszero() else F.const(0))
        M.append(row)
    return sorted(elem_divisors(M)), colset

if __name__ == "__main__":
    for (p, k, npr, n) in ((3, 1, 2, 1), (3, 2, 2, 1), (5, 1, 2, 1), (3, 3, 2, 1), (3, 4, 2, 1)):
        F.p, F.m = p, p*p - 1
        A, Bd = k*p, k
        sf, cf = spectrum(p, A, Bd, npr, n, False); sb, cb = spectrum(p, A, Bd, npr, n, True)
        sf2, _ = spectrum(p, A, Bd, npr, n, False, cf | cb); sb2, _ = spectrum(p, A, Bd, npr, n, True, cf | cb)
        print(f"p={p} k={k} {npr}x{n} (A={A}, B={Bd}): forward-only sum {sum(sf2)}, v_min {sf2[0]} | both directions sum {sum(sb2)}, "
              f"v_min {sb2[0]} | spectra equal: {sf2 == sb2}")
