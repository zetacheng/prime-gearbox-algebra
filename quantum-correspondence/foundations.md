# Finite-dimensional quantum conventions

An \(n\)-qubit pure state is a unit vector of \((\mathbf C^2)^{\otimes n}\) modulo global phase. Density operators are positive semidefinite with trace one. Unitary gates preserve the Hermitian product. Quantum channels are completely positive trace-preserving maps, typically specified with a dilation or Kraus operators. For a basis measurement of a pure state the output probability is the squared complex modulus of the corresponding coordinate. More general measurements use positive effects and trace probabilities. Entanglement of a bipartite pure state means failure to factor into a product state.

In this round the arithmetic implementation computes a designated complex amplitude for a unitary circuit on basis input. It uses no physical measurement or quantum backend. [Nielsen and Chuang, Quantum Computation and Quantum Information](https://doi.org/10.1017/CBO9780511976667)
