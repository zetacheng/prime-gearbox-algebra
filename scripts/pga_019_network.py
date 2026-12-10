"""Finite table contraction, normalized jets, and exchangeable strand transfer."""

from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from math import comb

from pga_007_inverse import dot


@dataclass(frozen=True)
class Factor:
    scope: tuple
    table: dict


def assignments(domains, scope):
    return product(*(range(domains[v]) for v in scope))


def table(domains, scope, entry):
    return Factor(scope, {key: entry(*key) for key in assignments(domains, scope)})


def contract(domains, factors, order, zero=0, one=1, add=None, mul=None):
    """Eliminate precisely the specified variables and retain all others."""
    if add is None:
        add = lambda a, b: a + b
    if mul is None:
        mul = lambda a, b: a * b
    active = list(factors)
    if len(set(order)) != len(order) or any(v not in domains for v in order):
        raise ValueError("invalid elimination order")
    for variable in order:
        bucket = [f for f in active if variable in f.scope]
        active = [f for f in active if variable not in f.scope]
        scope = tuple(dict.fromkeys(v for f in bucket for v in f.scope if v != variable))
        reduced = {}
        for key in assignments(domains, scope):
            state = dict(zip(scope, key))
            total = zero
            for x in range(domains[variable]):
                state[variable] = x
                weight = one
                for f in bucket:
                    weight = mul(weight, f.table[tuple(state[v] for v in f.scope)])
                total = add(total, weight)
            reduced[key] = total
        active.append(Factor(scope, reduced))
    boundary = tuple(v for v in domains if v not in order)

    def entry(*key):
        state = dict(zip(boundary, key))
        weight = one
        for f in active:
            weight = mul(weight, f.table[tuple(state[v] for v in f.scope)])
        return weight

    return table(domains, boundary, entry)


def collision_network(problem, weights=None):
    """A bounded linear instance with one table per nonconstant row."""
    domains = dict(enumerate(u + 1 for u in problem.upper))
    factors = []

    def append(row, check):
        scope = tuple(i for i, a in enumerate(row) if a)
        coeffs = tuple(row[i] for i in scope)
        factors.append(table(domains, scope, lambda *q: int(check(dot(coeffs, q)))))

    for row, target in problem.equalities:
        append(row, lambda v: v == target)
    for row, cap in problem.resources:
        append(row, lambda v: v <= cap)
    for row, residue, modulus in problem.modular:
        append(row, lambda v: (v - residue) % modulus == 0)
    if weights is not None:
        for i in domains:
            factors.append(table(domains, (i,), lambda q: weights(i, q)))
    return domains, factors


def valuation(n, p):
    if not n:
        raise ValueError("finite valuation requires a nonzero value")
    order = 0
    while n % p == 0:
        n //= p
        order += 1
    return order


@dataclass(frozen=True)
class Jets:
    """None denotes no nonzero monomial. (m,0) retains a finite anchor."""
    p: int
    h: int

    def __post_init__(self):
        if self.p < 2 or self.h < 1:
            raise ValueError("requires a prime and positive precision")

    @property
    def modulus(self):
        return self.p ** self.h

    def lift(self, value):
        value = Fraction(value)
        if not value:
            return None
        a = valuation(value.numerator, self.p)
        b = valuation(value.denominator, self.p)
        unit = value.numerator // self.p**a
        inverse = pow(value.denominator // self.p**b, -1, self.modulus)
        return a - b, unit * inverse % self.modulus

    def add(self, a, b):
        if a is None or b is None:
            return b if a is None else a
        if b[0] < a[0]:
            a, b = b, a
        gap = b[0] - a[0]
        aligned = self.p**gap * b[1] if gap < self.h else 0
        return a[0], (a[1] + aligned) % self.modulus

    def mul(self, a, b):
        if a is None or b is None:
            return None
        return a[0] + b[0], a[1] * b[1] % self.modulus

    def certificate(self, a):
        if a is None:
            return {"exact_zero": True}
        order, residue = a
        if not residue:
            return {"anchor": order, "valuation_at_least": order + self.h}
        return {"anchor": order, "valuation": order + valuation(residue, self.p)}


def quotient_transfer(n, matrix, fences, modulus):
    """Orbit masses under simultaneous strand permutations."""
    a, b = matrix[0]
    c, d = matrix[1]
    powers = [[pow(x, k, modulus) for k in range(n + 1)] for x in (a, b, c, d)]
    binomials = [[comb(k, j) % modulus for j in range(k + 1)] for k in range(n + 1)]
    pa, pb, pc, pd = powers
    kernel = []
    for k in range(n + 1):
        kernel.append([
            sum(binomials[k][l] * binomials[n-k][j-l] * pa[n-k-j+l]
                * pb[j-l] * pc[k-l] * pd[l]
                for l in range(max(0, j+k-n), min(j,k)+1)) % modulus
            for j in range(n + 1)])
    mass = [binomials[n][j] * fences[0][j] % modulus for j in range(n + 1)]
    for fence in fences[1:]:
        mass = [sum(mass[k] * kernel[k][j] for k in range(n + 1)) * f % modulus
                for j, f in enumerate(fence)]
    return sum(mass) % modulus


def bitwise_transfer(n, matrix, fences, modulus):
    """Classical mode-by-mode application of a Kronecker power."""
    size = 1 << n
    population = [key.bit_count() for key in range(size)]
    state = [fences[0][k] % modulus for k in population]
    a, b = matrix[0]
    c, d = matrix[1]
    for fence in fences[1:]:
        for bit in range(n):
            stride = 1 << bit
            for base in range(0, size, 2 * stride):
                for j in range(base, base + stride):
                    x, y = state[j], state[j + stride]
                    state[j] = (a*x + c*y) % modulus
                    state[j + stride] = (b*x + d*y) % modulus
        state = [x * fence[k] % modulus for x, k in zip(state, population)]
    return sum(state) % modulus
