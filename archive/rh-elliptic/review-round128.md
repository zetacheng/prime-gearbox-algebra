# Round 128 · Independent review by Claude

*Reviewer: Claude (Anthropic, Claude Opus 5.5), 2 December 2026. Reviewed commit `3a8f2d76f9d0af616f2ec958d3796e70e3044fc7` (PR #18), based on the Round 127 merge `9071cca`. Pinned upstream: `5b395ffb49b628e2f373f664a8160f4fbfb7e88c`. I followed the [review protocol](../REVIEW_PROTOCOL.md): scripts ran in a separate worktree, and only the named review files are committed.*

**Verdict: passes. I found no mathematical error.** I reproduced every CM table independently with my own code. I agree with Decision B (parameter divisibility), Decision D (the proposed theta transfer) and the suspension of the route. This review also corrects the framing of an illustration in my Round 127 review (§3). The PR is left unmerged pending authorization.

## 1. Checklist

| Item | Result |
| --- | --- |
| Derivative factorization over \(S=R/pR\) | [✓] <br>• Differentiating \(f(F(x,y))=G(f(x),f(y))\) in \(y\) at 0 gives \(f'(x)\,\partial_2F(x,0)=\partial_2G(f(x),0)\,f'(0)\). Since \(\partial_2F(x,0)\) is a unit, \(f'(0)=0\) forces \(f'=0\). <br>• Then \(na_n=0\) in \(S\). This needs only that integers prime to \(p\) are units, not that \(S\) is reduced, so \(f=h(x^p)\). <br>• The identity \((a+b)^p=a^p+b^p\) holds in any commutative ring of characteristic \(p\), and monomial substitution is injective. Together these give \(h:F^{(p)}\to G\). <br>• \([w^p]\bar g=0\), because \(p\ne1+im\) when \(m=p^2-1>p-1\). The second step therefore applies, and \(\bar g\in S[[w^{p^2}]]\). <br>• Degree \(1+im\) is divisible by \(q\) exactly when \(i\equiv1\bmod q\). So \(b_i\in pR\) for \(i=2,\dots,q\). |
| Integral formal-group identification | [✓] <br>• The normalized discriminant is a unit, \(y\) is an integral uniformizer at the 2-torsion point, and translation by \(t\) is an automorphism of the integral model. <br>• \(pt=t\) because \(p\) is odd. <br>• The strict integral transition to \(T\) (`isSeriesGenerator_formalParam`) makes \(g=[p]_T\) an endomorphism of an integral formal group law, so the factorization applies. |
| Uniform \(p^2\) floor | [✓] I rederived it. \(Y-Y^q-z=\bigl(Y(pz)/p-z\bigr)-\sum_{j\ge2}a_jY^{n_j}\). The first bracket has coefficients \(p^{n-1}y_n\) with \(n\ge q\). Each \(a_j=b_j(-1/b_1)^jp^{j-1}\) lies in \(p^{j-1+1}R\subseteq p^2R\). |
| Coordinate invariance | [✓] <br>• \(B_1=b_1+(p^q-p)h_1\), checked at degree \(q\). <br>• From the sparse chart, \(H=w+w^{n_2}\) gives \(B_2=p^{n_2}-p\), so \(v(e_2)=2\). <br>• The opposite choice \(h_2=-b_2/(p^{n_2}-p)\) gives \(B_2=0\). <br>• So the higher valuations are chart-dependent. The \(p^2\) floor is sharp only within the enlarged admissible class, and the round says exactly this. |
| Genuine CM \(-7\) data | [✓] **Independently reproduced.** <br>• **Setup:** I wrote my own exact rational program. It uses the model \(y^2=x^3-35x-98\) (\(j=-3375\), \((7,0)\) is 2-torsion) and the normalization \(v^2=r+ar^2+r^3\) with \(a^2=63/16\), which I rechecked via \(X=7+c^2r\), \(c^4=112\). It solves \(r''=2+4ar+6r^2\) and projects \(v=r'/2\) to degrees \(1\bmod m\). It then solves \(b_i\) directly from \(T(pz)=pT+\sum b_jT^{n_j}\), using powers of \(V\) in \(X=z^m\) rather than the round's recursion. <br>• **Results:** at \(p=3,5,13,19\), \(v(b)\), \(v(y)\) and \(v(e)\) agree exactly with the round's table. At \(p=13\) they are \((0,3,2,1,2)\), \((0,2,2,2,2)\) and \((168,4,4,4,4)\). \(b_2,\dots,b_5\) all have positive valuation, as the factorization requires. |
| Theta remainder | [✓] **Independently reproduced.** <br>• I checked `exponentSeries` at the pin (`Exponent.lean:210–213`): \(\Xi=-(\varpi^{p+1}/p)^{-1}g^\flat(\varpi z)\), so \(\Xi_n=-p(-p/b_1)^i[z^n](-\log\theta)\). <br>• With \((-\log\theta)''=\wp(z+t)\) up to constants, which affect only degrees \(\le2\), and \(\lambda=(1-p^{p-1})\Xi_{p+1}\), my program gives the valuations of \((\Xi-\lambda Y^{p+1})_{p+1+im}\), \(i=0,1,2\): <br>&nbsp;&nbsp;\(p=3\): \((2,1,2)\) &nbsp;&nbsp;\(p=5\): \((4,1,2)\) &nbsp;&nbsp;\(p=13\): \((12,1,2)\) &nbsp;&nbsp;\(p=19\): \((18,1,2)\). <br>&nbsp;&nbsp;These match the round. The common factor \(a^{(p-3)/2}\) is a unit for \(p\ne3,7\). <br>• Since \(\Xi_{p+1}\) is a unit, the \(i=0\) entry fixes the scalar modulo \(p^2\). The depth-one entry at \(i=1\) therefore refutes the uniform depth-two transfer for this exponent comparison. |
| Lubin–Tate and sparse comparison | [✓] For trace zero, \(\mathrm{Frob}_p^2=[-p]\), and on an \(\mathbb F_p\)-rational coordinate it is the \(q\)-power map. This gives the Lubin–Tate conditions for the uniformizer \(-p\), and the triangular conjugation with factors \((-p)^n+p\) is standard. The round correctly declines to assert monomial reduction for a general \(\mathbb C_p\) chart. The sparse identities \(E_{\rm sp}=Y_{\rm sp}(pz)/p-z\), \(e^{\rm sp}_i=p^{im}y^{\rm sp}_i\) and \(Y\equiv Y_{\rm sp}\bmod p^2\) are correct. |
| Charged coordinate change | [✓] <br>• \(i!C_{ij}/j!\) is integral (set-partition count times \(\prod(s!h_s)^{r_s}\)). <br>• A nonlinear \(H\) breaks the linear chain rule of `Count.lean`. <br>• The scopes of the Count bound and of the inert threshold are unchanged. |
| Scope | [✓] Two separations are stated explicitly and correctly: <br>• \(d=7\) is separate from the unsampled \(d=230999\); <br>• the one-curve exponent comparison is separate from M3. |
| Lean | [✓] Five new algebraic coefficient identities. I audited the raw log of CI run [46934655636](https://github.com/zetacheng/riemann-zeros-angles-radii/actions/runs/46934655636), which is on the reviewed head `3a8f2d7`, with the branch audit script: **686** standard-axiom reports (681 + 5), no `sorryAx`. |
| Scripts | [✓] <br>• `round128_cm_residuals.py` passes for \(p=3,5,13,17,19\). <br>• All 31 round-numbered scripts for Rounds 100–128 pass, as do the standalone-note, product-sieve and timestamp checks. <br>• Everything ran in the separate worktree; no files were modified afterwards. |
| Preservation | [✓] No changes to `paper/`, `notes/` or `validation/`. |

## 2. Assessment

- **Decision B is a genuine improvement.** The floor rises from \(pR[[z]]\) to \(p^2R[[z]]\) uniformly at inert primes, by a correct derivative argument applied to the pinned chart (P2; the factorization itself is P0).
- **Decision D is the most useful result of recent rounds, because it is a genuine counterexample.** In an actual CM curve, the parameter residual is very divisible (valuations \(168,4,4,4,4\) at \(p=13\)), yet the theta remainder has depth one. So a stronger parameter estimate does not transfer to the exponent comparison. The remainder has a separate logarithmic origin (the \(V\) term).
- **Why this matters for the programme:** this is the falsification-first method working as intended. The question was settled by computing an actual example, not by reasoning about what the hypotheses allow.

## 3. Correction to the framing of my Round 127 illustration

My Round 127 review used a toy recursion with a unit \(b_2\). It noted that the actual \(b_2\) was undetermined and that the toy was only an illustration. Round 128 proves \(b_2\in pR\) in the pinned chart, so a unit \(b_2\) is impossible there. The qualitative point of the illustration still holds, and the actual data confirm it: the exact valuation \(q-1\) occurs only in the first coefficient, followed by 4 at \(p=13\). But the toy's specific valuation-1 values cannot occur in the pinned chart. The Round 127 text is kept as written.

## 4. Originality

- **P0:** derivative factorization, Lubin–Tate, Faà di Bruno.
- **P2:** the pinned \(p^2\) floor, the exact \(d=7\) tables and the one-curve counterexample.
- **No P3 or P4 claim.**
- The author's earlier Prime Gear and residual directions are recorded separately (entry 486).

## 5. Decisions and recommendation

- **Decisions:** B for parameter divisibility, D for the proposed uniform depth-two theta transfer, C for M3 and RH relevance.
- **Route:** suspend the route as stated, pending new information about the logarithmic correction \(V\) or the admitted charged image.
- **Recommendation:** Round 128 confirms what my Round 127 review recommended: actual computations decide faster than structural reformulations. The natural next experiment uses the same exact machinery, extended by one step. Compute the logarithmic correction \(V\) directly for the \(d=7\) curve, then attempt the same at \(d=230999\) if feasible. This would show whether \(V\) has any residue structure that could matter.
- **Preserved:** v49, the standalone note, validation outputs, T3 and S2.
- **Merge:** keep PR #18 open until the author authorizes.
