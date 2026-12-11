"""Equal-output comparisons with exhaustive residues and scalar CRT."""
from statistics import median
from time import perf_counter_ns
import tracemalloc
from pga_011_local import crt, exhaustive, reconstruct
from math import prod


def time(f):
    samples=[]
    for _ in range(5):
        s=perf_counter_ns()
        a=f()
        samples.append(perf_counter_ns()-s)
    tracemalloc.start()
    assert a==f()
    _,mem=tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return a,(round(median(samples)/1000,2),mem)


def main():
    print("median microseconds, traced bytes; identical canonical row lattice")
    for d,local in ((2,((2,[(1,0)]),)),(2,((4,[(1,1)]),(3,[(1,0)]))),
                    (3,((4,[(1,1,0)]),(3,[(1,0,1)]))),
                    (4,((4,[(1,1,0,0),(0,1,0,1)]),(3,[(1,0,1,0)])))):
        a,u=time(lambda:reconstruct(d,local))
        b,v=time(lambda:exhaustive(d,local)[:2])
        assert a==b
        print(d,[m for m,_ in local],"rows",d+sum(len(g) for _,g in local),
              "residue candidates",prod(m for m,_ in local)**d,"HNF",u,"enumeration",v)
    res,mod=(2,3,4),(5,7,11)
    a,t=time(lambda:crt(res,mod))
    b,s=time(lambda:(sum(x*(385//p)*pow(385//p,-1,p) for x,p in zip(res,mod))%385,385))
    assert a==b
    print("ordinary fixed CRT, iterative/direct",t,s)


if __name__=="__main__":
    main()
