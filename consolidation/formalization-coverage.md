# Lean formalization coverage

| Level | Meaning applied to the stated mathematical claim |
| --- | --- |
| L0 | Written proof only. A nearby Lean declaration checks no defining mathematical content of this claim. |
| L1 | Finite examples or certificate arithmetic verified for concrete inputs. |
| L2 | General supporting algebra, combinatorics, or arithmetic proved. The defining geometric, analytic, or algorithmic theorem is written. |
| L3 | Precisely stated conditional Lean interface. A substantive premise in the named declaration supplies the missing mathematical content. |
| L4 | The exact claim in the stated mathematical model is proved in Lean. This includes specific finite-list or abstract-set theorems where that is the entire claim. |

Coverage refers to a statement, independent of how many declarations import its file. A textbook assumption or a typeclass such as associativity does not automatically reduce a proof to L3. An assumed conclusion, metric inequality, model realization or observation-compatibility condition is different. The following table enumerates substantive inputs where the interface can be mistaken for the arithmetic theorem.

| Lean declaration or family | Supplied mathematical content | What is checked and highest honest claim |
| --- | --- | --- |
| `Resources.score_from_rounding`, `price_certificate` (all names have namespace PGA) | Candidate floor/rounding bounds or prices and their feasibility/inequalities are input | Finite estimate or weak arithmetic certificate L2/L3. Real feasibility, strong duality and the asymptotic envelope are written. |
| `Interference.modular_depth_certificate` as a depth interface; `orbit_multiple_vanishes`, `orbit_layer_exact`, `orbit_factor_dvd` | Supplied normalized residue test, orbit multiplicity, remainder divisibility or orbit/stabilizer factorization, respectively | Elementary modular conclusion; no valuation minimum, orbit enumeration or optimizer found by Lean. L2, conditional interface L3 when used as a valuation statement. |
| `normalized_scalar_action`, `jet_*slot*`, `first_band_one_small`, `cubic_grouped_composition` | Actual formal-group model, allowed degree pattern and coefficients from the geometric chart are prior written inputs | Scalar law from supplied compatibility or numerical/degree identities L2. The geometric breakpoint and cubic spectrum are L0. |
| `combined_observations_separate`, `bounded_jet_budget` | Positivity, joint torsion-jet degree divisibility, degree bound, and their relation to distinct endomorphisms | Contradiction from supplied arithmetic budget L3. No formal geometric separation. |
| `minimum_norm_separation`, `verified_feasible_unique` | `model` gives the separating metric bound; `sep` already gives uniqueness for any feasible pair | L3 interfaces. Exact kernel minima, lattice reconstruction and arithmetic observation models are written. |
| `observation_translate`, `precision_swap_context`, `ordered_context_quotient` | Supplied subtraction compatibility or operation/congruence preservation; no order identification or valuation of the actual commutator | L4 only for each stated algebraic implication, L2 as support for the arithmetic reconstruction/reordering claims. |
| `two_observation_separation`, `same_observation_after_word` | Admitted maps and stable/recoverable keys are given, or agreement after every word is the premise | L3 for arithmetic compression/application. In contrast, the arbitrary-transition set quotient's stability and coarseness are proved outright by `same_future_stable`, `same_future_coarsest` and the quotient descent statements (L4 for that set theorem). |
| `joint_kill_iff_observe` | `reflDiff` supplies the zero-difference/equality equivalence for each coordinate | Aggregation/interface L3; there is no Selmer interpretation. |
| `finite_observation_kernel_monotone`, `finite_observation_kernel_stabilizes`, `future_identity_from_kernels` | Monotonicity follows from the definition; stabilization and future identity require an already-known adjacent equality `h` | L4 for the recursive inclusion, L3 stabilization/future use. No dimension/rank stabilization bound or arithmetic Selmer linearity is established. |
| `descendedPairing`, `descended_pairing_agrees`, `repeated_pairing_invisible` | `hleft`/`hright` give left/right invariance; `h` gives a zero pairing against every input | L3 pairing interface. No Cassels pairing theorem or radical computation for a Selmer object. |
| `reichardt_numeric_spot_check`, `cassels_dyadic_numeric_spot_checks` | Explicit numerals, no curve data structures | L1 only. Historical names remain aliases. |
| `towerObservationDown`, `tower_observation_compatible`, `tower_separates_if_some_level` | Adjacent observation compatibility or a distinguishing level is already supplied | Functional transport L2 and separation implication L3. No completed inverse limit, module invariant, or control theorem. |
| `modular_shift_precision`, `mixed_degree_bound`, `mixed_degree_witness` | Monotone charges or bounded component slopes are inputs | Integer comparisons L2. No monomial content identification or sharp group-ring moment theorem. |
| `reconstruction_coordinate_unique`, `hadamard_numerator_squared` | A bound and modular congruence are inputs to integer uniqueness; the Hadamard identity is proved on integer pairs | L4 for isolated integer claims, L2 for the amplitude package. The cyclotomic bound and ramified tests are L0. |
| `TensorNetworks` finite transfer and regrouping | Factor lists, coefficients and model are supplied; no correctness of an external contractor is assumed or proved in Lean | L2 for the network claims. The profile lift, symmetric-power formula and Appendix D complexity statement are written. |
