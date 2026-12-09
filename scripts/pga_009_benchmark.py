"""Equivalent modular cubic query against binary truncated composition."""
from time import perf_counter_ns
from statistics import median
import tracemalloc
from pga_006_exact import inverse, scalar_jet
from pga_009_spectrum import cubic_mod, fixed_model, iter_mod


def measured(f):
    timings = []
    for _ in range(9):
        start = perf_counter_ns()
        value = f()
        timings.append(perf_counter_ns()-start)
    tracemalloc.start()
    assert f() == value
    _,peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return value,(round(median(timings)/1000,2),peak)


def prepare(p):
    log = fixed_model()[:4]
    return scalar_jet(log,inverse(log,3),p)


def main():
    p = 5
    f,preprocess = measured(lambda:prepare(p))
    print("Cold curve-to-cubic jet preprocessing, median microseconds, traced bytes:",preprocess)
    for k,h in ((3,8),(50,8),(50,101),(1000,2001)):
        direct,base = measured(lambda:iter_mod(f,k,p,h,3)[3])
        special,opt = measured(lambda:cubic_mod(p,k,h))
        assert direct == special
        ops = [0]
        iter_mod(f,k,p,h,3,ops)
        print("p,k,H",p,k,h,"same query; compose/closed",base,opt,
              "nonzero columns",sum(bool(x) for x in f),"compositions",ops[0],
              "modulus bits",(p**h).bit_length())
    # Equivalent degree-three query, settled by classical divisibility.
    def staircase(k,h):
        return 0 if k>=h else iter_mod(f,k,p,h,3)[3]
    a,fast = measured(lambda:staircase(50,8))
    b,formula = measured(lambda:cubic_mod(p,50,8))
    assert a == b == 0
    print("Equivalent query at k=50,H=8: divisibility/closed",fast,formula)
    # Standard modular power is already the right baseline for scalar n=1.
    _,scalar = measured(lambda:pow(5,1000,5**2001))
    _,overhead = measured(lambda:cubic_mod(5,1000,2001))
    print("degree-one power baseline versus extra cubic processing (different output):",scalar,overhead)


if __name__ == "__main__":
    main()
