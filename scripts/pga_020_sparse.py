"""Exact radix-section queries on selected CM endomorphism germs."""

from dataclasses import dataclass


ZERO, ONE = (0, 0), (1, 0)


class Field:
    """F_p[alpha] with alpha² = shift*alpha - 1 in the inert CM models."""

    def __init__(self, p, cubic):
        if p <= 2 or (cubic and (p <= 3 or p % 3 != 2)) or (not cubic and p % 4 != 3):
            raise ValueError("expected an odd inert characteristic, excluding bad reduction")
        self.p = p
        self.shift = -int(cubic)

    def scalar(self, n):
        return n % self.p, 0

    def add(self, a, b):
        return (a[0]+b[0]) % self.p, (a[1]+b[1]) % self.p

    def neg(self, a):
        return -a[0] % self.p, -a[1] % self.p

    def mul(self, a, b):
        u, v = a
        x, y = b
        return (u*x-v*y) % self.p, (u*y+v*x+self.shift*v*y) % self.p

    def frob(self, a):
        return (a[0]+self.shift*a[1]) % self.p, -a[1] % self.p

    def inv(self, a):
        conjugate = self.frob(a)
        scalar = pow(self.mul(a, conjugate)[0], -1, self.p)
        return self.mul(conjugate, (scalar, 0))


def trim(poly):
    end = len(poly)
    while end and poly[end-1] == ZERO:
        end -= 1
    return tuple(poly[:end])


def get(poly, i):
    return poly[i] if 0 <= i < len(poly) else ZERO


def poly_add(field, a, b):
    return trim([field.add(get(a, i), get(b, i)) for i in range(max(len(a), len(b)))])


def poly_scale(field, a, k):
    return trim([field.mul(v, k) for v in a])


def poly_mul(field, a, b, precision=None):
    if not a or not b:
        return ()
    size = len(a)+len(b)-1
    if precision is not None:
        size = min(size, precision)
    out = [ZERO]*size
    for i, x in enumerate(a[:size]):
        if x != ZERO:
            for j, y in enumerate(b[:size-i]):
                if y != ZERO:
                    out[i+j] = field.add(out[i+j], field.mul(x, y))
    return trim(out)


def poly_power(field, a, power, precision=None):
    value = (ONE,)
    while power:
        if power & 1:
            value = poly_mul(field, value, a, precision)
        power >>= 1
        if power:
            a = poly_mul(field, a, a, precision)
    return value


def poly_divrem(field, a, b):
    if not b:
        raise ZeroDivisionError("zero polynomial")
    a = list(a)
    out = [ZERO]*max(0, len(a)-len(b)+1)
    leading_inverse = field.inv(b[-1])
    for i in range(len(out)-1, -1, -1):
        factor = field.mul(a[i+len(b)-1], leading_inverse)
        out[i] = factor
        if factor != ZERO:
            for j, x in enumerate(b):
                a[i+j] = field.add(a[i+j], field.neg(field.mul(factor, x)))
    return trim(out), trim(a)


@dataclass(frozen=True)
class Rational:
    field: Field
    num: tuple
    den: tuple = (ONE,)

    @classmethod
    def make(cls, field, num, den):
        if not den:
            raise ZeroDivisionError("zero rational denominator")
        if not num:
            return cls(field, ())
        a, b = num, den
        while b:
            a, b = b, poly_divrem(field, a, b)[1]
        num, rem = poly_divrem(field, num, a)
        den, other = poly_divrem(field, den, a)
        assert not rem and not other
        scale = field.inv(den[-1])
        return cls(field, poly_scale(field, num, scale), poly_scale(field, den, scale))

    def __add__(self, other):
        f = self.field
        return Rational.make(f, poly_add(f, poly_mul(f, self.num, other.den),
                                         poly_mul(f, other.num, self.den)),
                             poly_mul(f, self.den, other.den))

    def __neg__(self):
        return Rational(self.field, poly_scale(self.field, self.num, self.field.scalar(-1)), self.den)

    def __sub__(self, other):
        return self+(-other)

    def __mul__(self, other):
        f = self.field
        return Rational.make(f, poly_mul(f, self.num, other.num), poly_mul(f, self.den, other.den))

    def __truediv__(self, other):
        return self*Rational(other.field, other.den, other.num)

    def compose(self, other):
        f = self.field
        num, den = Rational(f, ()), Rational(f, ())
        for a in reversed(self.num):
            num = num*other+Rational(f, trim((a,)))
        for a in reversed(self.den):
            den = den*other+Rational(f, trim((a,)))
        return num/den

    def at_infinity(self):
        if not self.num:
            return self
        shift = len(self.den)-len(self.num)
        if shift < 0:
            raise ValueError("parameter ratio is not regular at infinity")
        return Rational(self.field, (ZERO,)*shift+self.num[::-1], self.den[::-1])


class CM:
    """Generic point maps (f(x), y*g(x)); None is the zero endomorphism."""

    def __init__(self, p, cubic):
        self.field = Field(p, cubic)
        self.x = Rational(self.field, (ZERO, ONE))
        self.a, self.b = (-1, 0) if not cubic else (0, 1)
        f = self.field
        self.cubic = Rational(f, (f.scalar(self.b), f.scalar(self.a), ZERO, ONE))
        self.P = (ONE,ZERO,f.scalar(self.a),f.scalar(self.b))
        self.P = trim(self.P)
        alpha = (0, 1)
        self.identity = (self.x, self.constant(1))
        self.rotation = (
            Rational(f, (ZERO, alpha)), self.constant(1)
        ) if cubic else (-self.x, Rational(f, (alpha,)))

    def constant(self, a):
        return Rational(self.field, trim((self.field.scalar(a),)))

    def frobenius(self):
        p, f = self.field.p, self.field
        return Rational(f, (ZERO,)*p+(ONE,)), Rational(f, poly_power(f, self.cubic.num, (p-1)//2))

    def plus(self, a, b):
        if a is None or b is None:
            return b if a is None else a
        u, v = a
        x, y = b
        if u == x:
            if v == -y:
                return None
            if v != y:
                raise ValueError("inconsistent maps of the generic curve point")
            slope = (self.constant(3)*u*u+self.constant(self.a))/(self.constant(2)*v*self.cubic)
        else:
            slope = (v-y)/(u-x)
        z = self.cubic*slope*slope-u-x
        return z, slope*(u-z)-v

    def integer(self, n, a):
        if a is None:
            return None
        if n < 0:
            a = a[0], -a[1]
            n = -n
        result = None
        while n:
            if n & 1:
                result = self.plus(result, a)
            n >>= 1
            if n:
                a = self.plus(a, a)
        return result

    def compose(self, a, b):
        if a is None or b is None:
            return None
        return a[0].compose(b[0]), b[1]*a[1].compose(b[0])

    def from_coordinates(self, coordinates):
        """Coordinates in the generated order 1, alpha, pi, alpha*pi."""
        if len(coordinates) != 4:
            raise ValueError("expected four generated-order coordinates")
        result = None
        pi = self.frobenius() if any(coordinates[2:]) else None
        bases = (self.identity, self.rotation, pi, self.compose(self.rotation, pi))
        for coordinate, basis in zip(coordinates, bases, strict=True):
            result = self.plus(result, self.integer(coordinate, basis))
        return result

    def ratio(self, a):
        if a is None:
            return self.constant(0)
        return (a[0]/(self.x*a[1])).at_infinity()


class Sections:
    """Shared fixed-digit path through bounded-degree rational sections."""

    def __init__(self, ratio, P):
        self.field = f = ratio.field
        p = f.p
        self.digit = (p-1)//2
        delta = tuple(f.mul(f.scalar(1-i), a) for i, a in enumerate(P))
        h = Rational.make(f, poly_mul(f, ratio.num, trim(delta)), poly_mul(f, ratio.den, P))
        self.start = h.num
        conjugate = trim(tuple(f.frob(c) for c in h.den))
        self.denominators = (h.den, conjugate)
        power = poly_power(f, P, self.digit)
        self.multipliers = tuple(
            poly_mul(f, power, poly_power(f, b, p-1)) for b in self.denominators
        )

    def step(self, numerator, phase):
        f = self.field
        # Form only the selected radix section; no full product is needed.
        a, b = numerator, self.multipliers[phase]
        size = max(0, (len(a)+len(b)-2-self.digit)//f.p + 1) if a else 0
        answer = []
        for j in range(size):
            k = self.digit+j*f.p
            value = ZERO
            for i in range(max(0, k-len(b)+1), min(len(a), k+1)):
                value = f.add(value, f.mul(a[i], b[k-i]))
            answer.append(value)
        return trim(answer)

    def trajectory(self, count, *, right_frobenius=0, left_frobenius=0):
        if min(count, right_frobenius, left_frobenius) < 0:
            raise ValueError("negative precision or Frobenius exponent")
        offset = min(count, right_frobenius+left_frobenius)
        out = [ZERO]*offset
        a = self.start
        inv = tuple(self.field.inv(b[0]) for b in self.denominators)
        for i in range(count-offset):
            phase = i % 2
            coefficient = self.field.mul(get(a, 0), inv[phase])
            out.append(self.field.frob(coefficient) if left_frobenius % 2 else coefficient)
            if i+1 < count-offset:
                a = self.step(a, phase)
        return out

    def general_coefficient(self, n, P):
        """Classical individual-index sections for the same implicit series."""
        f = self.field
        a = self.start
        phase = 0
        denominator_powers = tuple(poly_power(f, b, f.p-1) for b in self.denominators)
        while n:
            n, digit = divmod(n, f.p)
            multiplier = poly_mul(f, poly_power(f, P, digit), denominator_powers[phase])
            a = trim(poly_mul(f, a, multiplier)[digit::f.p])
            phase ^= 1
        return f.mul(get(a, 0), f.inv(self.denominators[phase][0]))


def rational_chart_ratio(ratio, P, chart_num, chart_den):
    """Return the residue-filtered ratio for W = T*chart_num(T)/chart_den(T)."""
    f = ratio.field
    if not chart_num or not chart_den or chart_num[0] == ZERO or chart_num[0] != chart_den[0]:
        raise ValueError("expected a strict rational coordinate")
    u = Rational(f, (ZERO, ONE), P)
    zero, one = Rational(f, ()), Rational(f, (ONE,))

    def add(a, b):
        return a[0]+b[0], a[1]+b[1]

    def minus(a):
        return -a[0], -a[1]

    def multiply(a, b):
        return a[0]*b[0]+u*a[1]*b[1], a[0]*b[1]+a[1]*b[0]

    def divide(a, b):
        norm = b[0]*b[0]-u*b[1]*b[1]
        return multiply(a, (b[0]/norm, -b[1]/norm))

    def evaluate(poly, t):
        out = zero, zero
        for a in reversed(poly):
            out = add(multiply(out, t), (Rational(f, trim((a,))), zero))
        return out

    def derivative(poly):
        return tuple(f.mul(f.scalar(i), a) for i, a in enumerate(poly) if i)

    t, at = (zero, one), (zero, ratio)
    transformed = multiply(at, divide(evaluate(chart_num, at), evaluate(chart_den, at)))
    slope = add(divide(evaluate(derivative(chart_num), t), evaluate(chart_num, t)),
                minus(divide(evaluate(derivative(chart_den), t), evaluate(chart_den, t))))
    return multiply(transformed, add((one, zero), multiply(t, slope)))[1]
