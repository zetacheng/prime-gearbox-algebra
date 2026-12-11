# Finite arithmetic tensor networks

Fix a commutative semiring R, finite variable set V with nonempty finite index sets D_v, a boundary B ⊆ V, and a list of factors T_i with scopes S_i ⊆ V. The tensor at a boundary assignment b is the sum over extensions x of b of the product of T_i(x restricted to S_i). Empty sums and products mean 0 and 1. A variable in no scope still contributes its domain size if internal. Scopes can be supplied as tables or as exact uniformly evaluable functions. Table sizes are products of the individual domain sizes.

An edge-only representation uses a copy of each variable per incidence, joined by an equality tensor, with a further port for a retained variable. For a variable with no incident factor, a unary all-ones factor supplies the same convention. Equality can be split into a tree of ternary equalities. Each edge assignment surviving these tests extends its original assignment uniquely.

Eliminate an internal variable by multiplying the factors mentioning it and summing that variable out. A variable with no incident factor uses an empty product. Distributivity moves factors independent of the variable outside the inner sum. Induction proves that every elimination ordering gives the same boundary tensor. Permuting summation is also legal in any semiring with commutative addition when the order of products is explicitly preserved.

This is the usual finite sum-product model. [Boundary operations](boundary-composition.md) · [Coefficient domains](coefficient-domains.md) · [Ordered evaluation](noncommutative-networks.md)
