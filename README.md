# Prime Gearbox Algebra (PGA)
Independent mathematical research launched 2026-12-07. RH is an optional application, not a required objective.

See [roadmap](ROADMAP.md), [review protocol](CONTRIBUTING.md), [credits](CONTRIBUTIONS_LOG.md), [F1](foundations/F1.md), and [archived RH PR64](archive/rh-pr64/explorations/prime-gearbox-algebra-literature-map.md). P1 is established elementary mathematics; P2–P5 and proposed new structures remain research questions.

[PGA-001 assessment](explorations/pga-001-assessment.md) · [PGA-000 and RH source verification](archive/rh-pr64-reviewed/README.md)

## Reproduce the PGA-001 checks

Run with the checked-in Lean toolchain and Python 3.10 or later. The Lean package uses bundled Std without external dependencies.

```sh
lake build
python3 scripts/verify_lean.py
python3 scripts/pga_001_exact.py > /tmp/pga-001-exact.txt
diff -u explorations/pga-001-exact-output.txt /tmp/pga-001-exact.txt
PYTHONPATH=archive/rh-pr64-reviewed/scripts python3 archive/rh-pr64/scripts/claude_pga_p1_check.py > /tmp/pga-001-p1.txt
diff -u archive/rh-pr64/explorations/prime-gearbox-algebra-p1-output.txt /tmp/pga-001-p1.txt
```

## PGA-002

[Collision and resource assessment](explorations/pga-002-assessment.md) · [RH collision archive](archive/rh-collision/README.md) · [Five research pillars](ROADMAP.md)

```sh
lake build
python3 scripts/verify_lean.py > /tmp/pga-002-lean.txt
diff -u explorations/pga-002-lean-audit.txt /tmp/pga-002-lean.txt
python3 scripts/pga_002_exact.py > /tmp/pga-002-exact.txt
diff -u explorations/pga-002-exact-output.txt /tmp/pga-002-exact.txt
python3 scripts/verify_rh_collision_archive.py > /tmp/pga-002-rh.txt
diff -u explorations/pga-002-rh-reproduction.txt /tmp/pga-002-rh.txt
```

## PGA-003

[Arithmetic interference and theorem inventory](explorations/pga-003-assessment.md) · [Rotation cancellation examples](dynamics/symmetry-induced-cancellation.md)

~~~sh
lake build
python3 scripts/verify_lean.py > /tmp/pga-003-lean.txt
diff -u explorations/pga-003-lean-audit.txt /tmp/pga-003-lean.txt
python3 scripts/pga_003_exact.py > /tmp/pga-003-exact.txt
diff -u explorations/pga-003-exact-output.txt /tmp/pga-003-exact.txt
~~~

## PGA-004

[Rotation–resource assessment](explorations/pga-004-assessment.md) · [All-level ternary theorem](dynamics/odd-prime-parameter-family.md) · [PGA-005 composition interface](explorations/pga-004-theta-transfer.md)

~~~sh
lake build
python3 scripts/verify_lean.py > /tmp/pga-004-lean.txt
diff -u explorations/pga-004-lean-audit.txt /tmp/pga-004-lean.txt
python3 scripts/pga_004_exact.py > /tmp/pga-004-exact.txt
diff -u explorations/pga-004-exact-output.txt /tmp/pga-004-exact.txt
~~~

## PGA-005

[Arithmetic superposition assessment](explorations/pga-005-assessment.md) · [Higher-precision digit automaton](computation/compressed-representations.md) · [Comparable benchmarks](computation/benchmark-results.md)

~~~sh
lake build
python3 scripts/verify_lean.py > /tmp/pga-005-lean.txt
diff -u explorations/pga-005-lean-audit.txt /tmp/pga-005-lean.txt
python3 scripts/pga_005_exact.py > /tmp/pga-005-exact.txt
diff -u explorations/pga-005-exact-output.txt /tmp/pga-005-exact.txt
python3 scripts/pga_005_benchmark.py
~~~

PGA-006 connects normalized scalar action to actual elliptic formal groups and proves a sharp divisibility and leading-residue law at the breakpoints of iterated multiplication. It also records a ramified counterexample, exact elliptic logarithm queries and the limitations of transferring earlier gearbox cancellation. [PGA-006 assessment](explorations/pga-006-assessment.md)

PGA-007 formalizes inverse fibers, proves bounded resource and modular reconstruction criteria, and implements exact fixed-parameter inverse counting and witness recovery. The multi-prime divisor-sum interface prepares PGA-008. [PGA-007 assessment](explorations/pga-007-assessment.md)

PGA-008 develops exact multi-prime aliquot transitions, simultaneous fixed-support cancellation depths, explicit fixed-template common-core search bounds and finite-cycle certificates. [PGA-008 assessment](explorations/pga-008-assessment.md)

PGA-009 reconstructs the elliptic breakpoint law, gives exact fixed-degree and weighted ramified laws, and proves growing finite cancellation at fixed degree in a fixed elliptic parameter. [PGA-009 assessment](explorations/pga-009-assessment.md)

PGA-010 extends the ordered framework to explicit supersingular quaternionic endomorphisms, with complete normalization in two letters, exact local commutator depths and the corresponding lowest formal degrees. [PGA-010 assessment](explorations/pga-010-assessment.md)

PGA-011 proves effective embedded-lattice and order gluing with supplied local input, sharp finite jet and torsion separation for actual supersingular endomorphisms, and exact restricted descent certificates. [PGA-011 assessment](explorations/pga-011-assessment.md) · [Consolidated theorem inventory](explorations/pga-001-to-011-consolidated-theorem-inventory.md)

PGA-012 reconstructs bounded endomorphism coordinates in supplied quaternion orders, using exact full observation kernels, sparse calibrated formal coefficients, and affine norm feasibility. [PGA-012 assessment](explorations/pga-012-assessment.md)

## Global arithmetic interference

[PGA-013](explorations/pga-013-assessment.md) gives exact local-to-global interference identities, sharp exponent return costs, forced prime support in return families and a restricted ABC-type inequality. [Definitions](global-arithmetic/definitions.md) · [Minimum height](global-arithmetic/minimum-height-cost.md) · [Benchmark](global-arithmetic/benchmark-results.md)

## Noncommutative quotient dynamics

[PGA-014](explorations/pga-014-assessment.md) proves optimal finite quaternion observation quotients for specified action families, with exact local structure, orbit lifts, bounded-height separation and order-preserving contraction. [Definitions](noncommutative/quotient-dynamics/definitions.md) · [Compression theorem](noncommutative/quotient-dynamics/arithmetic-compression.md) · [Benchmarks](noncommutative/quotient-dynamics/benchmark-results.md)

## Selmer reconstruction

[PGA-015](explorations/pga-015-assessment.md) records exact Selmer-label reconstruction from selected local bits, the contrast between two first Cassels pairings, and height-bounded rational reconstruction. [Descent certificates](local-global/selmer/descent-matrices.md) · [Global obstructions](local-global/selmer/cassels-tate-pairing.md)

## Compatible Iwasawa observations

[PGA-016](explorations/pga-016-assessment.md) proves finite-to-infinite observation criteria, a controlled size law for minimal observation modules and sharp moment windows for bounded cyclotomic measures. [Information growth](iwasawa/information-growth.md) · [Measure thresholds](iwasawa/amice-transform.md) · [Benchmarks](iwasawa/benchmark-results.md)

## Multivariate arithmetic

[PGA-017](explorations/pga-017-assessment.md) gives exact mixed-moment thresholds and minimal raw measurement sets, anisotropic quotient lengths, and sharp finite torsion separation on a known genus-two endomorphism lattice. [Moment reconstruction](multivariate/moment-reconstruction.md) · [Finite quotient lengths](iwasawa/anisotropic-finite-quotients.md) · [Polarized separation](applications/abelian-varieties/finite-observation-separation.md)

## Arithmetic interference computing

[PGA-018](explorations/pga-018-assessment.md) develops exact precision-aware group-ring evaluation and finite cyclotomic certificates for restricted quantum amplitudes. [Certified elimination](interference-computing/certified-elimination.md) · [Amplitude arithmetic](quantum-correspondence/algebraic-amplitudes.md) · [Matched classical comparisons](interference-computing/benchmark-results.md)

## Independent review consolidation

The [correction ledger](consolidation/correction-ledger.md) records the exact reviewed heads and open findings. The [theorem inventory](consolidation/theorem-inventory.md) and [Lean coverage register](consolidation/formalization-coverage.md) distinguish full finite-model proofs, formal interfaces, tested arithmetic and written proofs. See the [dependency and conflict plan](consolidation/merge-plan.md) before integration.

## Arithmetic tensor networks

[PGA-019](explorations/pga-019-assessment.md) gives finite weighted PGA contractions, a normalized residue semiring, exact orbit transfer and a conditional interface to a dyadic Boolean-edge theorem. [Definitions](tensor-networks/definitions.md) · [Benchmark](tensor-networks/benchmark-results.md) · [Source and novelty review](explorations/pga-019-literature-review.md)

## PGA-020

[Sparse formal jets](explorations/pga-020-assessment.md) gives a direct finite-field coefficient algorithm for explicit endomorphism maps in the two CM test models. It records exact controls, chart dependence and conversion limits. Independent review is pending.
