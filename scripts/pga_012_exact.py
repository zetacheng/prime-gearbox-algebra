"""Deterministic exact geometric and affine reconstruction certificates."""
from fractions import Fraction as F
from itertools import product
from math import comb,isqrt,prod
from random import Random
import json
from pga_010_exact import Extension
from pga_010_ordered import ONE,J,add,scale,power,commutator
from pga_012_geometry import Jets,reconstruct_geometric,torsion_rows
from pga_012_lattice import Order,affine,collision_threshold,dot,dual_exclusion,ellipsoid,ident,inside


def emit(**data): print(json.dumps(data,separators=(",",":")))


def local_sets():
    for p,cubic,r,m in ((11,False,2,3),(5,True,2,2),(3,False,3,1),(7,False,2,1),(11,True,2,1)):
        q=Order(p,cubic)
        assert all(all(F(v).denominator==1 for v in q.coordinates(q.mul(a,b)))
                   for a,b in product(q.basis,repeat=2))
        for s in range(r+1):
            (o,H),bad=affine(q.local_rows((0,)*4,s))
            assert bad is None and o==(0,)*4
            assert prod(H[i][i] for i in range(4))==p**(2*s)
        samples=[(0,0,0,0),(1,0,0,0),(0,1,0,0),(1,0,0,1),(2,-1,1,-1)]
        if m>1:
            samples.extend(tuple(int(t) for t in q.coordinates(z)) for z in
                           (J,power(J,2,q.a,q.b),q.mul(q.alpha,J)))
            samples.append((15 if p==11 else 4,0,0,0))
        for x in samples:
            D=q.Q(x)
            sol,digits,queries,nodes=reconstruct_geometric(q,r,m,x,D)
            assert x in sol
            if m*m*p**r>4*D:
                assert sol==[x]
            emit(geometric=[p,cubic,r,m],degree=int(D),trace=int(2*q.eval(x)[0]),coordinates=x,digits=digits,
                 unknown_queries=queries,feasibility_nodes=nodes,bounded_candidates=sol)
        jets=Jets(q,r)
        axis=jets.basis()
        assert all(jets.compose(a,b)==jets.evaluate(q.coordinates(q.mul(x,y)),axis)
                   for (a,x),(b,y) in product(zip(axis,q.basis),repeat=2))
        if m>1:
            rows=torsion_rows(jets,m,(0,0,0,0))
            (o,H),_=affine(rows)
            assert prod(H[i][i] for i in range(4))==m**4
        rows=[(row,0,m) for row in ident(4)]+q.local_rows((0,)*4,r)
        (_,H),_=affine(rows)
        assert prod(H[i][i] for i in range(4))==m**4*p**(2*r)
        if p in (5,11):
            truth=(0,0,0,1) if cubic else (0,0,1,0)
            full=jets.evaluate(truth,axis)
            rep,_,_=jets.extract(lambda j:full[j],r)
            deficient=Order(p,cubic,False)
            (o,H),_=affine(deficient.local_rows(rep,r))
            assert not ellipsoid(deficient.Q,o,H,q.Q(truth),cap=1)[0]
            emit(incomplete_order=p,cubic=cubic,actual_degree=int(q.Q(truth)))


def affine_oracle():
    rng=Random(12012)
    count=0
    for p,c in ((3,False),(5,True),(7,False),(11,True)):
        q=Order(p,c)
        for _ in range(15):
            D=rng.randrange(1,15)
            true=tuple(rng.randrange(-2,3) for _ in range(4))
            rows=[(a,dot(a,true)%m,m)
                  for a,m in [(tuple(rng.randrange(-3,4) for j in range(4)),rng.randrange(2,5))
                              for i in range(3)]]
            (o,b),bad=affine(rows)
            dual=[sum(F(c*c,w) for c,w in zip(row,(1,-q.a,p,-q.a*p)))
                  for row in zip(*(q.coordinates(v) for v in ident(4)))]
            boxes=[isqrt((D*c).__floor__()) for c in dual]
            expected=sorted(x for x in product(*(range(-h,h+1) for h in boxes)) if q.Q(x)<=D and
                            all(dot(a,x)%m==y for a,y,m in rows))
            assert ellipsoid(q.Q,o,b,D)[0]==expected
            best,v,_=ellipsoid(q.Q,o,b)
            assert best and all(q.Q(x)==v for x in best)
            assert all(dot(a,x)%m==y for a,y,m in rows for x in best)
            if expected:
                assert v==min(map(q.Q,expected))
            count+=1
    _,bad=affine([((2,0,0,0),1,4)])
    assert bad and bad["divisor"]==2 and bad["residual"]==1
    q=Order(7,False)
    (o,b),_=affine([((1,0,0,0),1,2)])
    valid,lb=dual_exclusion(q.Q,o,b,(F(1,2),0,0,0),0)
    assert valid and not ellipsoid(q.Q,o,b,0)[0]
    emit(seed=12012,affine_oracles=count,local_inconsistency=bad,dual_nonexistence_bound=str(lb))
    q=Order(3,False)
    x=(2,-1,1,-1)
    before=reconstruct_geometric(q,3,1,x,q.Q(x))[0]
    after,_,query,_=reconstruct_geometric(q,4,1,x,q.Q(x))
    assert len(before)==2 and after==[x]
    emit(adaptive={"r3_members":before,"r4_members":after,"precision_extension":query[-1]})


def midpoint():
    for p,cubic,m,r in ((3,False,1,1),(7,False,3,1),(5,True,1,1),(11,True,1,1),
                       (7,False,1,2),(5,True,2,1),(3,False,1,0),(5,True,3,0)):
        q=Order(p,cubic)
        b=affine([(u,0,m) for u in ident(4)]+q.local_rows((0,)*4,r))[0][1]
        lam=m*m*p**r
        # pi^r is integral and witnessed at the divisibility lower bound.
        v=q.coordinates(scale(m,power(J,r,q.a,q.b)))
        assert q.Q(v)==lam
        assert all(dot(row,v)%modulus==y for row,y,modulus in q.local_rows((0,)*4,r))
        near,point,deltas=collision_threshold(q.Q,b,lam)
        by_class={}
        found_collision=False
        for x in inside(q.Q,near):
            key=(tuple(int(a)%m for a in x),tuple(y for _,y,_ in q.local_rows(q.eval(x),r)))
            if key in by_class:
                assert max(q.Q(x),q.Q(by_class[key]))>=near
                found_collision=True
            by_class[key]=min(by_class.get(key,x),x,key=q.Q)
        assert found_collision
        emit(threshold=[p,cubic,m,r],kernel_min=lam,collision=int(near),
             witness=point,displacements=deltas)


def nonrational_j():
    p=37
    c=Extension((0,0,0,-1,0),p)
    def pw(x,n):
        y=(1,0)
        while n:
            if n%2:y=c.mul(x,y)
            x=c.mul(x,x)
            n//=2
        return y
    for t in product(range(p),repeat=2):
        if t in ((0,0),(1,0)):continue
        H=(0,0)
        for k in range((p-1)//2+1):
            H=c.add(H,c.mul((comb((p-1)//2,k)**2%p,0),pw(t,k)))
        one_minus=c.add((1,0),c.negative(t))
        u=c.add(one_minus,pw(t,2))
        j=c.divide(c.mul((256%p,0),pw(u,3)),c.mul(pw(t,2),pw(one_minus,2)))
        if H==(0,0) and j[1]:
            emit(nonrational_j=j,p=p,legendre_parameter=t,quadratic_nonsquare=c.d)
            return
    raise AssertionError


def inherited():
    for p,n in ((3,1),(7,2),(11,3)):
        q=Order(p,False)
        U=add(ONE,scale(p,J))
        f=power(U,p**n,q.a,q.b)
        x,y=q.mul(f,q.alpha),q.mul(q.alpha,f)
        c=commutator(f,q.alpha,q.a,q.b)
        r=2*n+3
        assert q.local_rows(x,r)==q.local_rows(y,r)
        assert q.local_rows(x,r+1)!=q.local_rows(y,r+1)
        assert q.Q(q.coordinates(c))%p**r==0
        emit(commutator_p=p,n=n,first_differing_digit=r,first_formal_degree=p**r,
             norm_bits=int(q.Q(q.coordinates(x))).bit_length())


if __name__=="__main__":
    local_sets()
    affine_oracle()
    midpoint()
    nonrational_j()
    inherited()
    for p,r in ((7,20),(11,40),(23,80)):
        q=Order(p,False)
        x=(p**(r//4)+1,-p**(r//4),7,-11)
        D=q.Q(x)
        (o,b),bad=affine(q.local_rows(q.eval(x),r))
        assert bad is None and ellipsoid(q.Q,o,b,D,cap=2)[0]==[x]
        emit(compact_only=[p,r],bit_length=int(D).bit_length(),output=x)
