"""Compare complete bounded counts and record output factorization separately."""

import json
import platform
from math import prod
from statistics import median
from time import perf_counter
import tracemalloc

from pga_013_arithmetic import combine, ExponentClass, exponent_class, factor


def modular_scan(a, b, u, requirements, bound):
    moduli = [p**h for p,h in requirements]
    values = [a % q for q in moduli]
    count, first = 0, None
    for n in range(1, bound+1):
        values = [value*u % q for value,q in zip(values,moduli)]
        if all((value+b) % q == 0 for value,q in zip(values,moduli)):
            count += 1
            if first is None:
                first = n
    return count, first


def lifted(a, b, u, requirements, bound):
    start = perf_counter()
    cls = [exponent_class(a,b,u,p,h) for p,h in requirements]
    split = perf_counter()
    result = ExponentClass(0,1)
    for c in cls:
        result = combine(result,c)
    count = result.count(bound) if result else 0
    answer = (count, result.minimum() if count else None)
    return answer, 1000*(split-start), 1000*(perf_counter()-split)


def measure(method, *args):
    times, runs = [], []
    for _ in range(3):
        start = perf_counter()
        runs.append(method(*args))
        times.append(1000*(perf_counter()-start))
    tracemalloc.start()
    method(*args)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return runs, round(median(times), 4), peak


def main():
    print(json.dumps({"python":platform.python_version(), "machine":platform.machine(),
                      "setup":"median of three untraced runs; separate traced allocation"}))
    for name,a,b,u,req,bound in [
        ("short",1,5,3,[(2,8)],3), ("larger",1,5,3,[(2,10)],30000),
        ("incompatible",1,5,3,[(2,10),(7,1)],30000),
        ("two-prime-return",1,-1,2,[(3,4),(5,2)],30000),
        ("larger-residue-field",1,-1,2,[(1019,2)],20),
    ]:
        args = (a,b,u,req,bound)
        rs, classic_ms, classic_peak = measure(modular_scan,*args)
        rl, lift_ms, lift_peak = measure(lifted,*args)
        answer = rs[0]
        assert all(x[0] == answer for x in rl)
        print(json.dumps({
            "case":name,"bound":bound,"requirements":req,"output":answer,
            "scan_modular_updates":bound*len(req),
            "scan_ms":classic_ms,"scan_peak_bytes":classic_peak,"lift_ms":lift_ms,
            "lift_peak_bytes":lift_peak,
            "local_classes_ms":round(median(x[1] for x in rl),4),
            "crt_and_result_ms":round(median(x[2] for x in rl),4),
        },sort_keys=True))
    # 2^37-1 has factors 223 and 616318177. The trial division certificate
    # includes running through the square root of the remaining prime.
    n = 2**37-1
    runs, elapsed, peak = measure(factor,n)
    assert prod(p**e for p,e in runs[0].items()) == n
    print(json.dumps({"case":"separate-output-factorization","integer":n,
                      "factors":runs[0],"trial_cost_ms":elapsed,"peak_bytes":peak}))


if __name__ == "__main__":
    main()
