"""T1.14 PGA structural divisibility vs the pinned proof of norm_jet_minorProd_le_of_isChargeExponent (exploratory, exact).
Units: v(p) = 1.  Inert p: rho = v(varpi) = 1/(p^2-1), gamma_p = 1/(p-1) - rho = p/(p^2-1), v(pi_p) = 1, I_p = odd e.
Per row (output filling = monomial mu of Sym^A x Sym^B on n' = npr rows, n = 1) the pinned chain is
  S0 = v_row(mu)  (row minimum of the kernel over all columns = worst integral W in F(varpi z) = W exp(c Xi))
  S1 = v(prod_x d_x!) - rho B - v(pi) D_trunc          (exact Legendre for the monomial columnDetProd; PGA digit form)
  S2 = B/(p-1) - card(DirectionVar)(floor(log_p B) + 1) - rho B - v(pi) D_trunc     (pinned Legendre lemma)
  S3 = predictedDivisibility - |Phi| N^3 (1 + log_p max(B,1))                     (pinned final statement)
and the proof gives S0 >= S1 >= S2 >= S3 (asserted).  Toy assumptions: two places, pr e swaps them for all odd e,
l_{ej} = 1, the exponential truncated by degree (couplings with p^e + 1 > B vanish in degree <= B)."""
import sys, os, math
from fractions import Fraction as Fr
from math import factorial
from functools import lru_cache
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claude_t1_composite_inputs import F, sym_schur, elem_divisors
from claude_t1_12_prime_digit_filtration import s_p
from claude_t1_13_dual_threshold import predicted, toy_kappa, toy_pr

def vfact(n, p): return Fr(n - s_p(n, p), p - 1)
def floor_log(B, p):
    e = 0
    while p**(e + 1) <= B: e += 1
    return e

@lru_cache(None)
def M(c, h, p):
    """max of sum_k s_p(d_k) over compositions d_1 + ... + d_h = c (d_k >= 0)."""
    if h == 1: return s_p(c, p)
    return max(s_p(d, p) + M(c - d, h - 1, p) for d in range(c + 1))

def deduction_trunc(p, A, Bd):
    """sum over odd e <= floor(log_p B) and both places of deductionTerm with marked = {}, only height-one columns."""
    B = A + Bd; tot = Fr(0)
    for e in range(1, floor_log(B, p) + 1, 2):
        tot += min(Fr(A, p**e), Fr(Bd)) + min(Fr(Bd, p**e), Fr(A))
    return tot

def kernel_rows(p, A, Bd, npr, both=True):
    """Theorem-K kernel for Sym^A (tau) x Sym^B (partner), n = 1; rows = output monomials (oa, ob).
    Teeth of Gamma_e^{p^j} for odd e, both directions (tau -> partner and partner -> tau) when both=True;
    both=False reproduces the forward-only toy exponential of T1.10-T1.13."""
    n = 1; nv = npr*n; cp = F.varpi_pow(p + 1).scale(Fr(1, p))
    def ok(m): return sum(m[:nv]) <= A and sum(m[nv:]) <= Bd
    def mul(X, Y):
        R = {}
        for a_, x in X.items():
            for b_, y in Y.items():
                m = tuple(i + j for i, j in zip(a_, b_))
                if ok(m): R[m] = R.get(m, F.const(0)) + x*y
        return {m: c for m, c in R.items() if not c.iszero()}
    one = tuple([0]*(2*nv)); E = {one: F.const(1)}; Xi = {}
    for e in range(1, 2*floor_log(max(A + Bd, 1), p) + 3, 2):
        for j in range(0, floor_log(max(A + Bd, 1), p) + 1):
            for t in range(nv):
                m = [0]*(2*nv); m[t] = p**(e + j); m[nv + t] = p**j            # z_tau^{p^{e+j}} z_partner^{p^j}
                if ok(m): Xi[tuple(m)] = Xi.get(tuple(m), F.const(0)) + F.const(1)
                if both:
                    m = [0]*(2*nv); m[nv + t] = p**(e + j); m[t] = p**j        # z_partner^{p^{e+j}} z_tau^{p^j}
                    if ok(m): Xi[tuple(m)] = Xi.get(tuple(m), F.const(0)) + F.const(1)
    X = {m: c*cp for m, c in Xi.items()}; term = dict(E); nn = 1
    while term:
        term = {m: c.scale(Fr(1, nn)) for m, c in mul(term, X).items()}
        for m, c in term.items(): E[m] = E.get(m, F.const(0)) + c
        nn += 1
    S1, o1, i1 = sym_schur(npr, n, A); S2, o2, i2 = sym_schur(npr, n, Bd)
    rows = [(a_, b_) for a_ in o1 for b_ in o2]
    vrow = {}
    for (oa, ob) in rows:
        mu = oa + ob                         # n = 1: the only input; P = z^mu with coefficient 1
        best = None
        for m, c in E.items():               # column nu = mu - m, entry varpi^{-|mu|} mu! [z^m]E
            if min(x - y for x, y in zip(mu, m)) < 0: continue
            v = (c.scale(Fr(math.prod(factorial(x) for x in mu)))*F.varpi_pow(-sum(mu))).val()
            best = v if best is None or v < best else best
        vrow[(oa, ob)] = best
    return vrow

def vd(q, p): return q - Fr(s_p(q, p), p - 1)

def deduction_pga(p, A, Bd):
    """max over integers q_f, q_r >= 0 with p q_f + q_r <= A, q_f + p q_r <= B of v(d_{q_f}) + v(d_{q_r})."""
    best = Fr(0)
    for qf in range(0, A//p + 1):
        for qr in range(0, Bd//p + 1):
            if p*qf + qr <= A and qf + p*qr <= Bd: best = max(best, vd(qf, p) + vd(qr, p))
    return best

def chain(p, A, Bd, npr):
    F.p, F.m = p, p*p - 1
    rho = Fr(1, p*p - 1); B = A + Bd; N = npr; Phi = 2
    D = deduction_trunc(p, A, Bd)
    cardDV = sum(range(N))*Phi*N                       # (sum_{h<N} h) * |Phi| * |n'|
    pd = predicted(p, toy_kappa(A, Bd), toy_pr)
    S3 = float(pd) - Phi*N**3*(1 + math.log(max(B, 1), p))
    S2 = Fr(B, p - 1) - cardDV*(floor_log(B, p) + 1) - rho*B - D
    Dp = deduction_pga(p, A, Bd); assert Dp <= D
    vrow = kernel_rows(p, A, Bd, npr, True); vfwd = kernel_rows(p, A, Bd, npr, False)
    worst = None; out = []; tight_pga = 0
    for (oa, ob), s0 in vrow.items():
        vm = sum(vfact(x, p) for x in oa + ob)
        S1 = vm - rho*B - D; P1 = vm - rho*B - Dp
        assert s0 >= P1 >= S1 >= S2 and S2 >= S3 - 1e-9, (oa, ob, s0, P1, S1, S2, S3)
        tight_pga += (s0 == P1)
        out.append((s0, S1))
        if worst is None or s0 < worst[0]: worst = (s0, S1, oa, ob)
    fwd_min = min(vfwd.values()); ndiff = sum(1 for r in vrow if vrow[r] != vfwd[r])
    gap01 = min(s0 - s1 for s0, s1 in out); gap01max = max(s0 - s1 for s0, s1 in out)
    tight = sum(1 for s0, s1 in out if s0 == s1)
    print(f"p={p} A={A} B={Bd} n'={npr}: rows {len(vrow)}; predicted {pd}; D_trunc {D}; "
          f"min_row S0 {worst[0]} (row {worst[2]},{worst[3]}) | S1 at that row {worst[1]} | S2 {S2} | S3 {S3:.2f}; "
          f"S0-S1 over rows in [{gap01}, {gap01max}]; min_row S0 - predicted = {worst[0] - pd}")
    print(f"      PGA deduction D_pga {Dp} (pinned D_trunc {D}); rows where S0 = v(mu!) - rho B - D_pga: {tight_pga}/{len(vrow)}; "
          f"forward-only exponential: min_row {fwd_min}, rows that change {ndiff}")
    return worst[0], pd

if __name__ == "__main__":
    print("M_p(c, h) = max sum of digit sums over compositions (PGA error per (place, height, row)), p = 3:")
    for h in (1, 2, 3):
        print(f"   h={h}: " + " ".join(f"{c}:{M(c, h, 3)}" for c in range(0, 28, 3)))
    for p in (3, 5):
        for c in range(1, 200):
            for h in (1, 2, 3):
                assert Fr(M(c, h, p), p - 1) <= h*(floor_log(c, p) + 1)
    print("   checked: M_p(c,h)/(p-1) <= h (floor(log_p c) + 1) for p = 3, 5, c < 200, h <= 3")
    viol = []
    for (p, A, Bd, npr) in ((3, 3, 1, 2), (3, 4, 1, 2), (3, 5, 1, 2), (3, 6, 1, 2), (3, 7, 1, 2), (3, 8, 1, 2),
                            (3, 6, 2, 2), (3, 9, 2, 2), (3, 10, 2, 2), (3, 9, 3, 2), (3, 12, 3, 2),
                            (5, 5, 1, 2), (5, 7, 1, 2), (5, 10, 1, 2), (3, 4, 1, 3), (3, 6, 1, 3)):
        s0, pd = chain(p, A, Bd, npr)
        if s0 < pd: viol.append((p, A, Bd, npr, s0, pd))
    print("Cases with min_row S0 < predictedDivisibility (the error term cannot be dropped there):")
    for v in viol: print(f"   p={v[0]} A={v[1]} B={v[2]} n'={v[3]}: S0 {v[4]} < predicted {v[5]}")
    print("All checks passed.")
