# Exact integral midpoint correction

**[V]** For displacement \(\delta=a-b\in\Lambda\setminus0\), put \(z=b+\delta/2\in O+\delta/2\). In the norm inner product \(B\),
\[
\max(Q(b),Q(b+\delta))=\tfrac14 Q(\delta)+Q(z)+|B(z,\delta)|.
\]
This follows by expanding both squares. For this displacement the correction is exactly \(\min_{z\in O+\delta/2}(Q(z)+|B(z,\delta)|)\). It is zero precisely when \(\delta\in2O\). It is at least the squared distance from the midpoint to \(O\), and the linear absolute term can matter. Nearest to the unweighted midpoint is not asserted to minimize the whole correction. To decide at budget \(D\), enumerate \(\delta\) with \(Q(\delta)\le4D\), then shifted lattice points with \(Q(z)\le D-Q(\delta)/4\), and check the remaining term. These ellipsoids are finite and no admissible pair is omitted. A nested nearest enumeration near a known upper witness computes the exact collision threshold.
