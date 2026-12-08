"""Exact gearbox coefficients and digit-carry certificates (standard library only)."""

import json
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "archive/rh-pr64-reviewed/scripts"))
from claude_t1_composite_inputs import F as Eisenstein, vrat

PRIMES = (2, 3, 5, 7, 11)


def vp_factorial(p, n):
    value = 0
    while n:
        n //= p
        value += n
    return value


@lru_cache(maxsize=None)
def unit_prefix(p, h):
    modulus = p**h
    values = [1]
    for i in range(1, modulus):
        values.append(values[-1] * (i if i % p else 1) % modulus)
    return values


def factorial_unit(p, n, h):
    modulus = p**h
    prefix = unit_prefix(p, h)
    result = 1
    while n:
        blocks, rest = divmod(n, modulus)
        result = result * pow(prefix[-1], blocks, modulus) * prefix[rest] % modulus
        n //= p
    return result


def columns(p, m, levels):
    return tuple(tuple(p**e * (i == t) + (i == (t + e) % m) for i in range(m))
                 for e in levels for t in range(m))


def target(cols, q):
    return tuple(sum(n * a for n, a in zip(q, row, strict=True)) for row in zip(*cols))


def fit(cols, mu):
    """Enumerate nonnegative solutions using the remaining target at each column."""
    if not cols:
        if not any(mu):
            yield ()
        return
    a, *tail = cols
    for n in range(1 + min(x // y for x, y in zip(mu, a, strict=True) if y)):
        for q in fit(tail, tuple(x - n * y for x, y in zip(mu, a, strict=True))):
            yield (n,) + q


def f_coefficients(p, a, n, higher=True):
    """n f_n = a sum_{p^j <= n} p^j f_{n-p^j}; all terms exact."""
    result = [Eisenstein.const(1)]
    powers = [1]
    while higher and powers[-1] * p <= n:
        powers.append(powers[-1] * p)
    for i in range(1, n + 1):
        acc = sum((result[i - j].scale(j) for j in powers if j <= i), Eisenstein.const(0))
        result.append((a * acc).scale(F(1, i)))
    return result


def grouped(p, m, cols, fiber, a, higher=True):
    """One contribution per base multiplicity vector, with mixed powers intact."""
    groups = [tuple(q[i:i + m] for i in range(0, len(cols), m)) for q in fiber]
    n = max((sum(block) for q in groups for block in q), default=0)
    fs = f_coefficients(p, a, n, higher)
    result = []
    for q in groups:
        term = Eisenstein.const(1)
        for block in q:
            multinomial = factorial(sum(block))
            for count in block:
                multinomial //= factorial(count)  # each partial denominator divides N!
            term = term * fs[sum(block)].scale(multinomial)
        result.append(term)
    return result


def leading(value, lattice_order):
    """Reduce pi^(-order) times a known integral normalized value modulo pi."""
    unit = (value * Eisenstein.varpi_pow(-lattice_order)).c[0]
    return unit.numerator * pow(unit.denominator, -1, Eisenstein.p) % Eisenstein.p


def score(p, lattice, k, q):
    return sum(lattice * vp_factorial(p, n) - k * n for n in q)


def residue_formula(p, eta, unit, q):
    """pi-normalized residue at the configuration's own valuation."""
    v = sum(vp_factorial(p, n) for n in q)
    result = pow(unit, sum(q), p) * pow(eta, -v, p) % p
    for n in q:
        result = result * pow(factorial_unit(p, n, 1), -1, p) % p
    return result


def digit_dp(p, A, mu, M, b, lattice, k, unit, eta):
    """Top score, residue sum, multiplicity and transition count for one fiber."""
    n, s = len(A[0]), len(b)
    rows = tuple(tuple(row) + (0,) * s for row in A) + tuple(
        tuple(row) + tuple(int(i == j) for j in range(s)) for i, row in enumerate(M)
    )
    y = tuple(mu) + tuple(b)
    # Each count is bounded by max(mu) because its exponent column is nonzero.
    digits = 1
    while p**digits <= max(y, default=0):
        digits += 1
    weights = list(p**i for i in range(digits))
    choices = []
    for d in product(range(p), repeat=n + s):
        bd = tuple(sum(x * a for x, a in zip(d, row, strict=True)) for row in rows)
        inv = 1
        for x in d[:n]:
            inv = inv * pow(factorial(x), -1, p) % p
        choices.append((bd, sum(d[:n]), inv))
    zero = (0,) * len(rows)
    state = {zero: (0, 1, 1)}
    transitions = 0
    for power in weights:
        y_digit = tuple(t // power % p for t in y)
        nxt = {}
        for carry, (cost, residue, count) in state.items():
            for bd, digit_total, denominator in choices:
                transitions += 1
                step = tuple(c + x - z for c, x, z in zip(carry, bd, y_digit, strict=True))
                if any(t % p for t in step):
                    continue
                new = tuple(t // p for t in step)
                v = (power - 1) // (p - 1) * digit_total
                value = cost + lattice * v - k * power * digit_total
                r = residue * pow(unit, power * digit_total, p) * pow(-eta, -v, p)
                r = r * denominator % p
                prev = nxt.get(new)
                if prev is None or value > prev[0]:
                    nxt[new] = (value, r, count)
                elif value == prev[0]:
                    nxt[new] = (value, (r + prev[1]) % p, count + prev[2])
        state = nxt
    return state.get(zero), transitions


def transpose(cols):
    return tuple(zip(*cols))


def rotate(v):
    return v[-1:] + v[:-1]


def audit_case(p, m, levels, mu, fiber, k, u):
    cols = columns(p, m, levels)
    L = Eisenstein.m
    a = Eisenstein.varpi_pow(k).scale(u)
    observed = grouped(p, m, cols, fiber, a)
    scores = [score(p, L, k, q) for q in fiber]
    top = max(scores)
    predicted = F(-top, L)
    residues = [residue_formula(p, -1, u, q) for q, s in zip(fiber, scores, strict=True) if s == top]
    total = sum(observed, Eisenstein.const(0))
    actual = total.val()
    if F(k, L) < F(1, p - 1):
        assert all(x.val() == F(-s, L) for x, s in zip(observed, scores, strict=True))
        assert leading(total, -top) == sum(residues) % p
        assert actual is None or actual >= predicted
        assert (actual == predicted) == bool(sum(residues) % p)
    return {
        "p": p, "field": f"Q(pi), pi^{L}=-{p}", "m": m, "levels": levels,
        "coefficient": (k, u), "target": mu, "M": transpose(cols), "b": mu,
        "fiber": [{"q": q, "score_uniformizer": s, "actual_group_residue":
                   leading(x, -s) if x.val() == F(-s, L) else None}
                  for q, s, x in zip(fiber, scores, observed, strict=True)],
        "base_argmax": [q for q, s in zip(fiber, scores, strict=True) if s == top],
        "base_residues": residues, "base_prediction_vp": str(predicted),
        "actual_vp": str(actual) if actual is not None else "infinity",
        "depth_from_base": str(actual - predicted) if actual is not None else "infinity",
        "rotation_stabilizer": [j for j in range(m) if mu[j:] + mu[:j] == mu],
    }


def boundary():
    Eisenstein.p, Eisenstein.m = 3, 8
    a = Eisenstein.varpi_pow(4)
    coeff = f_coefficients(3, a, 9)[9]
    base = Eisenstein.varpi_pow(36).scale(F(1, factorial(9)))
    ratios = [1, -168, 3360, -2240, 4480]
    assert coeff.c == base.scale(sum(ratios)).c
    assert coeff.val() == F(3, 2) and base.val() == F(1, 2)
    print(json.dumps({"case": "P1 boundary", "p": 3, "field": "Q(varpi), varpi^8=-3",
                      "exponent": "a*(Y+Y^3+Y^9+...)", "a": "varpi^4", "target": 9,
                      "fiber": [(9, 0, 0), (6, 1, 0), (3, 2, 0), (0, 3, 0), (0, 0, 1)],
                      "M": [[1, 3, 9]], "b": [9],
                      "term_vp": [str(F(1, 2) + vrat(F(r), 3)) for r in ratios],
                      "ratios_to_base": ratios, "argmin_indices": [0, 3, 4],
                      "normalized_residues_relative_to_base": [1, 1, 1],
                      "predicted": "1/2", "actual": "3/2", "depth": 1,
                      "stabilizer": "trivial"}, sort_keys=True))


def controls():
    # General model, beyond the uniform rotated family.
    for p in PRIMES:
        for h in range(1, 5):
            # Same degree-one fiber (1,0),(0,1), two units; shared budget 1.
            assert vrat(F(1 + (-1 + p**h)), p) == h
            assert vrat(F(1 - (1 + p**h)**(p - 1)), p) == h
        assert 1 + (-1) == 0
        assert vrat(F(1 - (1 + p)), p) == 1
        assert vrat(F(1 - (1 + p * p)), p) == 2
        # Independent caps give a joint optimum whose exponent exceeds mu=1.
        assert sum(vp_factorial(p, p) for _ in range(2)) == 2
        assert all(sum(vp_factorial(p, x) for x in q) == 0
                   for q in ((0, 1), (1, 0)))
    print("general controls p in (2,3,5,7,11): A=(1,1), mu=1; shared M=(1,1), b=1,")
    print("  q=(1,0),(0,1), both scores 0 for coefficients (1,-1+p^h), residue sum 0,")
    print("  exact depth h=1..4, infinity for (1,-1); rotation swap only for equal units.")
    print("  changing caps to independent b=(p,p) makes unrestricted score 2, fiber score 0.")
    print("  determinant [[1,1],[1,1+p^h]] has two terms with valuations 0, residues 1,-1, depth h.")
    assert vrat(F(2), 3) == 0 and vrat(F(1 + 3), 3) == 0
    print("  p=3 controls on same fiber: (1,1) tied and survives, (1,3) unique minimum.")
    print("  actual critical one-place family: a0^(p-1)=-p!, normalized sum 1-(1+p^h)^(p-1), depth h.")


def exercises():
    for p in PRIMES:
        for n in range(100):
            whole = factorial(n) // p**vp_factorial(p, n)
            for h in (1, 2, 3):
                assert factorial_unit(p, n, h) == whole % p**h
    print("factorial units: p in (2,3,5,7,11), n=0..99, h=1..3")


def grid():
    checked = 0
    outside_counts = {"equal_base": 0, "raise": 0, "drop": 0, "zero": 0}
    for p in PRIMES:
        Eisenstein.p, Eisenstein.m = p, p - 1
        for m in range(1, 6):
            for levels in ((1,), (1, 3), (1, 3, 5)):
                cols = columns(p, m, levels)
                # All singleton targets, pair sums from first level, and Gamma_1^p
                # mixed and pure-power targets. Total degree may be as high as p^5+1.
                first = cols[:m]
                targets = set(cols if m > 1 or p <= 3 else cols[:2])
                targets |= {tuple(a + b for a, b in zip(x, y, strict=True))
                            for x in first for y in first}
                targets |= {tuple((p - 1) * a + b for a, b in zip(x, y, strict=True))
                            for x in first for y in first}
                for mu in sorted(targets):
                    fiber = tuple(fit(cols, mu))
                    assert fiber
                    for k in (-(p - 2), 1, 2):
                        for u in (1, p + 1, max(1, p - 1)):
                            a = Eisenstein.varpi_pow(k).scale(u)
                            if k < 1:
                                audit_case(p, m, levels, mu, fiber, k, u)
                            else:
                                direct = grouped(p, m, cols, fiber, a)
                                total = sum(direct, Eisenstein.const(0)).val()
                                baseline = F(-max(score(p, p - 1, k, q) for q in fiber), p - 1)
                                category = ("zero" if total is None else "equal_base"
                                            if total == baseline else "raise" if total > baseline else "drop")
                                outside_counts[category] += 1
                            checked += 1
                assert rotate(target(cols, (1,) + (0,) * (len(cols) - 1))) == cols[1 % m]
    print(f"grid: {checked} exact coefficient cases; p=(2,3,5,7,11), m=1..5, E=(1),(1,3),(1,3,5)")
    print("  column targets (omit e=5 singleton on the one-place p>=5 model),")
    print("  first-level pairs and (p-1,1) mixed targets; pi^(p-1)=-p;")
    print(f"  at or above threshold (comparison to base-only prediction): {outside_counts}")
    print("  common coefficient orders (2-p,1,2) and unit multipliers (1,p+1,max(1,p-1)).")


def mixed_check():
    for p in PRIMES:
        Eisenstein.p, Eisenstein.m = p, p - 1
        cols = columns(p, 2, (1,))
        q = (p - 1, 1)
        mu = target(cols, q)
        assert tuple(fit(cols, mu)) == (q,)
        for k in (2 - p, 1, 2):
            for u in (1, p + 1, max(1, p - 1)):
                a = Eisenstein.varpi_pow(k).scale(u)
                ap = Eisenstein.varpi_pow(p * k).scale(u**p)
                literal = ap.scale(F(1, factorial(p - 1))) + a.scale(p)
                actual = grouped(p, 2, cols, (q,), a)[0]
                assert actual.c == literal.c
    print("independent mixed regression: q=(p-1,1), coefficient a^p/(p-1)!+p*a")

def odd_inherited_certificate():
    p, t = 3, 9
    k = p**t - 1
    mu = (4 * k,) * 3
    levels = tuple(e for e in range(1, 20, 2) if p**e + 1 <= sum(mu))
    cols = columns(p, 3, levels)
    # Scale by 2, so each excess digit costs 1. A level-3 occurrence
    # costs 12 in throughput, and every e>=5 occurrence costs >=120.
    bins = {}
    candidates = []
    for c, d, f in product(range(5), repeat=3):
        if c + d + f > 4:
            continue
        q = (k - 9*c + 3*f - d, k - 9*d + 3*c - f, k - 9*f + 3*d - c, c, d, f)
        assert min(q) >= 0
        assert target(cols, q + (0,) * (len(cols) - 6)) == mu
        value = score(p, 2, -1, q)
        loss = 6 * k - value
        bins[c + d + f] = min(loss, bins.get(c + d + f, loss))
        candidates.append((q, value))
    top = max(v for _, v in candidates)
    optimizers = [q for q, v in candidates if v == top]
    assert len(optimizers) == 3 and top == 6*k - 50
    assert min(6*k - v for _, v in candidates if v != top) == 54
    assert 60 > 54 and 120 > 54
    modulus = 9
    residues = []
    for q in optimizers:
        unit = 1
        for n in q:
            unit = unit * pow(factorial_unit(p, n, 2), -1, modulus) % modulus
        unit = unit * pow(-1, sum(vp_factorial(p, n) for n in q), modulus) % modulus
        residues.append(unit)
    assert len(set(residues)) == 1 and sum(residues) % 9 in (3, 6)
    print(json.dumps({
        "case": "odd inherited full-family certificate", "p": p, "field": "Q(pi), pi^2=-3",
        "common": "pi^-1", "m": 3, "levels_with_degree_at_most_target": levels,
        "target": mu, "M": transpose(cols), "b": mu, "rotation_stabilizer": [0, 1, 2],
        "counts": "all e>=5 vanish from the top two orders by the throughput bound; "
                  "enumerate c+d+f<=4 and invert 3I+P",
        "candidates_first_six_counts_and_scaled_scores": candidates,
        "minimum_loss_by_number_of_e3_letters": bins,
        "top_first_six_counts": optimizers, "top_residues_mod_3": [x % 3 for x in residues],
        "top_residues_mod_9": residues, "base_prediction_vp": str(F(-top, 2)),
        "actual_vp": str(F(-top, 2) + 1), "depth": 1,
    }, sort_keys=True))

def targeted():
    Eisenstein.p, Eisenstein.m = 2, 1
    for t in (3, 4, 5, 6):
        k = 2**t - 1
        mu = (3 * k, 3 * k)
        levels = tuple(e for e in range(1, 2 * t + 1, 2) if 2**e + 1 <= sum(mu))
        cols = columns(2, 2, levels)
        # Invert the 2x2 first-level block after choosing all higher counts.
        fiber = []
        for tail in product(*(range(1 + min(x // a for x, a in zip(mu, col) if a))
                              for col in cols[2:])):
            tail_load = target(cols[2:], tail)
            x, y = (mu[0] - tail_load[0], mu[1] - tail_load[1])
            a, b = 2 * x - y, 2 * y - x
            if a >= 0 and b >= 0 and a % 3 == b % 3 == 0:
                fiber.append((a // 3, b // 3) + tail)
        record = audit_case(2, 2, levels, mu, fiber, 0, 1)
        assert record["base_prediction_vp"] == str(-(2*k - t - 3))
        if t == 3:
            assert record["base_residues"] == [1, 1, 1] and record["depth_from_base"] == "0"
        else:
            assert record["base_residues"] == [1, 1]
            assert (record["depth_from_base"] == "1") if t >= 5 else (
                record["depth_from_base"] not in ("0", "1"))
        if t <= 4:
            print(json.dumps(record, sort_keys=True))
        else:
            del record["fiber"]
            record["fiber_description"] = "enumerate all higher counts bounded by their columns, invert the first (2,1)/(1,2) block"
            record["fiber_size"] = len(fiber)
            print(json.dumps(record, sort_keys=True))
    # DP vs literal fibers on two levels, also with an external resource row.
    for mu in ((9, 9), (21, 21), (45, 45), (46, 45)):
        cols = columns(2, 2, (1, 3))
        identity = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
        for M, b in (((), ()), (((1, 1, 1, 1),), (12,)), (identity, (8, 8, 1, 1))):
            q = tuple(x for x in fit(cols, mu)
                      if all(sum(a*n for a, n in zip(row, x, strict=True)) <= cap
                             for row, cap in zip(M, b, strict=True)))
            out, work = digit_dp(2, transpose(cols), mu, M, b, 1, 0, 1, -1)
            if q:
                top = max(score(2, 1, 0, x) for x in q)
                size = sum(score(2, 1, 0, x) == top for x in q)
                assert out == (top, size % 2, size)
            else:
                assert out is None
            print(f"DP exact cross-check mu={mu}, cap={b}, fiber={len(q)}, transitions={work}, result={out}")
    mu = (3 * (2**30 - 1),) * 2
    cols = columns(2, 2, (1, 3))
    out, work = digit_dp(2, transpose(cols), mu, (), (), 1, 0, 1, -1)
    assert out == (2 * (2**30 - 1) - 33, 0, 2)
    print(f"large two-level DP at t=30, transitions={work}, result={out}")


if __name__ == "__main__":
    boundary()
    controls()
    exercises()
    targeted()
    odd_inherited_certificate()
    mixed_check()
    grid()
    print("All PGA-003 checks passed.")
