"""T1.16 collision ceiling and the s-variable hybrid deduction (exploratory; exact).
Units v(p) = 1, inert p, rho = 1/(p^2-1).
Part 1. Hybrid Theorem H on the height-2 toy (two places, both carrying height-one "long rows", so every
        (place, e) is a collision in the sense of the pinned collisionSum): per filling, the worst-W row minimum S0
        (y = identity) is compared with
          pinned  : min_d v(d!) - rho B - D_trunc                      (exact Legendre in the s-variables)
          hybrid  : min_d v(d!) - rho B - D_H,  D_H = min_U [ sum_{edges not in U} min(t/p^e, r'+t')
                    + sum_{edges in U} r' + D_joint(U) ] + (low-column terms, unchanged)
        where U is the set of collision edges whose (1,1) pairings are left uncovered and handled by the PGA
        joint-degree bound on the height-one s-variables.  Asserted: S0 >= hybrid >= pinned-final.
Part 2. Regular a-place orbit (structural): collision charge per a-place a p^o/(p^{2o}-1) vs the joint charge."""
import sys, os, itertools, math
from fractions import Fraction as Fr
from math import factorial
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claude_t1_composite_inputs import F
from claude_t1_12_prime_digit_filtration import s_p
from claude_t1_13_dual_threshold import predicted
from claude_t1_14_structural_divisibility import vfact, floor_log, vd
from claude_t1_15_carry_asymptotics import d_orbit, poly_mul

def low_terms(p, kap, s, t, e):
    rr = lambda x: sum(c for h, c in kap[x].items() if h != 1)
    bb = lambda x: sum(h*c for h, c in kap[x].items() if h != 1)
    return Fr(rr(s), p**e) + min(Fr(bb(s), p**e), Fr(bb(t)))

def one_terms(p, kap, s, t, e, uncovered):
    tt = lambda x: kap[x].get(1, 0); rr = lambda x: sum(c for h, c in kap[x].items() if h != 1)
    if uncovered: return Fr(rr(t))                                  # partner pairing on the low partner columns only
    return min(Fr(tt(s), p**e), Fr(rr(t) + tt(t)))                  # pinned choice (covers the (1,1) pairs)

def deductions(p, kap, Btot):
    es = list(range(1, floor_log(Btot, p) + 1, 2))
    edges = [(0, 1, e) for e in es] + [(1, 0, e) for e in es]
    low = sum(low_terms(p, kap, s, t, e) for (s, t, e) in edges)
    Dtr = low + sum(one_terms(p, kap, s, t, e, False) for (s, t, e) in edges)
    best, bestU = None, None
    degs = {0: kap[0].get(1, 0), 1: kap[1].get(1, 0)}
    for k in range(len(edges) + 1):
        for U in itertools.combinations(edges, k):
            val = low + sum(one_terms(p, kap, s, t, e, (s, t, e) in U) for (s, t, e) in edges) + (d_orbit(p, degs, list(U)) if U else 0)
            if best is None or val < best: best, bestU = val, U
    return Dtr, best, bestU

def case(p, r0, t0, r1, t1):
    F.p, F.m = p, p*p - 1
    NV = 12; zi = lambda pl, b, a: pl*6 + b*2 + a
    def mono(n, *ixs):
        m = [0]*n
        for i in ixs: m[i] += 1
        return tuple(m)
    # s-variables (place, height in {1,2}, direction k, row b): index pl*9 + (0 if h==1 else 3 + 3k) + b
    NS = 18; si = lambda pl, h, k, b: pl*9 + (b if h == 1 else 3 + 3*k + b)
    def fillings(r, t):
        out = []
        for top in itertools.combinations_with_replacement(range(3), r + t):
            for bot in itertools.combinations_with_replacement(range(3), r):
                if all(top[i] < bot[i] for i in range(r)): out.append((top, bot))
        return out
    kap = {0: {1: t0, 2: r0}, 1: {1: t1, 2: r1}}
    for pl in (0, 1):
        for h in (1, 2):
            if kap[pl][h] == 0: del kap[pl][h]
    A = 2*r0 + t0; B1 = 2*r1 + t1; Btot = A + B1; rho = Fr(1, p*p - 1)
    E = {tuple([0]*NV): F.const(1)}
    def ok(m): return sum(m[:6]) <= A and sum(m[6:]) <= B1
    teeth = []
    for e in (1, 3, 5):
        for j in range(4):
            for b in range(3):
                for a in range(2):
                    for (s, t) in ((0, 1), (1, 0)):
                        m = [0]*NV; m[zi(s, b, a)] = p**(e + j); m[zi(t, b, a)] += p**j
                        if ok(m): teeth.append(tuple(m))
    cp = F.varpi_pow(p + 1).scale(Fr(1, p)); X = {t: cp for t in teeth}; term = dict(E); nn = 1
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
    Dtr, DH, U = deductions(p, kap, Btot)
    pd = predicted(p, kap, lambda e, t: 1 - t); N = 3
    S3 = float(pd) - 2*N**3*(1 + math.log(Btot, p))
    worst = None; cnt = 0; strict = 0
    for (top0, bot0) in fillings(r0, t0):
        for (top1, bot1) in fillings(r1, t1):
            Pz = {tuple([0]*NV): 1}; Ps = {tuple([0]*NS): 1}
            for pl, top, bot, r, t in ((0, top0, bot0, r0, t0), (1, top1, bot1, r1, t1)):
                for i in range(r):
                    b1, b2 = top[i], bot[i]
                    Pz = poly_mul(Pz, {mono(NV, zi(pl, b1, 0), zi(pl, b2, 1)): 1, mono(NV, zi(pl, b1, 1), zi(pl, b2, 0)): -1})
                    Ps = poly_mul(Ps, {mono(NS, si(pl, 2, 0, b1), si(pl, 2, 1, b2)): 1, mono(NS, si(pl, 2, 1, b1), si(pl, 2, 0, b2)): -1})
                for i in range(r, r + t):
                    Pz = poly_mul(Pz, {mono(NV, zi(pl, top[i], 0)): 1}); Ps = poly_mul(Ps, {mono(NS, si(pl, 1, 0, top[i])): 1})
            if not Pz or not Ps: continue
            acc = {}
            for mu, cmu in Pz.items():
                fm = math.prod(factorial(x) for x in mu)
                for m, em in E.items():
                    nu = tuple(x - y for x, y in zip(mu, m))
                    if min(nu) < 0: continue
                    acc[nu] = acc.get(nu, F.const(0)) + em.scale(Fr(cmu*fm))
            vals = [x.val() for x in acc.values() if not x.iszero()]
            if not vals: continue
            S0 = min(vals) - rho*Btot
            minv_s = min(sum(vfact(x, p) for x in d) for d in Ps)        # exact Legendre on columnDetProd (s-variables)
            bP = minv_s - rho*Btot - Dtr; bH = minv_s - rho*Btot - DH
            assert S0 >= bH >= bP and bP >= S3 - 1e-9, (top0, bot0, top1, bot1, S0, bH, bP, S3)
            cnt += 1; strict += (bH > bP)
            if worst is None or S0 < worst[0]: worst = (S0, bP, bH)
    print(f"   p={p} place0: {r0}x h2 + {t0}x h1 | place1: {r1}x h2 + {t1}x h1 (B {Btot}): fillings {cnt}; "
          f"D_trunc {Dtr} -> D_H {DH} (uncovered edges {[(s, t, e) for (s, t, e) in U]}); worst S0 {worst[0]} | "
          f"pinned+ThmA {worst[1]} | hybrid {worst[2]} | predicted {float(pd):.3f} | S3 {S3:.1f}; hybrid strictly better on {strict}/{cnt}")
    return Dtr, DH

def orbit_table():
    print("Part 2. Regular a-place orbit (every a-place has one out- and one in-edge for each collision e = o0, 3 o0, ...;")
    print("        height-one budget a per place; low partner columns r' assumed < a/p^e on the dropped edges):")
    for p in (3, 5, 7):
        for o in (1, 3):
            for a in (10**3, 10**6):
                C = [o*(2*i + 1) for i in range(6)]
                pinned = sum(Fr(a, p**e) for e in C)
                # joint: per place, max sum v(d_{q_e}) s.t. sum_e (p^e + 1) q_e <= a; optimum puts everything on e = o
                q = a // (p**o + 1); joint = vd(q, p)
                for q3 in range(0, a // (p**(3*o) + 1) + 1, max(1, a // (p**(3*o) + 1) // 50 or 1)):
                    rest = (a - (p**(3*o) + 1)*q3) // (p**o + 1)
                    joint = max(joint, vd(rest, p) + vd(q3, p))
                save = pinned - joint
                print(f"   p={p} o0={o} a={a}: collision charge/place {float(pinned):.1f}, joint {float(joint):.1f}, "
                      f"saving {float(save):.1f} = {float(save/pinned):.3f} of the charge (asymptotic p^-o0 = {p**-o:.3f}); "
                      f"a/(p^(2o0)-1) = {a/(p**(2*o) - 1):.1f}")

if __name__ == "__main__":
    print("Part 1. Hybrid Theorem H on the height-2 toy (n = 2, n' = 3, two places swapped, y = identity):")
    for args in ((3, 0, 3, 0, 1), (3, 0, 3, 0, 3), (3, 2, 3, 0, 1), (3, 2, 3, 0, 3), (3, 1, 3, 1, 3), (3, 2, 2, 0, 3),
                 (3, 0, 6, 0, 3), (5, 0, 5, 0, 1)):
        case(*args)
    orbit_table()
    print("All checks passed.")
