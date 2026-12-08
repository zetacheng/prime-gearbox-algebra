"""Deterministic regression oracles for PGA-008."""
from collections import Counter
from itertools import product
from math import gcd, lcm
from pga_007_exact import coupling, divisor_sum, geometric_mod, val
from pga_008_dynamics import (
    aliquot, classify, divisor_sieve, divisors, factor, factor_sieve,
    finite_template, local_transition, prime, two_one, two_one_scan,
)


def cyclotomic_value(p,n):
    pieces = {}
    for d in divisors(n):
        x = p**d-1
        for e,v in pieces.items():
            if d%e == 0:
                assert x%v == 0
                x //= v
        pieces[d] = x
    return pieces


def certify_cycle(cycle):
    assert len(set(cycle)) == len(cycle)
    assert all(aliquot(n) == cycle[(i+1)%len(cycle)] for i,n in enumerate(cycle))
    balances = {}
    for i,n in enumerate(cycle):
        nxt = cycle[(i+1)%len(cycle)]
        assert sum(divisors(n))-n == nxt
        sig = n+nxt
        assert gcd(n,sig) == gcd(n,nxt)
        for r in sorted(set(factor(n))|set(factor(sig))|set(factor(nxt))):
            a,b,c = val(n,r),val(sig,r),val(nxt,r)
            gain,loss = balances.get(r,(0,0))
            balances[r] = gain+c-min(a,b),loss+a-min(a,b)
    assert all(g == l for g,l in balances.values())
    return {r:g for r,(g,_) in sorted(balances.items()) if g}


def main():
    for n in (6,28,496,8128):
        f = factor(n)
        target = sorted(factor(2*n))
        matrix = [[coupling(r,p,e) for p,e in f.items()] for r in target]
        assert all(sum(row) == f.get(r,0)+(r==2) for r,row in zip(target,matrix))
        assert aliquot(n) == n
        print("perfect",n,f,"rows",target,"matrix",matrix)
    assert aliquot(12)>12 and 0<aliquot(8)<8 and aliquot(1)==0
    pairs = [(220,284),(1184,1210),(2620,2924),(5020,5564),(6232,6368),
             (10744,10856),(12285,14595),(17296,18416),(9363584,9437056)]
    for a,b in pairs:
        assert (aliquot(a),aliquot(b)) == (b,a)
        print("amicable",a,b,factor(a),factor(b),"gcd",gcd(a,b),"sigma",a+b)
    assert divisor_sum(factor(6)) == divisor_sum(factor(11)) == 12 != 17
    cycles = [(12496,14288,15472,14536,14264),(1264460,1547860,1727636,1305184)]
    n = 14316
    large = []
    for _ in range(28):
        large.append(n)
        n = aliquot(n)
    assert n == large[0] and len(set(large)) == 28
    for cycle in (*cycles,large):
        print("exact minimal cycle",len(cycle),cycle,"nonzero balanced losses/gains",certify_cycle(cycle))
    primes = (2,3,5,7,11,13,17,19,31)
    count = 0
    for p,a in product(primes,range(1,25)):
        pieces = cyclotomic_value(p,a+1)
        sigma = divisor_sum({p:a})
        assert sigma == (p**(a+1)-1)//pieces[1]
        nxt = aliquot(p**a)
        for r in primes:
            b = val(sigma,r)
            assert b == coupling(r,p,a) == sum(val(v,r) for d,v in pieces.items() if d>1)
            for h in (1,2,4):
                assert geometric_mod(p,a+1,r**h) == sigma%r**h
                observed,exact,_ = local_transition({p:a},r,h)
                actual = val(nxt,r)
                assert (actual == observed) if exact else (actual >= observed)
                count += 1
    for k in range(1,10):
        n = 3**(2**k)
        assert val(n,2) == val(divisor_sum({3:2**k}),2) == 0
        assert val(aliquot(n),2) == k+1
    print("Cyclotomic/LTE/modular checks",count,"and 9 witnesses for unbounded dyadic depth")
    assert aliquot(14) == 10 and 7 not in factor(10)
    assert [(val(n,3),val(divisor_sum(factor(n)),3),val(aliquot(n),3))
            for n in (4,7)] == [(0,0,1),(0,0,0)]
    assert local_transition({3:2**8},2,4)[:2] == (4,False)
    assert local_transition({3:2**8},2,10)[:2] == (9,True)
    # p=3; choose a common even base exponent activating each target.
    targets = (2,5,7)
    base = lcm(2,4,6)
    a = base * 2**3 * 5**2 * 7
    for r,k in zip(targets,(3,2,1)):
        assert val(aliquot(3**a),r) == val(aliquot(3**base),r)+k
    print("Same valuation inputs at r=3, distinct outputs: 4 -> 3, 7 -> 1")
    print("Simultaneous fixed-support depths verified at 2,5,7.")
    assert (val(7,2),val(divisor_sum(factor(7)),2),val(aliquot(7),2)) == (0,3,0)
    assert all(5 not in factor(v) for v in (14,24)) and 5 in factor(10)
    for core in range(1,101):
        assert two_one(core)[0] == two_one_scan(core)[0]
    for exponent in range(2,11):
        core = 2**exponent
        p,q,r = 3*2**(exponent-1)-1,3*2**exponent-1,9*2**(2*exponent-1)-1
        result,count = two_one(core)
        valid = all(prime(x) for x in (p,q,r))
        assert ((p,q,r) in result) == valid
        assert all((aliquot(core*p*q),aliquot(core*r)) == (core*r,core*p*q) for p,q,r in result)
        print("Thabit/core",exponent,core,factor(core),valid,"shifted choices",count,"all",result)
    for core,left,right in ((2,(1,),(1,1)),(4,(1,1),(1,)),(2,(2,),(1,)),(4,(1,1),(1,1))):
        found,statistics = finite_template(core,left,right)
        assert all((aliquot(a),aliquot(b)) == (b,a) for a,b in found)
        if core == 4 and right == (1,):
            assert found == [(220,284)]
        print("finite template",core,left,right,found,statistics)
    for bound in (100,1000,20000):
        a,b = divisor_sieve(bound),factor_sieve(bound)
        assert a == b
        labels = classify(set(range(1,bound+1)),a)
        classes = Counter(kind for kind,_,_ in labels.values())
        exact = sorted({key for kind,key,_ in labels.values() if kind=="cycle"})
        independent = set()
        visited = set()
        for start in range(1,bound+1):
            if start in visited:
                continue
            path = set()
            n = start
            while 0 < n <= bound and n not in path and n not in visited:
                path.add(n)
                n = b[n]
            if n in path:
                candidate = [n]
                m = b[n]
                while m != n:
                    candidate.append(m)
                    m = b[m]
                independent.add(frozenset(candidate))
            visited.update(path)
        assert independent == {frozenset(c) for c in exact}
        for cycle in exact:
            certify_cycle(cycle)
        print("interval",bound,sorted(classes.items()),"cycle sizes",sorted(Counter(map(len,exact)).items()))
    box = {2**i*3**j*5**k for i,j,k in product(range(5),range(4),range(3))}
    direct = {n:aliquot(n) for n in box}
    assert direct == {n:sum(divisors(n))-n for n in box}
    labels = classify(box,direct)
    print("box primes 2/3/5; max exponents 4/3/2",sorted(Counter(x[0] for x in labels.values()).items()))


if __name__ == "__main__":
    main()
