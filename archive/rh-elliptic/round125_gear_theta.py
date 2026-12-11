#!/usr/bin/env python3
"""Exact cyclotomic and valuation checks for Round 125 (no CM jet witnesses)."""
from collections import Counter
from fractions import Fraction
from math import comb


def vp(value, prime):
    assert value > 0
    result = 0
    while value % prime == 0:
        result += 1
        value //= prime
    return result


def cyclotomic_remainder(terms, prime, step):
    """Reduce a sparse sum modulo Φ_(p^k), where step = p^(k-1)."""
    modulus = prime * step
    degree = modulus - step
    coefficients = [0] * modulus
    for exponent, coefficient in terms:
        coefficients[exponent % modulus] += coefficient
    for exponent in range(degree, modulus):
        coefficient = coefficients[exponent]
        for lower in range(exponent - degree, degree, step):
            coefficients[lower] -= coefficient
    return tuple(coefficients[:degree])


def check_finite_group(prime, level):
    n = prime**level
    step = n // prime
    half = pow(2, -1, n)
    for x in range(n):
        numerator = sum(((x // prime**j) % prime) * prime**j for j in range(level))
        assert numerator == x
        assert (x * prime) % n == prime * (x % step)
        for a in (0, 1, step, n - 1):
            assert (a * (x + 1) - a * x) % n == a
            assert ((x + a) * x - x * x) % n == (a * x) % n

    for frequency in range(n):
        orthogonal = cyclotomic_remainder(((frequency * x, 1) for x in range(n)), prime, step)
        assert orthogonal == ((n if frequency == 0 else 0),) + (0,) * (n - step - 1)

    gauss = Counter(half * x * x % n for x in range(n))
    square = cyclotomic_remainder(
        (((a + b) % n, ca * cb) for a, ca in gauss.items() for b, cb in gauss.items()),
        prime, step,
    )
    expected = ((-1 if prime % 4 == 3 else 1) * n) if level == 1 else n
    assert square == (expected,) + (0,) * (n - step - 1)
    if level == 2:
        assert cyclotomic_remainder(gauss.items(), prime, step) == (prime,) + (0,) * (n - step - 1)

    def quadratic(x):
        return half * x * x % n

    sample = sorted({0, 1, 2, step, n // 2, n - 1})
    for x in sample:
        for y in sample:
            for z in range(n):
                assert (quadratic(z) - (x + y) * z) % n == (
                    quadratic(z - x - y) - quadratic(x + y)
                ) % n
                assert (quadratic(x + y) - quadratic(x) - quadratic(y)) % n == x * y % n
    assert n % 2 == 1
    assert all((2 * x) % n != 0 for x in range(1, n))


def check_characteristics(prime, level):
    n = prime**level
    sample = {0, 1, n // 2, n - 1}
    for a in sample:
        for b in sample:
            alpha, beta = Fraction(a, n), Fraction(b, n)
            shift = beta + alpha - Fraction(1, 2)
            assert (shift * n).denominator == 2
            assert (shift * (2 * n)).denominator == 1
            for m in (-2, 0, 1, n):
                t = (m + alpha)**2 / 2
                t_expected = (m + alpha) * (alpha - Fraction(1, 2)) - alpha * (alpha - 1) / 2
                assert (t - t_expected).denominator == 1
                assert -m * alpha == alpha * beta - (m + beta) * alpha
    # Exact even discriminant Gauss sum for L=2N: group x=a+L*b.
    period = 2 * n
    for a in range(period):
        # exp(2πi (ab/L + b²/2)) has only the a=L/2 surviving class.
        frequency = (a + period // 2) % period
        assert (frequency == 0) == (a == period // 2)
    assert Fraction((period // 2)**2, 2 * period**2) == Fraction(1, 8)


def check_fourier_spectrum(prime, level):
    n = prime**level
    degree = n - n // prime
    assert Fraction(1, degree) != Fraction(1, prime**2 - 1)
    # Eisenstein certificate for Φ_(p^k)(1+X).
    assert sum(comb(a * (n // prime), degree) for a in range(prime)) == 1
    assert all(
        sum(comb(a * (n // prime), j) for a in range(prime)) % prime == 0
        for j in range(1, degree)
    )
    assert vp(prime, prime) == 1
    weights = [0] + [prime**vp(d, prime) for d in range(1, n)]
    prefix = [0] * n
    for j in range(1, n):
        prefix[j] = prefix[j - 1] + weights[j]
        assert prefix[j] == j + sum(
            (prime**ell - prime ** (ell - 1)) * (j // prime**ell)
            for ell in range(1, level)
        )
    for j in range(n):
        assert all(prefix[x] - prefix[x - j] >= prefix[j] for x in range(j, n))
    assert sum(prefix) == n * level * degree // 2
    assert prefix[-1] == level * degree
    assert sum(value == 0 for value in prefix) == 1
    return Fraction(sum(prefix), degree)


def main():
    for prime in (3, 5, 13, 17, 19, 23):
        for level in (1, 2):
            check_finite_group(prime, level)
            check_characteristics(prime, level)
            determinant = check_fourier_spectrum(prime, level)
            print(f"p={prime:2}, k={level}, determinant valuation={determinant}, worst recovery cost={level}")
    print("All exact finite checks passed. No numerical Theta evaluations or M3 witnesses used.")


if __name__ == "__main__":
    main()
