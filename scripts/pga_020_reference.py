"""Dense reference for the implicit parameter equation, independent of sectioning."""

from pga_020_sparse import ONE, ZERO


def dense_implicit_ratio(ratio, a4, a6, precision):
    field = ratio.field
    z = [ZERO]*precision
    z_squared = [ZERO]*precision
    for n in range(1, precision):
        i = n-1
        z_squared[i] = sum_products(field, ((z[j], z[i-j]) for j in range(1, i)))
        cube = sum_products(field, ((z_squared[j], z[i-j]) for j in range(2, i)))
        coefficient = field.add(field.mul(field.scalar(a4), z_squared[i]),
                                field.mul(field.scalar(a6), cube))
        z[n] = field.add(coefficient, ONE if n == 1 else ZERO)

    def evaluate(poly):
        out = [ZERO]*precision
        nonzero = [(j, value) for j, value in enumerate(z) if value != ZERO]
        for constant in reversed(poly):
            following = [ZERO]*precision
            following[0] = constant
            for i, x in enumerate(out):
                if x == ZERO:
                    continue
                for j, y in nonzero:
                    if i+j >= precision:
                        break
                    following[i+j] = field.add(following[i+j], field.mul(x, y))
            out = following
        return out

    numerator, denominator = evaluate(ratio.num), evaluate(ratio.den)
    out = [ZERO]*precision
    reciprocal = field.inv(denominator[0])
    nonzero = [(j, value) for j, value in enumerate(denominator) if j and value != ZERO]
    for n in range(precision):
        correction = sum_products(field, ((y, out[n-j]) for j, y in nonzero if j <= n))
        out[n] = field.mul(reciprocal, field.add(numerator[n], field.neg(correction)))
    return out


def sum_products(field, terms):
    out = ZERO
    for a, b in terms:
        out = field.add(out, field.mul(a, b))
    return out
