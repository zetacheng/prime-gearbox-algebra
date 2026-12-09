"""Exact rational spectra with grouped last-layer terms, plus independent modular queries."""
from fractions import Fraction as Q
from math import comb, factorial
import json
from pga_006_exact import (MODELS, Curve, compose, invariants, inverse, logarithm,
                           modular, mul, scalar_jet, vp)
from pga_006_log_digit import classical_log_unit, log_unit


PRIMES = (2,3,5,7,11,13,17,19)


def unit(a,p):
    v = vp(a,p)
    a = Q(a)/(Q(p)**v)
    return a.numerator*pow(a.denominator,-1,p)%p


def contributions(f,g,n):
    """One term per outer degree and multiset of positive inner degrees."""
    support = [j for j in range(1,n+1) if g[j]]
    def visit(offset,left,size,den,power):
        if not left:
            if f[size]:
                yield f[size]*factorial(size) * power / den
            return
        for i in range(offset,len(support)):
            j = support[i]
            if j > left:
                break
            for q in range(1,left//j+1):
                yield from visit(i+1,left-j*q,size+q,den*factorial(q),power*g[j]**q)
    yield from visit(0,n,0,1,Q(1))


def iter_mod(f,k,p,h,n,stats=None):
    """Compute the same fixed-precision jet via binary composition."""
    m = p**h
    power = modular(f,m)
    out = [0,1]+[0]*(n-1)
    while k:
        if k%2:
            if stats is not None:
                stats[0] += 1
            out = compose(out,power,n,m)
        k //= 2
        if k:
            if stats is not None:
                stats[0] += 1
            power = compose(power,power,n,m)
    return out


def hull(coefficients,p):
    vertices = []
    for n,x in enumerate(coefficients):
        if not x:
            continue
        curr = (n,vp(x,p))
        while len(vertices)>1:
            a,b = vertices[-2:]
            if (b[1]-a[1])*(n-b[0]) < (curr[1]-b[1])*(b[0]-a[0]):
                break
            vertices.pop()
        vertices.append(curr)
    return vertices


def fixed_model():
    l = logarithm(MODELS["CM(-4)"],8)
    return compose(l,[0,1,1]+[0]*6,8)


def cubic_mod(p,k,h):
    m = p**h
    u = pow(p,k,m)
    return 2*u*u*(u-1)%m


def ramified_controls():
    """Q(pi), pi^2=5: sparse square-root coordinate and rational pair arithmetic."""
    n = 25
    def plus(x,y): return x[0]+y[0],x[1]+y[1]
    def times(x,y): return x[0]*y[0]+5*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
    def scale(x,s): return x[0]*s,x[1]*s
    zero,one = (Q(0),Q(0)),(Q(1),Q(0))
    def polys(a,b):
        out = [zero]*(n+1)
        for i,x in enumerate(a):
            if x != zero:
                for j,y in enumerate(b[:n+1-i]):
                    if y != zero:
                        out[i+j] = plus(out[i+j],times(x,y))
        return out
    def comp(a,b):
        out = [zero]*(n+1)
        for x in a[::-1]:
            out = polys(out,b)
            out[0] = x
        return out
    def w(a):
        # Distinct value classes ensure no internal tie.
        return min(vp(a[0],5),vp(a[1],5)+Q(1,2))
    series = [zero]*7
    series[4],series[6] = (Q(0),Q(1)),one
    power = [one]+[zero]*n
    log = [zero]*(n+1)
    for j in range(7):
        for i in range(n):
            log[i+1] = plus(log[i+1],scale(power[i],Q(comb(2*j,j)*(-1)**j,4**j*(i+1))))
        power = polys(power,series)
    exp = [zero,one]+[zero]*(n-1)
    for i in range(2,n+1):
        exp[i] = scale(comp(log,exp)[i],-1)
    f = comp(exp,[scale(x,5) for x in log])
    assert f[5] == (0,312) and w(f[25]) == 0
    assert all(w(c)>=Q(1,2) for c in f[2:25])
    second = comp(f,f)
    for x in (Q(1,100),Q(1,40),Q(1,25),Q(1,8),Q(1,4)):
        lf = lambda z: min(1+z,Q(1,2)+5*z,25*z)
        direct = min(w(c)+i*x for i,c in enumerate(second))
        # Truncation above 25 cannot matter where 26*x exceeds the known envelope.
        if 26*x > lf(lf(x)):
            assert direct == lf(lf(x))
    return {str(i):str(w(f[i])) if f[i]!=zero else None for i in range(1,n+1)}


def main():
    model_count,columns = 0,0
    cap = 20
    for name,model in MODELS.items():
        c4,delta = invariants(model)
        if name.startswith("non-CM"):
            assert Q(c4**3,delta).denominator > 1
        l = logarithm(model,cap)
        exp = inverse(l,cap)
        for p in PRIMES:
            if delta%p == 0:
                continue
            trace = p+1-len(list(Curve(model,p).points()))
            d = p if trace%p else p*p
            f = scalar_jet(l,exp,p)
            prev = [0,1]+[0]*(cap-1)
            mod_pow = iter_mod(f,2,p,5,cap)
            for k in (1,2):
                exact = scalar_jet(l,exp,p**k)
                assert exact == compose(prev,f,cap)
                if k == 2:
                    assert modular(exact,p**5) == mod_pow
                tests = {}
                for i in range(k+1):
                    if d**i <= cap:
                        order = k-i
                        assert vp(exact[d**i],p) == order
                        u = unit(f[d],p) if i else 1
                        assert unit(exact[d**i],p) == pow(u,sum(d**j for j in range(i)),p)
                        test = scalar_jet(l,exp,(-1 if p==2 else 2)*p**k)
                        assert vp(test[d**i],p) == order
                        assert unit(test[d**i],p) == unit(exact[d**i],p)*(-1 if p==2 else 2)%p
                        tests[d**i] = modular([exact[d**i]/p**order],p**2)[0]
                rows = []
                for n in range(1,cap+1):
                    q = exact[n]
                    i,j = 0,n
                    while j >= d:
                        i += 1
                        j //= d
                    assert vp(q,p) >= max(0,k-i)
                    if d <= n < 2*d:
                        assert modular([Q(q)/p**(k-1)],p)[0]==modular([f[n]],p)[0]
                    terms = list(contributions(prev,f,n))
                    assert sum(terms) == q
                    pred = min((vp(t,p) for t in terms),default=None)
                    best = [t for t in terms if vp(t,p)==pred]
                    depth = None if not q else vp(q,p)-pred
                    rows.append([n,str(q),vp(q,p) if q else None,unit(q,p) if q else None,
                                 pred,len(best),sum(unit(t,p) for t in best)%p,depth,
                                 "finite" if q else "cancelled" if terms else "empty"])
                    columns += 1
                prev = exact
                print(json.dumps({"kind":"spectrum","curve":name,"p":p,"trace":trace,"d":d,"k":k,
                                  "breakpoint_mod_p2":tests,"hull":hull(exact,p),"rows":rows}))
            model_count += 1
    # Compare degree-d normalized second digits in two strict parameters.
    l0 = logarithm(MODELS["CM(-4)"],8)
    exp0 = inverse(l0,8)
    phi = [0,1,0,0,0,1,0,0,0]
    inv_phi = inverse(phi,8)
    for k in (1,2,4):
        original = scalar_jet(l0,exp0,5**k)
        transformed = compose(phi,compose(original,inv_phi,8),8)
        diff = transformed[5]-original[5]
        assert diff==5**(5*k)-5**k
        assert modular([diff/5**(k-1)],25)==[20]
    print(json.dumps({"kind":"coordinate","breakpoint":"p=5, degree 5, normalized diff -5 mod 25"}))
    l = fixed_model()
    e = inverse(l,8)
    for p in (3,5,7,11,13,17,19):
        f = scalar_jet(l,e,p)
        for k in (2,3,4,10,20,40):
            prev = scalar_jet(l,e,p**(k-1))
            values = list(contributions(prev,f,3))
            q = scalar_jet(l,e,p**k)[3]
            assert sum(values)==q==2*p**(2*k)*(p**k-1)
            assert min(vp(x,p) for x in values)==k+1 and vp(q,p)==2*k
            assert iter_mod(f,k,p,2*k+1,3)[3]==cubic_mod(p,k,2*k+1)
    print(json.dumps({"kind":"fixed","case_count":42,"formula":"degree 3: V=2k, M=k+1, depth=k-1"}))
    for name in ("non-CM 1","non-CM 2","11a1","CM(-3)"):
        old_log = logarithm(MODELS[name],3)
        psi = compose(inverse(old_log,3),[0,1,1,0],3)
        new_log = compose(old_log,psi,3)
        assert new_log == [0,1,1,0]
        for p in (5,7,13):
            assert all(vp(x,p)>=0 for x in psi)
            exp = inverse(new_log,3)
            f = scalar_jet(new_log,exp,p)
            prev = scalar_jet(new_log,exp,p**3)
            assert min(vp(t,p) for t in contributions(prev,f,3))==5
            assert vp(compose(prev,f,3)[3],p)==8
    print(json.dumps({"kind":"chart_generalization","tests":12}))

    print(json.dumps({"kind":"ramified","v_p_pi":"1/2","profile":ramified_controls()}))
    for p in (5,7,11,13,17,19):
        for j in range(1,35):
            # Same central binomial unit with a changed linear denominator at j=0.
            v,u = log_unit(j,p,3)
            assert (v,u)==classical_log_unit(j,p,3)
            four,six = 4*j+1,6*j+1
            exact = Q(comb(2*j,j)*(-1)**j,4**j*six)
            adjust = Q(four,six)*(-1)**j
            assert vp(exact,p)==v+vp(adjust,p)
            assert unit(exact,p)==u*unit(adjust,p)%p
    print(json.dumps({"kind":"log_queries","count":204,"models":model_count,"coefficient_rows":columns}))


if __name__ == "__main__":
    main()
