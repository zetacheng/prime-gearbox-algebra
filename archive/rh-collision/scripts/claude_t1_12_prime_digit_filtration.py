"""T1.12 PGIT prime-digit filtration (exploratory; exact in Q(varpi)). Builds on T1.11 (#68): K = pref * (C B) * D_c.
(1) Prime-digit grading: v_p(d_nu) = |nu| - sum_x s_p(nu_x)/(p-1) for d_nu = nu! c^{-|nu|}, v(c) = -(p-2)/(p-1);
    generating function H_p(T,X) = sum_n T^n X^{(p-1)n - s_p(n)} = prod_j sum_{a<p} T^{a p^j} X^{a((p-1)p^j - 1)}.
(2) Distribution of v(d_nu) over the actual column support of K in the toy models.
(3) Lower bounds for the partial sums S_k(K) = s_1 + ... + s_k (sorted increasingly), compared with the truth:
    B1 Lemma E:          k v(pref) + S_k(CB) + k min v(d)
    B2 sorted:           k v(pref) + S_k(CB) + (sum of the k smallest v(d))
    B3 rank-greedy:      k v(pref) + S_k(CB) + (greedy sum under the rank profile R_h = rank of the columns with v(d) <= h)
    B4 p-adic filtered:  s_i(K) >= v(pref) + inf{h : N_h >= i},  N_h := #{i : s_i(CB_{<h}) + min_{<h} v(d) < h}
    (proofs in the note). Exact identity: S_k(K) = k v(pref) + min_{|J|=k} [S_k(CB_J) + sum_{j in J} v(d_j)], checked on the
    smallest model by enumerating all J.
(4) pinned predictedDivisibility for the toy weights, versus v_min(K)."""
import sys, os, itertools, time
from fractions import Fraction as Fr
from math import factorial
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claude_t1_composite_inputs import F, sym_schur, elem_divisors
from claude_t1_10_coupling_absorption import build, kernel
from claude_t1_11_pgit import mfact, cpow

def s_p(n, p):
    s = 0
    while n: s += n % p; n //= p
    return s

def vp_int(n, p):
    v = 0
    while n % p == 0: n //= p; v += 1
    return v

def check_generating_function():
    for p in (3, 5, 7):
        N = p**4
        lhs = Counter({(n, (p - 1)*n - s_p(n, p)): 1 for n in range(N)})
        rhs = Counter({(0, 0): 1})
        for j in range(4):
            new = Counter()
            for (t, x), c in rhs.items():
                for a in range(p): new[(t + a*p**j, x + a*((p - 1)*p**j - 1))] += c
            rhs = new
        assert lhs == rhs
        # v_p(n!) via Legendre, and v(d) formula
        for n in range(N):
            vf = sum(vp_int(m, p) for m in range(1, n + 1))
            assert Fr(n*(p - 2), p - 1) + vf == n - Fr(s_p(n, p), p - 1)
    print("generating function H_p = prod over digits, and v_p(d_n) = n - s_p(n)/(p-1): checked for p = 3, 5, 7, n < p^4")

def setup(p, k, npr, n):
    F.p, F.m = p, p*p - 1
    c = F.varpi_pow(p + 1).scale(Fr(1, p))
    E, _ = build(p, k, npr, n, "teeth")
    K, rows, cols, ins = kernel(p, k, npr, n, E)
    S1, o1, i1 = sym_schur(npr, n, k*p); S2, o2, i2 = sym_schur(npr, n, k)
    Dtot = k*(p + 1)
    Cm = {}; mus = set()
    for (oa, ob) in rows:
        for (ia, ib) in ins:
            A, Bp = S1.get((oa, ia), {}), S2.get((ob, ib), {})
            for ma, ca in A.items():
                for mb, cb in Bp.items():
                    key = ((oa, ob), ((ia, ib), ma + mb)); Cm[key] = Cm.get(key, 0) + ca*cb; mus.add(ma + mb)
    CB = {}
    for r in rows:
        for (i, nu) in cols:
            tot = F.const(0)
            for mu in mus:
                x = Cm.get((r, (i, mu)))
                if not x: continue
                g = tuple(a - b for a, b in zip(mu, nu))
                if min(g) < 0 or g not in E: continue
                tot = tot + (E[g].scale(Fr(mfact(mu), mfact(nu)))*cpow(c, -sum(g))).scale(Fr(x))
            if not tot.iszero(): CB[(r, (i, nu))] = tot
    pref = F.varpi_pow(-Dtot)*cpow(c, Dtot)
    vd = {nu: cpow(c, -sum(nu)).scale(Fr(mfact(nu))).val() for (_, nu) in cols}
    for nu in vd:   # prime-digit formula on the actual support
        assert vd[nu] == sum(nu) - Fr(sum(s_p(x, p) for x in nu), p - 1)
    return K, CB, rows, cols, pref.val(), vd

def mat(D, R, Cc): return [[D.get((r, cc), F.const(0)) for cc in Cc] for r in R]

def rank_field(M):
    """rank over Q(varpi): number of elementary divisors."""
    return len(elem_divisors(M)) if M and M[0] else 0

def bounds(p, k, npr, n, exact_J=False):
    t0 = time.time()
    K, CB, rows, cols, vpref, vd = setup(p, k, npr, n)
    sK = sorted(elem_divisors(mat(K, rows, cols))); r = len(sK)
    sCB = sorted(elem_divisors(mat(CB, rows, cols)))
    dist = Counter(vd[nu] for (_, nu) in cols)
    levels = sorted(dist)
    print(f"p={p} k={k} {npr}x{n}: K {len(rows)}x{len(cols)}, rank {r}; v(d) over the columns: {dict(sorted(dist.items()))}")
    allv = sorted(vd[nu] for (_, nu) in cols)
    assert all(x.val() >= 0 for x in CB.values()), "CB must be integral for B4"
    # rank profile R[h] = rank of the columns with v(d) < h, and per interval (l_j, l_{j+1}] the sorted values
    # t = s(CB_{<=l_j}) + min v(d) used by B4
    R = {}; T = {}
    for j, h in enumerate(levels + [max(levels) + 1]):
        sub = [cc for cc in cols if vd[cc[1]] < h]
        if not sub: R[h] = 0; continue
        e = sorted(elem_divisors(mat(CB, rows, sub))); R[h] = len(e)
        T[j] = [x + min(vd[cc[1]] for cc in sub) for x in e]
    def greedy(kk):
        tot, taken, prev = Fr(0), 0, 0
        for h in levels:
            Rh = R[next(x for x in sorted(R) if x > h)]   # rank of columns with v(d) <= h
            add = min(kk - taken, Rh - prev); tot += add*h; taken += add; prev = Rh
            if taken == kk: break
        return tot
    def b4():
        # #{i : s_i(K) - v(pref) < h} <= N_h := #{t in T_interval : t < h}, hence s_i(K) >= v(pref) + sup{h : N_h < i}.
        out = []
        for i in range(1, r + 1):
            best = levels[0]                       # h <= l_0: no column has v(d) < h, N_h = 0
            for j in range(len(levels)):
                lo = levels[j]; hi = levels[j + 1] if j + 1 < len(levels) else None
                t = T.get(j + 1, [])               # columns with v(d) <= l_j
                if len(t) < i: cand = hi
                elif t[i - 1] > lo: cand = t[i - 1] if hi is None else min(hi, t[i - 1])
                else: cand = None
                if cand is not None and cand > best: best = cand
            out.append(vpref + best)
        return out
    B4 = sorted(b4())
    rows_out = []
    for kk in sorted({1, max(1, r//4), max(1, r//2), max(1, 3*r//4), r}):
        Sk = sum(sK[:kk]); base = kk*vpref + sum(sCB[:kk])
        b1 = base + kk*allv[0]; b2 = base + sum(allv[:kk]); b3 = base + greedy(kk); b4s = sum(B4[:kk])
        assert b1 <= Sk and b2 <= Sk and b3 <= Sk and b4s <= Sk, (kk, Sk, b1, b2, b3, b4s)
        rows_out.append((kk, Sk, b1, b2, b3, b4s))
        print(f"   S_{kk}: actual {Sk} | B1 {b1} | B2 {b2} | B3 {b3} | B4 {b4s}")
    if exact_J:
        for kk in range(1, r + 1):
            best = None
            for J in itertools.combinations(cols, kk):
                e = elem_divisors(mat(CB, rows, list(J)))
                if len(e) < kk: continue
                val = kk*vpref + sum(sorted(e)[:kk]) + sum(vd[cc[1]] for cc in J)
                best = val if best is None or val < best else best
            assert best == sum(sK[:kk]), (kk, best, sum(sK[:kk]))
        print(f"   exact identity S_k(K) = k v(pref) + min_J [S_k(CB_J) + sum_J v(d)] verified for all k = 1..{r}")
    print(f"   ({time.time()-t0:.0f}s)")
    return rows_out

def predicted_divisibility_toy(p, k):
    """pinned predictedDivisibility for the toy weight: a_tau = kp, a_{g tau} = k columns of height one, no other columns,
    two places paired by e = 1 (tau -> g tau -> tau assumed for the toy), so every term (a/p^e - a' - 0)_+ vanishes."""
    a = {"tau": k*p, "gtau": k}; pr = {"tau": "gtau", "gtau": "tau"}
    tot = Fr(0)
    for e in (1, 3, 5):
        for t in a: tot += max(Fr(a[t], p**e) - a[pr[t]], 0)
    return tot

def pivot_columns(M, kk):
    """Min-valuation full pivoting (as in elem_divisors); returns the first kk pivot columns and pivot valuations."""
    M = [row[:] for row in M]; R, Cn = len(M), len(M[0]); rows, cols = list(range(R)), list(range(Cn)); J, pv = [], []
    while rows and cols and len(J) < kk:
        best = None
        for i in rows:
            for j in cols:
                if not M[i][j].iszero():
                    v = M[i][j].val()
                    if best is None or v < best[0]: best = (v, i, j)
        v, i0, j0 = best; J.append(j0); pv.append(v); pinv = M[i0][j0].inv()
        for i in rows:
            if i != i0 and not M[i][j0].iszero():
                f = M[i][j0]*pinv; M[i] = [a - f*b if not b.iszero() else a for a, b in zip(M[i], M[i0])]
        rows.remove(i0); cols.remove(j0)
    return J, pv

def tropical_minor(M):
    """min over row subsets of the min-weight matching of all columns of M (valuations); zero entries excluded."""
    import numpy as np
    from scipy.optimize import linear_sum_assignment
    BIG = 10**6
    W = np.array([[float(x.val()) if not x.iszero() else BIG for x in row] for row in M])
    r, c = linear_sum_assignment(W)
    tot = W[r, c].sum(); assert tot < BIG/2
    return Fr(tot).limit_denominator(10**4)

def decompose(p, k, npr, n, ks):
    """Gap of B3 at k = S_k(K) - B3 split at an optimal column set J* (first k pivot columns of K):
    delta_d = sum_{J*} v(d) - greedy(k) >= 0 (diagonal choice), delta_a = S_k(CB_{J*}) - S_k(CB) >= 0 (alignment),
    delta_a = mu + alpha with mu = S_k(CB_{J*}) - T(J*) >= 0 (minor cancellation, T = tropical k-minor) and
    alpha = T(J*) - S_k(CB) (filtered alignment, either sign). Also the cost at J_CB (CB's own pivot columns)."""
    K, CB, rows, cols, vpref, vd = setup(p, k, npr, n)
    MK, MC = mat(K, rows, cols), mat(CB, rows, cols)
    sK = sorted(elem_divisors(MK)); sCB = sorted(elem_divisors(MC)); r = len(sK)
    levels = sorted(set(vd[nu] for (_, nu) in cols))
    R = {}
    for h in levels:
        sub = [cc for cc in cols if vd[cc[1]] <= h]; R[h] = len(elem_divisors(mat(CB, rows, sub)))
    def greedy(kk):
        tot, taken, prev = Fr(0), 0, 0
        for h in levels:
            add = min(kk - taken, R[h] - prev); tot += add*h; taken += add; prev = R[h]
            if taken == kk: break
        return tot
    for kk in ks(r):
        J, pv = pivot_columns(MK, kk); Jc = [cols[j] for j in J]
        assert sum(pv) == sum(sK[:kk])
        sub = mat(CB, rows, Jc); SJ = sum(sorted(elem_divisors(sub))[:kk]); dJ = sum(vd[cc[1]] for cc in Jc)
        assert kk*vpref + SJ + dJ == sum(sK[:kk])           # J* attains the exact identity
        b3 = kk*vpref + sum(sCB[:kk]) + greedy(kk)
        dd = dJ - greedy(kk); da = SJ - sum(sCB[:kk]); T = tropical_minor(sub); mu = SJ - T; al = T - sum(sCB[:kk])
        assert dd >= 0 and da >= 0 and mu >= 0 and dd + da == sum(sK[:kk]) - b3
        Jcb, _ = pivot_columns(MC, kk); cost_cb = kk*vpref + sum(sCB[:kk]) + sum(vd[cols[j][1]] for j in Jcb)
        print(f"   p={p} k={k} {npr}x{n} S_{kk}: gap(B3) {sum(sK[:kk]) - b3} = diagonal {dd} + alignment {da} "
              f"[cancellation {mu} + filtered alignment {al}]; cost at J_CB {cost_cb} vs actual {sum(sK[:kk])}")

if __name__ == "__main__":
    check_generating_function()
    bounds(3, 1, 2, 1, exact_J=True)
    for args in ((3, 2, 2, 1), (3, 1, 3, 2), (3, 3, 2, 1), (3, 4, 2, 1), (5, 1, 2, 1)):
        bounds(*args)
    for (p, k, npr, n) in ((3, 1, 3, 2), (3, 2, 2, 1), (3, 3, 2, 1)):
        K, CB, rows, cols, vpref, vd = setup(p, k, npr, n)
        vmin = min(x.val() for x in K.values())
        print(f"   toy weight p={p} k={k} {npr}x{n}: pinned predictedDivisibility (in units of v(pi_p)) = {predicted_divisibility_toy(p, k)}; v_min(K) = {vmin}")
    print("Gap decomposition of B3 at an optimal column set J*:")
    for args in ((3, 1, 2, 1), (3, 2, 2, 1), (3, 1, 3, 2), (3, 3, 2, 1), (3, 4, 2, 1), (5, 1, 2, 1)):
        decompose(*args, ks=lambda r: sorted({max(1, r//2), r}))
    print("All checks passed.")
