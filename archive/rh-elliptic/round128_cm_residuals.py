#!/usr/bin/env python3
"""Exact pinned CM(-7) chart and comparison recursions, with no M3 witness."""

from fractions import Fraction as F
from math import comb, factorial

from round125_gear_theta import vp


def val(x, p):
    return "inf" if not x else vp(abs(x.numerator), p) - vp(x.denominator, p)


def mul(x, y, cap):
    return [sum((x[j] * y[i-j] for j in range(i+1)), F(0)) for i in range(cap+1)]


def padded(x, cap):
    return x[:cap+1] + [F(0)] * max(0, cap+1-len(x))


def power_coeff(x, n, cap):
    x = padded(x, cap)
    y = padded([F(1)], cap)
    while n:
        if n % 2:
            y = mul(y, x, cap)
        n //= 2
        if n:
            x = mul(x, x, cap)
    return y[cap]


def coeff(x, n, k):
    return power_coeff(x, n, k)


def residual(p, a):
    """Series in X=z^(q−1), using Y(z)=z*y(X) and index i."""
    q = p*p
    n = lambda i: 1 + i*(q-1)
    y, e = [F(1)], []
    for i in range(1, len(a)):
        g = sum((a[j]*coeff(y, n(j), i-j) for j in range(2, i+1)), F(0))
        u = p**(n(i)-1)
        yi = (coeff(y, q, i-1) - g)/(1-u)
        y.append(yi)
        e.append(u*yi-g)
        assert e[-1] == yi-coeff(y, q, i-1)
    return y, e


A2 = F(63, 16)  # a^2 = (21/c^2)^2, c^4=112


def curve_coefficients(top):
    """r''=2+4ar+6r², with r=Σ a^(k−1)c_k z^(2k)."""
    c = [F(0), F(1)]
    for k in range(2, top+1):
        convolution = sum((c[j]*c[k-1-j] for j in range(1,k-1)), F(0))
        c.append((4*c[k-1]+6/A2*convolution)/((2*k)*(2*k-1)))
    return c


def cm_T(p, count):
    c = curve_coefficients(count*(p*p-1)//2+1)
    return [F(1)] + [k*A2**((k-1)//2)*c[k]
                      for k in (i*(p*p-1)//2+1 for i in range(1,count+1))]


def unit_rational_power(series, exponent, cap):
    """Binomial expansion on the positive-degree part."""
    zero = padded([F(0)] + series[1:], cap)
    term = padded([F(1)], cap)
    output = list(term)
    choose = F(1)
    for k in range(1, cap+1):
        term = mul(term, zero, cap)
        choose *= (exponent-(k-1))/k
        output = [a+choose*b for a,b in zip(output,term)]
    return output


def cm_T_lagrange(p, count):
    """Lagrange inversion from dz/du=(1+a*u²+u⁴)^(-1/2), r=u²."""
    cap = count*(p*p-1)//2
    # X=a*u², so the two equations only use a² in the coefficients.
    base = padded([F(1), F(1), 1/A2], cap)
    dz = unit_rational_power(base, F(-1,2), cap)
    z_over_u = [v/(2*j+1) for j,v in enumerate(dz)]
    v_over_u = unit_rational_power(base, F(1,2), cap)
    dv = [(2*j+1)*v for j,v in enumerate(v_over_u)]
    result = [F(1)]
    for i in range(1, count+1):
        j = i*(p*p-1)//2
        n = 2*j+1
        z_inverse_power = unit_rational_power(z_over_u[:j+1], F(-n), j)
        result.append(A2**(j//2)*mul(dv, z_inverse_power, j)[j]/n)
    return result


def multiplication(p, t):
    """Use T(pz)=g(T(z)); the z exponents are 1+i(q−1)."""
    m = p*p-1
    b = [F(p)]
    for i in range(1, len(t)):
        b.append((p**(1+i*m)-p)*t[i]
                 -sum((b[j]*coeff(t,1+j*m,i-j) for j in range(1,i)),F(0)))
    return b


def multiplication_lagrange(p, t):
    m = p*p-1
    result = [F(p)]
    for i in range(1, len(t)):
        n = 1+i*m
        derivative = [(1+j*m)*p**(1+j*m)*t[j] for j in range(i+1)]
        result.append(mul(derivative, unit_rational_power(t, F(-n), i), i)[i]/n)
    return result


def theta_remainders(p, b1, y, count):
    """Pinned one-curve exponent minus its lambda*Y^(p+1) model.

    All coefficients are divided by the common a^((p-3)/2), a p-unit
    for p>3 here and of exponent zero at p=3.
    """
    m = p*p-1
    base = p+1
    top = (base+count*m-2)//2
    c = curve_coefficients(top)
    xi = []
    for i in range(count+1):
        n = base+i*m
        projected_logarithm = A2**(i*m//4)*c[(n-2)//2]/(n*(n-1))
        xi.append(-p*projected_logarithm*(-p/b1)**i)
    lam = (1-p**(base-2))*xi[0]
    assert val(lam,p) == 0
    return [xi[i]-lam*coeff(y,base,i) for i in range(count+1)]


def scaled(p, b):
    return [F(0), F(-1)] + [b[i]*(-1/b[1])**i*p**(i-1)
                            for i in range(2,len(b))]


def independent_scaled_T(p, t, b1):
    return [coefficient*(-F(p)/b1)**i for i,coefficient in enumerate(t)]


def check_symbolic_table(p, a, y, e):
    q = p*p
    n2, n3, n4 = (1+j*(q-1) for j in (2,3,4))
    _, r, s, t, u, _ = y
    formula_c = (
        F(1), q*r, q*s+comb(q,2)*r*r,
        q*t+2*comb(q,2)*r*s+comb(q,3)*r**3,
        q*u+comb(q,2)*(2*r*t+s*s)+3*comb(q,3)*r*r*s+comb(q,4)*r**4,
    )
    formula_a = (
        F(0), a[2], a[3]+a[2]*n2*r,
        a[4]+a[3]*n3*r+a[2]*(n2*s+comb(n2,2)*r*r),
        a[5]+a[4]*n4*r+a[3]*(n3*s+comb(n3,2)*r*r)
        +a[2]*(n2*t+2*comb(n2,2)*r*s+comb(n2,3)*r**3),
    )
    for i, (c, b) in enumerate(zip(formula_c, formula_a), 1):
        weight = p**(i*(q-1))
        assert (1-weight)*e[i-1] == weight*c-b


def check_models(p):
    n = p*p
    for b2 in (0, 1, p, p**(2*n-1), p**(2*n-1)*F(1,1-p**(n-1))):
        b = [F(p), F(-1), F(b2), F(0), F(0), F(0)]
        a = scaled(p, b)
        y, e = residual(p,a)
        check_symbolic_table(p,a,y,e)
        assert val(e[0],p) == n-1
        assert (1-p**(2*n-2))*e[1] == p**(2*n-2)*n*y[1]-a[2]
        if b2 == 0:
            assert all(e[i-1] == p**(i*(n-1))*y[i] for i in range(1,6))
        if b2 == 1:
            assert val(e[1],p) == 1
        if b2 == p:
            assert val(e[1],p) == 2
    coordinate_b2 = p**(2*n-1)-p
    _, changed = residual(p,scaled(p,[F(p),F(-1),F(coordinate_b2)]))
    assert val(changed[1],p) == 2
    _, cancelled = residual(p,scaled(p,[F(p),F(-1),p**(2*n-1)*F(1,1-p**(n-1))]))
    assert cancelled[1] == 0
    for factor in (1, 7):
        total = sum((factor, 2*factor, 3*factor))
        multinomial = F(factorial(total), factorial(factor)*factorial(2*factor)*factorial(3*factor))
        def ds(x):
            return 0 if x == 0 else x % p + ds(x//p)
        assert val(multinomial, p) == (sum(ds(j*factor) for j in (1,2,3))-ds(total))//(p-1)


def main():
    for p in (3,5,13,17,19,23):
        check_models(p)
    # The discriminant of the short Weierstrass equation is a unit at these inert primes.
    for p in (3,5,13,17,19,23):
        if pow((-7)%p,(p-1)//2,p) != p-1:
            continue
        assert (-16*(4*(-35)**3+27*(-98)**2)) % p
        t = cm_T(p,5)
        if p == 3:
            assert t == cm_T_lagrange(p,5)
        b = multiplication(p,t)
        if p == 3:
            assert b == multiplication_lagrange(p,t)
        a = scaled(p,b)
        y,e = residual(p,a)
        assert y == independent_scaled_T(p,t,b[1])
        assert val(b[1],p) == 0
        assert all(val(i,p) == "inf" or val(i,p) >= 1 for i in b[2:])
        print(f"CM(-7), p={p}: v(b1..b5)={[val(x,p) for x in b[1:]]}, "
              f"v(y1..y5)={[val(x,p) for x in y[1:]]}, v(e1..e5)={[val(x,p) for x in e]}")
        theta_depths = [val(x,p) for x in theta_remainders(p,b[1],y,2)]
        assert theta_depths[0] == p-1
        assert min(theta_depths) >= 1
        print(f"  one-curve theta remainder at p+1+i(q−1), i=0..2: {theta_depths}")
    print("All exact comparisons passed. The d=230999 curve and M3 data were not evaluated.")


if __name__ == "__main__":
    main()
