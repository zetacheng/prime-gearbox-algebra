"""Independent arithmetic controls and deterministic certificate generator."""

import json
from itertools import product
from math import comb, prod
from random import Random

from pga_014_quotient import LocalOrder, PI, THETA
from pga_016_towers import vp
from pga_018_amplitudes import center, crt_columns, divisible_from_residue, lambda_depth, numerator
from pga_018_interference import (
    cyclic_baseline, evaluate, interference_depth, project_marginal,
)


def emit(test, **data):
    print(json.dumps(dict(test=test, **data), sort_keys=True))


def reference_group(p, levels, k, layers):
    """Explicit independent binomial expansion of each enumerated path."""
    masses = {}
    q = [p**n for n in levels]
    modulus = p**k
    for path in product(*layers):
        alpha = tuple(sum(a[i] for a, _ in path) for i in range(len(q)))
        weight = prod(w for _, w in path)
        for index in product(*(range(a+1) for a in alpha)):
            coordinate = tuple(x % m for x, m in zip(index, q, strict=True))
            value = weight * (-1)**(sum(alpha)-sum(index)) * prod(
                comb(a, j) for a, j in zip(alpha, index, strict=True))
            masses[coordinate] = (masses.get(coordinate, 0)+value)%modulus
    return {i: w for i, w in masses.items() if w}


def group_controls():
    rng = Random(18)
    drops = 0
    for p, levels, k in product((2, 3, 5), ((0, 1),(1, 1),(2, 1)), (1, 2, 3)):
        for _ in range(3):
            layers = [[((rng.randrange(5), rng.randrange(6)), rng.randrange(-8, 9))
                       for _ in range(3)] for _ in range(3)]
            layers[0] += [((1, 1), 21), ((1, 1), -21)]
            expected = reference_group(p, levels, k, layers)
            assert cyclic_baseline(p, levels, k, layers) == expected
            for agg, support, precision in ((True, True, True), (True, True, False),
                                            (False, True, True), (False, False, False)):
                actual, stats = evaluate(p, levels, k, layers, grouped=agg,
                                         support=support, variable_precision=precision)
                assert actual == expected
                if agg and support and precision:
                    drops += stats.get("support_drops", 0)
            projected = [[((a[0],), w) for a, w in row if a[1]==0] for row in layers]
            assert evaluate(p, levels[:1], k, projected)[0] == project_marginal(expected, [0], p**k)
    emit("group_ring", cases=81, ablation_modes=4, certified_support_removals=drops)



def contextual_controls():
    cases = 0
    for p, q, k, r in ((2,4,4,2),(3,3,3,1),(5,5,3,1)):
        # Independent expansion of an observation column for the exact suffix p^r+omega.
        suffix = [((0,),p**r)] + [((i,),comb(q,i)) for i in range(1,q+1)]
        for exponent in range(q+k):
            key = ((exponent,),1)
            static = reference_group(p,(2 if q==4 else 1,),k,[[key]])
            image = reference_group(p,(2 if q==4 else 1,),k,[[key],suffix])
            assert image == {key:(weight*p**r)%p**k for key,weight in static.items()
                             if (weight*p**r)%p**k}
            depth = min((vp(weight,p) for weight in image.values()),default=k)
            digits = k-depth
            def observed(s):
                return reference_group(p,(2 if q==4 else 1,),k,
                                       [[((exponent,),p**s)],suffix])
            assert not observed(digits)
            if digits:
                assert observed(digits-1)
            cases += 1
    # The swap is harmless at depth 3 in an integral context but not after division by p.
    p = 3
    a = (1,p**3,0,1)
    b = (1,0,0,2)
    def mat(x,y):
        return tuple(sum(x[2*i+t]*y[2*t+j] for t in range(2))
                     for i,j in product(range(2),repeat=2))
    error = [x-y for x,y in zip(mat(a,b),mat(b,a),strict=True)]
    assert error == [0,p**3,0,0]
    assert all(x%p**3==0 for x in error) and (error[1]//p)%p**3 != 0
    emit("context", optimal_digit_columns=cases, matrix_depth=3,
         after_exact_division_depth=2)

def reference_amplitude(circuit, source, target):
    """Sum over all Hadamard output choices, with phases accumulated modulo eight."""
    h = sum(g[0]=="H" for g in circuit)
    phases = [0]*8
    for choices in product((0, 1), repeat=h):
        x = [(source >> i) & 1 for i in range(3)]
        cursor, sign = iter(choices), 0
        for name, *bits in circuit:
            i = bits[0]
            if name=="H":
                digit = next(cursor)
                sign += 4*x[i]*digit
                x[i] = digit
            elif name in ("T","S","Z"):
                sign += {"T":1,"S":2,"Z":4}[name]*x[i]
            elif name=="X":
                x[i] = 1-x[i]
            else:
                x[bits[-1]] ^= prod(x[j] for j in bits[:-1])
        if sum(bit<<i for i,bit in enumerate(x)) == target:
            phases[sign%8] += 1
    return tuple(phases[i]-phases[i+4] for i in range(4)), h


def quantum_controls():
    generator = Random(181)
    gates = [("H", 0), ("H", 1), ("T", 0), ("S", 2), ("Z", 1), ("X", 0),
             ("CX", 0, 1), ("CCX", 0, 1, 2)]
    cases = [[("H",0),("H",0)], [("H",0),("CX",0,1)],
             [("H",0),("H",1),("CCX",0,1,2)],
             [("H",0),("T",0),("H",0)], [("H",0),("Z",0),("H",0)]]
    cases += [generator.choices(gates, k=11) for _ in range(64)]
    count = 0
    for circuit in cases:
        for source in (0,5):
            for target in range(8):
                a,h = numerator(circuit,source,target)
                assert (a,h) == reference_amplitude(circuit,source,target)
                assert sum(v*v for v in a) <= 1<<h
                moduli = [3,5,7,11]
                residues,m = crt_columns([(q,numerator(circuit,source,target,q)[0]) for q in moduli])
                assert center(residues,m,h)==a
                depth = lambda_depth(a)
                assert depth is None if not any(a) else depth<=2*h
                bits = (2*h+4)//4
                image = numerator(circuit,source,target,1 << bits)[0]
                assert divisible_from_residue(image,bits,2*h+1) == (not any(a))
                is_certain = divisible_from_residue(image,bits,2*h) and any(a)
                square = [0]*4
                for i,u in enumerate(a):
                    for j,v in enumerate(a):
                        sign, e = divmod(i-j,4)
                        square[e] += (-1 if sign%2 else 1)*u*v
                assert bool(is_certain) == (square == [1<<h,0,0,0])
                count += 1
    for j in range(1,17):
        a,h = numerator([("H",0)]*(2*j),0,0)
        assert a == (2**j,0,0,0) and lambda_depth(a)==2*h
    case = [("H",0),("T",0),("H",0)]
    a,_ = numerator(case,0,0)
    b,_ = numerator(case,0,1)
    assert a == (1,1,0,0) and b == (1,-1,0,0)
    assert lambda_depth(a) == lambda_depth(b) == 1
    emit("amplitudes", circuits=len(cases), checked=count, sharp_dyadic_cases=16,
         equal_depth_hth_control=True)


def cancellation_controls():
    for p, n in product((2,3,5), range(1,30)):
        assert interference_depth(1, p**n-1, p, n) == (n, False)
        assert interference_depth(1, p**n-1, p, n+1) == (n, True)
        assert interference_depth(1, -1, p, n+1) == (n+1, False)
    # Unramified quadratic generators with nonsquare discriminants.
    for p, norm in ((3,1),(5,3),(7,1),(11,1)):
        q = LocalOrder(p,0,norm).quotient(5)
        assert q.mul(PI,THETA) != q.mul(THETA,PI)
        a = (1,0,p,0)
        b = THETA
        assert q.order.quotient(3).mul(a,b) == q.order.quotient(3).mul(b,a)
        assert q.order.quotient(4).mul(a,b) != q.order.quotient(4).mul(b,a)
        left, right = (2,1,1,0), (1,1,0,1)
        lo = q.order.quotient(3)
        assert lo.mul(lo.mul(left,lo.mul(a,b)),right)==lo.mul(lo.mul(left,lo.mul(b,a)),right)
    emit("cancellation", finite_unbounded_depth_controls=87, quaternion_primes=[3,5,7,11])


if __name__ == "__main__":
    group_controls()
    contextual_controls()
    quantum_controls()
    cancellation_controls()
