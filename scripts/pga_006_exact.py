"""Exact Weierstrass formal jets and public finite-field arithmetic."""
from fractions import Fraction as Q
from itertools import product


MODELS = {
    "CM(-4)": (0, 0, 0, -1, 0),
    "CM(-3)": (0, 0, 0, 0, 1),
    "non-CM 1": (0, 0, 0, 1, 1),
    "non-CM 2": (0, 0, 0, -1, 1),
    "11a1": (0, -1, 1, -10, -20),
    "char2 supersingular lift": (0, 0, 1, 0, 0),
    "CM(-7)": (0, 0, 0, -35, -98),
}
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 31)


def invariants(model):
    a, b, c, d, e = model
    b2, b4, b6 = a*a + 4*b, a*c + 2*d, c*c + 4*e
    b8 = a*a*e + 4*b*e - a*c*d + b*c*c - d*d
    return b2*b2 - 24*b4, -b2*b2*b8 - 8*b4**3 - 27*b6*b6 + 9*b2*b4*b6


def mul(a, b, n, modulus=None):
    out = [0] * (n+1)
    for i, x in enumerate(a[:n+1]):
        if x:
            for j, y in enumerate(b[:n+1-i]):
                if y:
                    out[i+j] += x*y
    return [x % modulus for x in out] if modulus else out


def compose(a, b, n, modulus=None):
    assert not b[0]
    out = [0] * (n+1)
    for x in reversed(a[:n+1]):
        out = mul(out, b, n, modulus)
        out[0] = x
    return out


def inverse(a, n):
    assert a[:2] == [0, 1]
    b = [Q(0), Q(1)] + [Q(0)] * (n-1)
    # Keep b^j through degree k-1, then update degree k in increasing j.
    powers = [[Q(0)]*(n+1) for _ in range(n+1)]
    powers[0][0] = powers[1][1] = Q(1)
    for k in range(2, n+1):
        for j in range(2, k+1):
            powers[j][k] = sum(b[i]*powers[j-1][k-i] for i in range(1,k-j+2))
        b[k] = -sum(a[j]*powers[j][k] for j in range(2,k+1))
        powers[1][k] = b[k]
    return b


def logarithm(model, n):
    a, b, c, d, e = model
    # w=t^3+a*t*w+b*t^2*w+c*w^2+d*t*w^2+e*w^3
    w = [0]*(n+4)
    for k in range(3, n+4):
        coeff = lambda i: w[i] if i >= 0 else 0
        square = lambda m: sum(w[j]*w[m-j] for j in range(3,m-2))
        w[k] = (int(k == 3) + a*coeff(k-1) + b*coeff(k-2)
                + c*square(k) + d*square(k-1)
                + e*sum(w[j]*square(k-j) for j in range(3,k-5)))
    u = w[3:3+n]
    # omega=(2u+t*u')/(u*(2-a*t-c*w)); divide over Q even at p=2.
    den_factor = [2]+[-a if i == 1 else -c*w[i] for i in range(1,n)]
    den = mul(u, den_factor, n-1)
    omega = []
    for i in range(n):
        omega.append(Q((i+2)*u[i]-sum(den[j]*omega[i-j] for j in range(1,i+1)),2))
    assert all(x.denominator == 1 for x in omega)
    return [Q(0)] + [x/(i+1) for i,x in enumerate(omega)]


def scalar_jet(log, exp, scalar):
    return compose(exp, [scalar*x for x in log], len(log)-1)


def formal_addition(log, exp, n):
    powers = [[1]+[0]*n]
    for _ in range(n):
        powers.append(mul(powers[-1], log, n))
    from math import comb
    return {(i,j): sum(exp[r+s]*comb(r+s,r)*powers[r][i]*powers[s][j]
                       for r in range(i+1) for s in range(j+1))
            for i in range(n+1) for j in range(n+1-i)}


def vp(x, p):
    if not x:
        return float("inf")
    x = Q(x)
    def exponent(n):
        count = 0
        while n % p == 0:
            n //= p
            count += 1
        return count
    return exponent(x.numerator)-exponent(x.denominator)


def modular(a, modulus):
    return [x.numerator * pow(x.denominator, -1, modulus) % modulus for x in map(Q,a)]


class Curve:
    def __init__(self, model, p, quadratic=False):
        self.model = model
        self.p = p
        self.quadratic = quadratic
        assert not quadratic or p % 4 == 3

    def reduce(self, a):
        return (a[0]%self.p,a[1]%self.p) if isinstance(a,tuple) else (a%self.p,0)

    def add(self,a,b):
        return self.reduce((a[0]+b[0],a[1]+b[1]))

    def negative(self,a):
        return self.reduce((-a[0],-a[1]))

    def mul(self,a,b):
        return self.reduce((a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]))

    def divide(self,a,b):
        inv = pow((b[0]**2+b[1]**2)%self.p,-1,self.p)
        return self.mul(a,self.reduce((b[0]*inv,-b[1]*inv)))

    def plus(self,P,Q):
        if P is None or Q is None:
            return Q if P is None else P
        # Unified generalized Weierstrass chord and tangent formulas.
        a,b,c,d,_ = map(self.reduce,self.model)
        x,y = P
        z,w = Q
        sub = lambda r,s: self.add(r,self.negative(s))
        if x == z:
            if w == self.negative(self.add(y,self.add(self.mul(a,x),c))):
                return None
            assert y == w
            numerator = sub(self.add(self.mul(self.reduce(3),self.mul(x,x)),
                                     self.add(self.mul(self.mul(self.reduce(2),b),x),d)),
                            self.mul(a,y))
            denominator = self.add(self.mul(self.reduce(2),y),self.add(self.mul(a,x),c))
        else:
            numerator,denominator = sub(w,y),sub(z,x)
        slope = self.divide(numerator,denominator)
        intercept = sub(y,self.mul(slope,x))
        x3 = sub(self.add(self.mul(slope,slope),self.mul(a,slope)),self.add(b,self.add(x,z)))
        y3 = self.negative(self.add(self.mul(self.add(slope,a),x3),self.add(intercept,c)))
        return x3,y3

    def scalar(self,n,P):
        if n < 0:
            P = self.scalar(-n,P)
            if P is None:
                return None
            x,y = P
            a,_,c,_,_ = map(self.reduce,self.model)
            return x,self.negative(self.add(y,self.add(self.mul(a,x),c)))
        result = None
        for digit in bin(n)[2:]:
            result = self.plus(result,result)
            if digit == "1":
                result = self.plus(result,P)
        return result

    def points(self):
        a,b,c,d,e = map(self.reduce,self.model)
        elements = list(product(range(self.p),range(self.p if self.quadratic else 1)))
        yield None
        for x,y in product(elements,repeat=2):
            left = self.add(self.mul(y,y),self.mul(self.add(self.mul(a,x),c),y))
            right = self.add(self.mul(self.add(self.mul(self.add(x,b),x),d),x),e)
            if left == right:
                yield x,y

    @staticmethod
    def frobenius(P):
        return None if P is None else tuple((x,-y) for x,y in P)

    def pi(self,P):
        value = self.frobenius(P)
        return None if value is None else tuple(map(self.reduce,value))


def torsion_hensel(f):
    """Lift [3](alpha*U)/(3*alpha) in Z_3[alpha], alpha^8=3."""
    precision = 15
    rational_modulus = 3**2  # 3^2=alpha^16 vanishes at the requested precision.
    def coeff(a,exponent):
        blocks,residue = divmod(exponent,8)
        assert blocks >= 0
        return [a*3**blocks if j == residue else 0 for j in range(8)]

    def residue(a,b):
        c = mul(a,b,14)
        for j in range(8,15):
            c[j-8] += 3*c[j]
        return [x % rational_modulus for x in c[:8]]

    def local_order(a):
        return min((8*vp(x,3)+j for j,x in enumerate(a)),default=float("inf"))

    polynomial = [[0]*8]
    for n,a in enumerate(f[1:],1):
        if n < 9:
            assert a % 3 == 0
            polynomial.append(coeff(int(a//3),n-1))
        else:
            polynomial.append(coeff(int(a),n-9))

    def eval_poly(unit):
        out = [0]*8
        for a in reversed(polynomial):
            out = [(x+y)%rational_modulus for x,y in zip(residue(out,unit),a)]
        return out

    root = coeff(1,0)
    assert local_order(eval_poly(root)) >= 1
    for h in range(1,precision):
        digit = coeff(1,h)
        lifts = [[(x+b*y)%rational_modulus for x,y in zip(root,digit)] for b in range(3)]
        winners = [candidate for candidate in lifts if local_order(eval_poly(candidate)) >= h+1]
        assert len(winners) == 1
        root = winners[0]
    for h in range(1, precision):
        perturbed = [(x+y)%rational_modulus for x,y in zip(root,coeff(1,h))]
        assert local_order(eval_poly(perturbed)) == h
    return root


def main():
    cap = 49
    print("PGA-006 exact; all model/prime pairs; degree 9 bivariate, degree 49 univariate")
    for name,model in MODELS.items():
        c4,delta = invariants(model)
        j = Q(c4**3,delta)
        if name.startswith("non-CM"):
            assert j.denominator > 1  # rational CM j would be integral
        log = logarithm(model,cap)
        exp = inverse(log,cap)
        assert compose(log,exp,cap) == [0,1]+[0]*(cap-1)
        terms = formal_addition(log,exp,9)
        assert all(x.denominator == 1 for x in terms.values())
        assert terms[1,0] == terms[0,1] == 1 and terms[1,1] == -model[0]
        print(name, "j",j,"discriminant",delta,
              "log[2..6]",[str(x) for x in log[2:7]],
              "F terms",sum(bool(x) for x in terms.values()))
        inverse_jet = scalar_jet(log[:10],exp[:10],-1)
        assert all(x.denominator == 1 for x in inverse_jet)
        for n in (-2,0,2,5):
            check = scalar_jet(log[:10],exp[:10],n)
            assert scalar_jet(log[:10],exp[:10],-n) == compose(inverse_jet,check,9)
        for p in PRIMES:
            if delta % p == 0:
                print(" p",p,"bad model")
                continue
            curve = Curve(model,p)
            points = list(curve.points())
            trace = p+1-len(points)
            for P in points:
                assert curve.scalar(len(points),P) is None
                assert curve.plus(curve.scalar(3,P),curve.scalar(5,P)) == curve.scalar(8,P)
            height = 1 if trace % p else 2
            d = p**height
            f = scalar_jet(log,exp,p)
            assert all(x.denominator == 1 for x in f)
            unit = f[d] % p if d <= cap else None
            assert all(f[i] % p == 0 for i in range(1,min(d,cap+1)))
            assert unit is None or unit
            g = [0,1]+[0]*(cap-1)
            modulus = p**4
            for k in range(1,4):
                g = compose(g,modular(f,modulus),cap,modulus)
                for n in range(1,cap+1):
                    power, i = 1,0
                    while power*d <= n:
                        power *= d
                        i += 1
                    assert g[n] % p**max(0,k-i) == 0
                    if power == n and i <= k:
                        residue = pow(int(unit),sum(d**r for r in range(i)),p) if i else 1
                        assert (g[n]//p**(k-i))%p == residue
            print(" p",p,"#E",len(points),"trace",trace,"height",height,"unit",unit)
            if p % 4 == 3 and p <= 11:
                extension = Curve(model,p,True)
                for P in extension.points():
                    pi = extension.pi(P)
                    dual = lambda Q: extension.plus(extension.scalar(trace,Q),
                                                   extension.scalar(-1,extension.pi(Q)))
                    assert dual(pi) == extension.scalar(p,P)
                    assert extension.pi(dual(P)) == extension.scalar(p,P)
    curve = Curve(MODELS["CM(-4)"],3,True)
    cm_i = lambda P: None if P is None else (curve.negative(P[0]), curve.mul((0,1),P[1]))
    witness = None
    for P in curve.points():
        assert cm_i(cm_i(P)) == curve.scalar(-1,P)
        assert curve.pi(cm_i(P)) == curve.scalar(-1,cm_i(curve.pi(P)))
        if curve.pi(cm_i(P)) != cm_i(curve.pi(P)):
            witness = P
    assert witness is not None
    print("Noncommuting CM/Frobenius witness over F9:",witness)
    log = logarithm(MODELS["CM(-4)"],12)
    f = scalar_jet(log,inverse(log,12),3)
    h = [0,1,1]+[0]*10
    transformed = compose(h,compose(f,inverse(h,12),12),12)
    assert f[2] == 0 and transformed[2] == 6 and f[9]%3 == transformed[9]%3 == 2
    print("Strict chart coefficient at degree 2:",f[2],transformed[2])
    outer = inverse(h,12)
    restored = compose(outer,compose(transformed,h,12),12)
    contributions = [transformed[1]*h[2],transformed[2],outer[2]*transformed[1]**2]
    assert restored == f and contributions == [3,6,-9]
    assert [vp(x,3) for x in contributions] == [1,1,2] and sum(contributions) == 0
    print("Actual elliptic coordinate composition, degree-two contributions:", [int(x) for x in contributions])
    print("Twist over F9: for y^2=x^3+i*x+1, relative Frobenius sends i to -i.")
    twisted, twist = Curve((0,0,0,(0,1),1),3,True), Curve((0,0,0,(0,-1),1),3,True)
    assert {twisted.pi(P) for P in twisted.points()} == set(twist.points())
    assert set(twisted.points()) != set(twist.points())
    print("At precision 3^4, 0 and 3^4 coincide; exact valuations are infinity and 4.")
    log = logarithm(MODELS["CM(-4)"],25)
    print("Elliptic torsion Hensel lift modulo alpha^15, alpha^8=3:",
          torsion_hensel(scalar_jet(log,inverse(log,25),3)))
    r = Curve(MODELS["CM(-3)"],7)
    rho = lambda P: None if P is None else (r.mul((2,0),P[0]),P[1])
    for P in r.points():
        assert rho(rho(rho(P))) == P
        assert r.plus(r.plus(P,rho(P)),rho(rho(P))) is None
    print("Verified CM order-three endomorphism and its quadratic relation over F7.")


if __name__ == "__main__":
    main()
