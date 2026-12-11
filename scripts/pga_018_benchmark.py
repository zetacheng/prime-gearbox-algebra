"""Matched group-ring ablations and exact separable circuit comparison."""

import json
import tracemalloc
from itertools import groupby
from statistics import median
from time import perf_counter

from pga_018_amplitudes import numerator
from pga_018_interference import (
    aggregate, convolution, cyclic_baseline, decode, evaluate,
)
from pga_018_verify import reference_amplitude


def binary_baseline(p, levels, k, layers):
    """Classical cyclic convolution with consecutive factor powers."""
    q = [p**n for n in levels]
    modulus = p**k
    one = {(0,)*len(q): 1}
    output = one
    keys = (tuple(sorted(aggregate(row, modulus).items())) for row in layers)
    for terms, occurrences in groupby(keys):
        n = sum(1 for _ in occurrences)
        factor = decode(p, levels, k, dict(terms))[0]
        while n:
            if n & 1:
                output = convolution(output, factor, q, modulus)
            n //= 2
            if n:
                factor = convolution(factor, factor, q, modulus)
    return output


def profile(run):
    timings = []
    for _ in range(5):
        start = perf_counter()
        result = run()
        timings.append(perf_counter()-start)
    tracemalloc.start()
    assert result == run()
    _, memory = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return result, {"seconds": median(timings), "peak_bytes": memory}


def benchmark_groups():
    for title, p, levels, k, row, length in [
        ("paired", 3, (1,1), 3,
         [((0,0),1),((1,1),1)] + [((i,i+1),1) for i in range(1,12)]
         + [((i,i+1),-1) for i in range(1,12)], 12),
        ("large_shifts", 2, (2,2), 3,
         [((0,0),1),((1,0),1),((5,1),1),((1,5),-1),((11,4),1)], 12),
        ("small_dense", 3, (1,1), 5,
         [((0,0),1),((1,1),1),((0,1),2),((1,0),2),((2,2),1)], 10),
        ("long_repetitions", 2, (1,1), 4,
         [((0,0),1),((1,0),1),((0,1),1)], 128),
    ]:
        layers = [row]*length
        expected, baseline = profile(lambda: cyclic_baseline(p,levels,k,layers))
        powered, binary = profile(lambda: binary_baseline(p,levels,k,layers))
        assert powered == expected
        report = {"test":title,"cyclic":baseline,"cyclic_binary":binary,"paths":len(row)**length}
        for label,grouped,support,variable in (
            ("full",True,True,True),("no_group",False,True,True),
            ("no_support",True,False,False),("uniform_precision",True,True,False),
        ):
            result, timing = profile(lambda: evaluate(p,levels,k,layers,grouped=grouped,
                                     support=support,variable_precision=variable))
            masses, counts = result
            assert masses == expected
            report[label] = dict(timing, **counts)
        print(json.dumps(report, sort_keys=True))


def cyclo_multiply(a,b):
    result = [0]*4
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            result[(i+j)%4] += (-1 if i+j>=4 else 1)*x*y
    return tuple(result)


def separable_reference(width):
    # A classical tensor-product simulator: one exact one-wire amplitude per factor.
    basis = reference_amplitude([("H",0),("T",0),("H",0)], 0, 0)[0]
    exponent = width
    value = (1,0,0,0)
    while exponent:
        if exponent & 1:
            value = cyclo_multiply(value,basis)
        exponent //= 2
        if exponent:
            basis = cyclo_multiply(basis,basis)
    return value, 2*width


def benchmark_quantum():
    for width in (2,5,8):
        circuit = [(name,i) for i in range(width) for name in ("H","T","H")]
        exact, dynamic = profile(lambda: numerator(circuit,0,0))
        expected, separable = profile(lambda: separable_reference(width))
        assert exact == expected
        print(json.dumps({"test":"separable_amplitude","width":width,
                          "exact_state_dp":dynamic,"classical_factorized":separable}))


if __name__ == "__main__":
    benchmark_groups()
    benchmark_quantum()
