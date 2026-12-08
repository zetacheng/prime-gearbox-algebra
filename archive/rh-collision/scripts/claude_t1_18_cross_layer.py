"""T1.18 cross-layer superposition: two-layer composite on the admissible rank chain 1 -> 2 -> 3 (layer_K of PR #61:
prev = layer_K(p,k,2,1), last = layer_K(p,k,3,2), composite = last . (I x prev)); exact in Q(varpi); minimum valuations
only (no determinant spectra).  For each composite row r and intermediate Weyl index alpha:
  L_r(alpha) = v_min of the alpha-block of row r of K_last,  R(alpha) = v_min of row alpha of K_prev.
Bounds for the row minimum of the composite (all valid lower bounds, asserted):
  plain  : min_a L_r + min_a R                         (per-layer uniform bounds composed: the plain-chain mechanism)
  torus  : max over linear gauges g(a) = s a_tau0 + t a_gtau0 of min_a (L_r - g) + min_a (R + g)
  tropical: min_a (L_r(a) + R(a))   (= best over ALL diagonal gauges of the intermediate basis)
Structural (dimension-free) profiles: L >= v(alpha!) - rho D - D_pga(last),  R >= v(A!) + v(B!) - rho D - D(alpha),
  D(alpha) = v(d_{Q(alpha)}), Q(alpha) = sum_x min(floor(alpha_tau,x / p), alpha_gtau,x) (forward teeth; toy has k < p).
Part 2: structural gain G(A, B, N, p) = (tropical') - (plain) by a digit DP over compositions into N parts."""
import sys, os, itertools, time
from fractions import Fraction as Fr
from math import factorial
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claude_t1_composite_inputs import F, layer_K
from claude_t1_12_prime_digit_filtration import s_p
from claude_t1_14_structural_divisibility import vfact, vd
from claude_t1_15_carry_asymptotics import K_formula

def build(p, k):
    F.p, F.m = p, p*p - 1
    Kp, rp, ip_, cp_ = layer_K(p, k, 2, 1)
    Kl, rl, il, cl = layer_K(p, k, 3, 2)
    assert set(rp) == set(il)
    R = {}
    for (a, c), x in Kp.items(): R[a] = min(R.get(a, x.val()), x.val())
    L = {}
    for (r, (a, nu)), x in Kl.items():
        key = (r, a); L[key] = min(L.get(key, x.val()), x.val())
    # composite row minima
    byblock = {}
    for (r, (a, nu)), x in Kl.items(): byblock.setdefault((r, nu), []).append((a, x))
    prow = {}
    for (a, c), x in Kp.items(): prow.setdefault(a, []).append((c, x))
    comp = {}
    for (r, nu), lst in byblock.items():
        acc = {}
        for a, x in lst:
            for c, y in prow.get(a, []):
                acc[c] = acc.get(c, F.const(0)) + x*y
        for c, z in acc.items():
            if not z.iszero(): comp[r] = min(comp.get(r, z.val()), z.val())
    return dict(R=R, L=L, comp=comp, rows=rl, alphas=il)

def analyse(p, k, grid=Fr(1, 8), half=24):
    t0 = time.time(); D = build(p, k); R, L, comp, rows, al = D["R"], D["L"], D["comp"], D["rows"], D["alphas"]
    A, B = k*p, k; rho = Fr(1, p*p - 1); Dtot = k*(p + 1)
    minR = min(R.values())
    gam = lambda a, s, t: s*a[0][0] + t*a[1][0]
    gs = [grid*i for i in range(-half, half + 1)]
    tot = {"actual": 0, "plain": 0, "trop": 0}; rows_gain = 0; best_common = None
    struct_ok = True
    Lst = lambda a: sum(vfact(x, p) for x in a[0] + a[1]) - rho*Dtot - vd(min(A//p, B), p)
    Rst = lambda a: vfact(A, p) + vfact(B, p) - rho*Dtot - vd(sum(min(a[0][x]//p, a[1][x]) for x in range(2)), p)
    for r in rows:
        Lr = {a: L[(r, a)] for a in al if (r, a) in L}
        if r not in comp or not Lr: continue
        plain = min(Lr.values()) + minR
        trop = min(Lr[a] + R[a] for a in Lr if a in R)
        st = min(Lst(a) for a in Lr) + min(Rst(a) for a in R)
        stt = min(Lst(a) + Rst(a) for a in Lr if a in R)
        assert comp[r] >= trop >= plain and trop >= stt >= st and min(Lr.values()) >= min(Lst(a) for a in Lr)
        tot["actual"] += comp[r]; tot["plain"] += plain; tot["trop"] += trop; rows_gain += (trop > plain)
    # common torus gauge, summed over rows
    for s in gs:
        for t in gs:
            val = 0
            mR = min(R[a] + gam(a, s, t) for a in R)
            for r in rows:
                Lr = [(a, L[(r, a)]) for a in al if (r, a) in L]
                if r not in comp or not Lr: continue
                val += min(x - gam(a, s, t) for a, x in Lr) + mR
            if best_common is None or val > best_common[0]: best_common = (val, s, t)
    # structural plain vs structural tropical on the intermediate index set
    stP = min(Lst(a) for a in al) + min(Rst(a) for a in al); stT = min(Lst(a) + Rst(a) for a in al)
    print(f"p={p} k={k}: composite rows {len(comp)}; sum over rows: actual {tot['actual']} | tropical {tot['trop']} | "
          f"best common torus gauge {best_common[0]} (s={best_common[1]}, t={best_common[2]}) | plain {tot['plain']}; "
          f"rows with tropical > plain: {rows_gain}; structural per row: plain {stP}, tropical {stT} (gain {stT - stP})  ({time.time()-t0:.0f}s)")
    return tot, best_common

# ---------------- Part 2: structural gain by DP ----------------
def h(a, b, p):
    """max q_f + q_r with p q_f + q_r <= a, q_f + p q_r <= b (per coordinate, both directions)."""
    best = 0
    for qf in range(a // p + 1):
        qr = min(a - p*qf, (b - qf) // p) if b >= qf else -1
        if qr >= 0: best = max(best, qf + qr)
    return best

def structural_gain(A, B, N, p):
    """G' = min_alpha sum_x [v(a_x!) + v(b_x!) - h(a_x, b_x)] - ( min_alpha sum_x [v(a_x!) + v(b_x!)] - D_pga(A,B) ),
    alpha = compositions of A and of B into N parts.  The tropical side uses h >= the true per-row deduction (weaker),
    the plain side uses the exact global D_pga (stronger), so G' is a lower bound for the structural gain."""
    from claude_t1_14_structural_divisibility import deduction_pga
    INF = 10**9
    cost = {(a, b): vfact(a, p) + vfact(b, p) - h(a, b, p) for a in range(A + 1) for b in range(B + 1)}
    dp = {(0, 0): Fr(0)}
    for _ in range(N):
        nd = {}
        for (ua, ub), v in dp.items():
            for a in range(A - ua + 1):
                for b in range(B - ub + 1):
                    key = (ua + a, ub + b); val = v + cost[(a, b)]
                    if key not in nd or val < nd[key]: nd[key] = val
        dp = nd
    trop = dp[(A, B)]
    Mp = lambda c: s_p(c, p) + (p - 1)*K_formula(c, N, p)
    minf = Fr(A - Mp(A), p - 1) + Fr(B - Mp(B), p - 1)
    plain = minf - deduction_pga(p, A, B)
    return trop - plain, trop, plain

if __name__ == "__main__":
    print("Part 1. Two-layer composite (rank chain 1 -> 2 -> 3), minimum valuations per composite row:")
    analyse(3, 1); analyse(5, 1)
    analyse(3, 2)
    print("Part 2. Structural cross-layer gain G'(A=pB, B, N) (lower bound; dimension-free digit DP):")
    for p in (3, 5):
        for N in (2, 4, 8, 16, 32):
            row = []
            for Bd in (1, 2, 3, 4, 6, 8, 12, 16):
                A = p*Bd
                if N > A + Bd + 1 or (p == 5 and Bd > 8): continue
                G, tr, pl = structural_gain(A, Bd, N, p)
                row.append(f"B={Bd}: {G} (v(d_B) {vd(Bd, p)})")
            print(f"   p={p} N={N}: " + "; ".join(row))
    print("All checks passed.")
