"""Exact affine congruences and four-dimensional definite feasibility."""
from fractions import Fraction as F
from math import gcd, isqrt
from pga_011_local import row_hnf
from pga_010_ordered import I,J,ONE,add,scale,mul,norm


def dot(a,b): return sum(x*y for x,y in zip(a,b,strict=True))
def ident(n): return [tuple(int(i==j) for i in range(n)) for j in range(n)]
def nearest(x): return (x+F(1,2)).__floor__()


def xgcd(a,b):
    if not b:
        return abs(a),(1 if a>=0 else -1),0
    d,u,v=xgcd(b,a%b)
    return d,v,u-(a//b)*v


def affine(rows,d=4):
    o,b=(0,)*d,ident(d)
    for ri,(row,y,m) in enumerate(rows):
        if not isinstance(m,int) or m<1 or len(row)!=d:
            raise ValueError("invalid modulus or row dimension")
        a=[dot(row,v) for v in b]
        for j in range(1,d):
            if a[j]:
                g,s,t=xgcd(a[0],a[j])
                b[0],b[j]=(add(scale(s,b[0]),scale(t,b[j])),
                           add(scale(-a[j]//g,b[0]),scale(a[0]//g,b[j])))
                a[0],a[j]=g,0
        g=gcd(a[0],m)
        rhs=y-dot(row,o)
        if rhs%g:
            return None,{"row":ri,"divisor":g,"residual":rhs%g}
        m0=m//g
        t0=(rhs//g)*pow(a[0]//g,-1,m0)%m0
        o=add(o,scale(t0,b[0]))
        b[0]=scale(m0,b[0])
    h=row_hnf(b,d)
    for i,z in enumerate(h):
        o=add(o,scale(-(o[i]//z[i]),z))
    return (o,h),None


def combine(b,z):
    return tuple(sum(row[i]*v for row,v in zip(b,z,strict=True)) for i in range(len(b)))


def intervals(center,rad):
    if rad<0:
        return
    q=center.denominator
    n=center.numerator
    root=isqrt((rad.numerator*q*q)//rad.denominator)
    low,high=-((n+root)//q),(-n+root)//q
    b=nearest(-center)
    if low<=b<=high:
        yield b
    for d in range(1,max(b-low,high-b)+1):
        yield from sorted((z for z in (b-d,b+d) if low<=z<=high),key=lambda z:abs(z+center))


def ellipsoid(Q,o,b,bound=None,cap=None):
    """Exact nearest point if bound is None; otherwise enumerate within the bound."""
    d=len(b)
    def inner(a,c): return (F(Q(add(a,c)))-Q(a)-Q(c))/2
    ortho,h,mu=[],[],[]
    for v in b:
        row=[inner(v,u)/g for u,g in zip(ortho,h)]
        residual=v
        for x,u in zip(row,ortho):
            residual=add(residual,scale(-x,u))
        ortho.append(residual)
        h.append(F(Q(residual)))
        assert h[-1]>0
        mu.append(row)
    offsets=[inner(o,v)/g for v,g in zip(ortho,h)]
    z=[0]*d
    center=lambda i:offsets[i]+sum(mu[j][i]*z[j] for j in range(i+1,d))
    for i in reversed(range(d)):
        z[i]=nearest(-center(i))
    babai=add(o,combine(b,z))
    best=F(Q(babai)) if bound is None else F(bound)
    found=[]
    nodes=0

    def walk(i,used):
        nonlocal best,nodes
        if cap is not None and len(found)>=cap:
            return
        nodes+=1
        if i<0:
            point=add(o,combine(b,z))
            if bound is None and used<best:
                found.clear()
                best=used
            found.append(point)
            return
        c=center(i)
        for z[i] in intervals(c,(best-used)/h[i]):
            new=used+h[i]*(z[i]+c)**2
            if new>best:
                break
            walk(i-1,new)
            if cap is not None and len(found)>=cap:
                break
    walk(d-1,F(0))
    return sorted(set(found)),best,nodes


class Order:
    def __init__(self,p,cubic,full=True):
        self.p,self.cubic,self.full=p,cubic,full
        self.a,self.b=(-3 if cubic else -1),-p
        self.alpha=scale(F(1,2),add(I,scale(-1,ONE))) if cubic else I
        self.a_pi=self.mul(self.alpha,J)
        if full and cubic:
            # (pi-1)(2+alpha)/3
            gamma=scale(F(1,3),self.mul(add(J,scale(-1,ONE)),add(scale(2,ONE),self.alpha)))
            self.basis=(ONE,self.alpha,J,gamma)
        elif full:
            beta=scale(F(1,2),add(ONE,J))
            self.basis=(ONE,I,beta,self.mul(I,beta))
        else:
            self.basis=(ONE,self.alpha,J,self.a_pi)

    def mul(self,x,y): return mul(x,y,self.a,self.b)
    def eval(self,x): return combine(self.basis,x)
    def Q(self,x): return norm(self.eval(x),self.a,self.b)
    def local(self,x):
        a,b,c,d=x
        return (a+b,2*b,c+d,2*d) if self.cubic else x
    def coordinates(self,element):
        a,b,c,d=self.local(element)
        if not self.full:
            return a,b,c,d
        if self.cubic:
            return a-2*d,b-d,c+d,-3*d
        return a-c,b-d,2*c,2*d

    def local_rows(self,rep,r):
        limits=(self.p**((r+1)//2),)*2+(self.p**(r//2),)*2
        data=self.local(rep)
        matrices=[self.local(b) for b in self.basis]
        return [(tuple(mod(a,m) for a in row),mod(y,m),m)
                for row,y,m in zip(zip(*matrices),data,limits) if m>1]


def mod(x,m):
    x=F(x)
    return x.numerator*pow(x.denominator,-1,m)%m


def inside(Q,D):
    return ellipsoid(Q,(0,)*4,ident(4),D)[0]


def collision_threshold(Q,b,upper):
    """An exact finite displacement-midpoint certificate with witnessed upper bound."""
    best=F(upper)
    moves=ellipsoid(Q,(0,)*4,b,4*best)[0]
    witness=None
    for delta in moves:
        if not any(delta) or Q(delta)>4*best:
            continue
        shift=scale(F(1,2),delta)
        room=best-F(Q(delta))/4
        for z in ellipsoid(Q,shift,ident(4),room)[0]:
            left=tuple(int(x-y) for x,y in zip(z,shift,strict=True))
            assert add(left,shift)==z
            right=add(left,delta)
            v=max(Q(left),Q(right))
            if v<=best:
                best,witness=v,(left,right)
    if witness is None:
        raise ValueError("upper bound was not witnessed")
    return best,witness,len(moves)


def dual_exclusion(Q,o,b,w,D):
    """Check a single dual vector certificate of empty bounded intersection."""
    if any(F(dot(w,v)).denominator!=1 for v in b) or not any(w):
        raise ValueError("expected a nonzero dual lattice vector")
    axis=ident(len(b))
    system=[[(F(Q(add(u,v)))-Q(u)-Q(v))/2 for v in axis]+[F(z)]
            for u,z in zip(axis,w,strict=True)]
    for i in range(len(b)):
        j=next(j for j in range(i,len(b)) if system[j][i])
        system[i],system[j]=system[j],system[i]
        system[i]=[v/system[i][i] for v in system[i]]
        for j in range(len(b)):
            if j!=i:
                system[j]=[a-system[j][i]*c for a,c in zip(system[j],system[i])]
    dual_norm=Q([row[-1] for row in system])
    phase=F(dot(w,o))
    gap=abs(phase-nearest(phase))
    bound=gap**2/dual_norm
    return bound>D,bound
