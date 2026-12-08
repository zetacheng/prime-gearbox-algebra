# Exact cycle conservation

**[K,V]** For a certified cycle write \(I_i=\sigma(N_i)/N_i\). Each \(I_i-1=N_{i+1}/N_i>0\), so \(\prod_i(I_i-1)=1\) by telescoping. A nonconstant closed cycle must have both an increase and a decrease. Equivalently it has both an abundant and a deficient state. Neither raw size nor abundancy supplies a universal strict Lyapunov function along these cycles.

Fix \(r\) and write \(a_i=v_r(N_i)\), \(b_i=v_r(\sigma(N_i))\), \(m_i=\min(a_i,b_i)\), \(\kappa_i=a_{i+1}-m_i\). Then
\[
a_{i+1}-a_i=\kappa_i-(a_i-b_i)_+,\qquad
\sum_i\kappa_i=\sum_i(a_i-b_i)_+.
\]
The first equation is subtraction and the second is telescoping. More precisely a gain is possible only at a tie, where the loss term is zero. When a loss occurs the depth term is zero. Consequently both displayed totals equal half the total variation \(\tfrac12\sum_i|a_{i+1}-a_i|\). Also \(\gcd(N_i,\sigma(N_i))=\gcd(N_i,N_{i+1})\), so these are valuations of explicit gain and loss ratios \(N_{i+1}/\gcd(N_i,N_{i+1})\) and \(N_i/\gcd(N_i,N_{i+1})\). The integer products of these ratios over the cycle are equal.

This yields an exact rejection certificate: if mandatory losses at one prime exceed proven upper bounds for possible tie gains, the proposed cycle cannot close. In particular a loss at an observed prime with no permitted tie gain rules out a closed cycle. Bounds for gains must be obtained from admissibility or sufficiently precise nonzero normalized residues, because finite vanishing alone only proves a lower bound. Conversely, local conservation at finitely many primes does not certify a global cycle. Exact integer successor checks (or all-prime observations with completeness) suffice. The identity is a bookkeeping refinement of telescoping, independently tested for the certified cycles including periods 4, 5 and 28.
