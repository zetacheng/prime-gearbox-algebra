"""Matched finite state counts and exact modular power comparisons."""

import json
import tracemalloc
from statistics import median
from time import perf_counter

from pga_014_quotient import ONE, PI, THETA, ambient_matrix, local_order, matrix_apply, stable_partition


def measure(fn):
    times=[]
    for _ in range(3):
        start=perf_counter()
        result=fn()
        times.append(1000*(perf_counter()-start))
    tracemalloc.start()
    assert result==fn()
    _,peak=tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return result,round(median(times),4),peak


def partition_counts(q):
    states=tuple(q.elements())
    observe=lambda x:(q.comm(x,THETA),q.comm(x,PI))
    before=len({observe(x) for x in states})
    partition,_=stable_partition(states,observe,(lambda x:q.mul(PI,x),))
    return before,len(set(partition.values()))


def formula(q):
    return q.p**(3*(q.depth//2)),q.p**(4*(q.depth//2))


def dense_matrix_power(q,x,n):
    m=q.moduli[0]
    a=ambient_matrix(q,x)
    current=ambient_matrix(q,ONE)

    def multiply(u,v):
        rows=list(zip(*u))
        return tuple(tuple(sum(a*b for a,b in zip(row,col,strict=True))%m
                           for row in rows) for col in v)

    while n:
        if n&1:
            current=multiply(current,a)
        n//=2
        if n:
            a=multiply(a,a)
    return matrix_apply(q,current,ONE)


def main():
    for p,r in [(3,1),(3,2),(3,3),(3,4),(5,3)]:
        q=local_order(p).quotient(r)
        generic=measure(lambda:partition_counts(q))
        closed=measure(lambda:formula(q))
        assert generic[0]==closed[0]
        print(json.dumps({"mode":"counts","prime":p,"depth":r,"state_count":p**(2*r),
                          "result":closed[0],"enumerative_ms_peak":generic[1:],"formula_ms_peak":closed[1:]}))
    for r,bits in [(2,8),(8,512),(64,512)]:
        q=local_order(5).quotient(r)
        unit=q.add(ONE,PI)
        n=(1<<bits)-7
        coordinates=measure(lambda:q.power(unit,n))
        dense=measure(lambda:dense_matrix_power(q,unit,n))
        assert coordinates[0]==dense[0]
        print(json.dumps({"mode":"power","depth":r,"exponent_bits":bits,
                          "coordinate_ms_peak":coordinates[1:],"dense_ms_peak":dense[1:]}))

    q=local_order(5).quotient(64)
    n=(1<<512)-7
    central=measure(lambda:(pow(2,n,q.moduli[0]),0,0,0))
    generic=measure(lambda:q.power((2,0,0,0),n))
    assert generic[0]==central[0]
    print(json.dumps({"mode":"central-negative-control","depth":64,"exponent_bits":512,
                      "coordinate_ms_peak":generic[1:],"scalar_ms_peak":central[1:]}))


if __name__=="__main__":
    main()
