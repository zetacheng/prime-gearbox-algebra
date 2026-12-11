"""P1 check (Prime Gearbox Algebra): test a stated formula, not a search for one.

Claim (ChatGPT; proofs reviewed in explorations/prime-gearbox-algebra-literature-map.md, section 4):
for v(a) < 1/(p-1),  v_p([Y^n] exp(a * sum_{j>=0} Y^{p^j})) = n v(a) - v_p(n!),
the unique term of least valuation is a^n/n!, and [Y^n] = (a^n/n!)(1 + r) with
v(r) >= 1 - (p-1) v(a) for n >= p (r = 0 for n < p), with equality attained at n = p.
With v(a) = -eps, eps = (p-2)/(p-1): the valuation is -n + s_p(n)/(p-1).
Controls: v(a) >= 0 (the formula is not claimed there), and the exponential Dieudonne-Dwork criterion
for a in Q_p: exp(a S) is integral iff G(X^p) - pG(X) in pXZ_p[[X]] iff a in pZ_p.
Exact arithmetic in Q(varpi), varpi^(p^2-1) = -p (v(varpi) = 1/(p^2-1)); fixed seed."""
import sys, os, random
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claude_t1_composite_inputs import F

def vp_fact(n, p):
    v, q = 0, p
    while q <= n: v += n // q; q *= p
    return v

def digit_sum(n, p):
    s = 0
    while n: s += n % p; n //= p
    return s

def coeffs(a, p, N):
    """[Y^n] exp(a sum_j Y^{p^j}) for n <= N, as product over j of exp(a Y^{p^j})."""
    res = [F.const(0) for _ in range(N + 1)]; res[0] = F.const(1)
    q = 1
    while q <= N:
        fac = [F.const(0) for _ in range(N + 1)]
        term = F.const(1); k = 0
        while k*q <= N:
            fac[k*q] = term
            k += 1; term = (term*a).scale(Fr(1, k))
        new = [F.const(0) for _ in range(N + 1)]
        for i, x in enumerate(res):
            if x.iszero(): continue
            for j in range(0, N + 1 - i, q):
                if not fac[j].iszero(): new[i + j] = new[i + j] + x*fac[j]
        res = new; q *= p
    return res

def pw(x, n):
    r = F.const(1)
    for _ in range(n): r = r*x
    return r

def check_negative(p, k, N, rnd):
    """a = u * varpi^(-k), v(a) = -k/m (k may be <= 0), u a random rational p-unit; requires v(a) < 1/(p-1)."""
    F.p, F.m = p, p*p - 1
    u = Fr(rnd.randrange(1, 10**4)*p + rnd.randrange(1, p), rnd.randrange(1, 10**4)*p + rnd.randrange(1, p))
    a = F.const(u)*F.varpi_pow(-k); va = Fr(-k, F.m); assert a.val() == va
    c = coeffs(a, p, N); worst_gap = None
    for n in range(N + 1):
        pred = n*va - vp_fact(n, p)
        assert c[n].val() == pred, (p, k, n, c[n].val(), pred)
        lead = pw(a, n).scale(Fr(1, 1)); 
        from math import factorial
        lead = lead.scale(Fr(1, factorial(n)))
        r = c[n]*lead.inv() - F.const(1)
        if n >= p:
            g = r.val() if not r.iszero() else None
            assert g is not None and g >= 1 - (p - 1)*va, (p, k, n, g)
            worst_gap = g if worst_gap is None or g < worst_gap else worst_gap
        else:
            assert r.iszero()
    assert worst_gap == 1 - (p - 1)*va, (p, k, worst_gap)   # equality attained (at n = p)
    return va, worst_gap

def main():
    rnd = random.Random(20261207)
    plan = [(3, 60), (5, 40), (7, 30)]
    for p, N in plan:
        m = p*p - 1; eps_k = (p - 2)*(p + 1)          # v(varpi^-eps_k) = -(p-2)/(p-1) = -eps
        for k in (eps_k, 1, m - 1, m + 3, 0, -1, -p):     # v(a) = -k/m; k = 0, -1, -p give v(a) = 0 and 0 < v(a) < 1/(p-1)
            va, g = check_negative(p, k, N, rnd)
            tag = " (= -eps)" if k == eps_k else ""
            print(f"p={p} v(a)={va}{tag}: formula n v(a) - v(n!) holds for n <= {N}; leading term unique; min residue gap {g} = 1 - (p-1) v(a)")
        # boundary v(a) = 1/(p-1): the proof gives only Delta >= 0; record what happens, no claim
        F.p, F.m = p, m
        a = F.const(Fr(1))*F.varpi_pow(p + 1); c = coeffs(a, p, N)
        from math import factorial
        bad = [n for n in range(N + 1) if c[n].iszero() or c[n].val() != n*Fr(1, p - 1) - vp_fact(n, p)]
        print(f"   boundary v(a) = 1/(p-1) (a = varpi^(p+1)): formula fails at {len(bad)} of {N+1} n (first: {bad[:4]}) -- outside the theorem")
        F.p, F.m = p, m
        for n in range(N + 1):   # closed form at v(a) = -eps
            assert n*Fr(-(p - 2), p - 1) - vp_fact(n, p) == -n + Fr(digit_sum(n, p), p - 1)
        print(f"p={p}: n(-eps) - v(n!) = -n + s_p(n)/(p-1) checked for n <= {N}")
        # controls with a in Q_p
        for a_val, name in ((Fr(1), "a = 1 (v = 0)"), (Fr(p), "a = p (v = 1)"), (Fr(p, p + 1), "a = p/(p+1) (v = 1)"), (Fr(1, p + 1), "a = 1/(p+1) (v = 0)")):
            c = coeffs(F.const(a_val), p, N)
            integral = all(x.val() is None or x.iszero() or x.val() >= 0 for x in c)
            dd = (a_val.numerator % p == 0)          # Dieudonne-Dwork: integral iff a in pZ_p
            fails = [n for n in range(N + 1) if not c[n].iszero() and c[n].val() != n*Fr(0 if a_val.numerator % p else 1) - vp_fact(n, p)]
            print(f"   control {name}: integral up to n={N}: {integral} (DD predicts {dd}); formula n v(a) - v(n!) fails at {len(fails)} of {N+1} n (first: {fails[:3]}); v(a) = 0 is covered by the theorem, v(a) = 1 is not")
            assert integral == dd
    print("All checks passed.")

if __name__ == "__main__":
    main()
