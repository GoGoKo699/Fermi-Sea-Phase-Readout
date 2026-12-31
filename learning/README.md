# Which correlations carry a relative phase?

[Project](../README.md) · [Argument](../science/result.md) · [Examples](../verification/README.md)

## Reading bridge

Start with J. Surace and L. Tagliacozzo, [*Fermionic Gaussian states*](https://arxiv.org/pdf/2111.08343v2), §§3.2–3.5 and 3.7–3.8.

A reduced free-fermion state retains the correlation matrix on the accessible sites. A phase on one window rotates only the off-diagonal block connecting the windows. Passive mixing must convert its entries into visible number changes.

The first 9 steps establish the objects needed to ask **which correlations carry a relative phase?** The remaining 21 develop the argument for **how many cross-window mixes extract a fixed fraction?** Each step uses the preceding conclusions. The last step tests where the result applies.

## Foundations

Use the reading above and the [problem statement](../README.md).

**M01** · Derive the half-filled projection by Fourier integration.

**M02** · Select two windows and label sites inward from their gap.

**M03** · Restrict the covariance matrix to the observable modes.

**M04** · Express a relative charge rotation as a one-body unitary.

**M05** · Show why separate occupation measurements miss the phase.

**M06** · Count pairs at a prescribed separation.

**M07** · Bound the parity oscillations in the inverse-square sum.

**M08** · Extract the logarithmic cross-window correlation weight.

**M09** · Compute the mean of a quadratic fermionic observable.

## How many cross-window mixes extract a fixed fraction?

Follow the [construction and proof](../science/result.md), then compare the [finite check](../verification/check.py).

**M10** · Use Wick contraction to evaluate its variance.

**M11** · Bound the variance by pairing opposite matrix entries.

**M12** · Relate a mean derivative to classical Fisher information.

**M13** · Build the current observable from the covariance derivative.

**M14** · Evaluate its phase slope and information guarantee.

**M15** · Diagonalize paired singular modes with phased beam splitters.

**M16** · Price the retained singular weight in cross-window gates.

**M17** · Extend the phase onto discarded sites with two ramps.

**M18** · Use monotonicity to compare with a larger measured state.

**M19** · Derive the weighted difference formula from projector idempotence.

**M20** · Bound the long-ramp contribution to the generator variance.

**M21** · Estimate the short-ramp and distant-tail costs.

**M22** · Match the leading quantum Fisher coefficient.

**M23** · Remove a terminal phase without changing readout probabilities.

**M24** · Telescope the effective generator through the circuit.

**M25** · Bound its rank by twice the number of cross-window splitters.

**M26** · Partition the correlation kernel into geometric bins.

**M27** · Expand a Cauchy denominator into separable products.

**M28** · Control the approximation error after restoring lattice parity.

**M29** · Prove the gate requirement for any fixed fraction below unity.

**M30** · Compare the two analytical bounds with numerical Gaussian QFI.

**Application.** Restrict the covariance to opposite sublattices. Check why a singular value decomposition now yields independent mixed blocks. [Check the argument](../science/local-pairing.md).

[Return to the result](../README.md)

## Local pairing as a phase receiver

Read J. Surace and L. Tagliacozzo, [*Fermionic Gaussian states*](https://arxiv.org/pdf/2111.08343v2), v2, §§2.3, 3.2–3.5 and 3.7–3.8. Restrict the covariance to opposite sublattices. Check why a singular value decomposition now yields independent mixed blocks. Then follow the [joint argument](../science/local-pairing.md).

## Applying the final milestone to [balanced pairs across a discarded interval](../science/separated-windows.md)

Use John Watrous, [*The Theory of Quantum Information*, chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) (Cambridge, 2018) for the operational meaning of trace distance and fidelity. Keep opposite sublattices and diagonalize their cross block. Determine which local covariances stay exactly one half. Compare your calculation with the [finite check](../verification/check_separated_windows.py).
