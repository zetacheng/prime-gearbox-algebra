"""Independent exact certificates: lattices, sharp jets, height and descent."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod
import json

from pga_006_exact import Curve, MODELS, compose, inverse, logarithm, modular, scalar_jet, vp
from pga_007_exact import val
from pga_010_ordered import I,J,ONE,add,commutator,mul,norm,power,scale
from pga_011_local import crt, exhaustive, member, rational_candidates, reconstruct


def emit(**kwargs):
    print(json.dumps(kwargs,separators=(",",":")))


def lattice_data():
    checks = [
        (2,((4,[(2,1)]),(3,[(1,1)]))),
        (3,((2,[(1,0,1),(0,1,0)]),(3,[(2,1,0)]))),
        (4,((2,[(1,0,1,0),(0,1,0,1)]),(3,[(1,2,0,1)]))),
    ]
    for d,loc in checks:
        N,H = reconstruct(d,loc)
        _,expected,count = exhaustive(d,loc)
        assert H == expected and count == N**d//prod(H[i][i] for i in range(d))
        emit(dimension=d,denominator=N,H=H,index=count)
    assert not member((0,1),reconstruct(2,((2,[(1,0)]),))[1])
    assert reconstruct(2,((2,[(1,0)]),))[1] != reconstruct(2,((2,[(0,1)]),))[1]
    try:
        crt((0,1),(4,6))
        raise AssertionError
    except ValueError:
        pass
    assert crt((2,8),(6,9))==(8,18)
    x=Q(-7,13)
    moduli=(11,17,19)
    residue,N=crt([x.numerator*pow(x.denominator,-1,m)%m for m in moduli],moduli)
    assert rational_candidates(residue,N,8,15)==[x]
    assert len(rational_candidates(1,5,5,3))>1
    emit(rational=str(x),residue=residue,modulus=N)


def order_data():
    for cubic,p in ((False,3),(False,7),(False,11),(True,5),(True,11),(True,17)):
        aa,bb=(-3 if cubic else -1),-p
        root = scale(Q(1,2),add(I,scale(-1,ONE))) if cubic else I
        old=(ONE,root,J,mul(root,J,aa,bb))
        local=((3,[(-2,-1,1,-1)]),) if cubic else ((2,[(1,0,1,0),(0,1,0,1)]),)
        N,H=reconstruct(4,local)
        _,other,idx=exhaustive(4,local)
        assert H==other and idx==(3 if cubic else 4) and gcd(N,p)==1
        # Convert algebra coefficients to {1,root,J,root*J}.
        def coords(x):
            a,b,c,d=x
            return (a+b,2*b,c+d,2*d) if cubic else x
        def eval_row(row):
            u=(0,0,0,0)
            for a,v in zip(row,old,strict=True):
                u=add(u,scale(Q(a,N),v))
            return u
        assert all(member(tuple(N*t for t in coords(mul(eval_row(a),eval_row(b),aa,bb))),H)
                   for a,b in product(H,repeat=2))
        # Old trace pairing has determinant -16 p² (quadratic) or -9 p² (cubic).
        gram=[[2*mul(a,b,aa,bb)[0] for b in old] for a in old]
        from itertools import permutations
        det=sum((-1)**sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))*
                prod(gram[i][perm[i]] for i in range(4)) for perm in permutations(range(4)))
        assert abs(det)==(idx*p)**2
        emit(end_model="j0" if cubic else "j1728",p=p,index=idx,denominator=N,
             H=H,discriminants=(idx*p,p))


def jet_data():
    for p,r,m in ((3,1,1),(3,3,5),(7,1,3),(11,1,1)):
        degree=p**r
        delta=scale(m,power(J,r,-1,-p))
        a=scale(Q(1,2),add(ONE,delta))
        b=scale(Q(1,2),add(ONE,scale(-1,delta)))
        D=norm(a,-1,-p)
        assert D==norm(b,-1,-p)==Q(m*m*degree+1,4) and a[0]==b[0]==Q(1,2)
        assert Q(vp(norm(delta,-1,-p),p),2)==Q(r,2)
        assert m*m*degree<=4*D<m*m*degree*p
        # In degree <= p^r, [2]a and [2]b are T ± m*T^(p^r).
        L=logarithm(MODELS["CM(-4)"],degree)
        half=scalar_jet(L,inverse(L,degree),Q(1,2))
        doubling=scalar_jet(L,inverse(L,degree),2)
        jets=[compose(modular(half,p),[0,1]+[0]*(degree-2)+[sgn*m%p],degree,p)
              for sgn in (1,-1)]
        assert jets[0][:-1]==jets[1][:-1] and (jets[0][-1]-jets[1][-1])%p==m%p
        assert compose(modular(doubling,p),jets[0],degree,p)==[0,1]+[0]*(degree-2)+[m%p]
        emit(jet_prime=p,r=r,torsion_level=m,degree=int(D),first_difference=degree,
             final_terms=[j[-1] for j in jets],common_prefix=jets[0][:-1])
    for p in (3,7,11):
        arr=[]
        for n in range(4):
            u=power(add(ONE,scale(p,J)),p**n,-1,-p)
            c=commutator(u,I,-1,-p)
            D=norm(u,-1,-p)
            assert D==(1+p**3)**(p**n)
            assert vp(norm(c,-1,-p),p)==2*n+3
            assert p**(2*n+3)<=4*D
            arr.append([n,D.bit_length(),2*n+3])
        emit(commutator_prime=p,iteration_degree_bits_value_exponent=arr)


def descent_data():
    for d in (1,5):
        C=(0,0,0,-d*d,0)
        P=(Q(25,4),Q(75,8))
        if d==5:
            assert P[1]**2==P[0]**3-25*P[0]
            # Independent obstruction certificates on weighted projective primitive pairs.
            for b1,m in ((2,125),(10,25)):
                sq={x*x%m for x in range(m)}
                assert all((b1*x**4+(100//b1)*y**4)%m not in sq
                           for x,y in product(range(m),repeat=2) if x%5 or y%5)
            assert 5*1**4+20*1**4==25
        else:
            assert 2*1**4+2*1**4==4
        traces={p:p+1-len(list(Curve(C,p).points())) for p in (3,7,11,13,17,19) if d%p}
        emit(descent_curve=d,alpha=([-5,-1,1,5] if d==5 else [-1,1]),
             alpha_dual=([1,5] if d==5 else [1,2]),rank=int(d==5),traces=traces,
             wild_and_bad_primes=([2,5] if d==5 else [2]))
    polynomial=lambda x,y,z:3*x**3+4*y**3+5*z**3
    assert polynomial(1,0,1)%2==0 and 9%2
    assert val(polynomial(0,7,1),3)>2*val(12*7**2,3)
    assert polynomial(1,2,0)%5==0 and 48%5
    emit(selmer_cubic_local_witnesses={2:[1,0,1],3:[0,7,1],5:[1,2,0]})


def heights():
    for exps in ((0,0,0),(1,2,1),(3,1,2)):
        primes=(2,5,7)
        L=12
        a=L*prod(r**e for r,e in zip(primes,exps))
        # The aliquot output for 3^a is (3^a-1)/2.
        N=(3**a-1)//2
        baseline=(3**L-1)//2
        vals=tuple(val(N,r) for r in primes)
        assert vals==tuple(val(baseline,r)+e for r,e in zip(primes,exps))
        costs=prod(r**v for r,v in zip(primes,vals))
        assert costs<=N and N%costs==0
        emit(fixed_support=[3],a=a,depths=vals,height_bits=N.bit_length())
    m=2**4*5**3*7**2
    terms=(Q(1,30),Q(m-1,30))
    assert [val(m,q) for q in (2,5,7)] == [4,3,2]
    for q in (2,5,7):
        assert vp(sum(terms),q)-min(vp(x,q) for x in terms)==val(m,q)
    assert sum((Q(1,30),Q(2,21),-Q(1,30)-Q(2,21)))==0
    moduli=(5**3,13**2)
    roots=[next(x for x in range(n) if (1+x*x)%n==0) for n in moduli]
    t,combined=crt(roots,moduli)
    reduced_norm=norm((1,t,0,0),-1,-1)
    assert reduced_norm==1+t*t and reduced_norm%combined==0
    emit(primitive_rational_sum=m,quaternion_norm=reduced_norm,norm_divisor=combined)
    # A genuine good-reduction local height component on the second multiple.
    P=(Q(25,4),Q(75,8))
    def ec_add(A,B):
        x,y=A
        z,w=B
        slope=(3*x*x-25)/(2*y) if A==B else (w-y)/(z-x)
        u=slope*slope-x-z
        return u,slope*(x-u)-y
    P2=ec_add(P,P)
    P6=ec_add(ec_add(P2,P2),P2)
    t2,t6=(-point[0]/point[1] for point in (P2,P6))
    assert vp(t2,3)==1 and vp(t6,3)==2
    L=logarithm((0,0,0,-25,0),6)
    f=scalar_jet(L,inverse(L,6),3)
    m=3**6
    assert sum(c*pow(modular([t2],m)[0],j,m) for j,c in enumerate(modular(f,m)))%m == modular([t6],m)[0]
    emit(local_height_example="x(2P)",x=str(P2[0]),valuation_at_3=vp(P2[0],3),
         t2_mod_729=modular([t2],m)[0],t6_mod_729=modular([t6],m)[0])


def main():
    lattice_data()
    order_data()
    jet_data()
    descent_data()
    heights()


if __name__=="__main__":
    main()
