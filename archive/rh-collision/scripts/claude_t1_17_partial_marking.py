"""T1.17 partial marking: combinatorial model of the pinned marking structure, and the per-orbit cost comparison.
Model (from the pinned lemmas): places = (Z/q1)^x; a-places = classes = 1 mod q0; g = class of -p mod q1;
induced prime of s = coset s<g^2>, its conjugate = coset s g <g^2> (inducedPlace_eq_or_star_iff,
inducedPlace_neg_pow_mul_of_odd; needs ord(g) even). Collision edge: (t, g^e t) with t, g^e t a-places, e odd
(then o0 | e, placeOfInt_mul_mem_aPlaces_iff). A marked set picks primes, never a prime and its conjugate.
Checked: every collision edge joins a prime and its conjugate; a full mark (one prime from each conjugate pair met by
a-places) kills every collision; removing any prime from a full mark leaves a collision; every a-place has
exactly one out-edge and one in-edge per collision exponent (regular orbit, used in T1.16 Section 3).
Part 2: per-orbit costs of marking vs leaving the collisions (with the hybrid deduction), as explicit formulas."""
import itertools
from math import gcd
from fractions import Fraction as Fr

def order(g, n):
    k, x = 1, g % n
    while x != 1: x = x*g % n; k += 1
    return k

def model(q0, s, p):
    q1 = q0 * 2**s
    G = [u for u in range(1, q1) if gcd(u, q1) == 1]
    g = (-p) % q1; o = order(g, q1); o0 = order((-p) % q0, q0)
    if o % 2 or o0 % 2 == 0: return None
    H = set(pow(g, 2*i, q1) for i in range(o))                    # <g^2>
    prime = {u: frozenset(u*h % q1 for h in H) for u in G}
    conj = {u: prime[u*g % q1] for u in G}
    A = [u for u in G if u % q0 == 1]
    es = [e for e in range(1, 2*o, 2)]
    edges = [(t, e, pow(g, e, q1)*t % q1) for t in A for e in es if (pow(g, e, q1)*t % q1) % q0 == 1]
    E_set = sorted(set(e for _, e, _ in edges))
    assert all(e % o0 == 0 for e in E_set)
    assert all(prime[u] == conj[v] for (u, e, v) in edges)                           # joins l and conj(l)
    pairs = {frozenset([prime[t], conj[t]]) for t in A}
    full = [min(pr, key=lambda x: min(x)) for pr in map(list, pairs)]                 # one prime from each pair
    def collisions(marked):
        mk = set().union(*[set(x) for x in marked]) if marked else set()
        return [(u, e, v) for (u, e, v) in edges if u not in mk and v not in mk]
    assert not collisions(full)
    for i in range(len(full)):
        assert collisions(full[:i] + full[i + 1:]), "removing a prime must leave a collision"
    outdeg = {t: sum(1 for (u, e, v) in edges if u == t) for t in A}
    indeg = {t: sum(1 for (u, e, v) in edges if v == t) for t in A}
    assert len(set(outdeg.values())) == 1 and outdeg == indeg
    print(f"   q0={q0} q1={q1} p={p}: ord(-p mod q1) = {o}, o0 = {o0}; a-places {len(A)}, conjugate pairs {len(pairs)}, "
          f"collision exponents (mod 2 ord) {E_set[:4]}...; each a-place: out = in = {outdeg[A[0]]}; "
          f"full mark size {len(full)} kills all collisions; every proper sub-mark leaves collisions")
    return True

def per_orbit_costs(p, o0, r_ceil, x1, a, poly):
    """Per a-place costs (in valuation units, one stage):
    marking (pinned lemma h_place): r * lowColumns(sigma) with lowColumns ~ a/x1 + poly, minus the a/x1 compensation
      of le_divisibilityBound; per a-place there are o0 places of the orbit half inducing the marked prime -> factor o0/2
      of non-a-places' charges (each ~ r a/x1 + poly);
    leaving (best of pinned/hybrid): >= joint charge a/(p^o0 + 1) - O(log a) per a-place."""
    mark = Fr(o0, 1) * (r_ceil * Fr(a, x1) + poly) - Fr(a, x1)   # = 2x the orbit average: an upper bound when positive
    leave = Fr(a, p**o0 + 1) - 4*a.bit_length()
    return mark, leave

if __name__ == "__main__":
    print("Part 1. Combinatorial model of marking (pinned structure):")
    n = 0
    for q0 in (7, 9, 13, 19, 31):
        for s_ in (2, 3, 4, 5):
            k = 0
            for p in range(2, 400):
                if k >= 2: break
                if gcd(p, q0*2**s_) == 1 and all(p % d for d in range(2, int(p**0.5) + 1)):
                    if model(q0, s_, p): n += 1; k += 1
    print(f"   {n} models checked")
    print("Part 2. Per a-place, marking vs leaving the collision (hybrid charge), illustrative sizes (NOT pinned sizes,")
    print("        which are far more extreme: x1 = floor(exp W), b > exp(W^6)):")
    for (p, o0, rc) in ((3, 1, 2), (3, 3, 4), (5, 1, 2), (101, 1, 1)):
        for x1, a, poly in ((10**6, 10**12, 10**4), (10**9, 10**20, 10**6)):
            mk, lv = per_orbit_costs(p, o0, rc, x1, a, poly)
            print(f"   p={p} o0={o0} r={rc} x1={x1:.0e} a={a:.0e} poly={poly:.0e}: marking <= {float(mk):.3e}, leaving >= {float(lv):.3e}"
                  f" -> {'mark' if mk < lv else 'leave'} (ratio {float(mk/lv):.1e})")
    print("All checks passed.")
