# RH PR #64 provenance for PGA-001

**[V] Snapshot comparison.** PGA initialization [PR #1](https://github.com/zetacheng/prime-gearbox-algebra/pull/1) is PGA-000 in the research numbering, regardless of its original title. This round uses its pinned head `2c17d0e48b364ab60bf637f5830327d201fa0647`. The earlier archive remains intact.

The four archived files were compared with [RH PR #64](https://github.com/zetacheng/riemann-zeros-angles-radii/pull/64) using file blob IDs. They match the stated source `82d10574a2c9b280109f9b370c99ddba846a1f41`. The latest visible RH head and Claude's reported review revision is [`6dbd4e34794913da8a0ce87de139a9a7567d43b2`](https://github.com/zetacheng/riemann-zeros-angles-radii/commit/6dbd4e34794913da8a0ce87de139a9a7567d43b2). No later independent approval for that revision was found in the PR's GitHub review record. Both upstream PRs were open at inspection.

| Source file | Earlier archive blob | Current RH head blob |
| --- | --- | --- |
| Contribution log | `6aa4c09d7c39433d8fba3cc0229a5b5f2dd05edc` | Same |
| Literature map | `143843519e85dabdf34956e7a0b926701cc593c2` | `bcf8d038ea73df7d414f57b456f2b9e35c79c805` |
| P1 verifier | `02f81723c9c26c68a1960b4e73fa8c6c46f460ca` | Same |
| P1 expected output | `1c2b42a597d055b787a5a7a2062ed4512b2a9db2` | Same |

The updated literature map records that P1 is proved and tested, limits its tie exclusion to the minimum valuation, uses the standard determinant expansion and reiterates that the critical-valuation witness is outside the theorem. The proof and the counterexamples are retained. The source contribution log (in particular entry 607) and PR description retain the historical stronger wording on ties. Use the revised note in this directory for the theorem scope. The unchanged [full contribution log](../rh-pr64/CONTRIBUTIONS_LOG.md) is carried through the parent branch.

The unchanged [verifier](../rh-pr64/scripts/claude_pga_p1_check.py) and [output](../rh-pr64/explorations/prime-gearbox-algebra-p1-output.txt) remain in the original archive. The verifier imports `F` from the original [helper](scripts/claude_t1_composite_inputs.py), added here byte-for-byte from the same RH head (blob `f35fa7daea78f1f9b795c0d663527fbe228c8339`). This makes the archived P1 check runnable without the original repository using the command in the project README. Its run reproduced the archived output byte-for-byte. The original RH repository was read only.
