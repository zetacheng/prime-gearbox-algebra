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

## PGA-015 arithmetic scope

The new split 2-descent certificates prove algebraic ranks for n=1,5,6,7,13,17,34,337 in the congruent-number family. At n=17 the Cassels pairing determines Sha[2∞], while at n=337 it has zero matrix and the independent necessary direction of Tunnell's theorem proves rank zero. The combination determines Sha[4] at 337, with higher 2-power information still absent. There is no computation of a central analytic order or lead coefficient in these results. Noncongruence via the necessary direction of Tunnell does not imply nonvanishing of the central value when that necessary numerical test happens to vanish.

Modularity supplies the classical analytic L-function for elliptic curves over Q. Gross–Zagier and Kolyvagin establish algebraic rank equal to analytic rank and finiteness of Sha in the established analytic rank 0 and 1 cases, with auxiliary Heegner choices and the relevant modular hypotheses. These results do not settle general rank or the complete leading term. Euler-system and Iwasawa-theoretic results can control specified prime-primary quantities under their own local and Galois hypotheses; any application must name the precise ordinary or supersingular setting, representation and main conjecture involved. PGA-016 may investigate finite-level control of actual local Kummer conditions from a specified formal group, the local-to-global transition at p, and what can be compared with Iwasawa classes. It requires separate authorization. There is no new implication for the original RH programme.
