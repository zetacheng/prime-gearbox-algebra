# Exact word normalization in two quaternion letters

**[V]** If a word has \(m\) copies of \(i\), \(n\) of \(j\), and \(I(w)=\#\{r<s:w_r=j,w_s=i\}\), its value is
\[
(-1)^{I(w)}a^{\lfloor m/2\rfloor}b^{\lfloor n/2\rfloor}i^{m\bmod2}j^{n\bmod2}.
\]
Move every \(j\) past later \(i\)'s, changing sign once for each inversion; then extract squares centrally. Equivalently \(I(uv)=I(u)+I(v)+n(u)m(v)\). Thus a run \(i^s\) changes parity by \(s\) times the number of preceding \(j\)'s, and \(j\)-runs do not change it. The normal form depends on normalized exponents and ordering parity, not the entire word. Central scalar extraction is not identification of \(p\)-fold composition and additive multiplication.

When the chosen target embeds the quaternion algebra, two evaluated words agree precisely when their basis and signed scalar agree. In the \(a=-1,b=-p\) order the magnitude also recovers the number of \(j\)'s, as proved in the inverse note. Lean verifies concatenation and the inversion identity and the two letter-product signs; the presented algebra associativity and confluence proofs are written. Multiplication and exhaustive normal forms are independently compared in the exact script.
