"""Matched exact Selmer-kernel counts and bounded rational reconstruction."""

import json
import tracemalloc
from fractions import Fraction
from math import gcd, prod
from statistics import median
from time import perf_counter

from pga_015_selmer import dot, echelon, monsky, rational_reconstruct


def measure(method):
    times=[]
    for _ in range(3):
        t=perf_counter()
        answer=method()
        times.append(1000*(perf_counter()-t))
    tracemalloc.start()
    assert method()==answer
    _,peak=tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return answer,round(median(times),4),peak


def brute_count(rows,n):
    return sum(not any(dot(row,x) for row in rows) for x in range(1<<n))


def syndrome_chain(rows,n):
    states={0:1}
    for i in range(n):
        shift=sum(((row >> i)&1) << j for j,row in enumerate(rows))
        updated=states.copy()
        for syndrome,count in states.items():
            key=syndrome^shift
            updated[key]=updated.get(key,0)+count
        states=updated
    return states[0],len(states)


def bounded_enumeration(r,m,A,B):
    for a in range(-A,A+1):
        for b in range(1,B+1):
            if gcd(a,b)==gcd(b,m)==1 and (a-r*b)%m==0:
                return Fraction(a,b)
    return None


def main():
    primes=(5,7,13,17,29,37,41,53,61)
    for k in (1,4,7,9):
        prec=primes[:k]
        rows,setup_ms,setup_peak=measure(lambda:monsky(prec))
        classic=measure(lambda:1 << (2*k-len(echelon(rows))))
        brute=measure(lambda:brute_count(rows,2*k))
        assert classic[0]==brute[0]
        chain=measure(lambda:syndrome_chain(rows,2*k))
        assert chain[0][0]==classic[0]
        print(json.dumps({"case":"kernel_count","factors_supplied":list(prec),
                          "integer_bits":prod(prec).bit_length(),"dimension":2*k,
                          "candidate_scan_size":1<<(2*k),"solution_count":classic[0],
                          "entry_preprocessing_ms_peak":[setup_ms,setup_peak],
                          "elimination_ms_peak":classic[1:],"enumeration_ms_peak":brute[1:],
                          "syndrome_ms_peak":chain[1:],"syndrome_states":chain[0][1]}))
    for A in (8,40,130):
        B=A
        m=2*A*B+11
        b=next(j for j in range(B,0,-1) if gcd(j,m)==1)
        r=pow(b,-1,m)
        classical=measure(lambda:rational_reconstruct(r,m,A,B))
        brute=measure(lambda:bounded_enumeration(r,m,A,B))
        assert classical[0]==brute[0]==Fraction(1,b)
        print(json.dumps({"case":"rational_reconstruction","height_bound":A,
                          "modulus_bits":m.bit_length(),"max_candidates":(2*A+1)*B,
                          "eea_ms_peak":classical[1:],"enumeration_ms_peak":brute[1:]}))



if __name__=="__main__":
    main()
