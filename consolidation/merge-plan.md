# Dependency-safe consolidation plan

This is a review and integration plan during the research freeze. Authorization to merge must be separate. Review comments and test success are distinct from approvals.

The live chain is #1 → #2 → #3 → #4 → #8 → #9 → #10 → #15 → #16 → #17 → #18 → #19 → #20 → #22 → #23 → #24 → #25 → #26 → #27. PGA-019 #21 forks at #20 (the exact PGA-012 head ac981c62d5702371c5b3dd1831544e1e078c46db). The two corrections each follow their respective reviewed heads. #21 is optional for #22–#27.

Preferred landing after review of the exact integration candidate and explicit owner authorization: merge the final integration PR into main with an ancestry-preserving merge or a verified fast-forward of the candidate. Its two ordered integration parents are #29 and #28, so the linear chain through #27 and the separate #21/28 chain already appear in dependency order. Re-check that main remains an ancestor at authorization, and match the post-merge tree against the approved candidate. A squash or rebase would lose pinned parent reachability and requires a separate ancestry plan and re-verification.

If the owner instead chooses to land the stack one PR at a time, land #1, #2, #3, #4, #8, #9, #10, #15–#20, then #22–#27 and #29. The independent #21 → #28 lane is based on #20 and should enter through the already resolved integration commit once both lane tips are reachable. Before retargeting any nested PR, check its pinned base ancestry and exact diff. Avoid landing each lane anew after the final aggregate PR is merged; reconcile the historical PRs by comparing reachable heads.

Roadmap PRs #7 and #14 are superseded. Both rows and approval paragraphs were found in the integration candidate, with the existing assessment links. Leave both records open during independent review; following owner disposition, close them as superseded without cherry-picking their changes.

## Five tested conflict paths

A Git merge-tree dry-run between the exact reviewed #29 and #28 tips found these five conflicted paths and no other conflicted paths. The dry-run did not update a branch or apply a merge.

| Path | Resolution invariant |
| --- | --- |
| .github/workflows/pga.yml | Maintain the SHA256-pinned Lean 4.19.0 setup and every inherited exact run/diff. Include both lanes’ commands exactly once. Generate one full integrated audit golden. Project the live audit onto each exact parent inventory and retain both parent golden comparisons. |
| CONTRIBUTIONS_LOG.md | Keep round attribution and archival/transparency entries from both branches. |
| PGA.lean | Union the imports. Retain the linear-stack order and add the independent TensorNetworks import. |
| README.md | Include both scoped descriptions and the consolidation inventory, with unconditional arithmetic and the conditional external claim stated separately. |
| ROADMAP.md | Keep the already-incorporated #7/#14 rows and their approved scope. Include the PGA-019 fork and completed PGA-018 direction. |

Then require a clean whitespace check, complete Lean build and axiom audit, every exact arithmetic regression from both lanes, and a diff against both parents showing no discarded research files. Check the new head and the conflict resolution independently, in addition to the already reviewed parent heads.
