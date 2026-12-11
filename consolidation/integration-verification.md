# Final integration verification

| Item | SHA |
| --- | --- |
| Main base at verification | 5b264a6d2d7c6a7f6e72fcb4ca2d3b0bc6a965d8 |
| First integration parent, PR #29 | 24479ba39ba72b5dbbe5beedd11d0053355476ea |
| Second integration parent, PR #28 | 005fa410a593c12f2179a184252b40cbcec603c9 |
| Common ancestor, PGA-012 | ac981c62d5702371c5b3dd1831544e1e078c46db |
| Independent temporary rehearsal tree reported in #29 | 494cc9e088dd44cf368319c673c5827201d2c154 |
| Reconstructed union before audit reconciliation | 16efab1dade86708134699b6b6c30398a8a7271f |
| Published integration merge commit | 46d46e94d04cc8aebdbec78fe005693833d18d92 |
| Published integration merge tree before this evidence note | 3795c1aa0630d6b6f62569d2aaa78463a2135494 |

The rehearsal tree is a temporary object unavailable by SHA in this clone or via the remote. We compared the reconstructed union against both pinned parent trees and the assembly properties in the independent review. The five conflicts, zero missing inherited files, declaration counts and two additive audit differences were reproduced. The final PR pins the exact submission head and tree, including this evidence note. The evidence child changes Markdown only.

Outside the five conflict paths and the consolidated evidence files, inherited blobs and modes match the parent contributions. Where the parents differed without a conflict, the other version matches the common ancestor. No inherited path was deleted. The file comparison confirmed 55 untouched inherited exploration TXT/JSONL files, including the parental audit goldens and archived exact certificate outputs. The Lean theorem sources and exact test scripts are byte-identical to the corresponding reviewed lane contributions.

## Replay and audit

- The pinned Lean 4.19.0 archive SHA256 matched and the clean full build succeeded.
- The integrated audit is the exact union of the parent inventories. The 260/20 and 198/15 parent inventories share 185 declarations and 14 test files, giving **273 declarations / 21 isolated regression files**. Every integrated declaration passes the original axiom allowlist of propext, Classical.choice and Quot.sound. Source checks found no sorry, admit, axioms, native_decide, unsafe, partial def or opaque declarations in the theory and test directories.
- The complete integrated audit matches the new golden byte-for-byte. Both parent golden reports are unchanged. The workflow projects the actual live integrated report onto each parent's declaration and test keys and compares both projections byte-for-byte against the historical reports. It rejects missing, unexpected and duplicate keys. Negative controls confirmed rejection of a removed declaration and detection of a changed axiom dependency.
- The full CI build, audit and reproduction steps passed **53/53 executable commands locally** after the pinned toolchain setup. All 20 exact arithmetic generators and their 23 golden comparisons passed, as did all three Lean audit golden comparisons. The GitHub Actions results for the identical verification inputs are attached to the final PR head. The independent rehearsal's 49/51 and two expected old-audit mismatches remain historical observations.

See the [27 review records](review-snapshot.json), [resolutions and publication gates](correction-ledger.md), [L0–L4 coverage register](formalization-coverage.md), and [merge plan](merge-plan.md). Independent PASS comments on #28 and #29 apply to those exact heads. The combined candidate requires its own independent review. The research freeze and owner approval requirement remain active.
