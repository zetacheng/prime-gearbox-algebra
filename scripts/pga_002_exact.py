"""Exact exhaustive small packing tests and rational LP primal/dual certificates."""

from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial
from random import Random

PRIMES = (2, 3, 5, 7, 11)
SEED = 20261208


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def digit_sum(p, n):
    result = 0
    while n:
        n, digit = divmod(n, p)
        result += digit
    return result


def digit_length(p, n):
    result = 0
    while n:
        n //= p
        result += 1
    return result


def valuation(p, value):
    def order(n):
        result = 0
        while n % p == 0:
            result += 1
            n //= p
        return result

    return None if not value else order(value.numerator) - order(value.denominator)


def score(p, q):
    return sum((p - 1) * x - digit_sum(p, x) for x in q)


def unit(m, i):
    return tuple(int(i == j) for j in range(m))


def individual(matrix, b):
    return tuple(min(F(cap, c) for c, cap in zip(col, b, strict=True) if c)
                 for col in zip(*matrix, strict=True))


def feasible(matrix, b, q):
    return all(dot(row, q) <= cap for row, cap in zip(matrix, b, strict=True))


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


def integer_points(matrix, b):
    return tuple(q for q in product(*(range(floor(a) + 1) for a in individual(matrix, b)))
                 if feasible(matrix, b, q))


def linear_system(matrix, b):
    rows = [list(map(F, row)) + [F(rhs)] for row, rhs in zip(matrix, b, strict=True)]
    for j in range(len(rows)):
        pivot = next((i for i in range(j, len(rows)) if rows[i][j]), None)
        if pivot is None:
            return None
        rows[j], rows[pivot] = rows[pivot], rows[j]
        base = [x / rows[j][j] for x in rows[j]]
        rows[j] = base
        for i, row in enumerate(rows):
            if i != j and row[j]:
                rows[i] = [x - row[j] * y for x, y in zip(row, base, strict=True)]
    return tuple(row[-1] for row in rows)


@lru_cache(maxsize=None)
def exact_lp(matrix, b):
    n = len(matrix[0])
    inequalities = matrix + tuple(tuple(-x for x in unit(n, i)) for i in range(n))
    rhs = b + (0,) * n
    x, best = (F(0),) * n, F(0)
    for basis in combinations(range(len(rhs)), n):
        u = linear_system([inequalities[i] for i in basis], [rhs[i] for i in basis])
        if u is not None and sum(u) > best and feasible(inequalities, rhs, u):
            x, best = u, sum(u)
    tight = [i for i, row in enumerate(matrix) if dot(row, x) == b[i]]
    cols = tuple(zip(*matrix, strict=True))
    for k in range(1, min(n, len(tight)) + 1):
        for support in combinations(tight, k):
            for active_cols in combinations(cols, k):
                values = linear_system([[col[i] for i in support] for col in active_cols], [1] * k)
                if values is None or min(values) < 0:
                    continue
                dual_map = dict(zip(support, values, strict=True))
                dual = tuple(dual_map.get(i, F(0)) for i in range(len(b)))
                if all(dot(col, dual) >= 1 for col in cols) and dot(b, dual) == best:
                    assert min(x) >= 0 and feasible(matrix, b, x)
                    return x, dual, best
    raise AssertionError((matrix, b, x, best))


def thresholds(p, c):
    return c if p > 2 else tuple(x - x % 2 for x in c)


def check_budget(p, matrix, b, points, x, dual, lp, scale=1):
    assert all(dot(col, dual) >= 1 for col in zip(*matrix, strict=True))
    assert min(dual) >= 0
    cb = tuple(scale * cap for cap in b)
    assert dot(cb, dual) == scale * lp
    joint = max(score(p, q) for q in points)
    n_best = sum(score(p, q) == joint for q in points)
    c = tuple(map(floor, individual(matrix, cb)))
    ind = score(p, c)
    assert (joint == ind) == feasible(matrix, cb, thresholds(p, c))
    assert 0 <= joint <= ind
    observed = scale * lp - F(joint, p - 1)
    rounded = tuple(floor(scale * y) for y in x)
    assert rounded in points
    exact_bound = scale * lp - F(score(p, rounded), p - 1)
    integer_bound = sum(1 + digit_length(p, scale) + digit_length(p, max(1, ceil(y)))
                        for y in x if y)
    assert 0 <= observed <= exact_bound <= integer_bound
    independent_lp = sum(individual(matrix, b))
    assert (independent_lp == lp) == feasible(matrix, b, individual(matrix, b))
    if lp == independent_lp:
        assert ind == joint
    c_cont = individual(matrix, b)
    ind_error = scale * independent_lp - F(ind, p - 1)
    ind_bound = sum(1 + digit_length(p, scale) + digit_length(p, max(1, ceil(y)))
                    for y in c_cont if y)
    assert 0 <= ind_error <= ind_bound
    fluctuation = F(ind - joint, p - 1) - scale * (independent_lp - lp)
    assert -ind_bound <= fluctuation <= integer_bound
    return joint, n_best, ind - joint, observed


def rotate(q):
    return q[-1:] + q[:-1]


def matrices(n):
    independent = tuple(unit(n, i) for i in range(n))
    shared = ((1,) * n,)
    pairwise = tuple(tuple(int(j in pair) for j in range(n))
                     for pair in combinations(range(n), 2)) or shared
    cyclic = tuple(tuple(2 * (j == i) + (j == (i + 1) % n) for j in range(n))
                   for i in range(n))
    return (("independent", independent), ("shared", shared),
            ("pairwise", pairwise), ("cycle", cyclic))


def score_tests(p):
    max_arg = 2 * p + 3
    for a, b in product(range(max_arg + 1), repeat=2):
        assert score(p, (a,)) == (p - 2) * a + (p - 1) * valuation(p, F(factorial(a)))
        gain = F(score(p, (a + b,)) - score(p, (a, b)), p - 1)
        assert gain == valuation(p, F(factorial(a + b), factorial(a) * factorial(b)))
    assert score(p, (p,)) == score(p, (1, p - 1)) + p - 1
    for k in (1, 2, 3):
        for n, expected in ((p**k, F(1, p - 1)), (p**k - 1, F(k))):
            for m in range(1, 6):
                row = ((1,) * m,)
                # The row sum is bounded by n. Check witness and concentration over
                # the whole feasible domain for small cases and use the sum formula
                # for the larger cases.
                witness = (n,) + (0,) * (m - 1)
                joint = score(p, witness)
                assert feasible(row, (n,), witness)
                if n <= 12:
                    assert max(score(p, q) for q in integer_points(row, (n,))) == joint
                assert n - F(joint, p - 1) == expected


def special_cases():
    p = 2
    matrix = ((1, 1, 0), (0, 1, 1), (1, 0, 1))
    b = (5, 5, 6)
    points = integer_points(matrix, b)
    x, dual, lp = exact_lp(matrix, b)
    assert x == (3, 2, 3) and dual == (F(1, 2),) * 3 and lp == 8
    assert [q for q in points if sum(q) == 8] == [(3, 2, 3)]
    assert score(p, x) == 3 and score(p, (2, 0, 4)) == 4
    assert max(score(p, q) for q in points) == 4
    print("integral throughput optimizer counterexample: triangle L=8, score=3, D_2=4")
    for p in PRIMES:
        for k in (0, 1, 2):
            n = 2 * p**k
            v = (p**k,) * 3
            assert feasible(matrix, (n,) * 3, v)
            assert F(3 * n, 2) - F(score(p, v), p - 1) == F(3, p - 1)
        for coefficients in [(F(1), F(p)), (F(1), F(p - 1)), (F(1), F(-1))]:
            for mu in (0, 1, 2, 3):
                for cap in range(4):
                    fiber = [q for q in integer_points(((1, 1),), (cap,)) if sum(q) == mu]
                    terms = [coefficients[0]**a * coefficients[1]**b / (factorial(a) * factorial(b))
                             for a, b in fiber]
                    if terms:
                        limit = min(valuation(p, x) for x in terms)
                        actual = valuation(p, sum(terms))
                        assert actual is None or actual >= limit >= -F(max(score(p, q) for q in fiber), p - 1)
                    else:
                        assert valuation(p, sum(terms)) is None
    assert feasible(((1, 1),), (1,), (1, 0))
    assert score(2, (1, 1)) == score(2, (1, 0)) == 0
    assert score(2, (4, 0)) > score(2, (2, 2))
    assert F(36, 3) - 3 - F(score(3, (9,)), 2) == F(1, 2)
    print("negative controls: binary plateau, integral symmetric average, zero linear hybrid margin")
    print("constrained exponential fibers: 5 primes × 3 coefficient pairs × 4 degrees × 4 caps")


def main():
    random = Random(SEED)
    print(f"PGA-002 exact verification; seed={SEED}; primes={PRIMES}")
    print("n=1..5; identity, unit shared row, all unweighted pairs, weighted cyclic incidence")
    print("each matrix: caps all 0, all 4, or seeded [0,5]; exhaustive boxes, scales 1 and 2")
    print("factorial/Kummer: a,b=0..2p+3; digit extremes k=1..3; rational vertex n=2p^k, k=0..2")
    counts = dict.fromkeys(PRIMES, 0)
    for n in range(1, 6):
        for name, matrix in matrices(n):
            for capacity_kind, b in enumerate(((0,) * len(matrix), (4,) * len(matrix),
                                               tuple(random.randrange(6) for _ in matrix))):
                x, dual, lp = exact_lp(matrix, b)
                for scale in (1, 2):
                    points = integer_points(matrix, tuple(scale * cap for cap in b))
                    if capacity_kind < 2:
                        assert set(points) == {rotate(q) for q in points}
                    symmetric = tuple(q for q in points if len(set(q)) == 1)
                    avg = (sum(x) / n,) * n
                    if capacity_kind < 2:
                        assert feasible(matrix, b, avg)
                    for p in PRIMES:
                        joint, n_best, saving, error = check_budget(
                            p, matrix, b, points, x, dual, lp, scale,
                        )
                        assert max(score(p, q) for q in symmetric) <= joint
                        if capacity_kind < 2:
                            assert all(score(p, q) == score(p, rotate(q)) for q in points)
                        counts[p] += n_best > 1
                if name == "cycle" and n > 1:
                    assert set(integer_points(matrix, rotate(b))) == {
                        rotate(q) for q in integer_points(matrix, b)
                    }
            print(f"n={n} family={name} exact LP/dual and exhaustive arithmetic PASS")
    for p in PRIMES:
        score_tests(p)
        print(f"p={p} instances with multiple arithmetic maximizers={counts[p]}")
    matrix = ((1, 1),)
    assert not feasible(((1, 0), (0, 1)), (1, 0), (0, 1))
    assert max(score(3, q) for q in integer_points(matrix, (1,))) == 1
    special_cases()
    print("All PGA-002 checks passed.")


if __name__ == "__main__":
    main()
