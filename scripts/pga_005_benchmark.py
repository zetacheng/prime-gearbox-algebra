"""Reproducible single-coefficient sparse convolution vs digit automata.

Wall time and peak tracemalloc are measured in separate runs. The benchmark
does not compare first-residue software with higher precision as if equivalent.
"""

from argparse import ArgumentParser
import platform
import statistics
import time
import tracemalloc

from pga_003_exact import digit_dp
from pga_005_digits import Jet, digit_jet, direct_terms, modular_binomial_dot


def measure(f, repeats):
    results = []
    for _ in range(repeats):
        start = time.perf_counter_ns()
        value = f()
        results.append(time.perf_counter_ns() - start)
    tracemalloc.start()
    second = f()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    assert value == second
    return value, statistics.median(results)//1000, peak


def quotient(key):
    carry, history, totals = key
    return carry, *min((history,totals),(history[::-1],totals[::-1]))


def run(repeats):
    print(f"Python {platform.python_version()} {platform.machine()} {platform.system()}; repeats={repeats}")
    print("Each method returns least order, normalized jet modulo 2^h, and minimum count.")
    print("a=1 in both full dyadic f_a layers, z degree 3*n, explicit one-level subfamily.")
    print("Times: median microseconds; peak: Python-traced bytes from a separate invocation.")
    for n,h,cap in [(31,1,None),(1023,1,None),(16383,1,None),
                    (31,3,10),(1023,3,341),(16383,3,5461),(31,5,None)]:
        limit = n if cap is None else cap
        funcs = {
            "fused_sparse_single_coefficient": lambda: direct_terms(((i,n-i) for i in range(limit+1)),(0,1),h),
            "modular_binomial_dot": lambda: modular_binomial_dot(n,limit,h),
        }
        if cap is None:
            funcs["digit_jet"] = lambda: digit_jet(((1,1),),(n,),(0,1),n,h)
            funcs["quotient_digit_jet"] = lambda: digit_jet(((1,1),),(n,),(0,1),n,h,quotient)
        else:
            funcs["digit_jet"] = lambda: digit_jet(((1,1,0),(1,0,1)),(n,cap),(0,1,-1),n,h)

        def previous():
            z, attempts = digit_dp(2,((1,1),),(n,),(),(),1,0,1,-1)
            v, residue, count = z
            return Jet(-v,residue,count),attempts

        if h == 1:
            funcs["PGA-003_digit_DP"] = previous
        output = None
        print(f"n={n}, h={h}, cap={cap}, target_bits={n.bit_length()}")
        for name,f in funcs.items():
            result, elapsed, peak = measure(f,repeats)
            actual = result[0]
            assert output is None or actual == output
            output = actual
            print(f"  {name}: us={elapsed}, bytes={peak}, "
                  f"fiber_terms_or_transition_attempts={result[1]}, peak_layer_states={result[2:] or '-'}")
        print(f"  order={output.order}, residue={output.residue}, minima={output.count}")


if __name__=="__main__":
    parser=ArgumentParser()
    parser.add_argument("--repeats",type=int,default=3)
    args=parser.parse_args()
    run(args.repeats)
