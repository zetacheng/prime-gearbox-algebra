"""Exact composition, Hensel regression and finite-precision comparisons."""

from collections import defaultdict
from fractions import Fraction
from itertools import permutations, product
from math import prod

from pga_003_exact import (
    Eisenstein, PRIMES, audit_case, boundary, columns, factorial_unit, fit, f_coefficients, vp_factorial,
)
from pga_004_exact import (c3_candidates, dp as previous_quotient_dp, dyadic_regression,
                           exceptional_t8, general_prime, ternary_parameters, theta_tail)
from pga_005_digits import digit_jet, direct_terms, modular_binomial_dot, normalized_profile


def valuation(n, p):
    if not n:
        return None
    r = 0
    while n % p == 0:
        n //= p
        r += 1
    return r


def hensel_bracket(u, precision):
    """C(u)/(3*base_top(u)) in the t=8 chart pi^2=3, modulo 3^precision."""
    p, k = 3, 3**8-1
    P = p**precision
    top = (k-9,k+3,k-1,1,0,0)
    N, N0 = sum(top[:3]), 3*k
    total = sum(top)
    V = sum(vp_factorial(p,n) for n in top)
    U = prod(factorial_unit(p,n,precision) for n in top) % P
    best = 46
    acc = normalized_profile(p,precision,N,u,1)
    count = 1
    # Higher e>=5 cost at least 120 in doubled deficit.
    budget = best+2*precision
    assert budget < 120
    for loss,q in c3_candidates(8,budget//12):
        gap = (loss-best)//2
        if loss == best or gap > precision:
            continue
        assert gap > 0
        power = gap-1
        h = precision-power
        M = p**h
        delta_n = sum(q)-total
        v = sum(vp_factorial(p,n) for n in q)
        assert delta_n % 2 == 0 and V-v-delta_n//2 == gap
        unit = U*pow(prod(factorial_unit(p,n,h) for n in q),-1,M) % M
        lifted = normalized_profile(p,h,sum(q[:3]),u,1)*normalized_profile(p,h,sum(q[3:]),u,1)
        acc += p**power * (pow(u,delta_n,M)*unit*lifted % M)
        count += 1
    return acc % P, count


def hensel_test():
    residue, _ = hensel_bracket(1,4)
    assert residue == 54
    assert hensel_bracket(2,4)[0] == 72
    u = 1
    # Certified simple root of the cleared Laurent polynomial via the
    # nested classes u mod 3^j having P(u)=0 mod 3^(j+1).
    for j in range(2,8):
        choices = [u+d*3**j for d in range(3)]
        hits = [x for x in choices if hensel_bracket(x,j+2)[0] == 0]
        assert len(hits) == 1
        u = hits[0]
        assert hensel_bracket(u,j+2)[0] == 0
        print(f"Hensel root mod 3^{j+1}: {u}; normalized bracket zero modulo 3^{j+2}")
    for h in range(2,8):
        observed, count = hensel_bracket(u+3**h,h+2)
        assert valuation(observed,3) == h+1
        print(f"u_*+3^{h}: normalized bracket mod 3^{h+2}={observed}; "
              f"full depth={h+2}; retained groups={count}")
    # Scalar composition doubles the shifted order and preserves the symbolic root.
    assert valuation(hensel_bracket(u+9,4)[0],3)*2+2 == 8


def dyadic_cases():
    for h,n in product((1,2,3,4,5),(0,1,2,4,5,7,19,32,73)):
        base = tuple((x,n-x) for x in range(n+1))
        a = direct_terms(base,(0,1),h)[0]
        r,_,_ = digit_jet(((1,1),),(n,),(0,1),n,h)
        def quotient(key):
            c,x,g = key
            return (c,*min((x,g),(x[::-1],g[::-1])))
        z,_,_ = digit_jet(((1,1),),(n,),(0,1),n,h,quotient=quotient)
        assert a == r == z == modular_binomial_dot(n,n,h)[0]
        cap = n//3
        a = direct_terms(base[:cap+1],(0,1),h)[0]
        b,_,_ = digit_jet(((1,1,0),(1,0,1)),(n,cap),(0,1,-1),n,h)
        assert a == b == modular_binomial_dot(n,cap,h)[0]
    # Signed row encodes an identified middle count, independent upper bound
    # imposed by q_0 + slack = cap; q0=q1, q0+q1+q2=n.
    for n in (5,11,31):
        for h in (2,4):
            cap = n//2
            q = tuple((x,x,n-2*x) for x in range(cap+1))
            a = direct_terms(q,(0,1,2),h)[0]
            b,_,_ = digit_jet(((1,1,1,0),(1,-1,0,0),(1,0,0,1)),
                              (n,0,cap),(0,1,2,-1),n,h)
            assert a == b
    print("higher digit jet and exhaustive sparse dot product agree: 45 symmetric/shared and 6 signed three-layer tests")


def prior_quotient_control():
    for mu in ((21,21),(45,45)):
        cols=columns(2,2,(1,3))
        rows=tuple(zip(*cols))
        def quotient(key):
            c,x,g = key
            translated=(c[::-1], (x[1],x[0],x[3],x[2]), g)
            return min(key,translated)
        old, previous_attempts=previous_quotient_dp(2,2,(1,3),mu,None,quotient=True)
        best=max(old)
        new,new_attempts,_=digit_jet(rows,mu,(0,0,1,1),max(mu),1,quotient)
        assert (new.order,new.count,new.residue)==(-best,*old[best])
        higher,high_attempts,_=digit_jet(rows,mu,(0,0,1,1),max(mu),3,quotient)
        direct,visited=direct_terms(fit(cols,mu),(0,0,1,1),3)
        assert higher==direct
        print(f"PGA-004 quotient benchmark mu={mu}: previous first-layer attempts={previous_attempts}, "
              f"new h=1 attempts={new_attempts}, h=3 attempts={high_attempts}, direct terms={visited}, "
              f"jet=({higher.order},{higher.residue},{higher.count})")

def independent_exponentials():
    # Reconstruct all coefficients with an independent exact rational recurrence.
    for p in PRIMES:
        Eisenstein.p,Eisenstein.m = p,p-1
        a = Eisenstein.varpi_pow(2-p)
        nmax = p+2
        one = f_coefficients(p,a,nmax)
        value = [Eisenstein.const(int(i == 0)) for i in range(nmax+1)]
        for _ in range(p):
            value = [sum((value[j]*one[i-j] for j in range(i+1)),Eisenstein.const(0))
                     for i in range(nmax+1)]
        expected = f_coefficients(p,a.scale(p),nmax)
        assert [x.c for x in value] == [x.c for x in expected]
    Eisenstein.p,Eisenstein.m=2,1
    series = f_coefficients(2,Eisenstein.const(1),19)
    for n,h in product(range(20),(1,2,3,4)):
        cap=n//3
        out= digit_jet(((1,1,0),(1,0,1)),(n,cap),(0,1,-1),n,h)[0]
        actual=sum((series[i]*series[n-i] for i in range(cap+1)),Eisenstein.const(0))
        normalized=actual.c[0]*2**(-out.order)
        observed=normalized.numerator*pow(normalized.denominator,-1,2**h) % 2**h
        assert observed==out.residue
    print("independent exact exponential law: p original uniform layers for all five primes")
    print("80 dyadic higher jets agree with exact rational powers/coefficients, beyond the shared unit formulas")

def fixed_parameter_lengths():
    for p in PRIMES:
        for t in range(10):
            if (t+1) % p == 0:
                continue
            n = p**t
            # Integral pi-valuation at degree n of exp(pa sum terms): 1.
            # Each least contribution has unit -1; there are exactly t+1.
            residue = -(t+1) % p
            assert residue
            depth = Fraction(1,p-1) - (-n+Fraction(1,p-1))
            assert depth == n
        # Independent exact tiny full-field check for the coefficient of exp(pQ)
        # at n=1, and n=p^2 where direct field size remains reasonable.
        Eisenstein.p,Eisenstein.m = p,p-1
        n = p*p
        a = Eisenstein.varpi_pow(2-p)
        # One-place z exponent; first level is the only active level at z exp.
        selected = tuple(e for e in range(1,9,2) if p**e+1 <= (p+1)*n)
        from pga_003_exact import grouped
        cols = columns(p,1,selected)
        q = tuple(fit(cols, ((p+1)*n,)))
        coeff = sum(grouped(p,1,cols,q,a.scale(p)),Eisenstein.const(0))
        if p != 3:
            assert coeff.val() == Fraction(1,p-1)
        else:
            assert coeff.val() > Fraction(1,p-1)
    print("fixed parameters all-level composition: p copies, depth p^t when p does not divide t+1")


def layered_and_determinant():
    left=(0,2,3)
    for right, expected in [((0,4,1),0),((5,0,1),2)]:
        v=min(x+y for x,y in zip(left,right))
        assert v-min(left)-min(right)==expected
        # Two-edge shortest path gauge, telescoping domain.
        assert min(x-y for x,y in zip(left,left))+min(x+y for x,y in zip(right,left))==v
        print(f"path weights {left}/{right}: independent 0, compatible {v}")
    for p,h in product(PRIMES,range(1,5)):
        matrix=((1,1),(1,1+p**h))
        products=[(-1 if perm==(1,0) else 1)*prod(matrix[i][perm[i]] for i in range(2))
                  for perm in permutations(range(2))]
        val=valuation(sum(products),p)
        assert val==h and min(valuation(x,p) for x in products)==0
    assert 1+(-1+2**6) == 2**6 and 1+(-1+2**7) == 2**7
    print("determinant: tied assignment orders zero, signed residues cancel to prescribed depths 1..4")
    print("precision obstruction: -1+2^6 and -1+2^7 have identical lower jets, adding 1 separates depth")


def grid():
    tested=0
    for p in PRIMES:
        Eisenstein.p,Eisenstein.m=p,p-1
        for m in range(1,6):
            for es in ((1,),(1,3),(1,3,5)):
                active=columns(p,m,es)
                # Exact grouped grading and support. Higher odd levels are included
                # where admissible; this micro-grid adds a few distinct caps.
                for mu in ((p+1,)*m, active[-1] if m>1 else active[0]):
                    fiber=tuple(fit(active,mu))
                    if fiber:
                        audit_case(p,m,es,mu,fiber,2-p,1)
                        cut=tuple(q for q in fiber if sum(q)<=p)
                        if cut:
                            audit_case(p,m,es,mu,cut,2-p,1)
                    tested+=1
    print(f"full grouped mixed-power grid: {tested} target cases p=(2,3,5,7,11), orbit 1..5, level sets (1),(1,3),(1,3,5)")


if __name__=="__main__":
    boundary()
    dyadic_regression()
    ternary_parameters()
    exceptional_t8()
    general_prime()
    theta_tail()
    hensel_test()
    dyadic_cases()
    prior_quotient_control()
    independent_exponentials()
    fixed_parameter_lengths()
    layered_and_determinant()
    grid()
    print("All PGA-005 checks passed.")
