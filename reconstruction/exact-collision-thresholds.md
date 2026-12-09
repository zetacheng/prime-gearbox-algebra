# Collision thresholds and computed gaps

**[V]** Minimize the midpoint expression over nonzero kernel displacements. With a witnessed upper bound \(U\), only displacements of norm \(\le4U\) and the corresponding bounded midpoint search are necessary. A witness is always \((0,\delta)\) for any nonzero kernel vector. This yields a complete finite algorithm, not a bit-polynomial claim for threshold computation. Given a nonzero shortest \(\delta\) with \(\delta/2\in O\), \(D_{\rm collision}=\lambda_Q/4\). This occurs for either CM model with even \(m\) by \(m\pi^r\). For \(j=1728\), odd \(m,r\), the PGA-011 same-trace family gives \(D_{\rm collision}=(m^2p^r+1)/4=\lceil\lambda_Q/4\rceil\).

| Curve, \(p,m,r\) | \(\lambda_Q\) | \(\lceil\lambda_Q/4\rceil\) | Exact collision |
| --- | ---: | ---: | ---: |
| \(j=1728,\ 3,1,1\) | 3 | 1 | 1 |
| \(j=1728,\ 7,3,1\) | 63 | 16 | 16 |
| \(j=0,\ 5,1,1\) | 5 | 2 | 2 |
| \(j=0,\ 11,1,1\) | 11 | 3 | 4 |
| \(j=1728,\ 7,1,2\) | 49 | 13 | 14 |
| \(j=0,\ 5,2,1\) | 20 | 5 | 5 |

Every row is verified both by the displacement-midpoint search and by hashing observation classes of the bounded original norm ball. Thus at \((j=0,p=11,m=1,r=1)\), degree 3 is still injective even though the universal norm-divisibility test is inconclusive. These finite certificates do not conjecture the entire threshold function.
