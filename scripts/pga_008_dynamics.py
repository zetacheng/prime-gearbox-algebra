"""Exact, explicit-domain aliquot dynamics and common-core templates."""
from fractions import Fraction as Q
from math import isqrt
from pga_007_exact import coupling, divisor_sum, geometric_mod, val


def factor(n):
    if n < 1:
        raise ValueError("factorization requires a positive integer")
    result = {}
    d = 2
    while d*d <= n:
        while n%d == 0:
            result[d] = result.get(d,0)+1
            n //= d
        d = 3 if d == 2 else d+2
    if n > 1:
        result[n] = 1
    return result


def prime(n):
    return n >= 2 and factor(n) == {n:1}


def aliquot(n):
    return divisor_sum(factor(n))-n


def local_transition(factors, r, h):
    """Return (valuation or certified lower bound, is_exact, normalized residue)."""
    if h < 1 or not prime(r):
        raise ValueError("requires positive precision and prime target")
    a = factors.get(r,0)
    b = sum(coupling(r,p,e) for p,e in factors.items())
    baseline = min(a,b)
    modulus = r**(baseline+h)
    value, sigma = 1,1
    for p,e in factors.items():
        value = value*pow(p,e,modulus) % modulus
        sigma = sigma*geometric_mod(p,e+1,modulus) % modulus
    residue = ((sigma-value)%modulus)//r**baseline
    if residue == 0:
        return baseline+h,False,0
    depth = val(residue,r)
    return baseline+depth,True,residue//r**depth


def divisors(n):
    small = [d for d in range(1,isqrt(n)+1) if n%d == 0]
    return sorted(set(small+[n//d for d in small]))


def two_one(core):
    """Enumerate shifted divisors of the known denominator square."""
    gap = 2-Q(divisor_sum(factor(core)),core)
    if gap <= 0:
        return [],0
    a,b = gap.numerator,gap.denominator
    answers,checked = [],0
    for d in divisors(b*b):
        if d >= b:
            break
        checked += 1
        e = b*b//d
        if (d+b)%a or (e+b)%a:
            continue
        p,q = (d+b)//a-1,(e+b)//a-1
        r = (p+1)*(q+1)-1
        if all(prime(t) and core%t for t in (p,q,r)):
            answers.append((p,q,r))
    return answers,checked


def two_one_scan(core):
    gap = 2-Q(divisor_sum(factor(core)),core)
    if gap <= 0:
        return [],0
    answers,checked = [],0
    last = (Q(2,gap)-1).__ceil__()-1
    first = (1/gap).__floor__()
    for p in range(max(2,first),last+1):
        checked += 1
        if not prime(p) or not core%p:
            continue
        v = 1/(gap-Q(1,p+1))
        if v.denominator != 1:
            continue
        q = int(v)-1
        r = (p+1)*(q+1)-1
        if p<q and all(prime(t) and core%t for t in (q,r)):
            answers.append((p,q,r))
    return answers,checked


def finite_template(core, left, right):
    """Exact enumeration for disjoint primes, with prescribed exponent multisets."""
    lam = Q(divisor_sum(factor(core)),core)
    slots = tuple(sorted((side,a) for side,items in enumerate((left,right)) for a in items))
    if not slots or any(a <= 0 for _,a in slots):
        raise ValueError("requires positive exponents and at least one slot")
    answers = []
    visited,tries,rejected = 0,0,0

    def visit(last, remaining, values, sums):
        nonlocal visited,tries,rejected
        visited += 1
        if not remaining:
            if sums[0] == sums[1] and values[0] != values[1] and lam*sums[0] == sum(values):
                answers.append((core*values[0],core*values[1]))
            return
        ratios = tuple(Q(x,y) for x,y in zip(values,sums))
        gap = sum(ratios)-lam
        if gap <= 0:
            rejected += 1
            return
        budget = sum(ratios[side] for side,_ in remaining)
        limit = int(budget/gap)
        for p in range(last+1,limit+1):
            tries += 1
            if not core%p or not prime(p):
                continue
            for role in dict.fromkeys(remaining):
                s,a = role
                next_remaining = list(remaining)
                next_remaining.remove(role)
                v,t = list(values),list(sums)
                v[s] *= p**a
                t[s] *= (p**(a+1)-1)//(p-1)
                visit(p,tuple(next_remaining),v,t)
    visit(1,slots,(1,1),(1,1))
    return sorted(answers),(visited,tries,rejected)


def divisor_sieve(limit):
    values = [0]*(limit+1)
    for d in range(1,limit//2+1):
        for n in range(2*d,limit+1,d):
            values[n] += d
    return values


def factor_sieve(limit):
    representative = [0]*(limit+1)
    for p in range(2,limit+1):
        if not representative[p]:
            for n in range(p,limit+1,p):
                if not representative[n]:
                    representative[n] = p
    sigma,geometric,power,remaining = ([1]*(limit+1) for _ in range(4))
    for n in range(2,limit+1):
        p = representative[n]
        q = n//p
        if q > 1 and representative[q] == p:
            power[n] = p*power[q]
            geometric[n] = geometric[q]+power[n]
            remaining[n] = remaining[q]
        else:
            power[n],geometric[n],remaining[n] = p,p+1,q
        sigma[n] = geometric[n]*sigma[remaining[n]]
    return [0]+[sigma[n]-n for n in range(1,limit+1)]


def classify(domain, transitions):
    """Label each bounded state by cycle (canonical), terminal, or escape and steps."""
    labels = {}
    for start in sorted(domain):
        path,index = [],{}
        n = start
        while n in domain and n not in index and n not in labels:
            index[n] = len(path)
            path.append(n)
            n = transitions[n]
        if n in index:
            cycle = path[index[n]:]
            anchor = cycle.index(min(cycle))
            key = tuple(cycle[anchor:]+cycle[:anchor])
            for a in cycle:
                labels[a] = ("cycle",key,0)
            path = path[:index[n]]
            kind,endpoint,steps = "cycle",key,0
        elif n in labels:
            kind,endpoint,steps = labels[n]
        else:
            kind,endpoint,steps = ("terminal" if n == 0 else "escape"),n,0
        for a in reversed(path):
            steps += 1
            labels[a] = kind,endpoint,steps
    return labels
