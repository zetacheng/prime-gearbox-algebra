# Shared information in joint observations

For finite \(p\)-primary \(V\), let \(K_A,K_B\) be kernels of two homomorphisms. The joint observed image is \(V/(K_A\cap K_B)\). The identity
\[
\log_p|S_A|+\log_p|S_B|-\log_p|S_{AB}|=\log_p|V/(K_A+K_B)|
\]
follows by counting the kernel of addition \(K_A\oplus K_B\to K_A+K_B\). The module on the right is the common quotient obtained from both images. For uniform inputs all outputs in each image are uniform, so this is precisely mutual information in base-\(p\) units. With three observations, alternating information can have either sign. A triple of identical nonconstant observations gives positive co-information. For two independent bits \(X,Y\) and \(Z=X+Y\) over \(\mathbf F_2\), pairwise mutual informations vanish and conditional mutual information of \(X,Y\) given \(Z\) is one bit, giving negative co-information.
