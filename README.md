# Reading a phase across a gap in a Fermi sea

Two windows of a half-filled Fermi chain are separated by an inaccessible region. One window receives a small phase shift. Counting particles separately on the two sides reveals nothing about the shift. **How many pairs of modes have to interfere to recover most of the available sensitivity?**

For windows of length L separated by R missing sites, with $`1\le R\ll L`$, the quantum Fisher information is

```math
F=\frac{2}{\pi^2}\ln(L/R)+O(1).
```

To read any fixed fraction strictly between zero and one, a passive receiver needs and can use **order $`\ln(L/R)`$ beam splitters between the windows**. It may rotate modes freely within each window and count occupations at the end.

The receiver pairs singular modes of the cross-window correlations. One balanced beam splitter per selected pair converts the phase into an occupation difference. A geometric decomposition of the correlation kernel explains why logarithmically many pairs suffice.

This is local phase estimation at a nominal operating point on the infinite ground state. The cost counts coherent links across the gap and leaves the internal networks unrestricted.

## [Balanced pairs across a discarded interval](science/separated-windows.md)

Two length-L windows separated by R discarded sites yield order (ln(L/R))^(2/3) balanced pairs at joint squared fidelity 0.9 using local Gaussian channels without communication. The [joint analysis](science/separated-windows.md) connects this model with [Fermi-Sea-Pair-Yield](https://github.com/GoGoKo699/Fermi-Sea-Pair-Yield).

## Explore the result

Read the [model and proof](science/result.md) or follow the [30 learning milestones](learning/README.md). Run `python3 verification/check.py` with NumPy for the [finite checks](verification/check.py).

[Sources and connections](references/README.md) · [How to check the calculation](verification/README.md)

## Local pairing as a phase receiver

Two separated Gaussian receivers with a common pairing phase recover a positive fraction of the logarithmic phase information. Each uses only local gates and a terminal occupation measurement.

[Derivation](science/local-pairing.md) · [Fermionic-Correlation-Readout](https://github.com/GoGoKo699/Fermionic-Correlation-Readout)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
