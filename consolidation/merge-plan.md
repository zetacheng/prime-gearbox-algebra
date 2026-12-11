# Dependency-safe consolidation plan

This is a review and integration plan during the research freeze. Authorization to merge must be separate. Review comments and test success are distinct from approvals.

The live chain is #1 → #2 → #3 → #4 → #8 → #9 → #10 → #15 → #16 → #17 → #18 → #19 → #20 → #22 → #23 → #24 → #25 → #26 → #27. PGA-019 #21 forks at #20 (the exact PGA-012 head ac981c62d5702371c5b3dd1831544e1e078c46db). The two corrections each follow their respective reviewed heads. #21 is optional for #22–#27.

When both independent audits and owner authorization are available, retain the PR commits while landing each verified base before its dependent head. Before retargeting a nested PR to main, check that the pinned old base is an ancestor of the target and that the resulting diff contains only the intended round. If squash or rebase removes those ancestors, rebuild the dependency stack deliberately, record each old/new SHA and re-run CI and re-review on changed heads. The publication-facing consolidation corrections follow #27. Integrate the reviewed #21 branch and its corrective delta with the completed linear stack only after the five conflict resolutions below have been checked. A possible alternative is an owner-authorized integration PR from both corrected tips, subject to the same resolved-tree validation.

Roadmap PRs #7 and #14 should be offered for closure as superseded after owner disposition. Their roadmap rows and approval paragraphs already occur at the #27 head. Cherry-picking those diffs would duplicate those records.

## Five tested conflict paths

A Git merge-tree dry-run between the exact reviewed #27 and #21 tips found these five conflicted paths and no other conflicted paths. The dry-run did not update a branch or apply a merge.

| Path | Resolution invariant |
| --- | --- |
| .github/workflows/pga.yml | Maintain the SHA256-pinned Lean 4.19.0 setup and every inherited exact run/diff. Include both lanes’ commands exactly once. Generate one full merged audit golden from the resolved sources and preserve historical audits. |
| CONTRIBUTIONS_LOG.md | Keep round attribution and archival/transparency entries from both branches. |
| PGA.lean | Union the imports. Retain the linear-stack order and add the independent TensorNetworks import. |
| README.md | Include both scoped descriptions and the consolidation inventory, with unconditional arithmetic and the conditional external claim stated separately. |
| ROADMAP.md | Keep the already-incorporated #7/#14 rows and their approved scope. Include the PGA-019 fork and completed PGA-018 direction. |

Then require a clean whitespace check, complete Lean build and axiom audit, every exact arithmetic regression from both lanes, and a diff against both parents showing no discarded research files. Check the new head and the conflict resolution independently, in addition to the already reviewed parent heads.
