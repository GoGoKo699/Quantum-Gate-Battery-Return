# What earlier results supply

The [three tests](../science/model.md) keep the physical interaction fixed and change the output a tester receives. The earlier results below motivate the comparison and supply several of its ingredients. The [bibliography](sources.bib) collects the sources.

## Correlations and the meaning of reuse

* [Åberg, Catalytic Coherence (2014)](https://arxiv.org/abs/1304.1060) uses coherent translations of a reservoir to supply energy-changing operations. The translation rule in our [construction](../science/construction.md) uses that principle. Retaining the ability to drive a later operation and being close to an uncorrelated product are different tests.
* [Vaccaro, Croke and Barnett (2018)](https://arxiv.org/abs/1804.05154) analyze the consequences of correlations in repeated use. [Takagi and Shiraishi (2022)](https://arxiv.org/abs/2106.12592) allow correlations among multiple catalysts in coherence transformations. The distinction between marginal and joint guarantees has a substantial history. Here even **one** gate on an unknown, possibly entangled input already has different sharp energy costs for the two guarantees. The battery test scores its entire register together.

## Control under energy conservation

* [Tajima, Shiraishi and Saito (2020)](https://arxiv.org/abs/1906.04076), Theorems 1 and 2, identify a sharp asymptotic coherence requirement in terms of quantum Fisher information. The spectral range of the gate's energy change is an important precedent. Fisher information can grow without bound at fixed mean energy. Place probability inversely proportional to the gap on the upper level of a pure two-level superposition. Its energy variance grows linearly with the gap.
* [Chiribella, Yang and Renner (2021)](https://arxiv.org/abs/1908.10884), especially the sine-shaped battery, reuse argument and Appendices C and D, establish energy requirements for approximate reversible operations. We use the same kind of energy shifts and sine profile. Their reduced gate accuracy and forward/inverse recycling estimates do not fix the optimum for a single channel returning its initial battery as part of the output.
* [Castellano et al. (2026 revision)](https://arxiv.org/abs/2506.11855v3), Table I and Appendices C, E and F, are particularly close. The Airy variational profile at fixed mean energy, its constant and the sine profile under a cutoff are prior results. Their qubit criterion is reduced Choi infidelity. See also the assumptions in the interaction analysis in Appendix C.2. Even an exact reduced Choi optimum would not settle the joint question. Taking the square root of a mixed-state leakage probability can fail, as the [direct-sum example](../science/converse.md) shows.
* [Castellano et al. on entropic coherence](https://arxiv.org/abs/2509.01515) bound another resource for realizing gates. In contrast, our battery dimension and entropic coherence are unrestricted.

The [lower bound here](../science/converse.md) uses the two extreme input energies **of the change operator** through reference tags. It combines the classical overlap of total-energy laws with a trace norm estimate on the amplitude outside the ideal range. It applies to arbitrary mixed finite batteries, spectra and conserving interactions. The finite device construction and marginal lower bound then give the two sharp ratios for balanced changes. We make no priority claim for the overlap inequality, packet shapes, trace-norm identities or sensitivity of correlations to discarding registers.

## Related calculations with different promises

[Quantum Control Coherence](https://github.com/GoGoKo699/Quantum-Control-Coherence) optimizes dimension and entropic coherence for a reduced gate. [Heralded Gate Battery](https://github.com/GoGoKo699/Heralded-Gate-Battery) imposes an exact success branch and studies the channel after discarding a flag. Both use energy shifts. Here the battery remains accessible and there is no flag. [Quantum Coherence Reuse](https://github.com/GoGoKo699/Quantum-Coherence-Reuse) targets preparation of a specific coherent state with balanced initial and final mean excitation. Its input promise excludes the pair of oppositely demanding unknown inputs used here.

## Mathematical tools

[Watrous, The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/), Sections 1.1, 2.1–2.2 and 3.1–3.3, supplies the channel and trace-norm background. The ensemble minimization in the mixed-state proof can also be obtained from the measurement characterization of fidelity in Section 3.2.2 by using the two positive matrices $`\sigma`$ and $`\sqrt\sigma Z^\dagger Z\sqrt\sigma`$. We give a direct finite-dimensional proof. The [NIST Digital Library of Mathematical Functions, Chapter 9](https://dlmf.nist.gov/9) gives the Airy equation, zeros and decay. These standard ingredients and the [learning guide](../learning/README.md) are separate from the physical optimization.

[Scientific guide](../science/README.md) · [Overview](../README.md)
