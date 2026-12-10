"""Exact squareclasses, Monsky matrices and finite observation algorithms."""

from fractions import Fraction
from math import gcd, isqrt


def parity(x):
    return x.bit_count() % 2


def dot(a, b):
    return parity(a & b)


def echelon(rows):
    pivots = {}
    for row in rows:
        while row:
            j = row.bit_length()-1
            if j not in pivots:
                pivots[j] = row
                break
            row ^= pivots[j]
    return pivots


def null_basis(rows, n):
    pivots = echelon(rows)
    basis = []
    for i in range(n):
        if i in pivots:
            continue
        x = 1 << i
        for j in sorted(pivots):
            if dot(x,pivots[j]):
                x ^= 1 << j
        basis.append(x)
    return basis


def selected_rows(rows):
    pivots = {}
    selected = []
    for i,row in enumerate(rows):
        while row:
            j = row.bit_length()-1
            if j not in pivots:
                pivots[j] = row
                selected.append(i)
                break
            row ^= pivots[j]
    return selected


def all_future_dual(observations, transitions):
    """Generate the row space closed under all supplied pullbacks."""
    rows = list(echelon(observations).values())
    ranks = [len(rows)]
    while True:
        candidates = rows.copy()
        for images in transitions:
            for row in rows:
                candidates.append(sum(dot(row,x) << i for i,x in enumerate(images)))
        updated = list(echelon(candidates).values())
        if len(updated) == len(rows):
            return rows,ranks
        ranks.append(len(updated))
        rows = updated


def legendre_bit(a, p):
    residue = pow(a % p,(p-1)//2,p)
    if not residue:
        raise ValueError("Legendre input must be a unit")
    return int(residue != 1)


def monsky(primes, even=False):
    """Odd Wang coordinates, and even Das–Saikia rank convention."""
    k=len(primes)
    a=[]
    for i,p in enumerate(primes):
        row=[legendre_bit(q,p) if j!=i else 0 for j,q in enumerate(primes)]
        row[i]=sum(row)%2
        a.append(sum(bit << j for j,bit in enumerate(row)))
    d2=[legendre_bit(2,p)<<i for i,p in enumerate(primes)]
    if even:
        d1=[legendre_bit(-1,p)<<i for i,p in enumerate(primes)]
        at=[sum(((a[j] >> i) & 1) << j for j in range(k)) for i in range(k)]
        return [d2[i] | ((a[i]^d2[i])<<k) for i in range(k)] + [
            (at[i]^d2[i]) | (d1[i]<<k) for i in range(k)]
    dm2=[legendre_bit(-2,p)<<i for i,p in enumerate(primes)]
    return [(a[i]^dm2[i]) | (d2[i]<<k) for i in range(k)] + [
        d2[i] | ((a[i]^d2[i])<<k) for i in range(k)]


def odd_local_cases(n, d1, d2, p):
    """The two unit square tests at an odd prime dividing squarefree n."""
    one,two = d1%p == 0,d2%p == 0
    if not one and not two:
        args=(d1,d2)
    elif not one:
        args=(2*d1,2*n//d2)
    elif not two:
        args=(-2*n//d1,2*d2)
    else:
        args=(-n//d1,n//d2)
    return not any(legendre_bit(a,p) for a in args)


def squareclass(a, basis):
    """Sign/prime square class. The supplied support must contain its odd valuations."""
    a = Fraction(a)
    if not a:
        raise ValueError("zero has no squareclass")
    value=abs(a.numerator*a.denominator)
    bits=int(a<0)
    for i,p in enumerate(basis,1):
        while value%p==0:
            value//=p
            bits^=1<<i
    if isqrt(value)**2!=value:
        raise ValueError("unaccounted squareclass support")
    return bits


def point_class(n, x, y, support):
    x,y=Fraction(x),Fraction(y)
    if not y or y*y!=x*x*x-n*n*x:
        raise ValueError("expected a nontorsion-form point on the model")
    return squareclass(x-n,support) | (squareclass(x+n,support) << (len(support)+1))


def torsion_classes(n, support):
    return [squareclass(a,support) | (squareclass(b,support) << (len(support)+1))
            for a,b in ((2,2*n),(-2*n,2))]


def rational_reconstruct(residue, m, a_bound, b_bound):
    """Classical EEA reconstruction, in the proven interval 2*A*B < m."""
    if m <= 2*a_bound*b_bound or a_bound<0 or b_bound<1:
        raise ValueError("requires a separating modulus")
    r,s=m,residue % m
    t,u=0,1
    while s>a_bound:
        q,r,s=r//s,s,r%s
        t,u=u,t-q*u
    a,b=(s,u) if u>0 else (-s,-u)
    if b<1 or b>b_bound or gcd(a,b)!=1 or gcd(b,m)!=1 or (a-residue*b)%m:
        return None
    return Fraction(a,b)


def tunnell_odd(n, weight):
    return sum(1+(v>0) for x in range(-isqrt(n//2),isqrt(n//2)+1)
               for z in range(-isqrt(n//weight),isqrt(n//weight)+1)
               if (v:=n-2*x*x-weight*z*z)>=0 and isqrt(v)**2==v)
