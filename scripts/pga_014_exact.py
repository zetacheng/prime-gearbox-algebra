"""Deterministic independent arithmetic, dynamics, and geometric controls."""

import json
from itertools import product
from random import Random

from pga_010_ordered import mul as old_mul
from pga_012_geometry import Jets
from pga_012_lattice import Order, affine, collision_threshold, ellipsoid, inside, mod

from pga_014_quotient import (
    LocalOrder, ONE, PI, THETA, ZERO, local_order, matrix_apply, orbit,
    regular_matrix, stable_partition, ambient_matrix,
)


def emit(test, **data):
    print(json.dumps({"test":test,**data},sort_keys=True))


def centers():
    for p,r in [(2,1),(2,2),(2,3),(3,1),(3,2),(3,3),(3,4),(5,2),(5,3),(7,2),(11,2)]:
        q = local_order(p).quotient(r)
        states = tuple(q.elements())
        center = [x for x in states if q.comm(x,THETA)==q.comm(x,PI)==ZERO]
        assert len(states)==p**(2*r)
        assert len(center)==p**(r//2+2*(r%2))
        assert sum(q.unit(x) for x in states)==(p*p-1)*p**(2*(r-1))
        assert len({q.conjugation_key(x) for x in states})*len(center)==len(states)
        if r>1:
            prev = local_order(p).quotient(r-1)
            assert len({prev.reduce(x) for x in states})*p**2==len(states)
        pairs = None
        if r==2 and p in (2,3):
            pairs = sum(q.comm(x,y)==ZERO for x in states for y in states)
            assert pairs==p*p**4+(p*p-p)*p**4+p*(p*p-1)*p**3
        emit("structure", p=p,r=r,size=len(states),center=len(center),commuting_pairs=pairs)


def observations():
    for p,r in [(2,1),(2,2),(2,3),(3,2),(3,3),(3,4),(5,2)]:
        q = local_order(p).quotient(r)
        states = tuple(q.elements())
        def observe(x):
            return q.comm(x,THETA),q.comm(x,PI)
        def conjugate(x):
            g = q.add(ONE,PI)
            return q.mul(q.mul(g,x),q.inverse(g))
        by_conjugate,n = stable_partition(states,observe,(conjugate,))
        assert n==0
        joint,stages = stable_partition(states,observe,(conjugate,lambda x:q.mul(PI,x)))
        for state in states:
            for key in (q.conjugation_key,q.two_step_key):
                assert key(q.reduce(state)) == key(state)
        assert len(set(zip(map(q.conjugation_key,states),by_conjugate.values())))==len(set(by_conjugate.values()))
        assert len(set(zip(map(q.two_step_key,states),joint.values())))==p**(4*(r//2))
        assert len(set(joint.values()))==p**(4*(r//2))
        assert stages<=1
        unit = q.add(ONE,PI)
        assert q.mul(unit,q.inverse(unit))==ONE
        order,_ = orbit(lambda x:q.mul(unit,x),ONE)
        emit("observations",p=p,r=r, conjugation=len(set(by_conjugate.values())),
             multiple_actions=len(set(joint.values())),rounds=stages,unit_period=order)


def arithmetic():
    rng=Random(14)
    for p in (3,5,7,11):
        model=local_order(p)
        q=model.quotient(6)
        for _ in range(30):
            x,y,z=(tuple(rng.randrange(-5,6) for _ in range(4)) for _ in range(3))
            assert q.mul(x,y)==q.reduce(old_mul(x,y,-model.norm,-p))
            assert q.mul(q.mul(x,y),z)==q.mul(x,q.mul(y,z))
            assert q.mul(x,y)==matrix_apply(q,regular_matrix(q,x),y)
            assert q.mul(x,y)==matrix_apply(q,ambient_matrix(q,x),y)
            assert q.order_at_most(q.comm(x,y))>=min(q.depth,q.order_at_most(x)+q.order_at_most(y))
        for r,s in product(range(1,4),repeat=2):
            x=q.mul(THETA,q.power(PI,r))
            if r%2==s%2==0:
                y=q.add(q.power(PI,s),q.power(PI,s+1))
                expected=r+s+1
            else:
                y=q.power(PI,s) if s%2 else q.mul(THETA,q.power(PI,s))
                if s%2==0:
                    x=q.power(PI,r)
                expected=r+s
            a,b=q.add(ONE,x),q.add(ONE,y)
            group=q.mul(q.mul(q.mul(a,b),q.inverse(a)),q.inverse(b))
            assert q.order_at_most(q.sub(group,ONE))==min(expected,q.depth)
        unit=q.add(ONE,q.mul(q.reduce((p,0,0,0)),PI))
        for n in (0,1):
            a=q.power(unit,p**n)
            assert q.order_at_most(q.comm(a,THETA))==2*n+3
    # At p=2, depth 2 has the exact torsion exception 1-2=-1.
    p2=local_order(2).quotient(8)
    assert p2.power(p2.reduce((-1,0,0,0)),2)==ONE
    assert p2.order_at_most(p2.sub(p2.power((3,0,0,0),2),ONE))==6
    p3=local_order(3).quotient(8)
    assert p3.order_at_most(p3.sub(p3.power(p3.add(ONE,PI),3),ONE))==4
    emit("arithmetic", random_products=120, commutator_families=36, exceptional_p2_and_p3=True)


def orbit_lifting():
    p=3
    for r in (1,2,3):
        base=local_order(p).quotient(r)
        upper=local_order(p).quotient(r+1)
        ker=[x for x in upper.elements() if base.reduce(x)==ZERO]
        assert len(ker)==p*p
        counts=[]
        for unit in (THETA,upper.add(ONE,PI)):
            inv=upper.inverse(unit)
            step=lambda x:upper.mul(upper.mul(unit,x),inv)
            periods=[orbit(step,x)[0] for x in ker]
            if unit==THETA and r%2:
                assert periods.count(1)==1 and periods.count(2)==p*p-1
            else:
                assert periods.count(1)==p*p
            counts.append(periods)
            low_len,_=orbit(lambda x:base.mul(unit,x),ONE)
            high_len,_=orbit(lambda x:upper.mul(unit,x),ONE)
            assert high_len in (low_len,p*low_len)
        length,tail=orbit(lambda x:upper.mul(PI,x),ONE)
        assert (length,tail)==(1,r+1)
        emit("orbit_lifting", r=r, conjugate_fixed=[g.count(1) for g in counts], nilpotent_tail=tail)
    upper=local_order(3).quotient(2)
    g=upper.add(ONE,PI)
    inv=upper.inverse(g)
    fiber=[s for s in upper.elements() if upper.order.quotient(1).reduce(s)==THETA]
    assert len(fiber)==9
    assert all(orbit(lambda x:upper.mul(upper.mul(g,x),inv),s)==(3,0) for s in fiber)
    emit("translation_return", quotient_depth=2,p=3,fiber_cycles=3,cycle_length=3)


def words():
    p=3
    q=LocalOrder(p,0,1).quotient(3)
    letters=(THETA,PI)
    for n in range(1,9):
        exact,modular=set(),set()
        for bits in product(range(2),repeat=n):
            value=ONE
            for i in bits:
                value=q.order.mul(value,letters[i])
            a,b=bits.count(0),bits.count(1)
            inversions=sum(x==1 and y==0 for i,x in enumerate(bits) for y in bits[i+1:])
            term=old_mul(THETA if a%2 else ONE,PI if b%2 else ONE,-1,-p)
            scale=(-1)**(a//2+inversions)*(-p)**(b//2)
            assert value==tuple(scale*v for v in term)
            exact.add(value)
            modular.add(q.reduce(value))
        assert len(exact)==2*n
        assert len(modular)==int(n>=q.depth)+sum(1+int(0<b<n) for b in range(min(n,q.depth-1)+1))
        emit("words", length=n,raw=2**n,global_distinct=len(exact),quotient_distinct=len(modular))


def tensor_count():
    q=LocalOrder(3,0,1).quotient(2)
    states=tuple(q.elements())
    letters=(THETA,q.add(ONE,PI))
    # Dense transition multiplicities are set independently by explicit index matches.
    matrix={(y,x):sum(y==q.mul(x,g) for g in letters) for x in states for y in states}
    weights={x:int(x==ONE) for x in states}
    for _ in range(4):
        weights={y:sum(matrix[y,x]*weights[x] for x in states) for y in states}
    reference=dict.fromkeys(states,0)
    for word in product(letters,repeat=4):
        value=ONE
        for g in word:
            value=q.mul(value,g)
        reference[value]+=1
    assert weights==reference
    emit("tensor_count", states=len(states),dense_entries=len(matrix),
         words=sum(weights.values()),nonzero=sum(v!=0 for v in weights.values()))


def geometric():
    for p,cubic in [(3,False),(7,False),(5,True),(11,True)]:
        r=2
        order=Order(p,cubic)
        q=LocalOrder(p,-1 if cubic else 0,1).quotient(r)
        jets=Jets(order,r)
        basis=jets.basis()
        x,y=(1,1,0,1),(0,1,1,0)
        ox,oy=order.eval(x),order.eval(y)
        def residue(a):
            return tuple(mod(v,m) for v,m in zip(order.local(a),q.moduli,strict=True))
        def jet_of(a):
            return jets.evaluate(tuple(int(t) for t in order.coordinates(a)),basis)
        ax,ay=jet_of(ox),jet_of(oy)
        assert jets.compose(ax,ay)==jet_of(order.mul(ox,oy))
        rep,_,_=jets.extract(lambda k:ax[k],r)
        assert residue(rep)==residue(ox)
        assert q.mul(residue(ox),residue(oy))==residue(order.mul(ox,oy))
        D=1
        states=inside(order.Q,D)
        assert len({residue(order.eval(z)) for z in states})==len(states)
        o,b=affine(order.local_rows(ox,r))[0]
        feasible,_,_=ellipsoid(order.Q,o,b,D)
        assert set(feasible)=={s for s in states if residue(order.eval(s))==residue(ox)}
        positive=order.alpha
        origin,kernel=affine(order.local_rows(positive,r))[0]
        found,_,_=ellipsoid(order.Q,origin,kernel,D)
        assert len(found)==1 and order.eval(found[0])==positive
        emit("geometric",p=p,cubic=cubic,depth=r,bounded_states=len(states),
             empty_coset=len(feasible)==0,unique_norm_one=found[0])
        if p in (3,5):
            kernel=affine(order.local_rows(ZERO,1))[0][1]
            threshold,witness,_=collision_threshold(order.Q,kernel,p)
            low=LocalOrder(p,-1 if cubic else 0,1).quotient(1)
            bound=inside(order.Q,int(threshold)-1)
            assert len({low.reduce(tuple(mod(v,m) for v,m in
                        zip(order.local(order.eval(a)),low.moduli))) for a in bound})==len(bound)
            assert max(order.Q(a) for a in witness)==threshold
            emit("collision_threshold",p=p,cubic=cubic,r=1,threshold=int(threshold),witness=witness)


if __name__ == "__main__":
    centers()
    observations()
    arithmetic()
    orbit_lifting()
    words()
    tensor_count()
    geometric()
