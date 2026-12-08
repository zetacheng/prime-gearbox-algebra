"""Cold equivalent-output measurements and separate trajectory stages."""
from statistics import median
from time import perf_counter_ns
import tracemalloc

from pga_007_exact import coupling, divisor_sum
from pga_008_dynamics import (
    classify, divisor_sieve, factor, factor_sieve, local_transition, two_one, two_one_scan,
)


def measure(operation):
    timings = []
    for _ in range(5):
        start = perf_counter_ns()
        x = operation()
        timings.append(perf_counter_ns()-start)
    tracemalloc.start()
    other = operation()
    _,peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    assert x == other
    return x,(round(median(timings)/1000,2),peak)


def cycles(make, bound):
    sig = make(bound)
    labels = classify(set(range(1,bound+1)),sig)
    return tuple(sorted({cycle for kind,cycle,_ in labels.values() if kind=="cycle"}))


def main():
    print("Time median microseconds / peak traced Python bytes")
    for bound in (1000,20000,100000):
        a, sieve = measure(lambda: cycles(divisor_sieve,bound))
        b, spf = measure(lambda: cycles(factor_sieve,bound))
        assert a == b
        print("bounded cycles",bound,len(a),"sum sieve",sieve,"SPF sigma",spf)
    for core in (4,256,1024,2**14):
        (a,ca),ma = measure(lambda: two_one(core))
        (b,cb),mb = measure(lambda: two_one_scan(core))
        assert a == b
        print("core",core,"solutions",len(a),"shift choices/resources",ca,ma,"scan choices/resources",cb,mb)
    n = 9363584
    f,tf = measure(lambda: factor(n))
    sigma,ts = measure(lambda: divisor_sum(f))
    targets = (2,3,5,7,11)
    _,tc = measure(lambda: [sum(coupling(r,p,a) for p,a in f.items()) for r in targets])
    _,tr = measure(lambda: [local_transition(f,r,4) for r in targets])
    out,to = measure(lambda: factor(sigma-n))
    print("one step",n,"input factor",tf,"sigma",ts,"coupling only",tc,
          "local certificates incl coupling",tr,"output factor",to,"output",out)


if __name__ == "__main__":
    main()
