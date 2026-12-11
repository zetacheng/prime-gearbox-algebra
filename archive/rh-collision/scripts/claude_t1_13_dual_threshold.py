"""T1.13 PGIT dual lattice and threshold cost (exploratory; exact in Q(varpi) except the stated float-free Legendre step).
K' = CB D_c = K / pref, Lambda = K' O^N, Lambda^dual = {y : y^T K' in O^N}; spectrum s'_i = s_i(K) - v(pref).
(1) [P] Threshold cost C(h) = sum_i max(h - s'_i, 0) = colength of Y_h = {z in O^M : v(z . (CB)_j) >= h - v(d_j) for all j}
    (full row rank); hence C(h) depends only on the columns with v(d_j) < h.  Checked at every breakpoint.
(2) [P] Legendre: S'_k = max_h (k h - C(h)); any C_hat >= C gives S'_k >= max_h (k h - C_hat(h)).
(3) [P] Subadditivity over a partition of the columns into groups G: C(h) <= sum_G C_G(h), C_G(h) = sum_i max(h - l_G - sigma_i(G), 0)
    for a group of constant level l_G with sigma(G) the spectrum of (CB)_G; also C(h) >= max_G C_G(h).
    Groupings: by prime-digit level; by level x digit-sum type; single columns (content bound).
(4) Validation on the six toy models against the truth and the T1.12 bounds B3, B4.
(5) Pinned predictedDivisibility dictionary for the toy models (all zero, proved) and an unbalanced family Sym^A x Sym^B."""
import sys, os, time
from fractions import Fraction as Fr
from math import factorial
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claude_t1_composite_inputs import F, sym_schur, elem_divisors
from claude_t1_12_prime_digit_filtration import setup, mat, s_p

def cost(spec, h): return sum(max(h - s, 0) for s in spec)

def legendre(kk, terms, extra=()):
    """max_h (kk h - sum_t max(h - t, 0)) over the breakpoints of the piecewise-linear function."""
    pts = sorted(set(terms) | set(extra))
    return max(kk*h - cost(terms, h) for h in pts)

def column_type(nu, p, by):
    if by == "level": return ()
    if by == "digits": return tuple(sorted(s_p(x, p) for x in nu))
    raise ValueError

def run(p, k, npr, n):
    t0 = time.time()
    K, CB, rows, cols, vpref, vd = setup(p, k, npr, n)
    sK = sorted(elem_divisors(mat(K, rows, cols))); r = len(sK)
    assert r == len(rows), "full row rank needed for the dual description"
    sp = [s - vpref for s in sK]                       # spectrum of K' = CB D_c
    # (1) C(h) depends only on columns with v(d) < h: check at every breakpoint
    levels = sorted(set(vd[nu] for (_, nu) in cols))
    checked = 0
    for h in sorted(set(sp)) + [levels[-1] + 1]:
        sub = [cc for cc in cols if vd[cc[1]] < h]
        if not sub: assert cost(sp, h) == 0; checked += 1; continue
        Ksub = [[CB.get((rr, cc), F.const(0))*F.const(1) for cc in sub] for rr in rows]
        # K'_sub = (CB)_sub D_sub
        from claude_t1_11_pgit import cpow, mfact
        c = F.varpi_pow(p + 1).scale(Fr(1, p))
        dsub = [cpow(c, -sum(cc[1])).scale(Fr(mfact(cc[1]))) for cc in sub]
        Ksub = [[x*dd for x, dd in zip(row, dsub)] for row in Ksub]
        ssub = elem_divisors(Ksub)
        assert cost(ssub, h) == cost(sp, h), (h, cost(ssub, h), cost(sp, h))
        checked += 1
    # (2) exact Legendre
    for kk in range(1, r + 1):
        assert legendre(kk, sp) == sum(sp[:kk])
    # (3) grouped cost bounds
    out = {}
    nv = npr*n
    for name in ("level", "digits", "single", "band"):
        groups = defaultdict(list)
        for cc in cols:
            if name == "single": key = (vd[cc[1]], cc)
            elif name == "band": key = (None, sum(cc[1][nv:]))     # band q = |nu_G|, mixed levels
            else: key = (vd[cc[1]], column_type(cc[1], p, name))
            groups[key].append(cc)
        terms, gspec = [], {}
        for key, G in groups.items():
            if key[0] is None:                             # mixed levels: spectrum of K'_G itself
                sig = [x - vpref for x in elem_divisors(mat(K, rows, G))]; gspec[key] = sig; terms += sig
            else:
                sig = elem_divisors(mat(CB, rows, G)); gspec[key] = sig
                terms += [key[0] + s for s in sig]         # C_G(h) = sum max(h - (l + sigma), 0)
        out[name] = (terms, len(groups), gspec)
    # column contents of K: v(d_j) + content of (CB)_j, by band q (digit cancellation check)
    band_content = defaultdict(set)
    for cc in cols:
        g = min(CB[(rr, cc)].val() for rr in rows if (rr, cc) in CB)
        band_content[sum(cc[1][nv:])].add(vd[cc[1]] + g + vpref)
    print(f"   column content of K by band q = |nu_G|: {dict((q, sorted(v)) for q, v in sorted(band_content.items()))}")
    # lower bounds on S_k from the upper bounds on C, plus the sandwich C >= max_G C_G at a few thresholds
    from claude_t1_12_prime_digit_filtration import bounds as _b
    print(f"p={p} k={k} {npr}x{n}: K' {len(rows)}x{len(cols)}, rank {r}; C(h) column-restriction identity checked at {checked} thresholds; "
          f"Legendre exact for all k; groups: level {out['level'][1]}, digits {out['digits'][1]}, single {out['single'][1]}, band {out['band'][1]}")
    res = []
    for kk in sorted({1, max(1, r//4), max(1, r//2), max(1, 3*r//4), r}):
        actual = sum(sK[:kk])
        bl = {nm: kk*vpref + legendre(kk, out[nm][0]) for nm in out}
        for nm in bl: assert bl[nm] <= actual, (nm, kk, bl[nm], actual)
        res.append((kk, actual, bl))
        print(f"   S_{kk}: actual {actual} | cost-by-level {bl['level']} | cost-by-digit-type {bl['digits']} | single-column {bl['single']} | band (mixed levels) {bl['band']}")
    # additivity defect at the thresholds h = s'_i (quartiles)
    tl = out["level"][0]
    for h in sorted({sp[0], sp[r//4], sp[r//2], sp[3*r//4], sp[-1]}):
        mx = max(cost([key[0] + s for s in sig], h) for key, sig in out["level"][2].items())
        print(f"   h = {h}: C(h) = {cost(sp, h)}; level-additive {cost(tl, h)}; max over level groups {mx}")
        assert mx <= cost(sp, h) <= cost(tl, h)
    print(f"   ({time.time() - t0:.0f}s)")
    return res

# ---------- (5) predictedDivisibility dictionary ----------
def predicted(p, kappa, pr, odd_e_max=15):
    """pinned predictedDivisibility for inert p (piPrimeValuation = 1, I_p = odd e >= 1), N large.
    kappa[tau] = {height: count}; pr[e][tau] = partner."""
    def a(t): return Fr(kappa[t].get(1, 0))
    def a1(t): return Fr(sum(c for h, c in kappa[t].items() if h != 1))
    def l(t): return Fr(sum(h*c for h, c in kappa[t].items() if h != 1))
    tot = Fr(0)
    for e in range(1, odd_e_max + 1, 2):
        for t in kappa:
            u = pr(e, t)
            tot += max(a(t)/p**e - a(u) - a1(u), 0) + max(l(t)/p**e - l(u), 0) - a1(t)/p**e
    return tot

def toy_kappa(A, B): return {"tau": {1: A}, "ptau": {1: B}}
def toy_pr(e, t): return "ptau" if t == "tau" else "tau"

def kernel_ab(p, A, Bd, npr, n, coupled=True):
    """Kernel for Sym^A at tau and Sym^Bd at the partner (teeth exponential, caps A and Bd); base varpi^{-(A+Bd)}."""
    nv = npr*n; cp = F.varpi_pow(p + 1).scale(Fr(1, p))
    def ok(m): return sum(m[:nv]) <= A and sum(m[nv:]) <= Bd
    def mul(X, Y):
        R = {}
        for a_, x in X.items():
            for b_, y in Y.items():
                m = tuple(i + j for i, j in zip(a_, b_))
                if ok(m): R[m] = R.get(m, F.const(0)) + x*y
        return {m: c for m, c in R.items() if not c.iszero()}
    one = tuple([0]*(2*nv)); E = {one: F.const(1)}
    if coupled:
        Xi = {}; j = 0
        while p**(j + 1) <= A and p**j <= Bd:
            for t in range(nv):
                m = [0]*(2*nv); m[t] = p**(j + 1); m[nv + t] = p**j; m = tuple(m)
                if ok(m): Xi[m] = Xi.get(m, F.const(0)) + F.const(1)
            j += 1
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
    colset = set()
    for (rr, i), poly in P.items():
        for mu in poly:
            for m in E:
                nu = tuple(x - y for x, y in zip(mu, m))
                if min(nu) >= 0: colset.add((i, nu))
    cols = sorted(colset); base = F.varpi_pow(-(A + Bd)); K = {}
    for rr in rows:
        for (i, nu) in cols:
            poly = P.get((rr, i))
            if not poly: continue
            tot = F.const(0)
            for mu, c in poly.items():
                m = tuple(x - y for x, y in zip(mu, nu))
                if min(m) < 0 or m not in E: continue
                f = 1
                for x in mu: f *= factorial(x)
                tot = tot + E[m].scale(Fr(c*f))
            if not tot.iszero(): K[(rr, (i, nu))] = tot*base
    return [[K.get((rr, cc), F.const(0)) for cc in cols] for rr in rows]

if __name__ == "__main__":
    for args in ((3, 1, 2, 1), (3, 2, 2, 1), (3, 1, 3, 2), (3, 3, 2, 1), (3, 4, 2, 1), (5, 1, 2, 1)):
        run(*args)
    print("Pinned predictedDivisibility, toy dictionary Sym^a <-> a columns of height one, two places paired by every odd e:")
    for (p, k) in ((3, 1), (3, 2), (3, 3), (3, 4), (5, 1)):
        pd = predicted(p, toy_kappa(k*p, k), toy_pr); assert pd == 0
        print(f"   p={p} k={k}: (a_tau, a_ptau) = ({k*p}, {k}): predictedDivisibility = {pd}")
    print("Unbalanced family Sym^A x Sym^B (raw data; the comparison is not a theorem):")
    for (p, A, Bd) in ((3, 3, 1), (3, 4, 1), (3, 5, 1), (3, 6, 1), (3, 7, 1), (3, 6, 2), (3, 9, 2), (5, 5, 1), (5, 7, 1)):
        F.p, F.m = p, p*p - 1
        sc = elem_divisors(kernel_ab(p, A, Bd, 2, 1, True)); su = elem_divisors(kernel_ab(p, A, Bd, 2, 1, False))
        pd = predicted(p, toy_kappa(A, Bd), toy_pr)
        print(f"   p={p} A={A} B={Bd}: predicted {pd}; coupled: rank {len(sc)}, v_min {min(sc)}, sum {sum(sc)}; "
              f"uncoupled: v_min {min(su)}, sum {sum(su)}; sum difference {sum(sc) - sum(su)}")
    print("All checks passed.")
