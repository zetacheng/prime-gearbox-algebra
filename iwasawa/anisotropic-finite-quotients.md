# Anisotropic quotient lengths

Put \(I=(p^k,\omega_{n_1},\ldots,\omega_{n_d})\) and \(q_i=p^{n_i}\). The quotient of \(\Lambda_d\) is the group ring over \(\mathbf Z/p^k\) on \(\prod_i C_{q_i}\); hence all finitely generated module reductions are finite. Length over \(\mathbf Z_p\) is the base-\(p\) log of cardinality.

| Module | Exact length |
| --- | --- |
| \(\Lambda_d\) | \(k\prod_i q_i\) |
| \(\Lambda_d/(p^a)\) | \(\min(a,k)\prod_i q_i\) |
| \(\Lambda_d/(T_i)\) | \(k\prod_{j\ne i}q_j\) |
| \(\Lambda_d/(T_i,T_j)\), \(i\ne j\) | \(k\prod_{h\ne i,j}q_h\) |
| \(\Lambda_d/(p^a,T_i)\) | \(\min(a,k)\prod_{j\ne i}q_j\) |
| \(\Lambda_d/(T_i-p)\) | \(\min(k,v_p((1+p)^{q_i}-1))\prod_{j\ne i}q_j\) |
| \(\Lambda_d/(\gamma_2-\gamma_1^{p^v})\) | \(k p^{\min(n_1,n_2+v)}\prod_{j>2}q_j\) |

The first five rows follow by a monic basis and specialization. In the sixth row substitute \(T_i=p\). Its valuation is \(1+n_i\) for odd \(p\), and at \(p=2\) is \(1\) for \(n_i=0\) or \(2+n_i\) for \(n_i\ge1\), by the usual power lifting identity. In the last row \(v\ge0\). Eliminate \(\gamma_2\); remaining powers of \(\gamma_1\) are subject to two periods \(p^{n_1}\) and \(p^{n_2+v}\), whose gcd is the asserted order. More general fixed integral linear group relations can be combined with the period matrix and evaluated by Smith normal form. Direct sums add lengths.
