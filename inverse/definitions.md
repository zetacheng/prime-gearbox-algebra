# Inverse gearbox problems

**[V]** An instance consists of a configuration set $C$, an admissible subset $D$, an observation map $\Phi:D\to Y$, a measured output $y$, and an output requirement. The exact fiber is $F_y=\{q\in D:\Phi(q)=y\}$. A decision query asks if it is nonempty, a count query asks for its cardinality, a witness query returns a verified member, and an enumeration query returns each distinct member. Once an order is chosen a nonempty finite fiber also has a canonical least representative. Recovering the original configuration from $y$ alone requires a singleton, assuming the measurement is exact and the original lies in $D$.

Equality of observations is an equivalence relation on $D$. The fibers are its classes and the quotient maps bijectively to the image. An output that specifies an equivalence class uniquely can still leave the original configuration undetermined. With a partial or noisy observation, define compatibility explicitly and take the union of its compatible exact fibers. The associated sets of compatible observations need not be equivalence classes.

The exact model used here is integer equalities, signed resource inequalities, finite nonnegative boxes, and row-wise modular observations. The abstract definition also covers nonlinear observations, but the digit algorithm needs the finite-state property proved for its specific model.
