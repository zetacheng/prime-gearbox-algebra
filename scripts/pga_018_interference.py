"""Exact evaluators for sparse factored Laurent-free polynomials in cyclic group rings."""

from collections import Counter
from itertools import product
from math import prod

from pga_016_towers import power_mod
from pga_017_multivariate import cyclic_parameters, monomial_cost


def accumulate(values, key, value, modulus):
    value = (values.get(key, 0) + value) % modulus
    if value:
        values[key] = value
    else:
        values.pop(key, None)


def aggregate(terms, modulus):
    result = {}
    for alpha, coefficient in terms:
        accumulate(result, alpha, coefficient, modulus)
    return result


def evaluate(p, levels, k, layers, *, grouped=True, support=True, variable_precision=True):
    """Return the exact mass vector and operation counts for the declared pass settings."""
    params = [cyclic_parameters(p, n) for n in levels]
    modulus = p**k
    powers = [p**j for j in range(k+1)] if support else []
    zero = (0,)*len(levels)
    state = {zero: 1}
    stats = Counter()
    for row in layers:
        stats["input_terms"] += len(row)
        terms = list(aggregate(row, modulus).items()) if grouped else row
        stats["grouped_terms"] += len(terms)
        successor = {}
        for alpha, a in state.items():
            for beta, b in terms:
                stats["pairs"] += 1
                gamma = tuple(x+y for x, y in zip(alpha, beta, strict=True))
                charge = 0
                if support:
                    for j, (q, e) in zip(gamma, params, strict=True):
                        c = monomial_cost(j, q, e)
                        if c is None:
                            charge = k
                            break
                        charge += c
                    if charge >= k:
                        stats["support_drops"] += 1
                        continue
                precision = powers[k-charge] if support and variable_precision else modulus
                stats["multiplications"] += 1
                accumulate(successor, gamma, a*b, precision)
        state = successor
        stats["peak_states"] = max(stats["peak_states"], len(state))
    result, columns = decode(p, levels, k, state)
    stats["output_terms"] = len(result)
    stats["decode_columns"] = columns
    stats["retained_monomials"] = len(state)
    return result, dict(stats)


def decode(p, levels, k, state):
    """Convert polynomial coordinates to the group basis using binary modular powering."""
    modulus = p**k
    q = [p**n for n in levels]
    columns = {}
    result = {}
    for alpha, weight in state.items():
        for i, j in enumerate(alpha):
            key = (i, j)
            if key not in columns:
                columns[key] = [(a, b) for a, b in enumerate(
                    power_mod([-1, 1], j, [-1]+[0]*(q[i]-1)+[1], modulus)) if b]
        for entries in product(*(columns[i, j] for i, j in enumerate(alpha))):
            accumulate(result, tuple(a for a, _ in entries), weight*prod(b for _, b in entries), modulus)
    return result, len(columns)


def convolution(left, right, q, modulus):
    """Sparse classical cyclic convolution with eager equal-key folding."""
    result = {}
    for alpha, a in left.items():
        for beta, b in right.items():
            x = tuple((i+j) % n for i, j, n in zip(alpha, beta, q, strict=True))
            accumulate(result, x, a*b, modulus)
    return result


def cyclic_baseline(p, levels, k, layers):
    modulus = p**k
    q = [p**n for n in levels]
    result = {(0,)*len(q): 1}
    cache = {}
    for row in layers:
        terms = aggregate(row, modulus)
        key = tuple(sorted(terms.items()))
        if key not in cache:
            cache[key] = decode(p, levels, k, terms)[0]
        result = convolution(result, cache[key], q, modulus)
    return result


def project_marginal(masses, axes, modulus):
    result = {}
    for coordinate, value in masses.items():
        accumulate(result, tuple(coordinate[i] for i in axes), value, modulus)
    return result


def interference_depth(x, y, p, cap):
    """Return a finite depth below cap, or a certified lower bound at cap."""
    v = 0
    residue = (x+y) % (p**cap)
    if not residue:
        return cap, False
    while residue % p == 0:
        v += 1
        residue //= p
    return v, True
