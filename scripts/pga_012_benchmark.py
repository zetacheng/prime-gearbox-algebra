"""Separate compact linear/feasibility and actual geometry costs."""
from fractions import Fraction as F
from itertools import product
from math import isqrt
from statistics import median
from time import perf_counter_ns
import tracemalloc
from pga_012_geometry import Jets,torsion_rows
from pga_012_lattice import Order,affine,dot,ellipsoid,ident


def measure(f,k=5):
    times=[]
    for _ in range(k):
        t=perf_counter_ns()
        ans=f()
        times.append(perf_counter_ns()-t)
    tracemalloc.start()
    assert ans==f()
    _,peak=tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return ans,(round(median(times)/1000,2),peak)


def main():
    print("median microseconds, traced bytes")
    q=Order(7,False)
    dual=[sum(F(c*c,w) for c,w in zip(row,(1,1,7,7)))
          for row in zip(*(q.coordinates(v) for v in ident(4)))]
    for D,m,x in ((16,9,(1,0,0,1)),(64,17,(3,-1,1,0)),(256,33,(7,0,-1,1))):
        ar=[(row,a%m,m) for row,a in zip(ident(4),x)]
        sides=[range(-isqrt((D*c).__floor__()),isqrt((D*c).__floor__())+1) for c in dual]
        aa,old=measure(lambda: sorted(t for t in product(*sides)
                         if ((2*t[0]+t[2])**2+(2*t[1]+t[3])**2+7*(t[2]**2+t[3]**2)<=4*D)
                         and all(dot(a,t)%m==b for a,b,m in ar)),3)
        ab,prep=measure(lambda:affine(ar)[0])
        (bb,_,nodes),fast=measure(lambda:ellipsoid(q.Q,*ab,D))
        cc,direct=measure(lambda:[t] if q.Q(t:=tuple((v+m//2)%m-m//2 for v in x))<=D else [])
        assert aa==bb==cc
        print("compact",D,m,"box",len(sides[0])*len(sides[1])*len(sides[2])*len(sides[3]),
              "nodes",nodes,"exhaustive",old,"affine",prep,"feasibility",fast,
              "direct centered CRT (certified feasible and separated)",direct)
    for p,cubic,r,m in ((11,False,2,3),(5,True,2,2),(3,False,3,1)):
        q=Order(p,cubic)
        t=perf_counter_ns()
        jet=Jets(q,r)
        axis=jet.basis()
        setup=round((perf_counter_ns()-t)/1000,2)
        x=(1,0,0,1)
        actual,acquire=measure(lambda:jet.evaluate(x,axis))
        (rep,known,digits),lift=measure(lambda:jet.extract(lambda j:actual[j],r))
        assert known==actual
        t=perf_counter_ns()
        row=torsion_rows(jet,m,x) if m>1 else []
        torsion=round((perf_counter_ns()-t)/1000,2)
        fiber,aff=measure(lambda:affine(row+q.local_rows(rep,r))[0])
        (ans,_,nodes),feas=measure(lambda:ellipsoid(q.Q,*fiber,q.Q(x)))
        assert ans==[x]
        print("geometry",p,cubic,r,m,"jet_degree",jet.n,"queries",r,"point_images",0 if m==1 else 2,
              "setup_us",setup,"test_oracle_full_jet",acquire,"lift",lift,"torsion_us",torsion,
              "affine",aff,"feasibility",feas,"nodes",nodes)


if __name__=="__main__":
    main()
