"""Deterministic inverse tests, including divisor boxes and valuation coupling."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm, prod
from random import Random

from pga_007_inverse import Problem, brute, reconstruct


def val(n,p):
    if n == 0:
        raise ValueError("zero does not have a finite valuation")
    a = 0
    while n%p == 0:
        a += 1
        n //= p
    return a


def integer(powers):
    return prod(p**a for p,a in powers.items())


def divisor_sum(powers):
    return prod((p**(a+1)-1)//(p-1) for p,a in powers.items())


def geometric_mod(p, length, modulus):
    power,s = 1,0
    block_power,block_sum = p % modulus,1 % modulus
    while length:
        if length % 2:
            power,s = power*block_power % modulus,(s+power*block_sum) % modulus
        block_power,block_sum = (block_power*block_power % modulus,
                                 (block_sum+block_power*block_sum) % modulus)
        length //= 2
    return s


def coupling(r,p,a):
    n = a+1
    if r == p:
        return 0
    if r == 2:
        return 0 if n%2 else val(p+1,2)+val(n,2)-1
    if (p-1)%r == 0:
        return val(n,r)
    d,unit = 1,p%r
    while unit != 1:
        d += 1
        unit = unit*p%r
    return 0 if n%d else val(p**d-1,r)+val(n//d,r)


def compare(problem, radix):
    expected = brute(problem)
    answer = reconstruct(problem,radix)
    assert (expected.count,expected.witness) == (answer.count,answer.witness), (problem,radix)
    return answer


def main():
    hand = [
        Problem((5,5),(((1,0),2),((0,1),4))),
        Problem((4,4),(((1,1),0),)),
        Problem((4,4),(((1,1),4),)),
        Problem((4,4),(((1,1),4),),(((0,1),0),)),
        Problem((4,4),(((1,1),4),((0,1),2)),(((1,1),5),)),
        Problem((4,4),(((2,2),3),),(((1,1),4),)),
        Problem((4,4),(((1,1),4),),(),(((1,0),1,2),)),
        Problem((4,4),(((-1,1),-2),),(((-1,2),-1),)),
        Problem((),(((),0),)),
    ]
    for case in hand:
        print("Fiber count/first",compare(case,2))
    rng = Random(7007)
    total = Counter()
    for _ in range(250):
        r = rng.randrange(1,4)
        upper = tuple(rng.randrange(5) for _ in range(r))
        row = lambda: tuple(rng.randrange(-2,3) for _ in range(r))
        eq = tuple((row(),rng.randrange(-5,6)) for _ in range(rng.randrange(3)))
        res = tuple((row(),rng.randrange(-5,6)) for _ in range(rng.randrange(2)))
        mod = tuple((row(),rng.randrange(-5,6),rng.randrange(1,5)) for _ in range(rng.randrange(2)))
        problem = Problem(upper,eq,res,mod)
        for p in (2,3):
            total[compare(problem,p).count] += 1
    print("Seed 7007, 500 bounded oracle checks; count histogram:",sorted(total.items()))

    # Exact observation design as a covering test on feasible differences.
    members = [(i,4-i) for i in range(5)]
    observe = (lambda q:q[0]%2,lambda q:q[0]%3,lambda q:q[1]//2)
    signatures = [tuple(f(q) for f in observe) for q in members]
    min_distance = min(sum(x!=y for x,y in zip(a,b)) for a,b in combinations(signatures,2))
    assert min_distance == 2
    assert len({s[:2] for s in signatures}) == 5
    assert all(len({s[i] for s in signatures}) < 5 for i in range(3))
    for erased in range(3):
        assert len({s[:erased]+s[erased+1:] for s in signatures}) == len(members)
    print("Five feasible points; two modular rows recover uniquely; distance",min_distance)
    triangle = ((0,0),(1,0),(0,1))
    for prime in (3,7):
        separating = sum(len({sum(a*b for a,b in zip(row,q)) % prime for q in triangle}) == 3
                         for row in product(range(prime),repeat=2))
        assert separating == (prime-1)*(prime-2)
        print("Single modular observation, triangle, prime",prime,"separating rows",separating)
    huge = 2**40-1
    fixed = reconstruct(Problem((huge,)*3,(((1,1,1),huge),)),2)
    assert (fixed.count,fixed.witness) == ((huge+1)*(huge+2)//2,(0,0,huge))
    print("40-bit bounded count:",fixed)
    assert sum(map(int,"12"),0) == sum(map(int,"21"),0)
    assert all(val(35,p)==val(77,p) for p in (2,3)) and 35%7==77%7
    assert 35%5 == 70%5 and 35%7 == 70%7
    assert 23%3 == 2 and 23%5 == 3 and 23%7 == 2
    assert [n for n in range(105) if (n%3,n%5,n%7)==(2,3,2)] == [23]
    assert gcd(4-1,15)==3 and gcd(4+1,15)==5
    print("Controls: equal digit sums 12/21; equal observed valuations 35/77; CRT gives 23 mod 105.")
    tight = Problem((4,4),(((1,1),4),),(((1,0),1),((0,1),3)))
    assert compare(tight,2).witness == (1,3)
    prices = (Fraction(3,2),Fraction(3,2))
    assert sum(p*b for p,(_,b) in zip(prices,tight.resources)) == prices[0]*4
    basis = (2,3,5,7,11,13,17,19,23,31)
    domains = ({2:1,3:1},{2:2,7:1},{2:2,5:1,11:1},{2:2,71:1},
               {3:6},{2:8,3:3,5:2,7:1},{5:4},{2:5})
    for powers in domains:
        N = integer(powers)
        divisors = sorted(integer(dict(zip(powers,counts)))
                          for counts in product(*(range(a+1) for a in powers.values())))
        sigma = divisor_sum(powers)
        assert len(set(divisors)) == prod(a+1 for a in powers.values())
        assert sum(divisors) == sigma
        assert all(N%d == 0 for d in divisors)
        for r in basis:
            assert val(sigma,r)==sum(coupling(r,p,a) for p,a in powers.items())
        for D in divisors:
            assert gcd(D,N)==D and lcm(D,N)==N
        print("N",N,"divisors",len(divisors),"sigma",sigma,"aliquot",sigma-N)
    for r,p in product(basis,repeat=2):
        for a in range(31):
            exact = (p**(a+1)-1)//(p-1)
            assert val(exact,r)==coupling(r,p,a)
            for h in (1,2,3):
                assert geometric_mod(p,a+1,r**h) == exact % r**h
    assert divisor_sum(domains[2]) == divisor_sum(domains[3]) == 504
    print("Coupling matched 3100 exact valuations and 9300 geometric-block residues.")


if __name__ == "__main__":
    main()
