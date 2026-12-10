"""Deterministic verification against independent modular and integer enumeration."""

import json
import sys
from fractions import Fraction
from itertools import product
from math import gcd, lcm, prod
from random import Random

from pga_013_arithmetic import (
    bounded_prime_power_sums, combine, ExponentClass, exponent_classes, factor, joint_class,
    least_return_exponent, primitive_pair, valuation,
)


def emit(case, **kwargs):
    print(json.dumps({"case": case, **kwargs}, sort_keys=True))


def primitive_checks():
    cases = 0
    for a,b in product(range(-19,20), repeat=2):
        if not a or not b or not 17*a+13*b:
            continue
        x,y = primitive_pair(Fraction(a, 13), Fraction(b, 17))
        support = set(factor(a*17)) | set(factor(b*13)) | set(factor(x+y)) | {13,17}
        excess = {}
        for p in support:
            va = valuation(a, p)-valuation(13, p)
            vb = valuation(b, p)-valuation(17, p)
            vs = valuation(17*a+13*b, p)-valuation(221, p)
            depth = vs-min(va,vb)
            assert depth >= 0
            if va != vb:
                assert depth == 0
            excess[p] = depth
        assert prod(p**k for p,k in excess.items()) == abs(x+y)
        assert abs(x+y) <= 2*max(abs(x), abs(y))
        if x*y < 0:
            assert abs(x+y) < max(abs(x), abs(y))
        cases += 1
    emit("primitive_rational_pairs", cases=cases)


def lifting_checks():
    cases = 0
    for a,b,u in [(1,5,3),(1,3,2),(1,1,3),(1,-1,3),(2,-1,-3),
                  (1,1,2),(1,-1,8),(1,-1,7),(1,-8,7),(1,-7,7)]:
        for p in (2,3,5,7,11):
            if a*b*u % p == 0:
                continue
            for k, result in enumerate(exponent_classes(a,b,u,p,4), 1):
                q = p**k
                actual_order = 1
                while pow(u, actual_order, q) != 1:
                    actual_order += 1
                assert [n for n in range(actual_order)
                        if (a*pow(u,n,q)+b) % q == 0] == (
                            [] if result is None else [result.residue])
                if result is not None:
                    assert result.period == actual_order
                cases += 1
    assert 3**11+5 == 2**10 * 173
    levels = list(exponent_classes(1,5,3,2,11))
    assert [cls.minimum() for cls in levels[5:]] == [11,11,11,11,11,267]
    assert list(exponent_classes(1,5,3,7,1)) == [ExponentClass(2,6)]
    assert joint_class(1,5,3,[(7,1),(2,3)]) is None
    emit("exponent_classes", cases=cases, example_3_11=3**11+5,
         minima_3_n_plus_5=[cls.minimum() for cls in levels],
         distinct_power_examples=[2**5+3**3,2**5-3**3])


def simultaneous_checks():
    rng = Random(13)
    for _ in range(70):
        x,y = [ExponentClass(rng.randrange(m),m) for m in (rng.randrange(1,23),rng.randrange(1,23))]
        result = combine(x,y)
        period = lcm(x.period,y.period)
        expected = [n for n in range(period) if x.contains(n) and y.contains(n)]
        assert expected == ([] if result is None else [result.residue])
        if result is not None:
            assert result.period == period
    for a,b,u,req in [(1,5,3,[(2,3),(7,1)]),(1,3,2,[(5,2),(7,1)]),
                       (1,-1,3,[(2,4),(5,2)])]:
        result = joint_class(a,b,u,req)
        expected = [n for n in range(1,301) if all((a*pow(u,n,p**k)+b) % p**k == 0
                                                     for p,k in req)]
        assert expected == ([] if result is None else [n for n in range(1,301) if result.contains(n)])
    minima = []
    for u,req in [(3,[(2,6),(5,2)]),(2,[(3,4),(5,2)]),(7,[(2,5),(3,3)])]:
        n = least_return_exponent(u,req)
        minima.append(n)
        assert joint_class(1,-1,u,req) == ExponentClass(0,n)
        assert all((pow(u,n,p**k)-1) % p**k == 0 for p,k in req)
        assert all(any((pow(u,j,p**k)-1) % p**k for p,k in req) for j in range(1,n))
    emit("joint_compatibility", generic_crt_checks=70, exact_return_minima=minima,
         incompatible_3_n_plus_5=True)


def primitive_divisors():
    cases = 0
    for u,n in [(2,6),(3,2),(2,12),(3,16),(5,12),(2,18),(7,6)]:
        support = factor(u**n-1)
        witnesses = {}
        for d in range(2,n+1):
            if n%d:
                continue
            candidates = [p for p in support if pow(u,d,p) == 1
                          and all(pow(u,d//ell,p) != 1 for ell in factor(d))]
            exceptional = (u,d) == (2,6) or (d == 2 and len(factor(u+1)) == 1 and (u+1)%2 == 0)
            assert bool(candidates) != exceptional
            if candidates:
                p = min(candidates)
                assert p % d == 1
                witnesses[d] = p
        assert len(set(witnesses.values())) == len(witnesses)
        assert prod(d+1 for d in witnesses) <= prod(support)
        emit("primitive_divisors", u=u, n=n, witnesses=witnesses)
        cases += 1
    assert cases == 7


def prime_power_search():
    support = (2,3,5,7)
    actual = list(bounded_prime_power_sums(2,3,7,support))
    expected = [(i,j,sign,abs(2**i+sign*3**j)) for i,j,sign in
                product(range(1,8),range(1,8),(1,-1))
                if set(factor(2**i+sign*3**j)) <= set(support)]
    assert actual == expected
    emit("s_unit_search", cases=98, matches=len(actual), support=support)


def triples(full=False):
    total = 0
    sample = []
    for c in range(3,125):
        for a in range(1,(c+1)//2):
            b = c-a
            if gcd(a,b) != 1:
                continue
            total += 1
            if full or c <= 10 or (a,b,c) in [(1,8,9),(5,27,32),(1,80,81)]:
                fa,fb,fc = map(factor,(a,b,c))
                rad = prod(fa)*prod(fb)*prod(fc)
                excess = a*b*c//rad
                sample.append({"triple":[a,b,c], "factors":[fa,fb,fc], "rad":rad,
                               "multiplicity_quotient":excess,
                               "quality_log_ratio":[c,rad], "output_depths":fc})
    for k in range(1,7):
        hits = [x for x in range(2, 1025) if valuation(x,2) == k
                and all(e == 1 for z in (x-1,x+1) for e in factor(z).values())]
        assert hits
        for x in hits:
            a,b,c = (x-1)**2,4*x,(x+1)**2
            assert a+b == c and gcd(a,b) == 1
            assert prod(factor(a*b*c)) == (x*x-1)*prod(factor(x))
            assert c <= prod(factor(a*b*c)) or x == 2
            assert valuation(c-a,2) == k+2
    emit("primitive_triples", total=total, sample=sample)


if __name__ == "__main__":
    primitive_checks()
    lifting_checks()
    simultaneous_checks()
    primitive_divisors()
    prime_power_search()
    triples(full="--all-triples" in sys.argv)
