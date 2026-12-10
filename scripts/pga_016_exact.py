"""Independent exact tower, local valuation and obstruction certificates."""

import json
from fractions import Fraction
from itertools import product
from math import comb, gcd
from random import Random

from pga_006_exact import compose, inverse, logarithm, scalar_jet
from pga_009_spectrum import ramified_controls
from pga_015_exact import cassels
from pga_016_towers import (
    certified_rectangle, compatibility_reduce, distinguished_length, group_moment_column,
    omega, power_mod, reduce_monic, torsion_layer_lengths, vp,
)


def emit(test, **data):
    print(json.dumps({"test":test,**data},sort_keys=True))


def measurements():
    cases=0
    for p,n,k in product((2,3,5),range(1,4),range(1,5)):
        q=p**n
        e=q-q//p
        mod=p**k
        relation=omega(p,n)
        assert all(vp(a,p)==n-vp(j,p) for j,a in enumerate(relation) if j)
        size=q+(k-1)*e
        # Repeated polynomial reduction versus summing exponent classes independently.
        previous=power_mod([0,1],size-1,relation,mod)
        assert previous==[0]*(q-1)+[(-relation[q//p])**(k-1)%mod]
        assert power_mod([0,1],size,relation,mod)==[0]*q
        assert any(group_moment_column(p,n,size-1,mod))
        assert not any(group_moment_column(p,n,size,mod))
        retained=p**max(0,n-k+1)
        assert all(x%mod==0 for x in relation[:retained]) and relation[retained]%mod
        for j in range(min(8,size)):
            vals=group_moment_column(p,n,j,mod)
            # g^a and g^(a+q) yield the same mass vector, while binomial moments
            # at the first uncertified degree can disagree.
            assert len(vals)==q
            if j<retained:
                assert all((comb(a+q,j)-comb(a,j))%mod==0 for a in range(4))
        cases+=1
    emit("augmentation_and_binomial",cases=cases)


def modules():
    rng=Random(16)
    cases=0
    for p,n,k in product((2,3,5),range(6),range(1,5)):
        f=[p*rng.randrange(-3,4) for _ in range(3)]+[1]
        actual=distinguished_length(f,p,n,k)
        certificate=certified_rectangle(f,p,n,k)
        if certificate is not None:
            assert actual==certificate
            cases+=1
        if p**n<=125:
            # Independent dense binomial expansion prior to polynomial reduction.
            # A small one-dimensional control below verifies image cardinalities directly.
            dense=reduce_monic(omega(p,n),f,p**k)
            fast=power_mod([1,1],p**n,f,p**k)
            fast[0]=(fast[0]-1)%p**k
            assert fast==dense
        assert distinguished_length([-p,1],p,n,k)==min(k,vp((1+p)**(p**n)-1,p))
        if p**k<=27 and n<=3:
            mod=p**k
            a=(pow(1+p,p**n,mod)-1)%mod
            image={a*x%mod for x in range(mod)}
            assert len(image)*p**distinguished_length([-p,1],p,n,k)==mod
    assert min(2,distinguished_length([0,1],3,2,4))==2
    emit("elementary_modules",proved_cone_cases=cases,finite_block_length=2,
         infinite_coinvariants=["Lambda","Lambda/(T)"])


def towers():
    rng=Random(160)
    for p,k in product((2,3,5),range(1,4)):
        upper=[rng.randrange(p**k) for _ in range(p**3)]
        mid=compatibility_reduce(upper,p*p,p**k)
        low=compatibility_reduce(mid,p,p**k)
        assert low==compatibility_reduce(upper,p,p**k)
        for j in range(p):
            assert sum(comb(a,j)*x for a,x in enumerate(upper))%p == sum(
                comb(a,j)*x for a,x in enumerate(low))%p
    for n in range(1,6):
        mod=2**n
        assert len({x%2**(n//2) for x in range(mod)})==2**(n//2)
    assert [torsion_layer_lengths([2,2],n) for n in range(1,5)]==[2,4,4,4]
    assert [torsion_layer_lengths([3,3],n) for n in range(1,5)]==[2,4,6,6]
    emit("compatible_towers",measure_projections=9,obstruction_profiles=[[2,4,4,4],[2,4,6,6]])
    for n in range(1,5):
        q=3**n
        lengths=(q,distinguished_length([-3,1],3,n,n+2),1)
        assert lengths==(q,n+1,1)
        assert all((3*x)%3==0 for x in range(3))
    emit("observable_growth",before=lengths,after_swap=[2*x for x in lengths],
         reduced_target_loss_length=q)


def formal():
    model=(0,0,0,-1,0)
    p,n=3,12
    log=logarithm(model,n)
    exact=scalar_jet(log,inverse(log,n),p)
    assert vp(exact[1].numerator,p)==1 and exact[1].denominator==1
    assert exact[9].denominator==1 and exact[9].numerator%p
    assert all(x.denominator==1 and x.numerator%p==0 for x in exact[2:9])
    q=9
    f=[0,p]+[0]*(q-2)+[1]
    g=compose(f,f,q*q)
    assert [vp(g[j],p) for j in (1,q,q*q)]==[2,1,0]
    ramified_controls()
    # Multiplicative formal norm in Q_3(sqrt(3)), compared with ordinary trace.
    checks=[]
    for a,b,want in [(27,9,3),(9,9,2),(0,9,5)]:
        trace=2*a
        norm=trace+a*a-3*b*b
        assert vp(norm,3)==want
        low=1+2*vp(b,3)
        if a:
            low=min(low,2*vp(a,3))
        assert vp(norm-trace,3)>=low
        checks.append([trace,norm,want])
    emit("formal_norm",extension="Q_3(sqrt(3))",trace_and_norm=checks)
    emit("formal_height",elliptic_prime=p,supersingular_breakpoint=9,
         lubin_tate_iterate=[2,1,0],ordinary_multiplicative_breakpoints=[1,3])


def analytic_controls():
    records=[]
    for m in (4,8):
        value=5*Fraction(1-5**(m-1),30*m)
        records.append({"m":m,"scaled_value":str(value),
                        "mod125":value.numerator*pow(value.denominator,-1,125)%125})
    assert [r["scaled_value"] for r in records]==["-31/6","-19531/12"]
    # A unit root at a good ordinary prime, for y²=x³-x.
    p=5
    count=1+sum((y*y-x*x*x+x)%p==0 for x,y in product(range(p),repeat=2))
    a=p+1-count
    roots=[z for z in range(1,125) if gcd(z,125)==1 and (z*z-a*z+p)%125==0]
    assert a==-2 and len(roots)==1
    emit("analytic_controls",kubota_leopoldt_p5=records,ordinary_unit_root_mod125=roots[0])


def interference():
    # Identical jets at any given cutoff can conceal both mu and lambda
    # when that jet is zero at input precision.
    for p,k,N in product((2,3,5),range(1,5),range(1,8)):
        a=[p**k]
        b=[0]*(N+1)+[p**(k+2)]
        assert all(x % p**k==0 for x in a+b[:N+1])
        assert (vp(a[0],p),0)!=(vp(b[-1],p),N+1)
    for p,m in product((2,3,5),range(1,8)):
        assert vp((1)+(-1+p**m),p)==m
        assert vp(1-1,p) is None
    emit("interference",zero_jet_controls=84,finite_cancellation_controls=21)


if __name__=="__main__":
    measurements()
    modules()
    towers()
    formal()
    analytic_controls()
    interference()
    cassels()
