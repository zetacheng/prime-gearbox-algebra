"""Reproduce PGA-001 exact checks. The complete sample is specified in main()."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import factorial, lcm
from random import Random

PRIMES = (2, 3, 5, 7, 11)
SEED = 20261207


def weight(p, digits):
    return sum(digit * p**i for i, digit in enumerate(digits))


def carry(p, digits, order, random):
    digits = list(digits)
    steps = 0
    while (eligible := [i for i, digit in enumerate(digits) if digit >= p]):
        if order == "random":
            i = random.choice(eligible)
        else:
            i = eligible[0] if order == "low" else eligible[-1]
        if i + 1 == len(digits):
            digits.append(0)
        digits[i] -= p
        digits[i + 1] += 1
        steps += 1
    while digits and not digits[-1]:
        digits.pop()
    return tuple(digits), steps


def radix(p, n):
    digits = []
    while n:
        n, remainder = divmod(n, p)
        digits.append(remainder)
    return tuple(digits)


def plus(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


def scale(k, column):
    return tuple(k * x for x in column)


def columns(p, m, e):
    return [tuple(p**e * (i == t) + (i == (t + e) % m) for i in range(m))
            for t in range(m)]


def exponent(matrix, labels, m):
    result = (0,) * m
    for label in labels:
        result = plus(result, matrix[label])
    return result


def test_fibers(p, m):
    blocks = columns(p, m, 1), columns(p, m, 3)
    matrix = sum(blocks, [])
    fibers = defaultdict(list)
    for size in range(4):
        for labels in combinations_with_replacement(range(2 * m), size):
            alpha = exponent(matrix, labels, m)
            fibers[alpha].append(labels)
    for degree, fiber in fibers.items():
        for labels in fiber:
            signed_difference = [labels.count(i) - fiber[0].count(i) for i in range(2 * m)]
            assert all(sum(c * a[j] for c, a in zip(signed_difference, matrix, strict=True)) == 0
                       for j in range(m))
        def carry_free(labels):
            for i in range(m):
                low = labels.count((i - 1) % m) + labels.count(m + (i - 3) % m)
                if max(low, labels.count(i), labels.count(m + i)) >= p:
                    return False
            return True

        assert sum(map(carry_free, fiber)) <= 1
        # Each one-block exponent map is injective on the tested domain.
        for offset in (0, m):
            assert sum(all(offset <= i < offset + m for i in labels)
                       for labels in fiber) <= 1, degree
    all_labels = tuple(range(m))
    next_labels = tuple(range(m, 2 * m))
    left = exponent(matrix, all_labels, m)
    right = exponent(matrix, next_labels, m)
    assert scale(p**3 + 1, left) == scale(p + 1, right)
    # A unit perturbation of one multiplicity is outside the integer kernel.
    assert scale(p**3 + 1, plus(left, matrix[0])) != scale(p + 1, right)
    return sum(len(fiber) > 1 for fiber in fibers.values()), sum(map(len, fibers.values()))


def valuation(p, x):
    if x == 0:
        return None

    def count(n):
        order = 0
        while n % p == 0:
            order += 1
            n //= p
        return order

    return count(x.numerator) - count(x.denominator)


def leading(p, x):
    order = valuation(p, x)
    if order is None:
        return None
    unit = x / Fraction(p)**order
    return unit.numerator * pow(unit.denominator, -1, p) % p


def multiply(a, b, cutoff):
    result = defaultdict(Fraction)
    for u, x in a.items():
        for v, y in b.items():
            w = plus(u, v)
            if sum(w) <= cutoff:
                result[w] += x * y
    return {w: c for w, c in result.items() if c}


def exp_jet(q, m, cutoff):
    identity = {(0,) * m: Fraction(1)}
    result, power = identity.copy(), identity
    for n in range(1, cutoff + 1):
        power = multiply(power, q, cutoff)
        if not power:
            break
        for w, x in power.items():
            result[w] = result.get(w, 0) + x / factorial(n)
    return {w: c for w, c in result.items() if c}


def combine(q, r):
    result = q.copy()
    for w, c in r.items():
        result[w] = result.get(w, 0) + c
    return {w: c for w, c in result.items() if c}


def substitute(poly, m, rotation, dilation, cutoff):
    return {
        tuple(dilation * alpha[(i - rotation) % m] for i in range(m)): coefficient
        for alpha, coefficient in poly.items() if dilation * sum(alpha) <= cutoff
    }


def test_superposition(p, m):
    q = {alpha: Fraction(i + 1, p) for i, alpha in enumerate(columns(p, m, 1))}
    r = {alpha: Fraction((-1)**i, p) for i, alpha in enumerate(columns(p, m, 1))}
    cutoff = 2 * p * (p + 1)
    left = exp_jet(combine(q, r), m, cutoff // p)
    right = multiply(exp_jet(q, m, cutoff // p), exp_jet(r, m, cutoff // p), cutoff // p)
    assert left == right
    assert {a: (valuation(p, c), leading(p, c)) for a, c in left.items()} == {
        a: (valuation(p, c), leading(p, c)) for a, c in right.items()
    }
    sub_q = substitute(q, m, 1, p, cutoff)
    transported = substitute(left, m, 1, p, cutoff)
    assert transported == exp_jet(combine(sub_q, substitute(r, m, 1, p, cutoff)), m, cutoff)
    assert substitute(sub_q, m, 2, 1, cutoff) == substitute(q, m, 3, p, cutoff)
    # Independently compare applying two operators to a nonconstant input
    # against applying the pair given by the composition law.
    cutoff = p * (p + 1)
    f = {(0,) * m: Fraction(1), (1,) + (0,) * (m - 1): Fraction(2, 3)}
    q_op = dict(list(q.items())[:1])
    r_op = dict(list(r.items())[-1:])
    inner = multiply(exp_jet(r_op, m, cutoff // p), substitute(f, m, 2, 1, cutoff // p),
                     cutoff // p)
    sequential = multiply(exp_jet(q_op, m, cutoff), substitute(inner, m, 1, p, cutoff), cutoff)
    composite = multiply(exp_jet(combine(q_op, substitute(r_op, m, 1, p, cutoff)), m, cutoff),
                         substitute(f, m, 3, p, cutoff), cutoff)
    assert sequential == composite
    return len(left)


def test_frobenius(p, m):
    # F_(p^2) = F_p[u]/(u² - linear*u - constant).
    linear, constant = (1, 1) if p == 2 else (
        0, next(n for n in range(1, p) if pow(n, (p - 1) // 2, p) == p - 1)
    )

    def field_mul(x, y):
        a, b = x
        c, d = y
        return ((a*c + constant*b*d) % p, (a*d + b*c + linear*b*d) % p)

    def sigma(x):
        power = (1, 0)
        for _ in range(p):
            power = field_mul(power, x)
        return power

    for x in product(range(p), repeat=2):
        assert sigma(sigma(x)) == x
        assert (sigma(x) == x) == (x[1] == 0)
    initial = tuple((int(i == 0), int(i == 0)) for i in range(m))
    point = initial
    for step in range(1, lcm(m, 2) + 1):
        point = tuple(sigma(point[(i + 1) % m]) for i in range(m))
        assert (point == initial) == (step == lcm(m, 2))
    assert (1 + 1)**p != 1**p + 1**p
    assert weight(p, [p]) == weight(p, [0, 1])
    assert weight(p, [p]) != weight(p, [0] * p + [1])


def test_residues(p):
    # On one place exponents are d=p+1 and kd=p³+1.
    # At degree kd the two exponent multiplicity vectors are (k,0),(0,1).
    k = p * p - p + 1
    base = Fraction(1, factorial(k))
    unequal = (base, Fraction(1))
    tied = (base, (p - 1) * base)
    assert valuation(p, unequal[0]) < valuation(p, unequal[1])
    assert valuation(p, tied[0]) == valuation(p, tied[1])
    assert (leading(p, tied[0]) + leading(p, tied[1])) % p == 0
    assert valuation(p, sum(tied)) == valuation(p, base) + 1
    assert valuation(p, sum((base, -base))) is None
    if p > 2:
        assert valuation(p, 2 * base) == valuation(p, base)


def main():
    random = Random(SEED)
    print(f"PGA-001 exact verification; seed={SEED}")
    print("Carries per prime: all 3-digit words over [0,p+1], plus 20 seeded 6-digit words")
    print("Word entries in seeded cases: [0,3p]; schedules: lowest, highest, seeded random")
    print("Per (p,m): e=1,3; total multiplicities <=3 plus explicit kernel witness/control")
    print("Frobenius: every F_(p²) element and one point with full twisted period per orbit")
    print("Superposition: stated rational Q,R at degree 2(p+1), pullback through 2p(p+1); operator composition through p(p+1)")
    print("Residues: degree p³+1 on one place with 2 terms, prescribed coefficients")
    for p in PRIMES:
        words = list(product(range(p + 2), repeat=3))
        words += [tuple(random.randrange(3 * p + 1) for _ in range(6)) for _ in range(20)]
        for word in words:
            expected = radix(p, weight(p, word))
            for order in ("low", "high", "random"):
                actual, steps = carry(p, word, order, random)
                assert actual == expected
                assert (p - 1) * steps == sum(word) - sum(actual)
        test_residues(p)
        for m in range(1, 6):
            collisions, checked = test_fibers(p, m)
            test_frobenius(p, m)
            terms = test_superposition(p, m)
            print(f"p={p:2} orbit={m} words={len(words):4} multisets={checked:3} "
                  f"bounded_collision_fibers={collisions} superposed_jet_terms={terms:2} PASS")


if __name__ == "__main__":
    main()
