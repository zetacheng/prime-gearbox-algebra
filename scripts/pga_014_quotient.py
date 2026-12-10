"""Exact coordinate arithmetic in O_D/P^r for pi^2=-p."""

from dataclasses import dataclass
from itertools import product

ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)
THETA = (0, 1, 0, 0)
PI = (0, 0, 1, 0)


def valuation(value, p, cap):
    depth = 0
    while depth < cap and value % p == 0:
        depth += 1
        value //= p
    return depth


@dataclass(frozen=True)
class LocalOrder:
    prime: int
    trace: int
    norm: int

    def quadratic_mul(self, a, b):
        x, y = a
        u, v = b
        return x*u - self.norm*y*v, x*v+y*u+self.trace*y*v

    def conjugate(self, a):
        return a[0] + self.trace*a[1], -a[1]

    def mul(self, x, y):
        a,b,c,d = x[:2],x[2:],y[:2],y[2:]
        ac = self.quadratic_mul(a,c)
        bsd = self.quadratic_mul(b,self.conjugate(d))
        ad = self.quadratic_mul(a,d)
        bsc = self.quadratic_mul(b,self.conjugate(c))
        return (ac[0]-self.prime*bsd[0], ac[1]-self.prime*bsd[1],
                ad[0]+bsc[0], ad[1]+bsc[1])

    def quotient(self, depth):
        return Quotient(self,depth)


@dataclass(frozen=True)
class Quotient:
    order: LocalOrder
    depth: int

    def __post_init__(self):
        if self.depth < 1:
            raise ValueError("positive depth required")

    @property
    def p(self):
        return self.order.prime

    @property
    def moduli(self):
        return (self.p**((self.depth+1)//2),)*2 + (self.p**(self.depth//2),)*2

    def reduce(self, x):
        return tuple(v % m for v,m in zip(x,self.moduli,strict=True))

    def elements(self):
        return product(*(range(m) for m in self.moduli))

    def mul(self, x, y):
        return self.reduce(self.order.mul(x,y))

    def sub(self, x, y):
        return self.reduce(tuple(a-b for a,b in zip(x,y,strict=True)))

    def add(self, x, y):
        return self.reduce(tuple(a+b for a,b in zip(x,y,strict=True)))

    def power(self, x, n):
        if n < 0:
            raise ValueError("nonnegative exponent required")
        acc = ONE
        while n:
            if n & 1:
                acc = self.mul(acc,x)
            n //= 2
            if n:
                x = self.mul(x,x)
        return acc

    def comm(self, x, y):
        return self.sub(self.mul(x,y),self.mul(y,x))

    def order_at_most(self, x):
        """Truncated w: depth means zero in this quotient."""
        a,b,c,d = self.reduce(x)
        return min(self.depth,2*min(valuation(a,self.p,self.depth),
                                    valuation(b,self.p,self.depth)),
                   1+2*min(valuation(c,self.p,self.depth),
                           valuation(d,self.p,self.depth)))

    def unit(self, x):
        return self.order_at_most(x) == 0

    def inverse(self, x):
        if not self.unit(x):
            raise ValueError("requires a unit")
        a,b,c,d = x
        abar = self.order.conjugate((a,b))
        y = (*abar,-c,-d)
        n = self.order.mul(x,y)
        assert not any(n[1:])
        scale = pow(n[0],-1,self.moduli[0])
        return self.reduce(tuple(scale*v for v in y))

    def conjugation_key(self, x):
        """Additive class modulo the center, in this coordinate chart."""
        _,a,b,c = self.reduce(x)
        return a % self.moduli[2],b,c

    def two_step_key(self, x):
        """Largest classification kernel under arbitrary left/right actions."""
        return tuple(v % self.moduli[2] for v in self.reduce(x))


def local_order(p):
    """Select an irreducible polynomial over a supplied prime field."""
    if p == 2:
        return LocalOrder(2,-1,1)
    nonsquare = next(d for d in range(2,p) if pow(d,(p-1)//2,p)==p-1)
    return LocalOrder(p,0,-nonsquare)


def stable_partition(states, observe, actions):
    def classify(signature):
        ids = {}
        return {x: ids.setdefault(signature(x),len(ids)) for x in states}

    blocks = classify(observe)
    rounds = 0
    while True:
        next_blocks = classify(lambda x: (blocks[x],*(blocks[f(x)] for f in actions)))
        if len(set(next_blocks.values())) == len(set(blocks.values())):
            return next_blocks,rounds
        blocks = next_blocks
        rounds += 1


def orbit(step, start):
    seen = {}
    while start not in seen:
        seen[start] = len(seen)
        start = step(start)
    return len(seen)-seen[start], seen[start]


def regular_matrix(q, x):
    """Columns for the exact mixed-modulus additive coordinate representation."""
    basis = ONE,THETA,PI,(0,0,0,1)
    return tuple(q.mul(x,e) for e in basis)


def matrix_apply(q, columns, y):
    return q.reduce(tuple(sum(v*c for v,c in zip(row,y,strict=True)) for row in zip(*columns)))


def ambient_matrix(q, x):
    """Square matrices over Z/p^ceil(r/2) on the ambient free module."""
    units = ONE,THETA,PI,(0,0,0,1)
    m = q.moduli[0]
    return tuple(tuple(v % m for v in q.order.mul(x,e)) for e in units)
