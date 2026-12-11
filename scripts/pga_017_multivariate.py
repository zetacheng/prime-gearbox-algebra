"""Exact mixed moment reconstruction, finite observation counts and models."""

from itertools import product
from math import comb, prod

from pga_016_towers import group_moment_column, power_mod


def cyclic_parameters(p,n):
    q=p**n
    return q,q-q//p if n else 0


def monomial_cost(exponent,q,e):
    if exponent<q:
        return 0
    if not e:
        return None
    return (exponent-q+e)//e


def surviving_indices(p,levels,k):
    """Yield only surviving monomials, charging a joint p-adic budget."""
    parameters=[cyclic_parameters(p,n) for n in levels]

    def visit(i,budget):
        if i==len(parameters):
            yield ()
            return
        q,e=parameters[i]
        for cost in range(budget+1 if e else 1):
            low=0 if not cost else q+(cost-1)*e
            high=q+cost*e
            for alpha in range(low,high):
                for tail in visit(i+1,budget-cost):
                    yield (alpha,*tail)
    return visit(0,k-1)


def minimal_count(p,levels,k):
    params=[cyclic_parameters(p,n) for n in levels]
    elementary=[1]+[0]*len(params)
    for i,(q,e) in enumerate(params):
        for j in range(i+1,-1,-1):
            elementary[j]=q*elementary[j]+(e*elementary[j-1] if j else 0)
    return sum(a*comb(k-1,j) for j,a in enumerate(elementary) if j<k)


def surviving_by_box(p,levels,k):
    params=[cyclic_parameters(p,n) for n in levels]
    box=product(*(range(q+(k-1)*e) for q,e in params))
    return (exponent for exponent in box
            if sum(monomial_cost(j,q,e) for j,(q,e) in zip(exponent,params,strict=True))<k)


def masses_from_moments(p,levels,k,moments,polynomial=False):
    """Transform arbitrary compatible moment data on the minimal support."""
    mod=p**k
    shape=[p**n for n in levels]
    out={x:0 for x in product(*(range(q) for q in shape))}
    columns={}
    for alpha,weight in moments.items():
        if not weight:
            continue
        for i,j in enumerate(alpha):
            if (i,j) not in columns:
                columns[i,j]=(power_mod([-1,1],j,
                              [-1]+[0]*(shape[i]-1)+[1],mod)
                              if polynomial else group_moment_column(p,levels[i],j,mod))
        for x in out:
            value=prod(columns[i,j][r] for i,(j,r) in enumerate(zip(alpha,x,strict=True)))
            out[x]=(out[x]+weight*value)%mod
    return out


def direct_moments(masses,indices,modulus):
    return {alpha:sum(weight*prod(comb(a,j) for a,j in zip(x,alpha,strict=True))
                      for x,weight in masses.items())%modulus for alpha in indices}


def join_length(p,k,n1,n2,v=0):
    return k*p**min(n1,n2+v)


def subset_polynomial(c,x):
    return sum(a*prod(q for i,q in enumerate(x) if S>>i&1)
               for S,a in enumerate(c))


def recover_subset_coefficients(points, evaluate):
    """Multiaffine interpolation at independently chosen distinct nodes."""
    from fractions import Fraction

    d=len(points)
    values={tuple(z):Fraction(evaluate(z)) for z in product(*points)}
    for j,(a,b) in enumerate(points):
        for x in list(values):
            if x[j]!=a:
                continue
            y=(*x[:j],b,*x[j+1:])
            v,w=values[x],values[y]
            values[x]=(b*v-a*w)/(b-a)
            values[y]=(w-v)/(b-a)
    return [values[tuple(nodes[S>>i&1] for i,nodes in enumerate(points))]
            for S in range(1<<d)]


def marginal(x,axis,q):
    return tuple(sum(w for z,w in x.items() if z[axis]==i) for i in range(q))


def collision_radius(m):
    return 4*((m+1)//2)**2
