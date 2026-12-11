# Minimal sets of raw moments

The unique inclusion-minimal sufficient set \(S\) has cardinality
\[
|S|=\sum_{J\subseteq[d]}\binom{k-1}{|J|}\prod_{i\in J}e_i\prod_{i\notin J}q_i .
\]
There are \(q_i\) exponents at zero cost and \(e_i\) at each attainable positive cost. For a chosen set of positive-cost directions \(J\), the partial sums of the positive costs form an arbitrary strictly increasing selection of \(|J|\) integers at most \(k-1\). At \(q=(2,2)\), \(k=2\), there are 8 measurements in \(S\), 9 in the least rectangular prefix and 10 through the least sufficient total degree.

If input measures are supported on the canonical representatives \(\prod_i[0,q_i)\), the minimum is \(\prod_i q_i\), realized by standard-box moments. Their matrix is a tensor product of triangular binomial matrices with ones on the diagonal. Cardinality over \(\mathbf Z/p^k\) proves the matching lower bound even for arbitrary scalar measurements of the same output size. For arbitrary measures direct coset mass queries attain the same information lower bound. The larger minimum above measures the cost of using individual raw moments.
