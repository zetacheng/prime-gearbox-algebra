# Computational dynamics

The reference implementation takes certified small positive inputs, factors by exact trial division, evaluates divisor sums by geometric products, and factors each successor only when a full next configuration is requested. The local query reports a precise valuation when visible, otherwise a lower bound at its available precision. Input zero is a terminal symbol outside the factorization domain. Internal tests verify terminal, escaping and preperiodic states independently of the factor reconstruction.

For a global finite interval we used a proper-divisor addition sieve and a smallest-prime-factor sigma recurrence. They return identical integer successor arrays before graph traversal. No per-successor factorization is needed when only bounded integer cycles are requested. The equal-output benchmark includes array construction and complete cycle identification; reported stage timings for a representative single step distinguish input factorization, sigma, coupling, residues and output factorization.

For constructions use the shifted-product fiber where it exists, or the exact rational prefix recursion with full primality and collision checks. It is legitimate to filter precomputed affine valuation rows with earlier inverse tools, but the full construction constraints involve nonlinear prime products. [Code](../../scripts/pga_008_dynamics.py)
