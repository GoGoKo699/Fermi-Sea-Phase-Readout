# Phase information across an unobserved gap

Two disjoint intervals of a critical Fermi sea contain correlations with a measurable relative phase. The particle numbers in the intervals alone are blind to that phase. What is gained by interfering the two sides, and how many coherent links must the receiver use?

## 1. State, phase and resources

Take the infinite one-dimensional nearest-neighbor hopping ground state at half filling with occupied momenta $`[-\pi/2,\pi/2]`$. The one-body density matrix $`P_{ij}=\langle c_j^\dagger c_i\rangle`$ is a projection,

```math
P_{ii}=1/2,\qquad P_{ij}=\frac{\sin(\pi(i-j)/2)}{\pi(i-j)}
\quad(i\ne j).
```

These are Fourier coefficients of the occupied momentum interval. Keep sites $`A=\{-L+1,\ldots,0\}`$ and $`B=\{R+1,\ldots,R+L\}`$ with $`R\ge1`$ sites between them. Discard everything else. A phase $`e^{i\theta N_A}`$ acts on the number in A. It can equivalently be imprinted before discarding. We study Fisher information at a known nominal phase, taken as zero by a local phase adjustment.

The unrestricted quantum Fisher information F is the supremum of classical Fisher information over measurements on these windows. Let $`F_k`$ be the supremum using a fixed passive fermionic linear circuit on the available modes followed by terminal occupation detection and arbitrary classical processing. Intra-window passive rotations are free. At most k two-mode beam splitters may mix an A mode with a B mode. The circuit can depend on the nominal phase. No intermediate readout, nonlinear coupling or extra state is supplied.

As $`L/R\to\infty`$,

```math
F=\frac{2}{\pi^2}\ln(L/R)+O(1),\qquad
F_k=\Theta\!\left(\min\{k,\ln(L/R)\}\right)
\quad(k\ge1).
```

With no cross-window mixer the information is zero. For **each** fixed fraction strictly between zero and one, the minimum mixer count needed to reach that fraction of F is of order $`\ln(L/R)`$. This is a local, single-preparation information comparison. It does not specify a global phase estimator or a minimum geometric depth for the intra-window networks.

## 2. The correlation weight

Write C for the compression of P to the two windows and K for its block from B to A. Number the sites inward from the gap by $`a,b=0,\ldots,L-1`$. Their separation is $`R+1+a+b`$. Thus

```math
W=\|K\|_F^2=\frac1{\pi^2}\sum_{a,b=0}^{L-1}
\frac{\sin^2(\pi(R+1+a+b)/2)}{(R+1+a+b)^2}.
```

For $`s=a+b+1\le L`$ there are s pairs, and the larger s contribute $`O(1)`$ by comparison with $`L\sum_{s\gt L}s^{-2}`$. On the shorter part the sine square selects every other integer. The alternating sum of $`s/(R+s)^2`$ is bounded by its total variation and endpoints, uniformly bounded since this sequence rises and then falls. Replacing the parity selector by one half therefore costs $`O(1)`$. Summing $`1/(R+s)-R/(R+s)^2`$ gives

```math
W=\frac{\ln(L/R)}{2\pi^2}+O(1).
```

## 3. A measurable lower bound

For a one-particle Hermitian matrix M write $`d\Gamma(M)=\sum_{ij}M_{ij} c_i^\dagger c_j`$. Its mean is $`\mathrm{Tr}(CM)`$. Wick contraction in this gauge-invariant Gaussian state gives

```math
\mathrm{Var}(d\Gamma(M))
=\mathrm{Tr}(CM(I-C)M)
=\sum_{i,j} \lambda_i(1-\lambda_j)|M_{ij}|^2
\le \tfrac12\|M\|_F^2 ,
```

where the last expression uses the eigenbasis and eigenvalues $`\lambda_i`$ of C. Pair opposite indices and use $`\lambda_i+\lambda_j-2\lambda_i\lambda_j\le1`$ on the unit square. For any statistic, its mean derivative squared divided by its variance is a lower bound on the Fisher information of its readout, by Cauchy–Schwarz with the score.

At the nominal phase $`\dot C=i[\Pi_A,C]`$, where $`\Pi_A`$ projects onto the A modes. Choose $`M=\dot C`$. Its off-diagonal blocks are $`iK,-iK^\dagger`$. Its observable has derivative $`\mathrm{Tr}(\dot C^2)=2W`$ and variance at most W. This proves $`F\ge4W`$.

More generally let the singular values of K be $`s_1\ge s_2\ge\cdots`$ and retain just its first k singular terms in M, or all terms if k exceeds L. The same calculation gives

```math
F_k\ge4\sum_{j=1}^{\min(k,L)}s_j^2 .
```

Indeed the selected left and right singular vectors are obtained by separate passive rotations. Each paired block of the Hermitian observable has eigenvalues $`\pm s_j`$. One balanced beam splitter with a relative quarter-turn diagonalizes it. The weighted differences of the two detected occupations then give the statistic. The variance bound treats the complete state, without any independence assumption between singular pairs.

## 4. A matching upper bound from the discarded region

Bounding F by four times the number variance in A includes fluctuations at its far end that cannot be compared with B. Instead, extend the charge profile into the unused sites. Set $`f_i=1`$ on A and zero on B. Use a linear ramp from zero at site $`-2L+1`$ to one at site $`-L+1`$, and another from one at site zero to zero at site $`R+1`$. Set the rest to zero.

On a larger finite region containing the support and both windows, imprint phase with generator $`D=\sum_i f_i n_i`$. Tracing its extra sites gives exactly the desired output. Monotonicity of available information and the bound by four times generator variance give $`F\le4\,\mathrm{Var}(D)`$. The latter bound follows by purifying the larger state and letting D act on its physical modes alone. Wick's identity and $`\sum_j|P_{ij}|^2=P_{ii}`$ on the full chain give

```math
\mathrm{Var}(D)=\sum_{i\lt j}(f_i-f_j)^2 |P_{ij}|^2 .
```

The sum over A and B is precisely W. To bound the remainder uniformly assume $`R\le L`$, as eventually holds.

- For each site strictly inside the long ramp, at separations $`d\le L`$ the difference in f is at most $`d/L`$. Such a pair cannot reach the short ramp because A intervenes. At larger separations use one. Its contribution is $`O(1/L)`$ after summing the inverse-square kernel, hence bounded for the whole ramp.
- The profile is globally Lipschitz with constant at most $`1/R`$. Each site inside the short ramp contributes $`O(1/R)`$ by the same split at R.
- Apart from the A and B pairs, the remaining unequal plateaus couple A to zeros beyond a ramp or beyond B, at distances at least L. Their total is bounded by a constant times $`L\sum_{d\ge L}d^{-2}`$.

Thus $`4W\le F\le4W+O(1)`$, giving the stated coefficient. Both ramps are devices for bounding information. The receiver never acquires these sites.

## 5. What each beam splitter can reveal

For a passive circuit with one-particle unitary U, multiply the output just before occupation measurement by the phase $`e^{-i\theta N_A}`$. This leaves all detection probabilities unchanged because the terminal effects commute with that phase. In the input frame the effective local generator now has one-particle matrix

```math
J=\Pi_A-U^\dagger\Pi_A U.
```

This is the derivative at the operating point, so no global identity of the two phase families is needed. Its norm is at most one as a difference of orthogonal projections. Inserting one circuit operation at a time telescopes J into conjugates of the projection changes for individual gates. Local gates give zero. A single cross-window mixer changes a projection within two dimensions. Hence $`\mathrm{rank}(J)\le2k`$. The same generator variance and Wick bounds imply

```math
F_{\mathrm{readout}}\le4\,\mathrm{Var}(d\Gamma(J))\le2\|J\|_F^2\le4k .
```

Equivalently every allowed circuit obeys the final bound, so taking a supremum needs no existence assumption. For zero mixers one may also commute the phase directly to the output.

## 6. Capturing any fixed fraction with logarithmically many modes

Here the detailed shape of K matters. Write $`u=R+1+a`$ and divide rows into geometric bins $`U\le u\lt2U`$, with U starting at $`R+1`$ and doubling. There are at most $`1+\log_2(1+L/(R+1))`$ bins. In one bin take $`c=3U/2`$ and approximate the denominator by p terms,

```math
\frac1{u+b}\ \simeq\
\sum_{j=0}^{p-1}\frac{(-1)^j(u-c)^j}{(c+b)^{j+1}} .
```

The relative error equals $`|(u-c)/(c+b)|^p\le3^{-p}`$ by the geometric identity. Each term has rank one after setting rows outside the bin to zero. The numerator $`\sin(\pi(u+b)/2)`$ is a sum of two separable products by the angle addition rule. Including it at most doubles the rank and preserves the relative bound entry by entry, including exact zeros. We have constructed a matrix of rank at most twice p times the number of bins with squared Frobenius error at most $`9^{-p}W`$.

The best approximation by that many singular terms does at least as well. Consequently with $`k=O(p\ln(L/R))`$ one can reach at least $`4(1-9^{-p})W`$. For any desired fraction strictly below one, first choose fixed p with slack and then take $`L/R`$ large enough that the bounded difference between F and $`4W`$ fits the slack. The converse in Section 5 proves necessity. To obtain the claimed order at smaller k, use p equal to one and the fact that the first k decreasing squared singular values have at least the mean of the first full group. This gives a constant times k until that group is exhausted, then a constant times $`\ln(L/R)`$.

## 7. Interpretation and checks

The usable coherent pairs occupy a range of length scales. The proof allows arbitrary mode transformations within each window and charges only cross-window beam splitters. A constraint on their spatial layout or on adaptive measurements would define another problem. The asymptotic formula requires a growing ratio. For a gap much larger than L even its logarithm has the wrong sign.

[Carollo and collaborators](https://arxiv.org/abs/1912.12313) give the Gaussian symmetric logarithmic derivative framework. [Klich and Levitov](https://arxiv.org/abs/0812.0006) discuss number fluctuations and superselection. [Fermionic Correlation Readout](https://github.com/GoGoKo699/Fermionic-Correlation-Readout/blob/5097334e34b824f41a12ce05d7b8ed45316249cf/science/converse.md) studies simultaneous estimation of many unknown bilinears across a hardware cut. [Ballistic Front Phase Witness](https://github.com/GoGoKo699/Ballistic-Front-Phase-Witness/tree/0f335616ba508cd7d632e9894234af44a77e2afa) studies a propagating phase mask. Here the initial covariance is known, and the only unknown is the relative phase between stationary windows.

The [finite calculation](../verification/check.py) compares an independent spectral quantum Fisher formula with the measurable lower bound and the ramp upper bound. It also checks the finite-rank approximation.
