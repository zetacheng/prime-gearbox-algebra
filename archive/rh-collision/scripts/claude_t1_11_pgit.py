"""T1.11 PGIT (exploratory; exact in Q(varpi)). Starting point: the pure-tooth kernel K_teeth of T1.10 (#67).
(1) Factorization check:  K = varpi^{-|D|} c^{|D|} * C * B * Dc  with
      C_{i',(i,mu)} = [z^mu] S_kappa(z)_{i'i}  (raw Schur coefficients, integral, |mu| = |D|),
      B_{mu,nu}     = [z^{mu-nu}]E * mu!/nu! * c^{-|mu-nu|}  (claim: integral, B_{nu,nu} = 1, E = exp(c Xi_teeth)),
      Dc            = diag(nu! c^{-|nu|}).
(2) Spectra of K, C, C.B and the Lemma E bound s_k(K) >= v(pref) + s_k(C.B) + min v(Dc).
(3) Torus/weight blocks: K_{i',(i,nu)} != 0 only if (wt(i'), -wt(i)) - wt(nu) lies in M = (p+1)<eps_b - eps'_a>;
    check block-diagonality, report block sizes; estimate for an actual shape.
Requires scripts/claude_t1_10_coupling_absorption.py (PR #67) on the same branch."""
import sys, os, time
from fractions import Fraction as Fr
from math import factorial
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claude_t1_composite_inputs import F, sym_schur, elem_divisors
from claude_t1_10_coupling_absorption import build, kernel
from claude_t1_9_functorial_spectra import weyl_dim

def mfact(m):
    r = 1
    for x in m: r *= factorial(x)
    return r

def cpow(c, e):
    r = F.const(1); b = c if e >= 0 else c.inv()
    for _ in range(abs(e)): r = r*b
    return r

def weight_n(m, npr, n):
    """weights of a monomial in z_{(b,a)} (one place block of npr*n variables): (row weights in Z^npr, column weights in Z^n)."""
    wr, wc = [0]*npr, [0]*n
    for idx, e in enumerate(m):
        b, a = divmod(idx, n); wr[b] += e; wc[a] -= e
    return wr, wc

def run(p, k, npr, n, mode="teeth", blocks=True):
    F.p, F.m = p, p*p - 1; nv = npr*n
    c = F.varpi_pow(p + 1).scale(Fr(1, p))
    E, _ = build(p, k, npr, n, mode)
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
    Bm = {}; minv = None; diag_ok = True
    for (i, nu) in cols:
        for mu in mus:
            g = tuple(a - b for a, b in zip(mu, nu))
            if min(g) < 0 or g not in E: continue
            val = E[g].scale(Fr(mfact(mu), mfact(nu)))*cpow(c, -sum(g)); Bm[(mu, nu)] = val
            v = val.val(); minv = v if minv is None or v < minv else minv
            if mu == nu and not (val - F.const(1)).iszero(): diag_ok = False
    pref = F.varpi_pow(-Dtot)*cpow(c, Dtot); bad = 0
    Dc = {nu: cpow(c, -sum(nu)).scale(Fr(mfact(nu))) for (_, nu) in cols}
    CB = {}
    for r in rows:
        for (i, nu) in cols:
            tot = F.const(0)
            for mu in mus:
                x = Cm.get((r, (i, mu))); y = Bm.get((mu, nu))
                if x and y is not None: tot = tot + y.scale(Fr(x))
            if not tot.iszero(): CB[(r, (i, nu))] = tot
            if not (pref*tot*Dc[nu] - K.get((r, (i, nu)), F.const(0))).iszero(): bad += 1
    mat = lambda D, R, Cc: [[D.get((r, cc), F.const(0)) for cc in Cc] for r in R]
    mucols = sorted({(i, mu) for (_, (i, mu)) in Cm})
    sK = elem_divisors(mat(K, rows, cols)); sC = elem_divisors([[F.const(Cm.get((r, cc), 0)) for cc in mucols] for r in rows])
    sCB = elem_divisors(mat(CB, rows, cols))
    vD = [Dc[nu].val() for (_, nu) in cols]
    # upper bound: the columns nu = mu (|mu| = |D|) of K are varpi^{-|D|} * P_mu * mu! (E_0 = 1), a sub-lattice of K's columns
    sub = elem_divisors([[ (F.varpi_pow(-Dtot)).scale(Fr(Cm.get((r, cc), 0)*mfact(cc[1]))) for cc in mucols] for r in rows])
    up_ok = len(sub) == len(sK) and all(a <= b for a, b in zip(sorted(sK), sorted(sub)))
    lb = sum(pref.val() + x + min(vD) for x in sCB)
    print(f"p={p} k={k} {npr}x{n} [{mode}]: K {len(rows)}x{len(cols)} | B integral {minv >= 0}, unit diagonal {diag_ok} | "
          f"K = pref*C*B*Dc entrywise: {bad == 0}")
    print(f"   s(C) = {dict(sorted(Counter(sC).items()))};  s(C*B) = s(C): {Counter(sC) == Counter(sCB)};  s(K) = {dict(sorted(Counter(sK).items()))}")
    print(f"   v(pref) = {pref.val()}, v(Dc) in [{min(vD)}, {max(vD)}];  Lemma E bound on sum s(K): {lb};  actual {sum(sK)};  slack {sum(sK) - lb}")
    print(f"   upper bound s_k(K) <= s_k(varpi^-|D| * P * diag(mu!)) (uncoupled columns): holds {up_ok}; sum of upper bound {sum(sub)} vs actual {sum(sK)}")
    assert bad == 0 and minv >= 0 and diag_ok and Counter(sC) == Counter(sCB) and up_ok
    if blocks:
        q = p + 1
        def key_row(r):
            (oa, ob) = r; w = [x + y for x, y in zip(oa, ob)]
            v = w + [0]*n; return (tuple(x % q for x in v), sum(v))
        def key_col(i, nu):
            (ia, ib) = i; wi = [x + y for x, y in zip(ia, ib)]
            r1, c1 = weight_n(nu[:nv], npr, n); r2, c2 = weight_n(nu[nv:], npr, n)
            v = [a + b for a, b in zip(r1, r2)] + [wi[a] + c1[a] + c2[a] for a in range(n)]
            return (tuple(x % q for x in v), sum(v))
        bad_block = sum(1 for (r, cc) in K if key_row(r) != key_col(*cc))
        R = defaultdict(int); Cc = defaultdict(int)
        for r in rows: R[key_row(r)] += 1
        for cc in cols: Cc[key_col(*cc)] += 1
        sizes = sorted(((R[kk], Cc.get(kk, 0)) for kk in R), reverse=True)
        print(f"   torus blocks (weights mod (p+1) and total): entries outside blocks {bad_block}; {len(R)} row classes; largest blocks (rows, cols) {sizes[:4]}")
        assert bad_block == 0
    return sK

def actual_shape_estimate():
    # r = 2, m = 2: k = 1, t = 10, gap 512; stage j = 2: rank n_2 = 23 output, n_1 = 12 input; output weight rows (a + 501, 501^11)
    for p in (3, 7):
        for a in (1, 1000):
            shape = [a + 501] + [501]*11
            d = weyl_dim(shape, 23); classes = (p + 1)**(23 + 12 - 1)
            print(f"   actual shape r=2, stage j=2, one place, a={a}, p={p}: dim S_lambda(C^23) ~ 10^{len(str(d))-1}; "
                  f"at most (p+1)^(n+n'-1) = 10^{len(str(classes))-1} weight classes, so some block has >= 10^{len(str(d//classes))-1} rows")

if __name__ == "__main__":
    t0 = time.time()
    for args in ((3, 1, 2, 1), (3, 2, 2, 1), (3, 1, 3, 2), (3, 3, 2, 1), (3, 4, 2, 1), (5, 1, 2, 1)):
        run(*args)
    run(3, 1, 3, 2, mode="full", blocks=False)
    actual_shape_estimate()
    print(f"All checks passed. ({time.time()-t0:.0f}s)")
