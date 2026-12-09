"""Independent exact fixtures for ordered noncommutative arithmetic."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
import json
from random import Random
from pga_006_exact import Curve, invariants, vp
from pga_010_ordered import (I,J,ONE,add,commutator,conjugate,inverse,mul,norm,
                             normal_runs,power,resource_counts,runs,scale,
                             trace_normal,word_product,word_signature)


class Extension(Curve):
    """F_p[s]/(s²-d), with d selected as the least positive nonsquare."""
    def __init__(self,model,p):
        super().__init__(model,p)
        self.quadratic = True
        self.d = next(d for d in range(2,p) if pow(d,(p-1)//2,p)==p-1)

    def mul(self,a,b):
        return self.reduce((a[0]*b[0]+self.d*a[1]*b[1],a[0]*b[1]+a[1]*b[0]))

    def divide(self,a,b):
        inv = pow((b[0]**2-self.d*b[1]**2)%self.p,-1,self.p)
        return self.mul(a,self.reduce((b[0]*inv,-b[1]*inv)))


def curve_certificate(family,model,p):
    assert invariants(model)[1]%p
    trace = p+1-len(list(Curve(model,p).points()))
    assert trace == 0
    curve = Extension(model,p)
    roots = 4 if family=="j1728" else 3
    root = next(z for z in product(range(p),repeat=2) if z not in ((0,0),(1,0))
                and curve.mul(z,z)==curve.negative((1,0))) if roots==4 else next(
                    z for z in product(range(p),repeat=2) if z!=(1,0) and
                    curve.mul(curve.mul(z,z),z)==(1,0))
    def aut(P):
        if P is None:
            return None
        x,y=P
        return (curve.negative(x),curve.mul(root,y)) if roots==4 else (curve.mul(root,x),y)
    points = list(curve.points())
    assert len(points)==(p+1)**2
    for P in points:
        assert curve.pi(curve.pi(P)) == curve.scalar(-p,P)
        if roots==4:
            assert aut(aut(P))==curve.scalar(-1,P)
            assert curve.pi(aut(P))==curve.scalar(-1,aut(curve.pi(P)))
        else:
            assert curve.plus(curve.plus(P,aut(P)),aut(aut(P))) is None
            assert curve.pi(aut(P))==aut(aut(curve.pi(P)))
    return [family,p,len(points),root]


def infinite_witness(p,n,deep):
    a,b = -1,-p
    U = add(ONE,scale(p if deep else 1,J))
    w = power(U,p**n,a,b)
    c = commutator(w,I,a,b)
    predicted = Q(2*n+(3 if deep else 1),2)
    assert c != (0,0,0,0)
    assert vp(norm(w,a,b),p)==0 and Q(vp(norm(c,a,b),p),2)==predicted
    return str(predicted)


def order_determinants(p, cubic):
    """Exact reduced-trace determinants for generated and enlarged lattices."""
    a,b = (-3 if cubic else -1),-p
    root = scale(Q(1,2),add(I,scale(-1,ONE))) if cubic else I

    def discriminant(basis):
        gram = [[2*mul(x,y,a,b)[0] for y in basis] for x in basis]
        det = 0
        for perm in permutations(range(4)):
            sign = (-1)**sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))
            term = sign
            for i in range(4):
                term *= gram[i][perm[i]]
            det += term
        return abs(det)
    basis = (ONE,root,J,mul(root,J,a,b))
    index = 3 if cubic else 4
    assert discriminant(basis) == (index*p)**2
    if cubic:
        gamma = mul(add(J,scale(-1,ONE)),inverse(add(ONE,scale(-1,root)),a,b),a,b)
        # 3Gamma=2J+root² J-2-root, so the coefficient of root*J is -1.
        expanded = (ONE,root,J,gamma)
    else:
        beta = scale(Q(1,2),add(ONE,J))
        expanded = (ONE,root,beta,mul(root,beta,a,b))
    assert discriminant(expanded) == p*p
    return [p,index,index*p,p]


def exact_matrix_controls():
    def mm(x,y):
        return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*y)) for row in x)
    def plus(x,y):
        return tuple(tuple(a+b for a,b in zip(r,s)) for r,s in zip(x,y))
    def scal(c,x): return tuple(tuple(c*a for a in r) for r in x)
    def sub(x,y): return plus(x,scal(-1,y))
    eye = ((1,0,0),(0,1,0),(0,0,1))
    X,Y = ((0,1,0),(0,0,0),(0,0,0)),((0,0,0),(0,0,1),(0,0,0))
    Z = sub(mm(X,Y),mm(Y,X))
    exp = lambda w:plus(plus(eye,w),scal(Q(1,2),mm(w,w)))
    assert mm(mm(X,Y),X)==scal(0,X) and mm(Y,X)==scal(0,X)
    assert mm(exp(X),exp(Y)) == exp(plus(plus(X,Y),scal(Q(1,2),Z)))
    assert mm(exp(X),exp(Y)) != exp(plus(X,Y))
    assert mm(exp(X),exp(X)) == exp(scal(2,X))
    assert vp(Q(1,2),2)==-1
    return ["E12 E23 is nonzero; E23 E12 vanishes","central bracket BCH, p=2 half-integral"]


def main():
    rng = Random(1010)
    checked = 0
    for length in range(11):
        words = list(product(range(2),repeat=length))
        results = Counter()
        brute_resources = Counter()
        for w in words:
            x, sig = normal_runs(runs(w),-1,-7)
            assert x == word_product(w,-1,-7)
            assert sig[2] == sum(w[i]>w[j] for i in range(length) for j in range(i+1,length))%2
            results[x] += 1
            balances = [2*sum(c==0 for c in w[:i])-i for i in range(1,length+1)]
            if all(0<=b<=2 for b in balances):
                brute_resources[tuple(y%5 for y in x),balances[-1] if balances else 0] += 1
            checked += 1
        assert all(word_signature(x,7,length)==count for x,count in results.items())
        observed,width = resource_counts(length,5,2,-1,-7)
        assert observed==brute_resources
    assert word_product((0,1),-1,-7) != word_product((1,0),-1,-7)
    assert normal_runs([(0,4)],-1,-7)[0]==ONE
    X,Y = mul(I,J,-1,-7),mul(J,I,-1,-7)
    assert X[0]==Y[0] and norm(X,-1,-7)==norm(Y,-1,-7)
    assert commutator(X,I,-1,-7)[2]
    for (a,b) in ((-1,-1),(1,1),(-1,-7),(-1,-11)):
        for _ in range(25):
            x,y=(tuple(rng.randrange(-4,5) for _ in range(4)) for _ in range(2))
            assert mul(x,conjugate(x),a,b)==scale(norm(x,a,b),ONE)
            assert norm(mul(x,y,a,b),a,b)==norm(x,a,b)*norm(y,a,b)
            if norm(x,a,b):
                assert mul(x,inverse(x,a,b),a,b)==ONE
    assert mul(add(ONE,I),add(ONE,scale(-1,I)),1,1)==(0,0,0,0)
    independent = {frozenset("ab"),frozenset("bc")}
    assert trace_normal("cba",independent)==trace_normal("cab",independent)==trace_normal("bca",independent)
    print(json.dumps({"words":checked,"maximum_length":10,"last_resource_width":width,
                      "quaternion_random":100,"trace_norm_collision":[X,Y]}))
    for p in (3,7,11,19,23):
        print(json.dumps({"curve":curve_certificate("j1728",(0,0,0,-1,0),p)}))
    for p in (5,11,17,23):
        print(json.dumps({"curve":curve_certificate("j0",(0,0,0,0,1),p)}))
    print(json.dumps({"order_index_and_discriminants":
        [order_determinants(p,False) for p in (3,7,11,19,23)] +
        [order_determinants(p,True) for p in (5,11,17,23)]}))
    extras = []
    for p in (13,17,19,23):
        for a,b in product(range(1,p),repeat=2):
            model = (0,0,0,a,b)
            c4,disc = invariants(model)
            if disc%p and len(list(Curve(model,p).points()))==p+1:
                extras.append((p,a,b,c4**3*pow(disc,-1,p)%p))
                break
    assert len(extras)>=2
    print(json.dumps({"extra_supersingular_trace_zero":extras}))
    for p in (3,7,11,19,23):
        print(json.dumps({"p":p,"deep":[infinite_witness(p,n,True) for n in range(4)],
                          "shallow":[infinite_witness(p,n,False) for n in range(4)] if p>3 else None}))
    assert commutator(power(add(ONE,J),3,-1,-3),I,-1,-3)==(0,0,0,0)
    print(json.dumps({"matrix_BCH":exact_matrix_controls()}))


if __name__ == "__main__":
    main()
