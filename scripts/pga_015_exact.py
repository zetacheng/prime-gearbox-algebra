"""Independent exact controls for the split-descent and reconstruction proofs."""

import json
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod
from random import Random

from pga_015_selmer import (
    all_future_dual, dot, echelon, monsky, null_basis, odd_local_cases,
    point_class, rational_reconstruct, selected_rows, torsion_classes, tunnell_odd,
)


def emit(case, **data):
    print(json.dumps({"case":case,**data},sort_keys=True))


def factors(n):
    return tuple(d for d in range(2,n+1) if n%d==0 and all(d%e for e in range(2,d)))


def matrix_cases():
    witnesses={5:[(-4,6)],6:[(-3,9)],7:[(25,120)],13:[(Fraction(-36,25),Fraction(1938,125))],
               34:[(-16,120),(-2,48)]}
    for n in (1,5,6,7,13,17,34,65,113,337):
        all_p=factors(n)
        primes=tuple(p for p in all_p if p!=2)
        rows=monsky(primes,n%2==0)
        k=len(primes)
        basis=null_basis(rows,2*k)
        good=[x for x in range(1<<(2*k)) if not any(dot(row,x) for row in rows)]
        assert len(good)==1<<len(basis)
        if n%2:
            for x in range(1<<(2*k)):
                u,v=(prod(p for j,p in enumerate(primes) if (x >> (j+i*k))&1) for i in (0,1))
                assert (x in good)==all(odd_local_cases(n,u,v,p) for p in primes)
        support=(2,*primes)
        torsion=torsion_classes(n,support)
        points=[point_class(n,x,y,support) for x,y in witnesses.get(n,[])]
        assert len(echelon(torsion))==2
        assert len(echelon(torsion+points))==2+len(points)
        if n in witnesses or n==1:
            assert len(points)==len(basis)
        # Use plane curve point counts as independent torsion bounds.
        reductions=[]
        for p in (3,7,11,19):
            if n%p:
                points_mod=1+sum((y*y-x*x*x+n*n*x)%p==0 for x,y in product(range(p),repeat=2))
                reductions.append(points_mod)
        assert gcd(*reductions)==4
        # Unit coordinate readouts chosen to determine exactly the finite kernel.
        columns=[sum(((b>>j)&1)<<i for i,b in enumerate(basis)) for j in range(2*k)]
        chosen=selected_rows(columns)
        assert len(chosen)==len(basis)
        assert len({tuple((x>>j)&1 for j in chosen) for x in good})==len(good)
        emit("monsky",n=n,rows=rows,basis=basis,kernel_count=len(good),selected_bits=chosen,
             rank_lower=len(points),rank_upper=len(basis),rational_torsion_order=4)


def cassels():
    for n,a,b,c,x0,y0,root2,root3,expected in [
        (17,1,1,3,2,5,3,7,1),(337,1,1,13,12,25,1,7,0),
    ]:
        assert 2*c*c==a*a+n*b*b
        assert y0*y0==n+2*x0*x0
        assert (root2**2-(n+16))%8==0
        # Verify actual 2-adic Hensel neighborhoods with the required residue.
        def hensel_odd(target,residue,power):
            return next(x for x in range(0,64) if x%power==residue and
                        (x*x-target)%64==0)
        u2=hensel_odd(n+16,root2,4)
        u3=hensel_odd(n+32,root3,8)
        l1=n*b-2*c*u2+a*u3
        l3=4-u2
        z=l1*l3
        while z%2==0:
            z//=2
        assert ((z%4)==3)==bool(expected)
        assert pow(n-1,(n-1)//2,n)==1
        counts=[tunnell_odd(n,w) for w in (32,8)]
        assert 2*counts[0]!=counts[1]
        # Cross-check the counts by a full signed cube at these small heights.
        for w,t in zip((32,8),counts):
            assert t==sum(2*x*x+y*y+w*z*z==n for x,y,z in product(range(-19,20),repeat=3))
        emit("cassels",n=n,gram=[[0,expected],[expected,0]],dyadic_roots_mod64=[u2,u3],
             dyadic_odd_part_mod4=z%4,tunnell=counts)


def reichardt():
    p=17
    assert 6**2%p==2 and pow(6,8,p)==16
    assert pow(2,8,p)==1
    assert (-7)%8==1 and (-7)**2==17+2*4**2
    assert (2*3**2-1)%17==0
    emit("reichardt_lind",dyadic_square=-7,p17_y=3,sqrt2=6,sqrt2_nonsquare=True)


def observations():
    size=6
    shift=tuple(0 if i==0 else 1<<(i-1) for i in range(size))
    rows,ranks=all_future_dual([1],[shift])
    assert ranks==list(range(1,size+1)) and len(rows)==size
    rng=Random(15)
    for _ in range(32):
        actions=[tuple(rng.randrange(1<<size) for _ in range(size)) for _ in range(2)]
        ini=[rng.randrange(1<<size) for _ in range(2)]
        rows,_=all_future_dual(ini,actions)
        def step(x,images):
            y=0
            for j,a in enumerate(images):
                if x>>j&1:
                    y^=a
            return y
        found=set(range(1<<size))
        while True:
            next_found={v for v in found if not any(dot(row,v) for row in ini)
                        and all(step(v,a) in found for a in actions)}
            if next_found==found:
                break
            found=next_found
        assert found=={v for v in range(1<<size) if not any(dot(row,v) for row in rows)}
    emit("stable_observations",rank_chain=ranks,independent_enumerations=32)


def reconstruction():
    for a,b,m in ((4,5,43),(8,4,67),(1,1,3),(12,7,173)):
        choices={}
        for x,y in product(range(-a,a+1),range(1,b+1)):
            if gcd(x,y)==gcd(y,m)==1:
                choices[x*pow(y,-1,m)%m]=Fraction(x,y)
        for r in range(m):
            assert rational_reconstruct(r,m,a,b)==choices.get(r)
    assert 1%2==(-1)%2
    for a,b in product(range(-3,4),range(1,4)):
        if gcd(a,b)!=1:
            continue
        value=Fraction(a,b)**3-25*Fraction(a,b)
        if value>0:
            assert (isqrt(value.numerator)**2!=value.numerator or
                    isqrt(value.denominator)**2!=value.denominator)
    assert Fraction(-4)**3-25*Fraction(-4)==36
    emit("bounded_reconstruction",residues=286,collision_mod2=[-1,1],negative_height_search=True)


if __name__=="__main__":
    matrix_cases()
    cassels()
    reichardt()
    observations()
    reconstruction()
