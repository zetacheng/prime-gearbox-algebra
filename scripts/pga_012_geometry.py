"""Actual Weierstrass formal/torsion observations in the two pinned CM models."""
from fractions import Fraction as F
from itertools import product
from pga_006_exact import formal_addition, inverse, logarithm
from pga_010_exact import Extension
from pga_010_ordered import ONE,J,add,scale,power
from pga_012_lattice import affine,ellipsoid,mod


Z=(0,0)
U=(1,0)


class Jets:
    def __init__(self,order,r):
        self.order=order
        self.p=order.p
        self.n=order.p**(r-1)
        self.model=(0,0,0,0,1) if order.cubic else (0,0,0,-1,0)
        self.field=Extension(self.model,self.p)
        c=self.field
        if order.cubic:
            self.root=next(a for a in product(range(self.p),repeat=2)
                           if a!=U and c.mul(c.mul(a,a),a)==U)
        else:
            self.root=next(a for a in product(range(self.p),repeat=2)
                           if c.mul(a,a)==c.negative(U))
        assert self.root[1]
        self.zero=[Z]*(self.n+1)
        self.T=self.zero.copy()
        self.T[1]=U
        self.Frob=self.zero.copy()
        if self.p<=self.n:
            self.Frob[self.p]=U
        L=logarithm(self.model,self.n)
        series=formal_addition(L,inverse(L,self.n),self.n)
        self.coeffs=[(i,j,mod(a,self.p)) for (i,j),a in series.items() if mod(a,self.p)]

    def mul(self,x,y):
        c=self.field
        out=self.zero.copy()
        for i,a in enumerate(x):
            if a==Z:
                continue
            for j,b in enumerate(y[:self.n+1-i]):
                if b!=Z:
                    out[i+j]=c.add(out[i+j],c.mul(a,b))
        return out

    def ordinary(self,x,y):
        return [self.field.add(a,b) for a,b in zip(x,y,strict=True)]

    def scale(self,c,x):
        return [self.field.mul(c,a) for a in x]

    def compose(self,x,y):
        out=self.zero.copy()
        for a in reversed(x):
            out=self.mul(out,y)
            out[0]=a
        return out

    def plus(self,x,y):
        unity=self.zero.copy()
        unity[0]=U
        xs,ys=[unity],[unity]
        for _ in range(self.n):
            xs.append(self.mul(xs[-1],x))
            ys.append(self.mul(ys[-1],y))
        out=self.zero.copy()
        for i,j,c in self.coeffs:
            out=self.ordinary(out,self.scale((c,0),self.mul(xs[i],ys[j])))
        return out

    def inv(self,x):
        assert x[1]!=Z
        c=self.field
        r=self.zero.copy()
        r[1]=c.divide(U,x[1])
        for i in range(2,self.n+1):
            r[i]=c.negative(c.divide(self.compose(x,r)[i],x[1]))
        assert self.compose(x,r)==self.T
        return r

    def integer(self,a,x):
        if a<0:
            return self.scale((self.p-1,0),self.integer(-a,x))
        out=self.zero.copy()
        while a:
            if a%2:
                out=self.plus(out,x)
            a//=2
            if a:
                x=self.plus(x,x)
        return out

    def basis(self):
        q=self.order
        alpha=self.scale(self.root,self.T)
        if not q.full:
            return (self.T,alpha,self.Frob,self.scale(self.root,self.Frob))
        if q.cubic:
            eta=self.inv(self.plus(self.T,self.scale(self.field.negative(self.root),self.T)))
            gamma=self.compose(self.plus(self.Frob,self.scale((self.p-1,0),self.T)),eta)
            return self.T,alpha,self.Frob,gamma
        beta=self.compose(self.inv(self.plus(self.T,self.T)),self.plus(self.T,self.Frob))
        return self.T,alpha,beta,self.scale(self.root,beta)

    def evaluate(self,coords,basis):
        out=self.zero.copy()
        for x,j in zip(coords,basis,strict=True):
            out=self.plus(out,self.integer(x,j))
        return out

    def extract(self,observe,r):
        """Observe only p^s coefficients of the unknown, using calibrated basis action."""
        c=self.field
        known=self.zero.copy()
        digit=[]; rep=(0,0,0,0)
        for s in range(r):
            k=self.p**s
            target=c.add(observe(k),c.negative(known[k]))
            b=target[1]*pow(self.root[1],-1,self.p)%self.p
            a=(target[0]-b*self.root[0])%self.p
            digit.append((a,b))
            atom=add(scale(a,ONE),scale(b,self.order.alpha))
            rep=add(rep,self.order.mul(atom,power(J,s,self.order.a,self.order.b)))
            image=self.zero.copy()
            image[k]=U
            term=self.plus(self.integer(a,image),self.integer(b,self.scale(self.root,image)))
            known=self.plus(known,term)
        return rep,known,digit


def torsion_rows(jets,m,x):
    """Point values directly over F_{p²}; output four scalar modular rows."""
    q=jets.order
    c=jets.field
    pts=[P for P in c.points() if c.scalar(m,P) is None]
    assert len(pts)==m*m
    pair=next((P,Q) for P in pts for Q in pts if
              len({c.plus(c.scalar(a,P),c.scalar(b,Q)) for a,b in product(range(m),repeat=2)})==m*m)
    coord={c.plus(c.scalar(a,pair[0]),c.scalar(b,pair[1])):(a,b)
           for a,b in product(range(m),repeat=2)}
    def alpha(P):
        if P is None: return None
        x,y=P
        return (c.mul(jets.root,x),y) if q.cubic else (c.negative(x),c.mul(jets.root,y))
    if q.cubic:
        pre={c.plus(P,c.scalar(-1,alpha(P))):P for P in pts}
        assert len(pre)==m*m
        gamma=lambda P:c.plus(c.pi(pre[P]),c.scalar(-1,pre[P]))
        maps=(lambda P:P,alpha,c.pi,gamma)
    else:
        beta=lambda P:c.scalar(pow(2,-1,m),c.plus(P,c.pi(P)))
        maps=(lambda P:P,alpha,beta,lambda P:alpha(beta(P)))
    rows=[]
    for P in pair:
        values=[f(P) for f in maps]
        result=None
        for a,R in zip(x,values,strict=True):
            result=c.plus(result,c.scalar(a,R))
        rows.extend((tuple(row),value,m) for row,value in zip(zip(*(coord[R] for R in values)),coord[result]))
    # Independent linearization check, including the output from actual point operations.
    assert all(sum(a*b for a,b in zip(row,x))%m==y for row,y,m in rows)
    return rows


def reconstruct_geometric(q,r,m,x,degree):
    jets=Jets(q,r)
    actual=jets.evaluate(x,jets.basis())
    observed=[]
    def coeff(k):
        observed.append(k)
        return actual[k]
    rep,known,digits=jets.extract(coeff,r)
    assert known==actual
    rows=q.local_rows(rep,r)
    if m>1:
        rows+=torsion_rows(jets,m,x)
    assert all(sum(a*b for a,b in zip(row,x))%modulus==y for row,y,modulus in rows)
    cl,bad=affine(rows)
    assert bad is None
    candidates,_,nodes=ellipsoid(q.Q,*cl,degree,cap=2)
    return candidates,digits,observed,nodes
