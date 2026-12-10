"""Matched exact length and binomial spectrum benchmarks."""

import json
import tracemalloc
from math import comb
from statistics import median
from time import perf_counter

from pga_016_towers import certified_rectangle, distinguished_length, omega, reduce_monic, vp


def measure(fn):
    times=[]
    for _ in range(3):
        start=perf_counter()
        answer=fn()
        times.append(1000*(perf_counter()-start))
    tracemalloc.start()
    assert fn()==answer
    _,bytes_peak=tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return answer,round(median(times),4),bytes_peak


def main():
    for p,n in ((2,4),(3,5),(2,10)):
        q=p**n
        formula=measure(lambda:[n-vp(j,p) for j in range(1,q+1)])
        exact=measure(lambda:[vp(comb(q,j),p) for j in range(1,q+1)])
        assert formula[0]==exact[0]
        print(json.dumps({"case":"binomial_rows","p":p,"n":n,"outputs":q,
                          "valuation_formula_ms_peak":formula[1:],"exact_binomial_ms_peak":exact[1:]}))
    for p,n,k,degree in ((3,3,2,4),(3,8,4,15),(2,24,14,28)):
        f=[-p]+[0]*(degree-1)+[1]
        direct=measure(lambda:distinguished_length(f,p,n,k))
        bound=measure(lambda:certified_rectangle(f,p,n,k))
        assert direct[0]==bound[0]
        print(json.dumps({"case":"distinguished_length","p":p,"n":n,"k":k,"degree":degree,
                          "certificate_ms_peak":bound[1:],"matrix_ms_peak":direct[1:],
                          "log_p_cardinality":bound[0]}))
    # Rank-one exact operation gives the same residue without constructing omega.
    p,n,k=3,3,4
    classical=measure(lambda:(pow(1+p,p**n,p**k)-1)%p**k)
    dense=measure(lambda:reduce_monic(omega(p,n),[-p,1],p**k)[0])
    assert classical[0]==dense[0]
    print(json.dumps({"case":"rank_one_negative_control","p":p,"n":n,"k":k,
                      "integer_modular_ms_peak":classical[1:],"dense_ms_peak":dense[1:]}))


if __name__=="__main__":
    main()
