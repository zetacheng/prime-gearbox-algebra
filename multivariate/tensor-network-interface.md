# Optional tensor interface

At fixed finite resolution the moment reduction is a linear combination of products of univariate residue columns. It can be encoded with diagonal index copies and one local table per coordinate, using the same coefficient ring \(\mathbf Z/p^k\). For arbitrary mixed moments the needed input slots are exactly the surviving support. A literal rectangular input tensor at \(q=(2,2),k=2\) has 9 slots, and omitting the provably dead corner leaves 8 slots. This encoding comparison is relative to a declared dense representation. A classical sparse group-ring implementation can make the same omission.

For collision and resource systems, encode the local carry constraints by finite factors once the reachable states are bounded. The size depends on the moduli, states and local table entry complexity. Results here use finite sums and classical polynomial or group-ring arithmetic. PGA-019 is optional background, and no external contraction bound is used.
