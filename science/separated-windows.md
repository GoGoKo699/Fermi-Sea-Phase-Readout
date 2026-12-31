# Balanced pairs across a discarded interval

Two length-L windows separated by R discarded sites yield order (ln(L/R))^(2/3) balanced pairs at joint squared fidelity 0.9 using local Gaussian channels without communication.

## From phase-sensitive modes to an entanglement yield

The cross correlation between two windows has a squared Frobenius norm growing logarithmically with their size ratio. That quantity governs the phase experiment. For extraction, even a large sum of squared correlations could come from modes too noisy to keep together. We must instead count the singular values very close to one half.

### One pair in two finite windows

Take the infinite half-filled hopping chain. Count offsets from the gap, starting at zero. For two windows of 128 sites separated by one discarded site, keep the even offsets on the left and odd offsets on the right. Their separations are 3 + 2i + 2j for i and j from 0 to 63. The alternating signs can be absorbed into the two local mode bases. The resulting matrix has entries 1/[π(3 + 2i + 2j)].

Within either retained sublattice every nonzero separation is even. The sine kernel vanishes there, leaving exactly half the identity. Local singular-vector rotations therefore preserve both local occupation matrices and isolate a leading correlation of 0.3035590. In the symmetric and antisymmetric orbitals the respective occupations are 0.8035590 and 0.1964410. The probability of finding exactly the symmetric orbital occupied is 0.8035590², about 0.6457071. The reduced state is Gaussian, so these diagonal occupations are statistically independent.

### Keeping many pairs

The same factorization multiplies the overlaps of successive pairs. In logarithmic spatial coordinates the kernel approaches a convolution whose multiplier falls quadratically from its maximum. The combined deficit of the first m correlations scales as m³ divided by the squared logarithm of L/R. Keeping this deficit bounded explains the extraction exponent.

A single rectangle suffices for the construction. Both rectangles enter the converse because a competing decoder may mix all available modes. The result concerns passive extraction and, in the upper bound, arbitrary deterministic local Gaussian channels with independent ancillas. No phase is imprinted, no measurement branch is selected, and no conversion to spin qubits is asserted.

## Proof and checks

The [full derivation in Fermi-Sea-Pair-Yield](https://github.com/GoGoKo699/Fermi-Sea-Pair-Yield/blob/c132b7f9551fa93cf2095d8d29744d2251b5a1d5/science/separated-windows.md) gives the hypotheses, proof and limits. The [original account](https://github.com/GoGoKo699/Fermi-Sea-Phase-Readout/tree/641b581499130f82fedb640df1f8be786087f323/science) supplies the starting model here.

Run `python3 verification/check_separated_windows.py` from the repository root to [check the finite example](../verification/check_separated_windows.py). See the [guided application](../learning/README.md) and [overview](../README.md).
