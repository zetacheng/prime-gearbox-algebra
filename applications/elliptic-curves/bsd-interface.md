# BSD dependency graph

**[K]** For \(E/\mathbb Q\), write \(r=\operatorname{rank}E(\mathbb Q)\). The rank conjecture asserts \(\operatorname{ord}_{s=1}L(E,s)=r\). The leading term conjecture, with finite \(\Sha\), asserts
\[
\frac{L^{(r)}(E,1)}{r!}
=\frac{\Omega_E\,\operatorname{Reg}_E\,|\Sha(E/\mathbb Q)|\prod_\ell c_\ell}
{|E(\mathbb Q)_{\rm tors}|^2}.
\]
Here \(\Omega_E=\int_{E(\mathbb R)}|\omega_{\rm N\acute eron}|\), including real components, the height pairing defining \(\operatorname{Reg}_E\) is the BSD-normalized Néron–Tate pairing, and \(c_\ell=[E(\mathbb Q_\ell):E_0(\mathbb Q_\ell)]\). For rank zero the regulator is 1.

| Dependency | Status in PGA-011 |
| --- | --- |
| Exact integral model and reduction \(\to\) good-prime counts and Euler factors | Established for the test curves, classical. |
| Formal logarithm on a deep subgroup \(\to\) local divisibility/Kummer image | Established with explicit hypotheses. |
| Global isogeny descent and all local conditions \(\to\) two exact rank certificates | Established by classical arithmetic descent for \(d=1,5\), with \(\Sha[2]\) controlled there. |
| Modular \(L\)-function \(\to\) certified central derivative/nonvanishing | Separate arithmetic/analytic computation, not done here. |
| Analytic rank 0 or 1 \(\to\) algebraic rank and finiteness conclusions | Gross–Zagier and Kolyvagin in their established modular scope, with the usual auxiliary hypotheses and choice of Heegner data. These are external theorems, not consequences of local coefficient laws. |
| Leading term \(\to\) complete BSD arithmetic expression | Needs certified periods, regulator, torsion, Tamagawa and all relevant \(\Sha\) factors and a theorem identifying the analytic leading term. The present 2-descent controls only the indicated primary part. |

Good Euler factors are \((1-a_\ell\ell^{-s}+\ell^{1-2s})^{-1}\), with \(a_\ell=\ell+1-\#E(\mathbb F_\ell)\). At \(\ell=13\), both test curves are ordinary, with traces \(6\) and \(-6\); height does not determine the Euler factor. Finite point counts are not analytic continuation, a functional equation or a central vanishing computation. Special identification via a proved bounded conductor or a modular form is extra global data. No stronger BSD conclusion is established here.
