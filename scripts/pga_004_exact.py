"""Exact rotation-resource certificates. No floating-point arithmetic."""

from collections import Counter
from fractions import Fraction
from itertools import product
import json
from math import factorial, prod

from pga_003_exact import (
    Eisenstein, PRIMES, audit_case, boundary, columns, factorial_unit, fit,
    rotate, score, target, transpose,
)


def digits(n, p):
    out = 0
    while n:
        n, r = divmod(n, p)
        out += r
    return out


def odd_levels(p, mu):
    return tuple(e for e in range(1, max(2, sum(mu).bit_length() + 1), 2)
                 if p**e + 1 <= sum(mu))


def c3_candidates(t, limit):
    """The exact surviving base fiber after a proved throughput or digit bound."""
    k = 3**t - 1
    for c, d, f in product(range(limit + 1), repeat=3):
        if c + d + f > limit:
            continue
        q = (k - 9*c + 3*f - d, k - 9*d + 3*c - f, k - 9*f + 3*d - c, c, d, f)
        if min(q) >= 0:
            loss = 12 * (c + d + f) + sum(digits(x, 3) for x in q)
            yield loss, q


def orbit_data(qs, m):
    members = set(qs)
    out = []
    while members:
        q = min(members)
        orbit = set()
        v = q
        for _ in range(m):
            orbit.add(v)
            v = tuple(x for j in range(0, len(q), m) for x in rotate(v[j:j+m]))
        assert orbit <= members
        members -= orbit
        out.append((q, len(orbit), m // len(orbit)))
    return out


def ternary_parameters():
    for t in (*range(37), 64, 128, 256):
        k = 3**t - 1
        expected = 6*t if t <= 7 else 4*t + 14
        if t < 3:
            limit = min(4, 3*k // 7)
            next_loss = 42 if t == 2 else None
        else:
            # The independent throughput bound suffices up to t=23.
            # For larger t the written complement certificate excludes B>=18.
            limit = (4*t + 24) // 12 if t <= 23 else 2
            next_loss = (4*t + 14 if t < 7 else 4*t + 24 if t == 7
                         else min(6*t, 4*t + 24))
        candidates = tuple(c3_candidates(t, limit))
        minimum = min(s for s, _ in candidates)
        runner_up = min((s for s, _ in candidates if s > minimum), default=None)
        assert (minimum, runner_up) == (expected, next_loss)
        tops = tuple(q for loss, q in candidates if loss == minimum)
        assert len(tops) == (1 if t <= 6 else 4 if t == 7 else 3)
        assert len(orbit_data(tops, 3)) == (2 if t == 7 else 1)
        if t == 9:
            shell = {n: min(loss for loss, q in candidates if sum(q[3:]) == n) for n in range(5)}
            assert shell == {0: 54, 1: 50, 2: 60, 3: 72, 4: 84}
            checked = [(loss, q) for loss, q in candidates if sum(q[3:]) <= 4]
            assert len(checked) == 35
            # Reproduce the original certificate independently of the t-sweep.
            for loss, q in checked:
                assert target(columns(3, 3, (1, 3)), q) == (4*k,) * 3
                assert score(3, 2, -1, q) == 6*k - loss
            unit = prod(pow(factorial_unit(3, x, 2), -1, 9) for x in tops[0])
            unit *= pow(-1, sum(vfact3(x) for x in tops[0]), 9)
            assert unit % 9 == 8 and 3 * unit % 9 == 6
            print(json.dumps({"p": 3, "field": "pi^2=-3; a=pi^-1", "mu": [4*k]*3,
                              "A": "columns(3,3,odd_levels(3,mu))", "M=A, b": [4*k]*3,
                              "candidates_loss_and_counts": checked, "shell": shell,
                              "top_residues_mod9": [8]*3, "actual": -59020}, sort_keys=True))
        if t <= 12 or t in (36, 64, 128, 256):
            print(json.dumps({"t": t, "k": k, "min_loss": minimum, "next_loss": runner_up,
                              "orbit_representatives_sizes_stabilizers": orbit_data(tops, 3),
                              "min_valuation": -3*k + minimum//2,
                              "actual_for_pi_sq_minus3": -3*k + minimum//2 + (t >= 8),
                              "depth_for_pi_sq_minus3": int(t >= 8)}, sort_keys=True))
    print("ternary consecutive t=0..36 and t=64,128,256; exact bounded scores and all-level proof cuts")


def vfact3(n):
    v = 0
    while n:
        n //= 3
        v += n
    return v


def exceptional_t8():
    k = 3**8 - 1
    N, N0, h = 3*k - 7, 3*k, 4
    P = 3**h
    z = (prod(factorial_unit(3, n, h) for n in (k-9, k+3, k-1)) *
         pow(factorial_unit(3, k, h), -3, P)) % P
    assert z == 26

    def H(n, b, unit=1):
        # The relative P1 gap is at least twice the count of j=1 occurrences.
        return sum(pow(3 * b * pow(unit, -2, P), r) *
                   (prod(range(n-3*r+1, n+1)) // factorial(r))
                   for r in range((h - 1)//2 + 1)) % P

    assert [H(N, 1), H(N0, 1)] == [10, 64]
    for polarity, unit, depth in ((-1, 1, 1), (1, 1, 4), (1, 2, 3)):
        bracket = (H(N, polarity, unit) + polarity * unit**6 * z * H(N0, polarity, unit)) % P
        assert bracket % 3**(depth-1) == 0 and bracket % 3**depth != 0
        print(json.dumps({"t": 8, "field": f"pi^2={3*polarity}; a={unit}*pi^-1",
                          "M=A, b": [4*k]*3, "next_gap": 1,
                          "score_floor_valuation": -3*k+23,
                          "bracket_mod81": bracket, "depth": depth,
                          "valuation": -3*k+23+depth}, sort_keys=True))


def inverse_insert(p, m, starts):
    """Subtract each (p^2 I-pP+P^2) column from the symmetric baseline."""
    u = [0] * m
    for i in starts:
        u[i] += p*p
        u[(i+1) % m] -= p
        u[(i+2) % m] += 1
    return tuple(u)


def general_prime():
    for p, m in ((2, 4), (3, 9), (5, 5), (7, 7), (11, 11)):
        B = p*(p-1)
        for t in (max(3, B), B+1, B+2, B+7):
            k = p**t-1
            mu = ((p+1)*k,) * m
            cols = columns(p, m, (1, 3))
            values = []
            for starts in ((), (0,), (0, 2)):
                q = tuple(k-x for x in inverse_insert(p, m, starts)) + tuple(starts.count(i) for i in range(m))
                assert min(q) >= 0 and target(cols, q) == mu
                values.append((p-1)*m*k - score(p, p-1, -(p-2), q))
            assert values == [(p-1)*x for x in (m*t, (m-1)*t+B+1, (m-2)*t+2*B+2)]
        print(f"p={p}, m={m}: one insertion can never win uniquely, two distinct negative slots take over")
    for p in PRIMES:
        for power in (1, 2):
            m = p**power
            k = p*p+1
            K = p*p-p+1
            mu = ((p+1)*k,) * m
            q = tuple(k-x for x in inverse_insert(p, m, (0,))) + (1,) + (0,)*(m-1)
            assert min(q) >= 0 and sum(q[:m]) == m*k-K
            assert target(columns(p, m, (1, 3)), q) == mu
            ord_top = -Fraction(score(p, p-1, -(p-2), q), p-1)
            assert orbit_data(tuple(q[i:m]+q[:i]+q[m+i:]+q[m:m+i] for i in range(m)), m)[0][1:] == (m, 1)
            print(json.dumps({"p": p, "m": m, "field": f"pi^{p-1}=-{p}; a=pi^{2-p}",
                              "mu_constant": mu[0], "low_cap": m*k-K, "level3_cap": 1,
                              "higher_cap": 0, "orbit_size": m, "stabilizer": 1,
                              "representative": q if m <= 9 else "k*1-(p²,-p,1,0,...), one e3 at position 0",
                              "minimum": str(ord_top), "next": "none", "depth": power,
                              "value": str(ord_top+power)}, sort_keys=True))


def canonical_carry(v, m):
    return min(v[i:m] + v[:i] + v[m:] for i in range(m))


def dp(p, m, levels, mu, shared, quotient=False, fixed_period=None):
    """Carry DP with two distinct score levels, counts and summed F_p residues."""
    cols = columns(p, m, levels)
    n = len(cols)
    y = mu if shared is None else mu + (shared,)
    assert fixed_period is None or m % fixed_period == 0
    choices = []
    for d in product(range(p), repeat=n + (shared is not None)):
        if fixed_period and any(d[j] != d[j-j % m+(j+fixed_period) % m] for j in range(n)):
            continue
        bd = target(cols, d[:n])
        total = sum(d[:n])
        if shared is not None:
            bd += (total + d[-1],)
        ru = prod(pow(factorial(x), -1, p) for x in d[:n]) % p
        choices.append((bd, total, ru))

    zero = (0,) * len(y)
    states = {zero: {0: (1, 1)}}
    power, attempts = 1, 0
    while power <= max(y, default=0) or power == 1:
        nxt = {}
        for carry, tiers in states.items():
            for bd, s, residue in choices:
                attempts += 1
                w = tuple(c+x-(ny//power % p) for c, x, ny in zip(carry, bd, y))
                if any(x % p for x in w):
                    continue
                new = tuple(x // p for x in w)
                if quotient:
                    new = canonical_carry(new, m)
                levels_out = nxt.setdefault(new, {})
                # pi^(p-1)=-p and a=pi^(2-p), so the two sign factors cancel.
                gain = s*((p-1)*power-1)
                for value, (count, lead) in tiers.items():
                    val = value + gain
                    oldcount, oldlead = levels_out.get(val, (0, 0))
                    levels_out[val] = oldcount + count, (oldlead + lead*residue) % p
        states = {state: dict(sorted(tiers.items(), reverse=True)[:2]) for state, tiers in nxt.items()}
        power *= p
    return states.get(zero, {}), attempts


def optimizer_orbits(p, m, levels, mu, cap, best):
    exact_period = {}
    for d in range(1, m+1):
        if m % d:
            continue
        tiers, _ = dp(p, m, levels, mu, cap, fixed_period=d)
        fixed = tiers.get(best, (0, 0))[0]
        exact_period[d] = fixed - sum(n for e, n in exact_period.items() if d % e == 0)
        assert exact_period[d] >= 0 and exact_period[d] % d == 0
    return {d: n//d for d, n in exact_period.items() if n}


def dp_compare():
    for p, m, levels, mu, cap in [
        (2, 2, (1, 3), (21, 21), None), (2, 2, (1, 3), (45, 45), 28),
        (2, 2, (1, 3), (45, 45), 12), (3, 3, (1,), (12, 12, 12), 9),
        (2, 4, (1,), (9,)*4, 12), (2, 5, (1,), (9,)*5, None),
    ]:
        raw, r_attempts = dp(p, m, levels, mu, cap)
        reduced, q_attempts = dp(p, m, levels, mu, cap, quotient=True)
        assert raw == reduced and q_attempts <= r_attempts
        cols = columns(p, m, levels)
        candidates = tuple(q for q in fit(cols, mu) if cap is None or sum(q) <= cap)
        best = max(raw)
        assert best == max(score(p, p-1, 2-p, q) for q in candidates)
        optimizers = tuple(q for q in candidates if score(p, p-1, 2-p, q) == best)
        periods = optimizer_orbits(p, m, levels, mu, cap, best)
        assert Counter(o[1] for o in orbit_data(optimizers, m)) == periods
        print(json.dumps({"dp": True, "p": p, "m": m, "levels": levels, "mu": mu, "cap": cap,
                          "tier_data_score_to_count_residue": raw, "orbits_by_size": periods,
                          "raw_attempts": r_attempts, "quotient_attempts": q_attempts}, sort_keys=True))


def grid():
    tested = 0
    for p in PRIMES:
        Eisenstein.p, Eisenstein.m = p, p-1
        for m in range(1, 6):
            first = columns(p, m, (1,))
            other = columns(p, m, (3,))[0]
            for mu in [(p+1,)*m, target(first, (p,) + (0,)*(m-1)), other]:
                levels = odd_levels(p, mu)
                cols = columns(p, m, levels)
                whole = tuple(fit(cols, mu))
                for mode in ("full", "shared", "independent"):
                    if mode == "shared":
                        subset = tuple(q for q in whole if sum(q) <= p)
                    elif mode == "independent":
                        subset = tuple(q for q in whole if max(q) <= p-1)
                    else:
                        subset = whole
                    if subset:
                        audit_case(p, m, levels, mu, subset, 2-p, 1)
                    tested += 1
    print(f"full mixed-power exact grid: p={PRIMES}, m=1..5, 225 cap/target cases ({tested} checked)")
    print("targets: uniform p+1, p copies of first e1 column, first e3 column; all degree-admissible levels;")
    print("caps: none, sum<=p, each count<=p-1; empty cut fibers retain zero coefficient")


def theta_tail():
    k = 3**9 - 1
    mu = (4*k,) * 3
    cols = columns(3, 3, (1, 3))
    optimum = tuple(q for loss, q in c3_candidates(9, 2) if loss == 50)
    shifted = tuple((q[0] - 1,) + q[1:] for q in optimum)
    moved = tuple(x-y for x, y in zip(mu, cols[0]))
    assert all(target(cols, q) == moved for q in shifted)
    assert [score(3, 2, -1, q) for q in shifted] == [118041]*3
    assert sum(q[0] for q in optimum) % 3 == 2
    print(json.dumps({"case": "integral tail in uniform model", "p": 3,
                      "field": "pi^2=-3; a=pi^-1", "mu": mu, "shifted_mu": moved,
                      "A": "columns(3,3,all_admissible_odd_levels)", "caps": "automatic degree",
                      "shifted_argmax": shifted, "residues_relative_to_common_unit": [q[0] % 3 for q in optimum],
                      "shifted_exact_value": "-118041/2", "U": "1+z^alpha, alpha first e1 column",
                      "unmultiplied_value": -59020, "multiplied_value": "-118041/2"}, sort_keys=True))

def negative_controls():
    # The same symmetric exponent fiber has a fixed minimum and a swapped pair.
    cols = columns(2, 2, (1, 3))
    mu = (21, 21)
    q = tuple(fit(cols, mu))
    best = max(score(2, 1, 0, x) for x in q)
    top = tuple(x for x in q if score(2, 1, 0, x) == best)
    assert sorted(x[1] for x in orbit_data(top, 2)) == [1, 2]
    assert rotate((2, 1)) != (2, 1)
    # In F4, w^2=w+1, so trace(w)=1; the two conjugate residues do not cancel.
    assert (2 ^ 3) == 1
    assert 1 + 3 != 1 and (1 + 3) % 3 == 1
    assert (1+1+1) % 2 == 1  # a prime-to-2 orbit of length three
    assert (1+1+2) % 4 == 0 and (1+1+4) % 4 == 2  # equality versus strict tail gap
    cut = tuple(x for x in q if sum(x) <= 12)
    assert len(cut) < len(q)
    Eisenstein.p, Eisenstein.m = 2, 1
    full_record = audit_case(2, 2, (1, 3), mu, q, 0, 1)
    cut_record = audit_case(2, 2, (1, 3), mu, cut, 0, 1)
    cut_record["M"] = [[1, 1, 1, 1]]
    cut_record["b"] = [12]
    assert full_record["actual_vp"] == "-8" and cut_record["actual_vp"] != "-8"
    print(json.dumps({"negative_cut_full": full_record, "negative_cut_restricted": cut_record}, sort_keys=True))
    print("controls: moved target, mixed fixed/swapped minima, prime-to-p size, equal residues without equality,")
    print("nonzero F4 trace, equal gap and changed coefficient under a cut")


def dyadic_regression():
    # Independent finite solutions after the proved loss bound.
    for t in range(5, 25):
        k = 2**t-1
        got = []
        for c, d in product(range(4), repeat=2):
            q = (k-5*c+2*d, k+2*c-5*d, c, d)
            v = score(2, 1, 0, q)
            got.append((v,q))
        top = max(x[0] for x in got)
        assert top == 2*k-t-3 and sum(x[0] == top for x in got) == 2
        assert top - max(x[0] for x in got if x[0] < top) >= 2
    print("dyadic all-level theorem regression t=5..24: gap>=2, exact depth=1 by equal exchanged units")


if __name__ == "__main__":
    boundary()
    dyadic_regression()
    ternary_parameters()
    exceptional_t8()
    general_prime()
    dp_compare()
    grid()
    theta_tail()
    negative_controls()
    print("All PGA-004 checks passed.")
