# Research roadmap
PGA is independent of RH. P1 is a proved elementary result in the archived source; P2–P4 are open research questions, not theorems.
- Foundations (F1): coefficient rings, digit normalization, filtered algebra, comparison with Witt vectors.
- Arithmetic (P2): separate carries, valuation ties and residue cancellation; enumerate small orbit cases and determinant permutations.
- Dynamics (P3/P4): functional equations, Frobenius lifts, coupled teeth and semilinear slopes; distinguish characteristic zero from characteristic p.
- Computation (P5): superposition, composition, shared intermediate computations and compression; compare exact outputs and bit complexity with standard algorithms, including preprocessing and memory.
- Elliptic curves (E1): formal groups, endomorphisms, point operations, comparison with existing methods and defensive cryptographic security analysis on public toy curves. No assumed speedup or security break.
Milestones: F1 independent review; Lean and exact regression setup; P2 enumeration; P3/P4 tests; P5 benchmarks; E1 comparison. Each milestone gets a separate PR.
PGA-000 is the initialization PR #1. [PGA-001](explorations/pga-001-assessment.md) establishes finite carries, the labelled toric model, Frobenius and rotation laws, and a preliminary P5 composition law. Its [source verification](archive/rh-pr64-reviewed/README.md) preserves the distinct RH revisions.

PGA-002 targets P2 in the actual uniform-coefficient family. Stage the single-variable critical-boundary regression, then run size-two and size-three orbit tests with mixed powers. Retain additive valuation, least-term multiplicity and leading residue at every fiber, and audit the polynomial and determinant layers separately. Retain P3/P4 as hypotheses and defer benchmarking claims until an alternative exact algorithm and baseline are defined.
