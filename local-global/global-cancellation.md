# Simultaneous finite cancellation

**[V]** For a rational sum \(S=\sum_i x_i\ne0\), clear denominators by \(L>0\) and divide the integer vector \(Lx_i\) by its positive gcd \(g\), giving \(u_i\). At each prime the minimum valuation of the normalized \(u_i\) is zero, so
\[
\Delta_\ell(S)=v_\ell\Bigl(\sum_i u_i\Bigr),\qquad
\prod_{\ell\in F}\ell^{\Delta_\ell}\le \left|\sum_i u_i\right|\le\sum_i|u_i|.
\]
The product divides the integer sum; exact zero requires distinct proof. This is an exact primitive-height budget, independent of the denominator chosen. Target depths realized via CRT require the modulus product as a divisor and the normalized minimum must still be checked. For example \(1+(M-1)=M\), \(M=\prod\ell^{h_\ell}\), has the specified depths exactly at primes dividing \(M\), with height \(|M|\). Polynomial evaluations and norm forms impose further image conditions; CRT alone cannot supply a polynomial preimage.

For the PGA-008 family \(3^a\) with target primes \(2,5,7\), start at \(a=12\) and multiply by \(2^{t_2}5^{t_5}7^{t_7}\). The exact depth increments are the \(t_r\) by LTE and the odd inputs are units at the target primes when the output divides. The archived general theorem works with any fixed input prime off the finite target set and an appropriate base exponent. The global integer size grows with the exponent \(a\); the certificates record the output bits and exact depths. For formal group evaluations or endomorphisms, a CRT solution is not by itself realization by a rational point or an actual isogeny.
