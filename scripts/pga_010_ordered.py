"""Exact ordered words and the two-generator quaternion model."""
from collections import Counter
from fractions import Fraction
from itertools import groupby
from math import comb


ONE = (1,0,0,0)
I = (0,1,0,0)
J = (0,0,1,0)


def add(x,y):
    return tuple(a+b for a,b in zip(x,y,strict=True))


def scale(c,x):
    return tuple(c*a for a in x)


def mul(x,y,a,b):
    out = [0]*4
    for r,u in enumerate(x):
        for s,v in enumerate(y):
            i,j,k,l = r%2,r//2,s%2,s//2
            out[r^s] += u*v*(-1)**(j*k)*a**(i*k)*b**(j*l)
    return tuple(out)


def conjugate(x):
    return (x[0],*(-t for t in x[1:]))


def norm(x,a,b):
    r,s,t,u = x
    return r*r-a*s*s-b*t*t+a*b*u*u


def inverse(x,a,b):
    return scale(1/Fraction(norm(x,a,b)),conjugate(x))


def power(x,n,a,b):
    assert n >= 0
    out = ONE
    while n:
        if n%2:
            out = mul(out,x,a,b)
        n //= 2
        if n:
            x = mul(x,x,a,b)
    return out


def commutator(x,y,a,b):
    return add(mul(x,y,a,b),scale(-1,mul(y,x,a,b)))


def word_product(word,a,b):
    x = ONE
    for symbol in word:
        x = mul(x,(I,J)[symbol],a,b)
    return x


def runs(word):
    return [(symbol,sum(1 for _ in group)) for symbol,group in groupby(word)]


def run_product(encoded,a,b):
    out = ONE
    for symbol,count in encoded:
        out = mul(out,power((I,J)[symbol],count,a,b),a,b)
    return out


def normal_runs(encoded,a,b):
    m,n,parity = 0,0,0
    for symbol,count in encoded:
        if symbol == 0:
            parity ^= (n & count & 1)
            m += count
        else:
            n += count
    out = [0]*4
    out[(m%2)+2*(n%2)] = (-1)**parity*a**(m//2)*b**(n//2)
    return tuple(out),(m,n,parity)


def signed_count(m,n,parity):
    total = comb(m+n,m)
    imbalance = 0 if m%2 and n%2 else comb((m+n)//2,m//2)
    return (total+(-1)**parity*imbalance)//2


def word_signature(x,p,length):
    """Exact inverse count for i²=-1, j²=-p, and supplied length."""
    if sum(bool(c) for c in x) != 1:
        return 0
    idx = next(i for i,c in enumerate(x) if c)
    unit,n = abs(x[idx]),0
    while unit%p == 0:
        n += 2
        unit //= p
    if unit != 1:
        return 0
    n += idx//2
    m = length-n
    if m<0 or m%2 != idx%2:
        return 0
    parity = (int(x[idx]<0)+m//2+n//2)%2
    return signed_count(m,n,parity)


def resource_counts(length,modulus,capacity,a,b):
    """Exact multiplicity of residues with a running balance in [0,capacity]."""
    states = {(tuple(x%modulus for x in ONE),0):1}
    width = 1
    for _ in range(length):
        out = Counter()
        for (q,balance),count in states.items():
            for step,g in ((1,I),(-1,J)):
                if 0 <= balance+step <= capacity:
                    r = tuple(x%modulus for x in mul(q,g,a,b))
                    out[r,balance+step] += count
        states = out
        width = max(width,len(states))
    return states,width


def trace_normal(word,independent):
    """Lexicographically first extension of the dependency DAG of a word."""
    rest = list(range(len(word)))
    output = []
    while rest:
        available = [i for i in rest if all(
            j >= i or frozenset((word[i],word[j])) in independent for j in rest)]
        selected = min(available,key=lambda i:(word[i],i))
        output.append(word[selected])
        rest.remove(selected)
    return tuple(output)
