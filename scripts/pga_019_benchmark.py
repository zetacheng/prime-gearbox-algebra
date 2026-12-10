"""Matched modular transfers with deterministic parameters and traced peak memory."""

import json
import platform
import tracemalloc
from math import comb
from statistics import median
from time import perf_counter

from pga_019_network import bitwise_transfer, quotient_transfer


def measure(method, *args):
    times = []
    for _ in range(3):
        start = perf_counter()
        answer = method(*args)
        times.append(perf_counter() - start)
    tracemalloc.start()
    assert method(*args) == answer
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return answer, round(1e3*median(times), 3), peak


def independent(n, matrix, fences, modulus):
    """Special control when every fence is the identity."""
    x = y = 1
    for _ in fences[1:]:
        x, y = ((x*matrix[0][0] + y*matrix[1][0]) % modulus,
                (x*matrix[0][1] + y*matrix[1][1]) % modulus)
    return pow(x+y, n, modulus)


def main():
    print(json.dumps({"python": platform.python_version(), "system": platform.machine(),
                      "method": "median of three untraced runs; fourth run traces Python peak"}))
    matrix = ((3, -2), (1, 7))
    results = [(n, h, False) for n, h in ((3, 13), (8, 13), (12, 13), (16, 13), (12, 4096))]
    results.append((14, 13, True))
    for n, h, is_independent in results:
        modulus = 2**h
        fences = [[1 if is_independent else (k*k + t*k + 3) % 17
                   for k in range(n+1)] for t in range(5)]
        quotient = measure(quotient_transfer, n, matrix, fences, modulus)
        classical = measure(bitwise_transfer, n, matrix, fences, modulus)
        assert quotient[0] == classical[0]
        record = {"strands": n, "layers": len(fences), "precision_bits": h,
                  "raw_states": 2**n, "orbit_states": n+1,
                  "raw_butterfly_pairs": (len(fences)-1)*n*2**(n-1),
                  "quotient_setup_terms": comb(n+3, 3),
                  "quotient_transfer_terms": (len(fences)-1)*(n+1)**2,
                  "quotient_ms_peak_bytes": quotient[1:], "bitwise_ms_peak_bytes": classical[1:]}
        if is_independent:
            comparison = measure(independent, n, matrix, fences, modulus)
            assert comparison[0] == quotient[0]
            record["independent_ms_peak_bytes"] = comparison[1:]
        print(json.dumps(record, sort_keys=True))


if __name__ == "__main__":
    main()
