"""Deterministic certificates and independent small-instance comparisons."""

import json
from fractions import Fraction
from itertools import product
from math import factorial, prod
from random import Random

from pga_007_inverse import Problem, reconstruct
from pga_019_network import Jets, bitwise_transfer, collision_network, contract, quotient_transfer, table


def emit(group, **data):
    print(json.dumps({"group": group, **data}, sort_keys=True))


def check_collision():
    rng = Random(19)
    for _ in range(48):
        problem = Problem((2, 3, 2), (((1, 1, -1), rng.randrange(-3, 7)),),
                          (((-2, 1, 2), rng.randrange(-2, 11)),),
                          (((1, 0, -1), rng.randrange(3), 3),))
        domain, unweighted = collision_network(problem)
        source = [q for q in product(range(3), range(4), range(3)) if problem.accepts(q)]
        assert len(source) == reconstruct(problem, 2).count
        assert contract(domain, unweighted, (2, 0, 1)).table[()] == len(source)
        boundary = contract(domain, unweighted, (0, 2)).table
        assert boundary == {(j,): sum(q[1] == j for q in source) for j in range(4)}

        def weight(i, q):
            return Fraction((i - 2)**q, factorial(q))

        _, weighted = collision_network(problem, weight)
        reference = sum(prod(weight(i, x) for i, x in enumerate(q)) for q in source)
        assert contract(domain, weighted, (0, 1, 2)).table[()] == reference
        for p in (2, 3, 5):
            for h in (1, 3, 8):
                ops = Jets(p, h)
                lifted = [table(domain, f.scope, lambda *x: ops.lift(f.table[x])) for f in weighted]
                actual = contract(domain, lifted, (1, 2, 0), None, (0, 1),
                                  ops.add, ops.mul).table[()]
                terms = [ops.lift(prod(weight(i, x) for i, x in enumerate(q))) for q in source]
                orders = [term[0] for term in terms if term is not None]
                if not orders:
                    assert actual is None and reference == 0
                    continue
                anchor = min(orders)
                scale = Fraction(p)**(-anchor)
                normalized = reference * scale
                residue = normalized.numerator * pow(normalized.denominator, -1, p**h)
                assert actual == (anchor, residue % p**h)
    emit("collision", bounded_instances=48, inherited_digit_dp="agree",
         fixed_precision_checks=48*9, weighted_domain="Q")


def check_precision():
    entries = []
    # Direct two-term contributions share the same zero anchor.
    for d in (1, 2, 7, 33):
        a = 1
        b = 2**d - 1
        exact = Jets(2, d+1)
        short = Jets(2, d)
        assert exact.certificate(exact.add(exact.lift(a), exact.lift(b)))["valuation"] == d
        assert short.certificate(short.add(short.lift(a), short.lift(b)))["valuation_at_least"] == d
        entries.append(d)
    ops = Jets(2, 5)
    tied = ops.add(ops.lift(1), ops.lift(-1))
    assert tied == (0, 0) and ops.certificate(tied) == {"anchor": 0, "valuation_at_least": 5}
    # At e=2, in Q_3(pi) with pi^2=3, 1-1+pi^3 has uniformizer valuation 3.
    def quadratic_order(a, b):
        orders = [2*item[0] + offset for offset, c in enumerate((a, b))
                  if (item := Jets(3, 5).lift(c)) is not None]
        return min(orders, default=None)
    assert quadratic_order(1-1, 3) == 3
    emit("precision", finite_depths=entries, exact_zero_anchor=tied, ramified_order=3)


def check_cost_polynomials():
    rng = Random(191)
    cases = 0
    for h in (1, 3, 7):
        ops = Jets(2, h)
        d = {0: 2, 1: 2, 2: 2}
        for _ in range(20):
            source = [table(d, scope, lambda *_: Fraction(rng.randrange(-4, 5), 16))
                      for scope in ((0, 1), (1, 2), (0, 2))]
            anchors = [min(ops.lift(x)[0] for x in f.table.values() if x) for f in source
                       if any(f.table.values())]
            if len(anchors) != len(source):
                continue
            ranges = [max(ops.lift(x)[0] for x in f.table.values() if x)-m
                      for f, m in zip(source, anchors)]
            dimension = 1 + sum(ranges)

            def polynomial(a, b):
                return tuple(sum(a[j]*b[k-j] for j in range(k+1)) % modulus
                             for k in range(dimension))

            results = []
            for count, modulus in ((True, 16), (False, ops.modulus)):
                zero = (0,)*dimension
                one = (1,) + zero[1:]
                tables = []
                for f, m in zip(source, anchors):
                    def entry(*x):
                        item = ops.lift(f.table[x])
                        if item is None:
                            return zero
                        shift, unit = item
                        return tuple((1 if count else unit) if j == shift-m else 0
                                     for j in range(dimension))
                    tables.append(table(d, f.scope, entry))
                results.append(contract(d, tables, (0, 1, 2), zero, one,
                                        lambda a,b: tuple((x+y) % modulus for x,y in zip(a,b)),
                                        polynomial).table[()])
            counts, units = results
            layers = [k for k, c in enumerate(counts) if c]
            lifted = [table(d, f.scope, lambda *q: ops.lift(f.table[q])) for f in source]
            direct = contract(d, lifted, (2, 0, 1), None, (0, 1), ops.add, ops.mul).table[()]
            if layers:
                first = layers[0]
                assert direct == (sum(anchors) + first,
                                  sum(units[j]*2**(j-first) for j in layers) % ops.modulus)
            else:
                assert direct is None
            cases += 1
    emit("cost_polynomials", instances=cases, fast_external_solver_executed=False)


def check_symmetry():
    rng = Random(190)
    for n in range(9):
        for modulus in (2, 16, 81, 1009):
            matrix = tuple(tuple(rng.randrange(-3, 5) for _ in range(2)) for _ in range(2))
            fences = [[rng.randrange(-3, 7) for _ in range(n+1)] for _ in range(4)]
            assert quotient_transfer(n, matrix, fences, modulus) == bitwise_transfer(n, matrix, fences, modulus)
    n = 3
    matrix = ((2, -1), (3, 5))
    fences = [[2, 0, 4, 7], [3, 0, 2, 1]]
    direct = sum(fences[0][sum(x)] * fences[1][sum(y)]
                 * prod(matrix[a][b] for a, b in zip(x, y))
                 for x in product(range(2), repeat=n) for y in product(range(2), repeat=n))
    assert quotient_transfer(n, matrix, fences, 81) == direct % 81
    emit("symmetry", random_checks=36, independent_enumeration=direct,
         characteristic_dividing_orbit=True)


def check_digit_network():
    cases = 0
    for target in range(11):
        for radix in (2, 3):
            # Each coordinate is encoded by exactly two digits and is independently capped.
            bound = radix**2 - 1
            problem = Problem((bound, bound), (((1, 2), target),))
            digits = list(product(range(radix), repeat=2))
            states = range(-1, 4)
            domains = {"c0": len(states), "d0": len(digits), "c1": len(states),
                       "d1": len(digits), "c2": len(states)}
            factors = [table(domains, ("c0",), lambda i: int(states[i] == 0)),
                       table(domains, ("c2",), lambda i: int(states[i] == target // radix**2))]
            for j in range(2):
                def step(c, digit, out):
                    a,b = digits[digit]
                    return int(states[c] + a + 2*b - target//radix**j % radix == radix*states[out])
                factors.append(table(domains, (f"c{j}", f"d{j}", f"c{j+1}"), step))
            result = contract(domains, factors, tuple(domains)).table[()]
            assert result == reconstruct(problem, radix).count
            assert result == sum(x + 2*y == target for x,y in product(range(bound+1), repeat=2))
            cases += 1
    emit("digits", cases=cases, carry_bond=5, digit_bundle_bonds=[4,9])


def check_geometry():
    n = 7
    domains = dict.fromkeys(range(n), 2)
    # A star gives a width-one leaf order and a width-six center-first order.
    star = [table(domains, (0, v), lambda a,b: 1+a+2*b) for v in range(1, n)]
    reference = sum(prod(1+x[0]+2*b for b in x[1:]) for x in product(range(2), repeat=n))
    assert contract(domains, star, tuple(range(n))).table[()] == reference
    assert contract(domains, star, tuple(range(1,n))+(0,)).table[()] == reference
    emit("geometry", variables=n, primal_widths=[1,6], exact_scalar=reference)


def check_applications():
    domains = dict(enumerate((5, 3, 2, 2)))
    f = table(domains, tuple(domains), lambda a,b,c,d: int(a+2*b+3*c+4*d == 4))
    assert contract(domains, [f], tuple(domains)).table[()] == 5

    def multiply(a, b):
        return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2))
                     for i in range(2))

    i = ((0, -1), (1, 0))
    j = ((0, 1), (1, 0))
    ij, ji = multiply(i, j), multiply(j, i)
    assert ij != ji and ij == tuple(tuple(-x for x in row) for row in ji)
    d = {0: 2, 1: 2, 2: 2}
    pieces = [table(d, (0, 1), lambda a,b: i[a][b]), table(d, (1, 2), lambda a,b: j[a][b])]
    assert contract(d, pieces, (1,)).table == {(a,b): ij[a][b] for a,b in product(range(2), repeat=2)}
    crt_domains = {0: 36}
    congruences = [table(crt_domains, (0,), lambda x: int(x % 4 == 3)),
                   table(crt_domains, (0,), lambda x: int(x % 9 == 7))]
    assert contract(crt_domains, congruences, ()).table[(7,)] == 1
    assert contract(crt_domains, congruences, (0,)).table[()] == 1
    # Multiplicative formal group [2](T)=2T+T^2 and [4](T)=(1+T)^4-1.
    coefficients = {1: 2, 2: 1}
    xy = {0: 2, 1: 2}
    a = table(xy, (0,), lambda x: coefficients[x+1])
    b = table(xy, (1,), lambda x: coefficients[x+1])
    composed = [0]
    for degree in range(1, 5):
        rhs = table(xy, (0, 1), lambda x,y: int(x+y+2 == degree))
        composed.append(2*coefficients.get(degree, 0) + contract(xy, [a,b,rhs], (0, 1)).table[()])
    assert composed == [0,4,6,4,1]
    emit("applications", partitions_of_four=5, split_quaternion_products=[ij, ji],
         crt_representative=7, multiplicative_formal_group_4=composed)


if __name__ == "__main__":
    check_collision()
    check_precision()
    check_cost_polynomials()
    check_symmetry()
    check_digit_network()
    check_geometry()
    check_applications()
