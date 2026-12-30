# Local pairing reveals the phase without a link

In the half-filled infinite hopping ground state keep two windows A and B of length L separated by R discarded sites, with $`R\ge1`$. Apply $`e^{i\theta N_A}`$ and work near zero. Separate parity-preserving Gaussian circuits with a **calibrated relative pairing phase** and one terminal occupation readout recover a positive constant fraction of the quantum Fisher information as $`L/R\to\infty`$. All gates are within a window. There is no shared entangled ancilla or communication until classical processing. Internal circuit depth is unrestricted and reports are ideal.

## Keep a sublattice

Write $`C_{ij}=\langle c_j^\dagger c_i\rangle`$, K for the block from B to A at zero, and $`W=\|K\|_F^2`$. The [correlation sum and ramp upper bound](https://github.com/GoGoKo699/Fermi-Sea-Phase-Readout/blob/d7a5cb7ceb328119f28674edad441ba4c1647622/science/result.md) give

```math
W=\frac{\ln(L/R)}{2\pi^2}+O(1),\qquad F_Q=4W+O(1).
```

At distinct sites the kernel is $`\sin(\pi(i-j)/2)/(\pi(i-j))`$, zero on equal site parities. K splits into two opposite-parity rectangles. Select the rectangle carrying at least half of W. Ignore other modes at readout. In each retained sublattice the local covariance is **exactly** half the identity. Use separate passive rotations to diagonalize the selected rectangle by a singular value decomposition. Denote the singular values by $`s_i`$ in decreasing order. The marginal on these modes has two-mode blocks

```math
C_i=\begin{pmatrix}
1/2 & s_i e^{i\theta}\\
s_i e^{-i\theta} & 1/2
\end{pmatrix},\qquad 0\le s_i\le1/2 .
```

There are no anomalous contractions in the input. Wick's rule now factors all even moments across disjoint blocks. This establishes independence for the grouped measurements below in the actual reduced state. Neither purity nor independence for the original full singular bases is assumed.

## Measure a double phase

For consecutive indices i,j form $`p_A=a_j a_i`$, $`p_B=b_j b_i`$ in the selected mode bases. Measure

```math
X_A=p_A+p_A^\dagger,\qquad
Y_B=(p_B^\dagger-p_B)/i .
```

Each is a Pauli quadrature on vacuum and double occupation and zero on odd occupation. The two quadratures and $`1-n_i-n_j`$ generate rotations on the even subspace by quadratic Hamiltonians. Thus a local quarter-turn followed by the score $`1-n_i-n_j`$ from terminal occupations implements each measurement. Use the same settings on every disjoint pair of indices. The two labs then multiply their scores.

Wick contraction gives $`\langle p_A p_B^\dagger\rangle=s_i s_j e^{2i\theta}`$ and the terms changing total number have zero expectation. The product score has mean $`2s_i s_j\sin(2\theta)`$ and variance at most one. Its exact variance at zero is $`(1+16s_i^2s_j^2)/4`$ since its square tests even occupation on both sides, each local parity has zero mean and the parity in block i has mean $`-4s_i^2`$.

## Sum enough pairs

Put $`J=1+\lfloor\log_2((R+L)/(R+1))\rfloor`$. The geometric row approximation of the [passive receiver](https://github.com/GoGoKo699/Fermi-Sea-Phase-Readout/blob/d7a5cb7ceb328119f28674edad441ba4c1647622/science/result.md) with one term per bin works on the chosen rectangle. For $`U\le u=R+1+a\lt2U`$, with a and b counted inward from the gap starting at zero, replacing $`1/(u+b)`$ by $`1/(3U/2+b)`$ has relative error at most one third. The sine numerator has rank at most two. Restriction preserves this entrywise bound. Thus the first 2J singular values have squared sum at least $`(8/9)(W/2)`$ by best rank approximation. There are enough modes for large ratios.

Let Z be the sum of J product scores. Since the values are sorted, the sum of squared differences within adjacent pairs is at most $`s_1^2\le1/4`$ by telescoping the nonnegative differences before squaring. Therefore

```math
\left.\partial_\theta\mathbb E Z\right|_0
=4\sum_{r=1}^J s_{2r-1}s_{2r}
\ge \tfrac89 W-\tfrac12,\qquad
\mathrm{Var}_0 Z\le J .
```

The score inequality gives Fisher information at least the squared slope divided by variance. As $`J=\ln(L/R)/\ln 2+O(1)`$, the limiting inferior fraction of $`F_Q`$ is at least $`8\ln 2/(81\pi^2)`$. This conservative bound does not optimize the fraction.

The [Gaussian cut argument](https://github.com/GoGoKo699/Fermionic-Correlation-Readout/blob/5097334e34b824f41a12ce05d7b8ed45316249cf/science/converse.md) makes every cross-cut bilinear response vanish for a separated terminal effect. Here the state is known up to one phase and the signal is fourth order, measured by products of local even quadratures. Local number-conserving effects commute with every phase imprint. Even effects still commute with a shift by π, so this method has a global ambiguity. If the relative drive phase were uniformly randomized and hidden, the displayed mean slope would vanish.

[Botero and Reznik](https://arxiv.org/abs/quant-ph/0404176) derive modewise structure for pure and certain isotropic mixed Gaussian states. The sublattice reduction here follows directly from the mixed marginal's kernel. [White, Vaccaro and Wiseman](https://arxiv.org/abs/0807.0064) study references for accessible entanglement under local number constraints. Here the calibrated drive phase enables a [terminal fourth-moment measurement](https://github.com/GoGoKo699/Fermionic-Correlation-Readout/blob/main/science/local-pairing.md) for local phase estimation.

[Return to the project](../README.md)

[Companion analysis in Fermionic-Correlation-Readout](https://github.com/GoGoKo699/Fermionic-Correlation-Readout/blob/main/science/local-pairing.md). Rotate the even sector of each local mode pair. Compute the product score and explain how it evades the obstruction for bilinears.

[Reproduce the finite checks](../verification/check_local_pairing.py). The calculation tests examples and constants. The asymptotic conclusions use the proof above.
