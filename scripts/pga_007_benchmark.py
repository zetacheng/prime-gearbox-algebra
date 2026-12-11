"""Equivalent count and lexicographic witness, including preprocessing."""
import json
import platform
from statistics import median
from time import perf_counter_ns
import tracemalloc
from pga_007_inverse import Answer, Problem, reconstruct


def constrained(n, cap, residue):
    return Problem((n,n,n),(((1,1,1),n),),(((0,1,0),cap),),(((1,0,0),residue,5),))


def row_scan(n, cap, residue):
    count, witness = 0,None
    for x in range(residue,n+1,5):
        count += min(cap,n-x)+1
        if witness is None:
            witness = x,0,n-x
    return Answer(count,witness)


def sum_formula(n, cap, residue):
    if residue > n:
        return Answer(0,None)
    size = (n-residue)//5+1
    first = max(0,min(size,(n-cap-residue)//5+1))
    tail = size-first
    count = first*(cap+1) + tail*(n-residue+1) - 5*tail*(first+size-1)//2
    return Answer(count,(residue,0,n-residue))


def observe(f):
    samples = []
    for _ in range(7):
        start = perf_counter_ns()
        a = f()
        samples.append(perf_counter_ns()-start)
    tracemalloc.start()
    assert a == f()
    _,peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return a, {"us":round(median(samples)/1000,2),"traced_B":peak,
               "layers":a.layers,"peak_states":a.peak_states,"attempts":a.attempts}


def main():
    print(platform.python_version(),platform.machine())
    for n in (31,1023,32767,2**22-1,2**80-1):
        cap,residue = n//3,2
        p = constrained(n,cap,residue)
        methods = [("formula",lambda:sum_formula(n,cap,residue)),
                   ("digit",lambda:reconstruct(p,2))]
        if n < 2**24:
            methods.append(("row_scan",lambda:row_scan(n,cap,residue)))
        record = {}
        truth = sum_formula(n,cap,residue)
        for name, f in methods:
            a,measurements = observe(f)
            assert (a.count,a.witness) == (truth.count,truth.witness)
            record[name] = measurements
        print(json.dumps({"n":n,"cap":cap,"residue":residue,
                          "count":truth.count,"witness":truth.witness,"results":record}))


if __name__ == "__main__":
    main()
