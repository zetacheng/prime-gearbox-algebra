"""T1.9: valuation spectra of functorial matrices (tensor, exterior, symmetric, Schur) over Z_(p).
Theorem (note §1): for a polynomial functor F with a GL_n(O)-stable integral form and A with Smith valuations s,
the elementary-divisor valuations of F(A) are the weights <chi, s> (with multiplicity), i.e. G_{F(A)} = char_F(X^{s_1},...).
This script checks the statement exactly on random integer matrices (fixed seed) and checks compressed invariants."""
import itertools, random, sys
from fractions import Fraction as Fr
from collections import Counter
from math import comb, factorial, prod

P = 3

def vp(x, p=P):
    x = Fr(x)
    if x == 0: return None
    n, d, v = x.numerator, x.denominator, 0
    while n % p == 0: n //= p; v += 1
    while d % p == 0: d //= p; v -= 1
    return v

def eds(M):
    """p-adic elementary-divisor valuations of a rational matrix (list of rows); zeros omitted."""
    M = [[Fr(x) for x in r] for r in M]
    R, C = len(M), len(M[0]) if M else 0
    out = []; rows = list(range(R)); cols = list(range(C))
    while rows and cols:
        best = None
        for i in rows:
            for j in cols:
                if M[i][j] != 0:
                    v = vp(M[i][j])
                    if best is None or v < best[0]: best = (v, i, j)
        if best is None: break
        v, i0, j0 = best; out.append(v); piv = M[i0][j0]
        for i in rows:
            if i != i0 and M[i][j0] != 0:
                f = M[i][j0] / piv
                for j in cols: M[i][j] -= f*M[i0][j]
        rows.remove(i0); cols.remove(j0)
    return sorted(out)

def matmul(A, B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]

def rand_unimod(n, rnd):
    while True:
        U = [[rnd.randint(-5, 5) for _ in range(n)] for _ in range(n)]
        if vp(det(U)) == 0: return U

def det(M):
    M = [[Fr(x) for x in r] for r in M]; n = len(M); d = Fr(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] != 0), None)
        if piv is None: return Fr(0)
        if piv != c: M[c], M[piv] = M[piv], M[c]; d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c]/M[c][c]
            for j in range(c, n): M[r][j] -= f*M[c][j]
    return d

def rand_with_spectrum(nr, nc, s, rnd):
    D = [[0]*nc for _ in range(nr)]
    for i, v in enumerate(s): D[i][i] = P**v
    return matmul(matmul(rand_unimod(nr, rnd), D), rand_unimod(nc, rnd))

# ---- functors on matrices (integral forms with weight bases)
def kron(A, B): return [[a*b for a in ra for b in rb] for ra in A for rb in B]

def exterior(A, k):
    R = list(itertools.combinations(range(len(A)), k)); C = list(itertools.combinations(range(len(A[0])), k))
    return [[det([[A[i][j] for j in J] for i in I]) for J in C] for I in R]

def sym(A, k):
    """Sym^k on the monomial lattice: entry (a', a) = coeff of x^{a'} in prod_c (sum_b A_bc x_b)^{a_c}."""
    nr, nc = len(A), len(A[0])
    def mons(n): return [m for m in itertools.product(range(k + 1), repeat=n) if sum(m) == k]
    R, C = mons(nr), mons(nc)
    def polymul(p1, p2):
        out = {}
        for a, x in p1.items():
            for b, y in p2.items():
                e = tuple(i + j for i, j in zip(a, b)); out[e] = out.get(e, 0) + x*y
        return out
    M = []
    cols = []
    for a in C:
        poly = {tuple([0]*nr): 1}
        for c, e in enumerate(a):
            lin = {tuple(1 if i == b else 0 for i in range(nr)): A[b][c] for b in range(nr)}
            for _ in range(e): poly = polymul(poly, lin)
        cols.append(poly)
    return [[cols[j].get(ap, 0) for j in range(len(C))] for ap in R]

# ---- predicted spectra
def weights_ssyt(shape, n):
    """weights (as tuples) of all SSYT of the given shape (row lengths) with entries 1..n (brute force)."""
    cells = [(r, c) for r, L in enumerate(shape) for c in range(L)]
    res = []
    def rec(idx, T):
        if idx == len(cells): res.append(tuple(sum(1 for v in T.values() if v == i) for i in range(n))); return
        r, c = cells[idx]
        lo = 0
        if c > 0: lo = max(lo, T[(r, c - 1)])
        if r > 0: lo = max(lo, T[(r - 1, c)] + 1)
        for v in range(lo, n): T[(r, c)] = v; rec(idx + 1, T); del T[(r, c)]
    rec(0, {}); return res

def pred(weights, s):
    """spectrum {<w, s>} ignoring weights that use a zero singular value (index >= len(s))."""
    out = []
    for w in weights:
        if any(w[i] for i in range(len(s), len(w))): continue
        out.append(sum(a*b for a, b in zip(w, s)))
    return sorted(out)

def check(name, got, want):
    ok = Counter(got) == Counter(want)
    print(f"  {name}: {'OK' if ok else 'FAIL'} ({len(got)} divisors)"); assert ok

def main():
    rnd = random.Random(20261208)
    print(f"p = {P}")
    for trial in range(3):
        n = 3; s = sorted(rnd.choice([0, 1, 2, 4]) for _ in range(n))
        A = rand_with_spectrum(n, n, s, rnd)
        assert eds(A) == sorted(s)
        t = sorted(rnd.choice([0, 1, 3, 5]) for _ in range(2)); B = rand_with_spectrum(2, 2, t, rnd)
        print(f"trial {trial}: spectrum(A) = {s}, spectrum(B) = {t}")
        check("A (x) B  = all s_i + t_j", eds(kron(A, B)), sorted(a + b for a in s for b in t))
        for k in (1, 2, 3):
            check(f"Lambda^{k} A = e_{k}", eds(exterior(A, k)), sorted(sum(c) for c in itertools.combinations(s, k)))
        for k in (2, 3, 4):
            check(f"Sym^{k} A (monomial lattice) = h_{k}", eds(sym(A, k)), sorted(sum(c) for c in itertools.combinations_with_replacement(s, k)))
        for a in (1, 2):
            got = eds(sym(exterior(A, 2), a))
            check(f"Sym^{a}(Lambda^2 A) = s_({a},{a}) via SSYT", got, pred(weights_ssyt((a, a), 3), s))
    # rank-deficient rectangular case
    s = [0, 1]; A = rand_with_spectrum(3, 3, s, rnd)        # rank 2 in 3x3
    print(f"rank-deficient 3x3, spectrum {s} (+ zero)")
    check("Sym^3 A", eds(sym(A, 3)), pred([m for m in itertools.product(range(4), repeat=3) if sum(m) == 3], s))
    check("Lambda^2 A", eds(exterior(A, 2)), pred([tuple(1 if i in c else 0 for i in range(3)) for c in itertools.combinations(range(3), 2)], s))
    # compressed invariants: count = dim, sum = |lambda| dim / n * sum(s), min / max by sorted pairing
    for shape, s in (((3, 1), [0, 1, 2]), ((2, 2), [0, 0, 3]), ((4, 2, 1), [1, 1, 2]), ((5, 5, 2), [0, 2, 2])):
        n = len(s); W = pred(weights_ssyt(shape, n), s)
        dim = weyl_dim(shape, n); tot = Fr(sum(shape)*dim, n)*sum(s)
        lo = sum(a*b for a, b in zip(sorted(shape, reverse=True), sorted(s)))
        hi = sum(a*b for a, b in zip(sorted(shape, reverse=True), sorted(s, reverse=True)))
        ok = (len(W), sum(W), min(W), max(W)) == (dim, tot, lo, hi)
        print(f"  compressed invariants shape {shape}, s = {s}: dim {dim}, sum {tot}, min {lo}, max {hi}: {'OK' if ok else 'FAIL'}"); assert ok
    # composite counterexample: equal spectra, different composites (alignment matters)
    A = [[1, 0], [0, P]]; B1 = [[P, 0], [0, 1]]; B2 = [[1, 0], [0, P]]
    assert eds(B1) == eds(B2) == [0, 1]
    print(f"  composite: spectra A, B1, B2 = {eds(A)}, {eds(B1)}, {eds(B2)}; A B1 -> {eds(matmul(A, B1))}, A B2 -> {eds(matmul(A, B2))}")
    assert eds(matmul(A, B1)) == [1, 1] and eds(matmul(A, B2)) == [0, 2]
    # cross terms of (sum_x g_x)^(p^j): every non-pure multinomial coefficient is divisible by p (Kummer), exact valuation
    for j in (1, 2):
        q = P**j
        for kk in itertools.product(range(q + 1), repeat=3):
            if sum(kk) != q or max(kk) == q: continue
            mult = factorial(q) // prod(factorial(x) for x in kk)
            v = vp(mult); dsum = sum(digit_sum(x) for x in kk)
            assert v == (dsum - 1)//(P - 1) and v >= 1
    print(f"  cross terms of (g_1+g_2+g_3)^(p^j), j = 1, 2: every non-pure multinomial has v_p = (sum s_p(k) - 1)/(p-1) >= 1: OK")
    # compression demo at an actual shape (r = 2, m = 2: k = 1, t = 10, gap 512): stage j = 2 has rank n = 23 and
    # columns of height 1 (a of them) and 512 - 11 = 501 columns of height 12. Weyl dimension via the closed formula only.
    for a in (1, 10, 1000):
        shape = [a + 501]*1 + [501]*11
        print(f"  actual-shape demo (r=2, j=2, n=23): a = {a}: dim S_lambda = 10^{len(str(weyl_dim(shape, 23))) - 1} (approx), computed by the Weyl formula without expanding")
    print("All checks passed.")

def digit_sum(n):
    s = 0
    while n: s += n % P; n //= P
    return s

def weyl_dim(shape, n):
    lam = list(shape) + [0]*(n - len(shape))
    num = prod(lam[i] - lam[j] + j - i for i in range(n) for j in range(i + 1, n))
    den = prod(j - i for i in range(n) for j in range(i + 1, n))
    return num // den

if __name__ == "__main__":
    main()
