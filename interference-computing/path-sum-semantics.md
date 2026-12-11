# Compositional path sums

For fixed endpoints the \((y,x)\) entry of \(A_L\cdots A_1\) is the sum over intermediate labels of \(A_L(y,x_{L-1})\cdots A_1(x_1,x)\). Prove this by induction on the number of transitions using distributivity. A cut through a layer expresses the result as the sum of suffix entries times prefix entries. This justifies finite dynamic programming, parallel-edge folding, and grouping any intermediate matrix chain with the same ordered product. Over commutative coefficients parallel independent systems use tensor products, and fixed-time composition respects disjoint tensor factors. Noncommutative coefficients require a specified global product order or separate commuting embeddings.

Grouping due to a state equivalence requires well-defined induced transitions and observations. Standard weighted automata, algebraic branching programs, transfer matrices and factor graphs already encompass the ordinary finite recurrence.
