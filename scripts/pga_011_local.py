"""Exact generators of embedded lattices from supplied local modules."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod


def crt(residues,moduli):
    value,combined = 0,1
    for a,m in zip(residues,moduli,strict=True):
        step = gcd(combined,m)
        if (a-value)%step:
            raise ValueError("incompatible residues")
        reduced = m//step
        value += combined*((a-value)//step*pow(combined//step,-1,reduced)%reduced)
        combined *= reduced
    return value,combined


def row_hnf(rows,d):
    """HNF of full-rank row lattice by unimodular Euclidean operations."""
    out = [list(r) for r in rows]
    for i in range(d):
        pivot = next(j for j in range(i,len(out)) if out[j][i])
        out[i],out[pivot] = out[pivot],out[i]
        for j in range(i+1,len(out)):
            while out[j][i]:
                q = out[i][i]//out[j][i]
                out[i],out[j] = out[j],[a-q*b for a,b in zip(out[i],out[j],strict=True)]
        if out[i][i] < 0:
            out[i] = [-x for x in out[i]]
        for j in range(i):
            q = out[j][i]//out[i][i]
            out[j] = [a-q*b for a,b in zip(out[j],out[i],strict=True)]
    return tuple(tuple(r) for r in out[:d])


def reconstruct(d,local):
    """Modules are given as (prime-power modulus, list of row generators)."""
    m = tuple(n for n,_ in local)
    if any(n<2 for n in m) or any(gcd(a,b)!=1 for i,a in enumerate(m) for b in m[:i]):
        raise ValueError("require pairwise coprime nontrivial moduli")
    N = prod(m)
    rows = [tuple(N*int(i==j) for i in range(d)) for j in range(d)]
    for modulus,gens in local:
        e = (N//modulus)*pow(N//modulus,-1,modulus)
        for row in gens:
            if len(row)!=d:
                raise ValueError("invalid generator dimension")
            rows.append(tuple(e*x%N for x in row))
    h = row_hnf(rows,d)
    return N,h


def member(row,h):
    row = list(map(Q,row))
    for i,v in enumerate(h):
        q = row[i]/v[i]
        if q.denominator != 1:
            return False
        row = [x-q*y for x,y in zip(row,v,strict=True)]
    return not any(row)


def subgroup(d,m,gens):
    """Small independent oracle by direct coefficient enumeration."""
    return {tuple(sum(a*g[i] for a,g in zip(co,gens,strict=True))%m for i in range(d))
            for co in product(range(m),repeat=len(gens))}


def exhaustive(d,local):
    N = prod(m for m,_ in local)
    blocks = [(m,subgroup(d,m,rows)) for m,rows in local]
    selected = [r for r in product(range(N),repeat=d)
                if all(tuple(x%m for x in r) in block for m,block in blocks)]
    h = row_hnf(selected+[tuple(N*int(i==j) for i in range(d)) for j in range(d)],d)
    return N,h,len(selected)


def rational_candidates(residue,m,A,B):
    return [Q(a,b) for b in range(1,B+1) if gcd(b,m)==1
            for a in range(-A,A+1)
            if gcd(a,b)==1 and (a-b*residue)%m==0]
