"""Fixed-precision dyadic digit automaton for fully grouped exponential products."""

from dataclasses import dataclass
from functools import lru_cache
from itertools import product
from math import factorial, prod

from pga_003_exact import factorial_unit, vp_factorial


@dataclass(frozen=True)
class Jet:
    order: int
    residue: int
    count: int


def join(a, b, h):
    """Jets remember the least term order even if the truncated sum is zero."""
    if a is None:
        return b
    if b is None:
        return a
    if a.order > b.order:
        a, b = b, a
    gap = b.order - a.order
    residue = a.residue + ((b.residue << gap) if gap < h else 0)
    return Jet(a.order, residue % (1 << h), a.count + (b.count if gap == 0 else 0))


def depth(jet, h):
    if jet is None:
        return "empty"
    if jet.residue == 0:
        return f"at least {h}"
    return (jet.residue & -jet.residue).bit_length() - 1


@lru_cache(maxsize=None)
def correction_patterns(p, h):
    """(D, B, denominator) for P1 gaps D<h at the inherited scale."""
    levels = []
    j = p
    while j - 1 < h:
        levels.append(j)
        j *= p

    def walk(i, D, B, denominator):
        if i == len(levels):
            yield D, B, denominator
            return
        r = levels[i]
        for t in range((h - 1 - D) // (r - 1) + 1):
            yield from walk(i + 1, D + (r - 1)*t, B + r*t, denominator*factorial(t))

    return tuple(walk(0, 0, 0, 1))


def normalized_profile(p, h, n, a_unit, pi_power_sign=-1):
    """H_n = n! f_n/a^n mod p^h, a=pi^(2-p)*unit, pi^(p-1)=sign*p."""
    P = p**h
    value = 0
    for D, B, den in correction_patterns(p, h):
        if n < B:
            continue
        # Every product of B successive integers is divisible by this denominator.
        v = 0
        unit_den = den
        while unit_den % p == 0:
            unit_den //= p
            v += 1
        M = P * p**v
        falling = 1
        for x in range(n-B+1, n+1):
            falling = falling*x % M
        assert falling % p**v == 0
        power = (p-2)*D // (p-1)
        a_factor = pow(pi_power_sign*p, power, P) * pow(a_unit, -D, P)
        value += (falling // p**v) * pow(unit_den, -1, P) * a_factor
    return value % P


def direct_terms(terms, group_ids, h):
    """Fused sparse dot product on requested terms; no dense output table."""
    count_groups = max(group_ids, default=-1) + 1
    modulus = 1 << h
    all_jets = None
    visited = 0
    @lru_cache(maxsize=None)
    def scalar(n):
        v = n - n.bit_count()
        return v, pow(factorial_unit(2, n, h), -1, modulus)
    @lru_cache(maxsize=None)
    def profile(n):
        return normalized_profile(2, h, n, 1)
    for q in terms:
        visited += 1
        totals = [0]*count_groups
        v, unit = 0, 1
        for x, group in zip(q, group_ids, strict=True):
            a, b = scalar(x)
            v -= a
            unit = unit*b % modulus
            totals[group] += x
        for x in totals:
            unit = unit*profile(x) % modulus
        all_jets = join(all_jets, Jet(v, unit, 1), h)
    return all_jets, visited


def modular_binomial_dot(n, cap, h):
    """Single-target exponential generating convolution using a binomial recurrence.

    Both layers are the dyadic uniform a=1 single-level series. At cap>=0
    the split i=0 is admissible and fixes the minimum -v_2(n!).
    """
    modulus = 1 << h
    unit, order = 1, 0
    residue = count = 0
    for i in range(cap+1):
        if order == 0:
            count += 1
        if order < h:
            residue += ((unit * normalized_profile(2,h,i,1) *
                         normalized_profile(2,h,n-i,1)) << order)
            residue %= modulus
        if i < cap:
            num, den = n-i, i+1
            a = (num & -num).bit_length()-1
            b = (den & -den).bit_length()-1
            order += a-b
            unit = unit * (num >> a) * pow(den >> b,-1,modulus) % modulus
    residue = residue*pow(factorial_unit(2,n,h),-1,modulus) % modulus
    return Jet(-(n-n.bit_count()),residue,count),cap+1


def digit_jet(rows, rhs, groups, bound, h, quotient=None):
    """Solve Bx=y over nonnegative integers, assuming all counts <= bound.

    Columns using group -1 are unweighted slack/state coordinates.
    The horizon may also admit counts larger than bound, so bound must be a
    proved bound on every solution, or caps must be encoded in Bx=y.
    A quotient callback must be induced by an equivariance of the entire state.
    """
    if h < 1:
        raise ValueError("positive precision required")
    weighted = [j for j, group in enumerate(groups) if group >= 0]
    n_groups = max(groups, default=-1)+1
    modulus = 1 << h
    denom_order = max((vp_factorial(2,t) for _, _, t in correction_patterns(2,h)), default=0)
    K = h + denom_order if h > 1 else 0
    history_width = 1 << (h-1)
    prefix = [1]
    for j in range(1, modulus):
        prefix.append(prefix[-1]*(j if j % 2 else 1) % modulus)
    inverse = [pow(x, -1, modulus) for x in prefix]
    block_inverse = inverse[-1]
    choices = []
    for d in product((0, 1), repeat=len(groups)):
        bd = tuple(sum(x*y for x, y in zip(r,d,strict=True)) for r in rows)
        by_group = tuple(sum(d[j] for j in weighted if groups[j] == g) for g in range(n_groups))
        ds = tuple(d[j] for j in weighted)
        choices.append((bd, ds, by_group, sum(ds)))
    zero = (0,)*len(rows)
    # key = carry, recent digit bits, truncated group totals.
    states = {(zero, (0,)*len(weighted), (0,)*n_groups): Jet(0, 1, 1)}
    attempts, peak = 0, 1
    steps = max(1, bound.bit_length(), *(n.bit_length() for n in rhs))
    if any(n < 0 for n in rhs):
        raise ValueError("nonnegative right hand sides expected")
    for j in range(steps):
        nxt = {}
        y = tuple(n >> j & 1 for n in rhs)
        bv = (1 << j)-1
        block_exp = (1 << (j-h+1))-1 if j >= h else 0
        bf = pow(block_inverse, block_exp, modulus)
        for (carry, history, totals), jet in states.items():
            for bd, ds, by_group, pop in choices:
                attempts += 1
                z = tuple(c+x-r for c,x,r in zip(carry,bd,y,strict=True))
                if any(x & 1 for x in z):
                    continue
                carry_new = tuple(x//2 for x in z)
                windows = tuple(a+b*history_width for a,b in zip(history,ds,strict=True))
                # Right-shifting the window keeps the recent h-1 bits.
                next_history = tuple(x >> 1 for x in windows)
                next_totals = tuple((a+(b<<j)) & ((1<<K)-1)
                                    for a,b in zip(totals,by_group,strict=True))
                unit = pow(bf,pop,modulus)
                if j >= h-1:
                    for x in windows:
                        unit = unit*inverse[x] % modulus
                key = (carry_new,next_history,next_totals)
                if quotient is not None:
                    key = quotient(key)
                value = Jet(jet.order-bv*pop, jet.residue*unit % modulus, jet.count)
                nxt[key] = join(nxt.get(key),value,h)
        states = nxt
        peak = max(peak,len(states))
    result = None
    for (carry,history,totals), jet in states.items():
        if carry != zero:
            continue
        unit = 1
        for history_value in history:
            for shift in range(h-1):
                # Early slots with no full window were not emitted.
                if steps + shift >= h-1:
                    unit = unit*inverse[history_value >> shift] % modulus
        for n in totals:
            unit = unit*normalized_profile(2,h,n,1) % modulus
        result = join(result,Jet(jet.order,jet.residue*unit % modulus,jet.count),h)
    return result, attempts, peak
