"""Exact polynomial, cyclic group ring and finite length calculations."""

from math import comb


def vp(x, p):
    if not x:
        return None
    depth = 0
    while x % p == 0:
        x //= p
        depth += 1
    return depth


def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out


def reduce_monic(poly, f, modulus):
    if len(f)<2 or f[-1]!=1:
        raise ValueError("positive-degree monic polynomial required")
    d=len(f)-1
    a=[x % modulus for x in poly] + [0]*max(0,d-len(poly))
    for i in range(len(a)-1,d-1,-1):
        for j,c in enumerate(f[:-1]):
            a[i-d+j]=(a[i-d+j]-a[i]*c)%modulus
    return a[:d]


def power_mod(base, index, f, modulus):
    out=[1]
    while index:
        if index&1:
            out=reduce_monic(mul(out,base),f,modulus)
        index//=2
        if index:
            base=reduce_monic(mul(base,base),f,modulus)
    return reduce_monic(out,f,modulus)


def omega(p,n):
    q=p**n
    return [0]+[comb(q,j) for j in range(1,q+1)]


def cokernel_length(rows,p,k):
    """Diagonalize a square presentation over Z/p^k by unit operations."""
    mod=p**k
    a=[[x % mod for x in row] for row in rows]
    d=len(a)
    result=0
    for r in range(d):
        candidates=[(vp(a[i][j],p),i,j) for i in range(r,d) for j in range(r,d) if a[i][j]]
        if not candidates:
            return result+(d-r)*k
        v,i,j=min(candidates)
        a[r],a[i]=a[i],a[r]
        for row in a:
            row[r],row[j]=row[j],row[r]
        pv=p**v
        inverse=pow(a[r][r]//pv,-1,mod)
        a[r]=[x*inverse%mod for x in a[r]]
        for i in range(r+1,d):
            factor=a[i][r]//pv
            a[i]=[(x-factor*y)%mod for x,y in zip(a[i],a[r],strict=True)]
        # Clearing the pivot row by column operations leaves the lower block unchanged.
        result+=v
    return result


def distinguished_length(f,p,n,k):
    d=len(f)-1
    modulus=p**k
    w=power_mod([1,1],p**n,f,modulus)
    w[0]=(w[0]-1)%modulus
    return cokernel_length([reduce_monic([0]*j+w,f,modulus) for j in range(d)],p,k)


def certified_rectangle(f,p,n,k):
    d=len(f)-1
    if d<1 or f[-1]!=1 or any(x % p for x in f[:-1]):
        raise ValueError("positive-degree distinguished polynomial required")
    required,capacity=0,1
    while capacity<d:
        required+=1
        capacity*=p
    return d*k if n>=k-1+required else None


def group_moment_column(p,n,j,modulus):
    """Coefficients of (g-1)^j in the cyclic generator basis."""
    q=p**n
    out=[0]*q
    for i in range(j+1):
        out[i%q]=(out[i%q]+(-1)**(j-i)*comb(j,i))%modulus
    return out


def compatibility_reduce(values,q,modulus):
    out=[0]*q
    for i,a in enumerate(values):
        out[i%q]=(out[i%q]+a)%modulus
    return out


def torsion_layer_lengths(exponents,power,divisible=0):
    return sum(min(e,power) for e in exponents)+divisible*power
