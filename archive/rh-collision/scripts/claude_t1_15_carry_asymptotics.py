"""T1.15 PGA carry optimization and asymptotic divisibility (exploratory; exact except the float logs in part D).
Units v(p) = 1, inert p: rho = 1/(p^2-1), gamma_p = p/(p^2-1), v(d_q) = q - s_p(q)/(p-1).
A. M_p(c,h) = s_p(c) + (p-1) K_max(c,h), K_max(c,h) = sum_{i>=1} min(floor(c/p^i), h - ceil((h + c mod p^i)/p^i)).
   Checked against brute force (compositions) and a digit DP.
B. Theorem B' (any diagrams, any partner permutation with edges tau -> pr_e tau): jet >= min_mu v(mu!) - rho B - D_orbit.
   Checked on a height-2 toy (n = 2, n' = 3, two places swapped), against the pinned deduction with exact Legendre.
C. Asymptotics on A = pB (Sym family, n = 1, two places): worst-row S0, Theorem B bound, predictedDivisibility.
D. Structural estimate of Theorem A at the pinned column multiplicities (no matrices)."""
import sys, os, math, itertools
from fractions import Fraction as Fr
from math import factorial
from functools import lru_cache
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claude_t1_composite_inputs import F
from claude_t1_12_prime_digit_filtration import s_p
from claude_t1_13_dual_threshold import predicted
from claude_t1_14_structural_divisibility import kernel_rows, deduction_pga, deduction_trunc, vfact, floor_log, vd

# ---------------- A ----------------
def K_formula(c, h, p):
    tot, i = 0, 1
    while p**i <= c:
        r = c % p**i
        tot += min(c // p**i, h - (-(-(h + r) // p**i)))
        i += 1
    return tot

def K_dp(c, h, p):
    """digit DP over carries kappa_i (carry into position i): S_i = c_i + p kappa_{i+1} - kappa_i in [0, h(p-1)]."""
    digits, x = [], c
    while x: digits.append(x % p); x //= p
    best = {0: 0}
    for d in digits:
        nb = {}
        for ci, val in best.items():
            for co in range(h + 1):
                S = d + p*co - ci
                if 0 <= S <= h*(p - 1) and nb.get(co, -1) < val + co: nb[co] = val + co
        best = nb
    return best.get(0, 0)

def M_brute(c, h, p):
    @lru_cache(None)
    def M(c, h):
        if h == 1: return s_p(c, p)
        return max(s_p(d, p) + M(c - d, h - 1) for d in range(c + 1))
    return M(c, h)

def part_A():
    n = 0
    for p in (2, 3, 5, 7):
        for h in (1, 2, 3, 4, 5):
            for c in range(0, 160 if h > 3 else 300):
                Mb = M_brute(c, h, p); kf = K_formula(c, h, p)
                assert Mb == s_p(c, p) + (p - 1)*kf == s_p(c, p) + (p - 1)*K_dp(c, h, p), (p, h, c)
                n += 1
    print(f"A. M_p(c,h) = s_p(c) + (p-1) K_max(c,h) with the closed formula and the digit DP: {n} cases checked "
          f"(p = 2,3,5,7; h <= 5) against brute force over compositions")
    for p in (3,):
        print("   p=3, K_max(c,h) for c = 1..30:")
        for h in (2, 3):
            print(f"     h={h}: " + " ".join(str(K_formula(c, h, p)) for c in range(1, 31)))

# ---------------- B ----------------
def d_orbit(p, degs, edges):
    """degs: place -> degree; edges: list of (src, dst, e). Max of sum v(d_q) over integers q_edge >= 0 with
    sum_{edges from s} p^e q + sum_{edges into s} q <= deg_s for every place s (brute force, small sizes)."""
    ranges = [range(0, min(degs[s] // p**e, degs[t]) + 1) for (s, t, e) in edges]
    best = Fr(0)
    for qs in itertools.product(*ranges):
        use = {s: 0 for s in degs}
        for (s, t, e), q in zip(edges, qs): use[s] += p**e*q; use[t] += q
        if all(use[s] <= degs[s] for s in degs): best = max(best, sum(vd(q, p) for q in qs))
    return best

def deduction_term(p, kap, s, t, e):
    """pinned deductionTerm with marked = {}: min(t_s/p^e, r_t + t_t) + r_s/p^e + min(B_s/p^e, B_t)."""
    tt = lambda x: kap[x].get(1, 0); rr = lambda x: sum(c for h, c in kap[x].items() if h != 1)
    bb = lambda x: sum(h*c for h, c in kap[x].items() if h != 1)
    return min(Fr(tt(s), p**e), Fr(rr(t) + tt(t))) + Fr(rr(s), p**e) + min(Fr(bb(s), p**e), Fr(bb(t)))

def poly_mul(P, Q):
    R = {}
    for a, x in P.items():
        for b, y in Q.items():
            m = tuple(i + j for i, j in zip(a, b)); R[m] = R.get(m, 0) + x*y
    return {m: c for m, c in R.items() if c}

def height2_case(p, r0, t0, B, r1=0):
    """places 0, 1 swapped; n = 2 directions, n' = 3 rows; place 0: r0 columns of height 2 and t0 of height 1;
    place 1: B columns of height 1 and r1 of height 2. Variables z(pl, b, a), index pl*6 + b*2 + a; y = identity."""
    F.p, F.m = p, p*p - 1
    NV = 12; idx = lambda pl, b, a: pl*6 + b*2 + a
    def mono(*ixs):
        m = [0]*NV
        for i in ixs: m[i] += 1
        return tuple(m)
    # all fillings: SSYT of shape (r0 + t0, r0) at place 0, one row of length B at place 1, entries 0..2
    fill0 = []
    for top in itertools.combinations_with_replacement(range(3), r0 + t0):
        for bot in itertools.combinations_with_replacement(range(3), r0):
            if all(top[i] < bot[i] for i in range(r0)): fill0.append((top, bot))
    fill1 = []
    for top in itertools.combinations_with_replacement(range(3), r1 + B):
        for bot in itertools.combinations_with_replacement(range(3), r1):
            if all(top[i] < bot[i] for i in range(r1)): fill1.append((top, bot))
    A = 2*r0 + t0; B1 = 2*r1 + B; Btot = A + B1
    kap = {0: {1: t0, 2: r0}, 1: {1: B, 2: r1}}
    for pl in (0, 1):
        for h in (1, 2):
            if kap[pl][h] == 0: del kap[pl][h]
    # exponential: teeth z(0,x)^{p^{e+j}} z(1,x)^{p^j} and reverse, odd e
    E = {tuple([0]*NV): F.const(1)}
    capd = (A, B1)
    def ok(m): return sum(m[:6]) <= capd[0] and sum(m[6:]) <= capd[1]
    teeth = []
    for e in (1, 3, 5):
        for j in range(4):
            for b in range(3):
                for a in range(2):
                    m = [0]*NV; m[idx(0, b, a)] = p**(e + j); m[idx(1, b, a)] = p**j
                    if ok(m): teeth.append(tuple(m))
                    m = [0]*NV; m[idx(1, b, a)] = p**(e + j); m[idx(0, b, a)] = p**j
                    if ok(m): teeth.append(tuple(m))
    cp = F.varpi_pow(p + 1).scale(Fr(1, p))
    X = {t: cp for t in teeth}; term = dict(E); nn = 1
    def mulE(Pa, Qa):
        R = {}
        for a_, x in Pa.items():
            for b_, y in Qa.items():
                m = tuple(i + j for i, j in zip(a_, b_))
                if ok(m): R[m] = R.get(m, F.const(0)) + x*y
        return {m: c for m, c in R.items() if not c.iszero()}
    while term:
        term = {m: c.scale(Fr(1, nn)) for m, c in mulE(term, X).items()}
        for m, c in term.items(): E[m] = E.get(m, F.const(0)) + c
        nn += 1
    rho = Fr(1, p*p - 1)
    edges = [(0, 1, e) for e in (1, 3, 5) if p**e <= Btot] + [(1, 0, e) for e in (1, 3, 5) if p**e <= Btot]
    Dorb = d_orbit(p, {0: A, 1: B1}, edges)
    Dtr = sum(deduction_term(p, kap, 0, 1, e) + deduction_term(p, kap, 1, 0, e)
              for e in range(1, floor_log(Btot, p) + 1, 2))
    pd = predicted(p, kap, lambda e, t: 1 - t); N = 3
    S3 = float(pd) - 2*N**3*(1 + math.log(max(Btot, 1), p))
    worst = None; cnt = 0; rows_better_B = 0
    for (top, bot) in fill0:
        P = {tuple([0]*NV): 1}
        for i in range(r0):
            b1, b2 = top[i], bot[i]
            P = poly_mul(P, {mono(idx(0, b1, 0), idx(0, b2, 1)): 1, mono(idx(0, b1, 1), idx(0, b2, 0)): -1})
        for i in range(r0, r0 + t0): P = poly_mul(P, {mono(idx(0, top[i], 0)): 1})
        for (top1, bot1) in fill1:
            Q = P
            for i in range(r1):
                b1, b2 = top1[i], bot1[i]
                Q = poly_mul(Q, {mono(idx(1, b1, 0), idx(1, b2, 1)): 1, mono(idx(1, b1, 1), idx(1, b2, 0)): -1})
            for i in range(r1, r1 + B): Q = poly_mul(Q, {mono(idx(1, top1[i], 0)): 1})
            fb = (top1, bot1)
            if not Q: continue
            acc = {}
            for mu, cmu in Q.items():
                fm = math.prod(factorial(x) for x in mu)
                for m, em in E.items():
                    nu = tuple(x - y for x, y in zip(mu, m))
                    if min(nu) < 0: continue
                    acc[nu] = acc.get(nu, F.const(0)) + em.scale(Fr(cmu*fm))
            vals = [x.val() for x in acc.values() if not x.iszero()]
            if not vals: continue
            S0 = min(vals) - rho*Btot
            minv = min(sum(vfact(x, p) for x in mu) for mu in Q)
            bA = minv - rho*Btot - Dtr; bB = minv - rho*Btot - Dorb
            assert S0 >= bA and S0 >= bB and min(bA, bB) >= S3 - 1e-9, (top, bot, fb, S0, bA, bB, S3)
            cnt += 1; rows_better_B += (bB > bA)
            if worst is None or S0 < worst[0]: worst = (S0, bA, bB, (top, bot, fb))
    print(f"   p={p} place0: {r0}x height2 + {t0}x height1, place1: {r1}x height2 + {B}x height1 (B_tot {Btot}): fillings {cnt}; "
          f"D_orbit {Dorb} vs pinned D_trunc {Dtr}; worst S0 {worst[0]} | pinned deduction + Thm A {worst[1]} | "
          f"Thm B' {worst[2]} | predicted {pd} | S3 {S3:.1f}; rows where Thm B' beats the pinned deduction {rows_better_B}/{cnt}")
    return Dorb, Dtr

def part_B():
    print("B. Theorem B' on a height-2 toy (n = 2 directions, n' = 3 rows, two places swapped, y = identity):")
    for args in ((3, 3, 0, 1), (3, 3, 0, 2), (3, 3, 0, 3), (3, 3, 0, 4), (3, 2, 3, 1), (3, 2, 3, 2), (3, 3, 3, 1),
                 (3, 0, 4, 1), (5, 5, 0, 1), (3, 3, 0, 0, 3), (3, 2, 0, 1, 2)):
        height2_case(*args)
    print("   Structural comparison (no matrices), place 0: r columns of height 2, place 1: B columns of height 1, two places:")
    for p in (3, 5):
        for r in (3, 9, 27, 45, 90):
            row = []
            for Bd in sorted({1, max(1, 2*r//p), r, 3*r}):
                kap = {0: {2: r}, 1: {1: Bd}}; Bt = 2*r + Bd
                edges = [(0, 1, e) for e in (1, 3) if p**e <= Bt] + [(1, 0, e) for e in (1, 3) if p**e <= Bt]
                Do = d_orbit(p, {0: 2*r, 1: Bd}, edges)
                Dt = sum(deduction_term(p, kap, 0, 1, e) + deduction_term(p, kap, 1, 0, e) for e in range(1, floor_log(Bt, p) + 1, 2))
                row.append(f"B={Bd}: D_orbit {float(Do):.2f} / pinned {float(Dt):.2f}" + (" (pinned smaller)" if Dt < Do else ""))
            print(f"     p={p} r={r}: " + "; ".join(row))
    print("   Large-n remark: M_p(c, n) = c whenever n >= c (all parts 1), so in z-variables with many input directions the")
    print("   worst monomial is squarefree and min v(mu!) can be 0; checked:",
          all(M_brute(c, n, p) == c for p in (3, 5) for c in range(0, 9) for n in range(max(c, 1), 10)))
    # two-place Sym family: D_orbit coincides with the T1.14 D_pga
    for (p, A, Bd) in ((3, 9, 3), (3, 12, 3), (3, 6, 2), (5, 7, 1), (3, 30, 3)):
        edges = [(0, 1, e) for e in (1, 3, 5) if p**e <= A + Bd] + [(1, 0, e) for e in (1, 3, 5) if p**e <= A + Bd]
        assert d_orbit(p, {0: A, 1: Bd}, edges) == deduction_pga(p, A, Bd) or p**3 <= A + Bd
    print("   Sym family: D_orbit = D_pga of T1.14 whenever no e >= 3 edge fits (checked)")

# ---------------- C ----------------
def boundB_closed(p, Bd, npr=2):
    """Theorem B bound on the balanced line, worst row, in closed form:
    ((p+1)B - M_p(pB, n') - M_p(B, n'))/(p-1) - rho (p+1) B - v(d_B)."""
    Mp = lambda c, h: s_p(c, p) + (p - 1)*K_formula(c, h, p)
    return Fr((p + 1)*Bd - Mp(p*Bd, npr) - Mp(Bd, npr), p - 1) - Fr((p + 1)*Bd, p*p - 1) - vd(Bd, p)

def part_C():
    print("C. Asymptotics on the balanced line A = pB (Sym family, n = 1, n' = 2, two places, both directions):")
    for p, Bs in ((3, range(1, 11)), (5, range(1, 6))):
        for Bd in Bs:
            F.p, F.m = p, p*p - 1
            A = p*Bd; rho = Fr(1, p*p - 1)
            vrow = kernel_rows(p, A, Bd, 2, True)
            Dp = deduction_pga(p, A, Bd); Dt = deduction_trunc(p, A, Bd)
            boundB = min(sum(vfact(x, p) for x in oa + ob) for (oa, ob) in vrow) - rho*(A + Bd) - Dp
            s0 = min(vrow.values()); pd = predicted(p, {"t": {1: A}, "u": {1: Bd}}, lambda e, t: "u" if t == "t" else "t")
            S3 = float(pd) - 2*8*(1 + math.log(A + Bd, p))
            assert s0 >= boundB and boundB == boundB_closed(p, Bd) and deduction_pga(p, A, Bd) == vd(Bd, p)
            print(f"   p={p} B={Bd} A={A}: worst S0 {s0} | Thm B bound {boundB} | B/(p-1) {Fr(Bd, p - 1)} | predicted {pd} | "
                  f"D_trunc {Dt} vs D_pga {Dp} (gain {Dt - Dp}) | S3 {S3:.1f}")

# ---------------- D ----------------
def part_C2():
    print("   closed-form Theorem B bound on A = pB for large B (worst row; predictedDivisibility = 0 on this line):")
    for p in (3, 5, 7):
        first = next(Bd for Bd in range(1, 10**5) if boundB_closed(p, Bd) > 0 and all(boundB_closed(p, x) > 0 for x in range(Bd, Bd + 200)))
        vals = [(Bd, boundB_closed(p, Bd)) for Bd in (10, 100, 1000, 10000)]
        print(f"     p={p}: bound > 0 for all B in [{first}, {first + 200}); " + "; ".join(f"B={b}: {float(v):.1f} (B/(p-1) = {b/(p-1):.1f})" for b, v in vals))
        for Bd in range(1, 3000):
            assert boundB_closed(p, Bd) >= Fr(Bd, p - 1) - 3*floor_log(p*Bd, p) - 2

def part_D():
    print("D. Theorem A at the pinned column multiplicities (Data.columnCount; structural, no matrices).")
    print("   Pinned error f N^3 (1 + log_p B) vs the Theorem-A bound sum_{tau, present h < N} N (h floor(log_p kappa_h) + 1).")
    print("   Placeholders (assumptions, not pinned values): every place is an a-place, a = weight = r^8, f = 4.")
    for p in (3, 101):
        for r in (10, 100, 1000):
            m = r; k = r + 1 - m; t = 5*r; gap = 2*r**8; f = 4
            for j in (0, m - 1):
                N = k + (j + 1)*(t + 1)
                kap = {}
                kap[1] = r**8                                           # a
                if k != 1: kap[k] = r**8 + 3*r**8 - (k + t + 1)//2     # liftWeight_1 - floor((k+t+1)/2), weight = r^8
                for i in range(1, j + 1):
                    h = k + i*(t + 1)
                    if h < N: kap[h] = gap - (t + 1)
                B = f*sum(h*c for h, c in kap.items())
                pinned = f*N**3*(1 + math.log(B, p))
                pga = f*sum(N*(h*math.floor(math.log(c, p)) + 1) for h, c in kap.items())
                support = f*N*sum(kap)*(math.floor(math.log(B, p)) + 1)        # crude Legendre on present heights only
                main = p/(p*p - 1)*B
                print(f"   p={p} r={r} m={m} j={j}: N={N}, present heights {len(kap)}, boxes B~{B:.2e}; pinned error {pinned:.3e}, "
                      f"present-heights crude {support:.3e}, Thm A bound {pga:.3e} (ratio to pinned {pga/pinned:.2e}); "
                      f"pinned error / (gamma_p B) = {pinned/main:.2e}")

if __name__ == "__main__":
    part_A(); part_B(); part_C(); part_C2(); part_D()
    print("All checks passed.")
