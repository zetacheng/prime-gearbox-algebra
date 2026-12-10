"""Exact exponent lifting, generalized CRT, and bounded radical certificates."""

from dataclasses import dataclass
from fractions import Fraction
from math import gcd, lcm


def valuation(value, p):
    """Return None for exact zero. The caller supplies a prime."""
    if value == 0:
        return None
    depth = 0
    while value % p == 0:
        depth += 1
        value //= p
    return depth


@dataclass(frozen=True)
class ExponentClass:
    residue: int
    period: int

    def minimum(self):
        return self.residue or self.period

    def contains(self, exponent):
        return (exponent - self.residue) % self.period == 0

    def count(self, bound):
        return max(0, (bound - self.minimum()) // self.period + 1)


def exponent_classes(a, b, u, p, precision):
    """Yield the class at each level, or None at and after the first failure."""
    if precision < 1 or p < 2 or (a*b*u) % p == 0:
        raise ValueError("requires a prime, positive precision, and unit inputs")
    target = -b * pow(a, -1, p) % p
    value, period, residue = 1, 0, None
    while True:
        if value == target:
            residue = period
        period += 1
        value = value*u % p
        if value == 1:
            break
    modulus = p
    for j in range(1, precision + 1):
        yield ExponentClass(residue, period) if residue is not None else None
        if j == precision or residue is None:
            continue
        next_modulus = modulus*p
        step = (pow(u, period, next_modulus) - 1) // modulus
        unit = a * pow(u, residue, next_modulus) % next_modulus
        error = ((unit + b) % next_modulus) // modulus
        if step:
            digit = -error * pow(unit*step, -1, p) % p
            residue += digit*period
            period *= p
        elif error:
            residue = None
        modulus = next_modulus


def exponent_class(a, b, u, p, precision):
    for result in exponent_classes(a, b, u, p, precision):
        if result is None:
            return None
    return result


def combine(left, right):
    if left is None or right is None:
        return None
    g = gcd(left.period, right.period)
    difference = right.residue - left.residue
    if difference % g:
        return None
    quotient = right.period // g
    digit = difference // g * pow(left.period // g, -1, quotient) % quotient
    return ExponentClass(left.residue + digit*left.period, left.period*quotient)


def joint_class(a, b, u, requirements):
    result = ExponentClass(0, 1)
    for p, precision in requirements:
        result = combine(result, exponent_class(a, b, u, p, precision))
        if result is None:
            break
    return result


def lte_kernel(u, p):
    """T, h with v_p(u^(T*m)-1)=h+v_p(m), and T forced above depth h-1."""
    if abs(u) <= 1 or p < 2 or u % p == 0:
        raise ValueError("requires a unit base of absolute value greater than one")
    if p == 2:
        if u % 4 == 1:
            return 1, valuation(u-1, p)
        return 2, valuation(u*u-1, p)
    base = exponent_class(1, -1, u, p, 1)
    h, modulus = 1, p*p
    while pow(u, base.period, modulus) == 1:
        h += 1
        modulus *= p
    return base.period, h


def least_return_exponent(u, requirements):
    """Least n>=1 with v_p(u^n-1)>=depth, for depths >= the kernel h."""
    periods = []
    for p, depth in requirements:
        t, h = lte_kernel(u, p)
        if depth < h:
            raise ValueError("threshold below the stated depth domain")
        periods.append(t*p**(depth-h))
    return lcm(*periods)


def primitive_pair(a, b):
    a, b = Fraction(a), Fraction(b)
    if not a or not b or not a+b:
        raise ValueError("the inputs and sum must be nonzero")
    den = lcm(a.denominator, b.denominator)
    x, y = int(a*den), int(b*den)
    g = gcd(x, y)
    return x//g, y//g


def factor(n):
    """Complete trial factorization for small certificates, using exact divisions."""
    if n == 0:
        raise ValueError("cannot factor zero")
    n = abs(n)
    factors = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        factors[n] = 1
    return factors


def bounded_prime_power_sums(p, q, bound, support):
    """Enumerate bounded powers p^i ± q^j with output supported on supplied primes."""
    for i in range(1, bound+1):
        a = p**i
        for j in range(1, bound+1):
            b = q**j
            for sign in (1,-1):
                c = abs(a+sign*b)
                if not c:
                    continue
                cofactor = c
                for prime in support:
                    cofactor //= prime**valuation(cofactor,prime)
                if cofactor == 1:
                    yield i,j,sign,c
