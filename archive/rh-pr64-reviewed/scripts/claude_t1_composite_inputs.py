"""Two-layer composite models on an admissible rank chain 1 -> 2 -> 3 (exploratory, exact in Q(varpi)).

Layer 1 (prev): Hom(C^1, C^2) (2x1 matrices), layer 2 (last): Hom(C^2, C^3) (3x2 matrices).
Same column data at both layers (height-1 columns only): weight Sym^{kp} at tau, Sym^k at g tau.
Schur matrix of z (n' x n) on Sym^a: entry (alpha', alpha) = coefficient of x^{alpha'} in prod_c (sum_b z_{bc} x_b)^{alpha_c}.
Coupling at each layer: C = sum_{coordinates (b,c)} z_{tau,bc}^p z_{gtau,bc}  (k < p).
K_layer[i', (i, nu)] = sum_mu P_{i' i}[mu] mu! varpi^{-|mu|} [z^{mu-nu}] exp(c'C).
Composite (data-independent restriction of the last layer to the image lattice of the previous layer):
    K_comp[i', (nu_last, nu_prev)] = sum_i K_last[i', (i, nu_last)] * K_prev[i, (0, nu_prev)].
Reports absolute elementary divisors, row minima, rank, and relative gain, for K_last (all inputs) and K_comp.
"""
from fractions import Fraction as Fr
from math import factorial
import itertools, sys

def vrat(x, p):
    if x == 0: return None
    n, d, v = x.numerator, x.denominator, 0
    while n % p == 0: n //= p; v += 1
    while d % p == 0: d //= p; v -= 1
    return v

class F:
    """Elements of Q(varpi), varpi^m = -p, m = q-1; stored as list of m Fractions."""
    p = m = None
    __slots__ = ("c",)
    def __init__(self, c): self.c = c
    @classmethod
    def const(cls, a): c = [Fr(0)]*cls.m; c[0] = Fr(a); return cls(c)
    @classmethod
    def varpi_pow(cls, e):
        # varpi^e for integer e (may be negative): varpi^{m} = -p
        qd, r = divmod(e, cls.m)
        c = [Fr(0)]*cls.m; c[r] = Fr(-cls.p)**qd
        return cls(c)
    def __add__(s, o): return F([a + b for a, b in zip(s.c, o.c)])
    def __sub__(s, o): return F([a - b for a, b in zip(s.c, o.c)])
    def __mul__(s, o):
        m, p = F.m, F.p
        r = [Fr(0)]*(2*m)
        for i, a in enumerate(s.c):
            if a:
                for j, b in enumerate(o.c):
                    if b: r[i + j] += a*b
        out = r[:m]
        for i in range(m, 2*m): out[i - m] -= p*r[i]
        return F(out)
    def scale(s, a): return F([x*a for x in s.c])
    def iszero(s): return all(x == 0 for x in s.c)
    def val(s):
        best = None
        for i, a in enumerate(s.c):
            if a:
                v = vrat(a, F.p) + Fr(i, F.m)
                best = v if best is None or v < best else best
        return best
    def inv(s):
        # solve s * t = 1 via linear system over Q (m x m)
        m = F.m
        cols = []
        for j in range(m):
            e = [Fr(0)]*m; e[j] = Fr(1)
            cols.append((s*F(e)).c)
        A = [[cols[j][i] for j in range(m)] + [Fr(1 if i == 0 else 0)] for i in range(m)]
        for c in range(m):
            piv = next(r for r in range(c, m) if A[r][c] != 0)
            A[c], A[piv] = A[piv], A[c]
            pv = A[c][c]; A[c] = [x/pv for x in A[c]]
            for r in range(m):
                if r != c and A[r][c] != 0:
                    f = A[r][c]; A[r] = [x - f*y for x, y in zip(A[r], A[c])]
        return F([A[i][m] for i in range(m)])

def elem_divisors(M):
    """Valuations of elementary divisors of a matrix over Q(varpi) (valuation ring pivoting)."""
    M = [row[:] for row in M]
    R, C = len(M), len(M[0])
    out = []
    rows, cols = list(range(R)), list(range(C))
    while rows and cols:
        best = None
        for i in rows:
            for j in cols:
                if not M[i][j].iszero():
                    v = M[i][j].val()
                    if best is None or v < best[0]: best = (v, i, j)
        if best is None: break
        v, i0, j0 = best
        out.append(v)
        pinv = M[i0][j0].inv()
        for i in rows:
            if i != i0 and not M[i][j0].iszero():
                f = M[i][j0]*pinv
                M[i] = [a - f*b if not b.iszero() else a for a, b in zip(M[i], M[i0])]
        rows.remove(i0); cols.remove(j0)
    return out

def exp_coeffs(p, k):
    """[z^d] exp(c' * sum_j H^{p^j}) for d up to profile (kp, kp | k, k); H = x1^p y1 + x2^p y2 (char-0 powers).
    Monomials as tuples (a1, a2, g1, g2)."""
    cp = F.varpi_pow(p + 1).scale(Fr(1, p))
    cap = (k*p, k*p, k, k)
    def mul(A, B):
        R = {}
        for ma, ca in A.items():
            for mb, cb in B.items():
                mm = tuple(x + y for x, y in zip(ma, mb))
                if all(x <= c for x, c in zip(mm, cap)):
                    R[mm] = R.get(mm, F.const(0)) + ca*cb
        return R
    H = {(p, 0, 1, 0): F.const(1), (0, p, 0, 1): F.const(1)}
    C = {}
    j = 0
    while (p + 1)*p**j <= k*(p + 1):
        Hp = {(0, 0, 0, 0): F.const(1)}
        for _ in range(p**j): Hp = mul(Hp, H)
        for mm, cc in Hp.items(): C[mm] = C.get(mm, F.const(0)) + cc
        j += 1
    X = {mm: cc*cp for mm, cc in C.items()}            # c' C
    E = {(0, 0, 0, 0): F.const(1)}; term = {(0, 0, 0, 0): F.const(1)}
    n = 1
    while term:
        term = {mm: cc.scale(Fr(1, n)) for mm, cc in mul(term, X).items()}
        term = {mm: cc for mm, cc in term.items() if not cc.iszero()}
        for mm, cc in term.items(): E[mm] = E.get(mm, F.const(0)) + cc
        n += 1
    return E


def mono_list(nvars, deg):
    return [m for m in itertools.product(range(deg + 1), repeat=nvars) if sum(m) == deg]

def pmul(A, B):
    R = {}
    for ma, ca in A.items():
        for mb, cb in B.items():
            m = tuple(x + y for x, y in zip(ma, mb)); R[m] = R.get(m, 0) + ca*cb
    return {m: c for m, c in R.items() if c}

def sym_schur(npr, n, a):
    """Sym^a(C^n) -> Sym^a(C^{n'}) for z of size n' x n; variables z_{bc} indexed b*n + c.
    Returns dict (alpha', alpha) -> polynomial in the n'*n variables, plus index lists."""
    nv = npr*n
    outs, ins = mono_list(npr, a), mono_list(n, a)
    # poly in (x_b) with coefficients polys in z: represent as dict over (xexp, zexp)
    M = {}
    for alpha in ins:
        cur = {((0,)*npr, (0,)*nv): 1}
        for c in range(n):
            lin = {}
            for b in range(npr):
                xe = [0]*npr; xe[b] = 1; ze = [0]*nv; ze[b*n + c] = 1
                lin[(tuple(xe), tuple(ze))] = 1
            for _ in range(alpha[c]):
                new = {}
                for (xa, za), ca in cur.items():
                    for (xb, zb), cb in lin.items():
                        key = (tuple(x + y for x, y in zip(xa, xb)), tuple(x + y for x, y in zip(za, zb)))
                        new[key] = new.get(key, 0) + ca*cb
                cur = new
        for (xe, ze), c in cur.items():
            M.setdefault((xe, alpha), {})
            M[(xe, alpha)][ze] = M[(xe, alpha)].get(ze, 0) + c
    return M, outs, ins

def layer_K(p, k, npr, n):
    """Universal matrix of one layer: places tau (Sym^{kp}) and g tau (Sym^k)."""
    nv = npr*n
    S1, o1, i1 = sym_schur(npr, n, k*p)
    S2, o2, i2 = sym_schur(npr, n, k)
    rows = [(a, b) for a in o1 for b in o2]
    ins = [(a, b) for a in i1 for b in i2]
    cp = F.varpi_pow(p + 1).scale(Fr(1, p))
    def expc(d):
        dt, dg = d[:nv], d[nv:]
        if any(x < 0 for x in d) or any(dt[t] != p*dg[t] for t in range(nv)): return None
        c = F.const(1)
        for _ in range(sum(dg)): c = c*cp
        den = 1
        for x in dg: den *= factorial(x)
        return c.scale(Fr(1, den))
    P = {}
    for (oa, ob) in rows:
        for (ia, ib) in ins:
            A, B = S1.get((oa, ia), {}), S2.get((ob, ib), {})
            if A and B:
                P[(oa, ob), (ia, ib)] = {ma + mb: ca*cb for ma, ca in A.items() for mb, cb in B.items()}
    colset = set()
    for (ip, i), poly in P.items():
        for mu in poly:
            for asum in itertools.product(*[range(mu[nv + t] + 1) for t in range(nv)]):
                nu = list(mu); ok = True
                for t in range(nv):
                    nu[t] -= p*asum[t]; nu[nv + t] -= asum[t]
                    if nu[t] < 0: ok = False
                if ok: colset.add((i, tuple(nu)))
    cols = sorted(colset)
    base = F.varpi_pow(-k*(p + 1))
    K = {}
    for ip in rows:
        for (i, nu) in cols:
            tot = F.const(0)
            for mu, c in P.get((ip, i), {}).items():
                e = expc(tuple(x - y for x, y in zip(mu, nu)))
                if e is None: continue
                mf = 1
                for x in mu: mf *= factorial(x)
                tot = tot + e.scale(Fr(c*mf))
            if not tot.iszero(): K[ip, (i, nu)] = base*tot
    return K, rows, ins, cols

def to_matrix(K, rows, cols):
    M = [[K.get((r, c), F.const(0)) for c in cols] for r in rows]
    keep = [j for j in range(len(cols)) if any(not M[i][j].iszero() for i in range(len(rows)))]
    return [[r[j] for j in keep] for r in M]

def stats(M, p):
    s = elem_divisors(M)
    mins = sorted(min(x.val() for x in r if not x.iszero()) for r in M if any(not x.iszero() for x in r))
    eps = 1 - Fr(1, p - 1)
    g = (sum(s) - sum(mins))/eps if len(s) == len(mins) else None
    return s, mins, g

def fmt(v):
    from collections import Counter
    c = Counter(v); return ", ".join(f"{x}(x{c[x]})" for x in sorted(c))

EXPECTED = {  # (p, k): (gain_prev, gain_last, gain_comp, eldiv_last, eldiv_comp) as multisets
    (3, 1): (1, 0, 0, {Fr(-1, 2): 30}, {Fr(0): 30}),
    (3, 2): (9, 57, 0, {Fr(-1, 2): 30, Fr(0): 138}, {Fr(1, 2): 168}),
}

def run(p, k):
    from collections import Counter
    F.p, F.m = p, p*p - 1
    Kp, rp, ip_, cp_ = layer_K(p, k, 2, 1)
    Kl, rl, il, cl = layer_K(p, k, 3, 2)
    assert set(rp) == set(il)
    Mp, Ml = to_matrix(Kp, rp, cp_), to_matrix(Kl, rl, cl)
    nu_last = sorted({nu for (i, nu) in cl})
    comp = {}
    for ipr in rl:
        for nl in nu_last:
            for pc in cp_:
                tot = F.const(0)
                for i in il:
                    a = Kl.get((ipr, (i, nl))); b = Kp.get((i, pc))
                    if a is not None and b is not None: tot = tot + a*b
                if not tot.iszero(): comp[ipr, (nl, pc)] = tot
    Mc = to_matrix(comp, rl, sorted({c for (_, c) in comp}))
    res = {}
    for name, M in (("prev", Mp), ("last", Ml), ("comp", Mc)):
        s, mins, g = stats(M, p)
        res[name] = (s, mins, g, (len(M), len(M[0])))
        print(f"p={p} k={k} {name}: dims {len(M)}x{len(M[0])} rank {len(s)} gain {g} eps")
        print(f"     elementary divisors: {fmt(s)}")
        print(f"     row minima         : {fmt(mins)}", flush=True)
    vmin_prev = min(min(x.val() for x in r if not x.iszero()) for r in Mp)
    bound = sum(res["last"][0]) + len(res["last"][0])*vmin_prev
    print(f"     Lemma E bound for sum of composite divisors: {bound}; actual: {sum(res['comp'][0])}; excess {sum(res['comp'][0]) - bound}")
    e = EXPECTED[(p, k)]
    assert (res["prev"][2], res["last"][2], res["comp"][2]) == e[:3]
    assert Counter(res["last"][0]) == Counter(e[3]) and Counter(res["comp"][0]) == Counter(e[4])

if __name__ == "__main__":
    run(3, 1)
    if "--full" in sys.argv:   # about 15 minutes
        run(3, 2)
    print("All checks passed.")
