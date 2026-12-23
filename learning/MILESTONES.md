# How accurately can a quantum battery be returned?

The six background questions build one test for a meaningful separation. The 24 research questions put it to work in four steps of six questions each. Solve a qubit, bound an arbitrary gate, check the effect of mixing, then build matching devices. Each step ends in a synthesis. This gives most of the map to the two arguments a complete result needs, a restriction on every device and an explicit way to reach it.

Each question pairs a tool from John Watrous, [*The Theory of Quantum Information* (2018)](https://cs.uwaterloo.ca/~watrous/TQI/), with the project argument that uses it. The section links open the author's free chapter PDFs. The battery results and the calculus behind the sine and Airy profiles are developed in the project files.

## Phase I · Background and preliminaries

### M01. What can an energy-conserving device actually do?

Draw the system and an independent battery entering one unitary. Group their basis states by total energy. Explain why arbitrary rotations inside a group are allowed and why a change of group would require an extra resource. This determines which devices count.

Start here · [Watrous §1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf#page=24) · [Physical resources](../science/model.md#physical-resources)

### M02. Whose correlations must the device preserve?

Draw a reference entangled with the gate input and trace the output over each physical register in turn. Explain why the user can inspect the reference, while a hypothetical purifier of the initial battery is outside the return promise. This fixes which states enter the comparisons.

Builds on M01 · [Watrous §2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=10) · [Input and return](../science/model.md#physical-resources)

### M03. How do the three tests differ?

Write the ideal joint channel, then discard the battery or the system. Check that the ideal battery channel returns the same state for every input and leaves it independent of the reference. Identify the extra correlations detectable when both outputs are available.

Builds on M02 · [Watrous §§2.2.1–2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=15) · [Three tests](../science/model.md#three-tests)

### M04. Why measure error with half the diamond norm?

Relate trace distance to a binary discrimination experiment. Then allow a reference and maximize over inputs to obtain a channel test. Explain why one carefully chosen input certifies a lower bound, while a proposed device needs a guarantee for every input.

Builds on M02, M03 · [Watrous §3.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=2) · [Watrous §3.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=43) · [Error convention](../science/model.md#three-tests)

### M05. Which energy changes matter most?

Diagonalize Δ, the difference between the gate-transformed Hamiltonian and the original one. Find the largest absolute change R and half the range d. Relate R to the demand from one input and 2d to the contrast between two inputs. Check that both vanish for a commuting gate.

Builds on M01, M03 · [Watrous §1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf#page=24) · [Energy changes](../science/model.md#the-energy-changes-that-set-the-scale)

### M06. What would count as evidence that separate tests miss something?

**Synthesis.** Use partial trace to order the gate, separate and joint errors for one device. Then describe how to prove a strict separation of the optima at a fixed budget. You need a device passing both separate tests and a joint lower bound covering every device.

Builds on M03, M04, M05 · [Watrous §3.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=52) · [Optimization problem](../science/model.md#three-tests)

## Phase II · Research narrative and innovation

**A · Solve a finite bit flip**

### M07. How can one input probe both directions of energy flow?

Apply the flip to half of a Bell pair. Work out the overlap between the actual and ideal output maps on battery vectors. The reference labels remove the unchanged-bit terms and leave an average of two opposite unit shifts. This is the test input sought in M06.

Builds on M04, M06 · [Watrous §2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=10) · [Reference qubit](../science/bit-flip.md#lower-bound-from-a-reference-qubit)

### M08. Can extra levels between the rungs help?

Draw the chains formed by gaps of exactly one energy unit. Bound the norm arriving at a rung by the average of its two neighbors' norms. Diagonalize this path matrix using a sine wave. Explain why only the integer part of the span controls the longest chain, even with degeneracies.

Builds on M01, M07 · [Watrous §1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf#page=24) · [Unit-step chains](../science/bit-flip.md#lower-bound-from-a-reference-qubit)

### M09. Why does the overlap bound survive mixing?

Pair the two output subspaces using singular vectors. In each resulting plane find a norm-one observable with opposite expectations on the two directions. Explain why combining these observables into one measurement works for every battery mixture. This converts the cosine bound into a sine distance.

Builds on M04, M08 · [Watrous §3.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=2) · [A common witness](../science/bit-flip.md#why-the-bound-survives-mixing)

### M10. Which battery guarantees that distance or less on every input?

Use the first sine mode as a battery packet and swap each pair of equal-total-energy states. Put the phase i on both unpaired endpoints. Verify that the endpoint contribution is imaginary for every input, so the real overlap gives a uniform bound matching M09.

Builds on M08, M09 · [Watrous §3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=16) · [Matching interaction](../science/bit-flip.md#matching-battery-and-interaction)

### M11. Why mix packets starting at different energies?

Shift a uniform mixture of interior packets by one rung and cancel common terms. Only the end packets remain. Then follow a qubit superposition through the same swaps. The two battery paths differ by two rungs, so their overlap determines the loss of gate coherence.

Builds on M03, M10 · [Watrous §2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=10) · [Two reduced channels](../science/bit-flip.md#a-battery-that-passes-the-separate-tests)

### M12. Can a tolerance of 0.15 distinguish the promises?

**Synthesis.** At span 16 and packet width 7, compare battery error 1/9 and gate error about 0.1281 with the universal joint minimum of about 0.1736. Explain why this settles M06. Identify which numbers come from one construction and which need the proof for arbitrary mixtures.

Builds on M06, M09, M10, M11 · [Watrous §3.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=52) · [Finite separation](../science/bit-flip.md#a-finite-separation)

**B · Find a bound for any gate**

### M13. What replaces the Bell pair for an arbitrary gate?

Tag equal amplitudes of the two extreme eigenvectors of Δ. Project the actual output onto the ideal system and reference vector, leaving the battery free. Name the passing map A and the rejected part Z. The rejection probability, called leakage, is observable in the gate test alone.

Builds on M05, M07 · [Watrous §2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=43) · [Tagged inputs](../science/converse.md#1-tag-the-energy-changes)

### M14. What survives if we measure only the tag and total energy?

For a pure starting battery choose the normalized passing vector as the comparison battery when the projection succeeds. Express each measured energy law as a sum of independent system and battery energies. Bound the quantum overlap by the sum of square roots of paired outcome probabilities. This removes the unknown interaction.

Builds on M01, M13 · [Watrous §3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=16) · [Measured overlap](../science/converse.md#2-a-scalar-bound-on-the-overlap)

### M15. How can two different battery distributions give one useful bound?

Apply the weighted arithmetic–geometric mean inequality to each paired outcome. Use opposite signs of the test function h for the two tags and derive the common correction k. Check that averaging over the tags gives the same expression h² − d h′ on both sides. The two battery laws may now differ freely.

Builds on M05, M14 · [Watrous §2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=43) · [Scalar comparison](../science/converse.md#2-a-scalar-bound-on-the-overlap)

### M16. Why does π return under a span constraint?

Place the poles of a tangent just outside the allowed total energies. Differentiate to make the expression in M15 a negative constant. Check that the margin keeps the cubic remainder smaller than the overlap loss. Connect the resulting leakage amplitude πd/L at leading order to the sine mode in M08.

Builds on M08, M15 · [Watrous §3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=16) · [Span estimate](../science/converse.md#3-span-constraint)

### M17. What replaces the two endpoints under a mean constraint?

Use the negative logarithmic derivative of a shifted Airy function. Show how its differential equation turns the quadratic expression into a linear function of energy, whose expectation a mean can control. Move away from the zero and flatten the argument at large energies. The test stays bounded while the full probability law remains intact.

Builds on M14, M15 · [Watrous §2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=43) · [Bounded Airy test](../science/converse.md#a-bounded-airy-test)

### M18. How can the same argument cover a nearly empty packet and a rare energetic one?

**Synthesis.** For a pure component of mean m, bound the unnormalized energy after projection by m + n. Scale the test by m + √(nE) and handle a small passing probability separately. Recover the uniform leakage amplitude bound with coefficient κ. Explain why averaging its square gives a gate bound under either budget.

Builds on M13, M16, M17 · [Watrous §2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=10) · [Uniform expansion](../science/converse.md#uniform-expansion) · [Gate bound](../science/converse.md#5-the-gate-error-and-a-trap-for-the-joint-error)

**C · Prove what mixtures cannot hide**

### M19. Why is the square root of leakage unsafe for mixtures?

Give the sine battery a second, orthogonal sector where the device does nothing. Compute the joint error and leakage by adding the weighted sector values. Compare the average distance with the root mean square distance. This example pinpoints the failed step in extending the pure-state argument.

Builds on M10, M18 · [Watrous §3.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=2) · [Counterexample](../science/converse.md#5-the-gate-error-and-a-trap-for-the-joint-error)

### M20. What information does the off-diagonal block retain?

Reflect about the passing subspace and subtract the reflected state difference. The remaining block records coherence between passing and rejected outputs. Derive the compression by Q = A†A, then check that the retained mass tends to one at small error and its unnormalized energy is at most E + 2n.

Builds on M13, M18, M19 · [Watrous §1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf#page=24) · [Block and compression](../science/converse.md#keep-an-off-diagonal-block)

### M21. Which ensemble makes the trace norm equal an average amplitude?

Start with the triangle inequality and check its direction. Diagonalize the positive operator in the ensemble proof on the support of the compressed state. Use its eigenvectors to attain equality, then apply Jensen's inequality with normalized weights. This recovers the joint bound without taking the square root of averaged leakage.

Builds on M18, M20 · [Watrous §1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf#page=24) · [Minimizing ensemble](../science/converse.md#choose-an-ensemble-that-realizes-the-trace-norm) · [Joint bounds](../science/converse.md#finish-both-bounds)

### M22. How far must the battery move under a hard cap?

Choose one input attaining the absolute change R. Turn each rescaled Hamiltonian into a measurement effect and use conservation to bound R by the sum of span-weighted marginal errors. Then move a tiny probability to a very high energy to see why a mean cannot simply replace the cap.

Builds on M04, M05, M12 · [Watrous §2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=43) · [Hard upper level](../science/marginal.md#a-hard-upper-level)

### M23. Which bounded measurement still detects a mean-energy change?

Integrate the positive part of 1 − x/2 to build a bounded observable of rescaled total energy. Its expected slope on the initial battery is at least one half. Project the system onto its nearly pure target and explain why the product approximation is needed only in the term already multiplied by n/E.

Builds on M17, M22 · [Watrous §2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=10) · [Mean-energy measurement](../science/marginal.md#a-bounded-measurement-for-a-mean-budget)

### M24. Which lower bounds must a construction match?

**Synthesis.** Make a two-row table for span and mean. Enter the leading lower bounds for gate, separate and joint tests, tracking the square in the gate column and the factor of two in the mean separate column. Explain why a single extreme input yields R while the tagged pair yields d.

Builds on M18, M21, M22, M23 · [Watrous §3.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=52) · [Gate and joint bounds](../science/converse.md) · [Separate bounds](../science/marginal.md)

**D · Build finite devices and read the theorem**

### M25. How do the qubit swaps generalize to real energy gaps?

Pair each system transition with the opposite battery translation. In Fourier coordinates verify unitarity at every frequency and bound the derivative of the relative gate by R. Integrating this estimate connects the joint error to the derivative norm of a battery packet. The continuous line is a calculation aid awaiting a finite realization.

Builds on M10, M24 · [Watrous §§2.2.1–2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=15) · [Translation rule](../science/construction.md#the-translation-rule) · [Joint estimate](../science/construction.md#the-joint-error-measures-an-amplitude)

### M26. Why can the gate error fall quadratically?

Trace out the battery and average the frequency-dependent channels. Show how a real packet cancels the odd term and identify the remaining coherent commutator. Incorporate its inverse correction into the same conserving interaction. Center Δ inside the double commutator to see why d² controls the gate coefficient.

Builds on M05, M25 · [Watrous §3.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=43) · [Corrected gate](../science/construction.md#removing-the-coherent-error-in-the-reduced-gate)

### M27. Which packets realize π and κ?

Compute the derivative norm of the normalized sine on a unit interval. For the Airy profile, integrate its equation against the profile and against position times its derivative to recover mean one and derivative norm κ. Explain how smooth cutoffs and a little mean slack preserve these limits while leaving room for energy shifts.

Builds on M16, M17, M25, M26 · [Watrous §1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf#page=24) · [Pure profiles](../science/construction.md#choosing-the-pure-packet)

### M28. How can one mixed battery achieve both separate guarantees?

Average a narrower packet over many centers with the same interaction throughout. Show that the gate loses its first-order term while the battery retains a derivative that integrates to the two endpoints. Relate the available lengths, almost L or almost 2E, to the two lower bounds in M24.

Builds on M11, M24, M25 · [Watrous §2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=10) · [Mixture construction](../science/construction.md#a-mixture-for-the-separate-tests)

### M29. Can a finite battery handle irrational energy gaps exactly?

Separate the sampling mesh from integer labels that record exact energy transfers. Check orthogonality on active labels and complete the isometry within each energy sector. Then compare the Gram matrices of all shifted and unshifted packets together. A common coordinate system preserves the return test while the sampled channel errors converge.

Builds on M01, M25, M27, M28 · [Watrous §2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=20) · [Finite realization](../science/construction.md#finite-realization)

### M30. When do we know the exact leading cost of joint return?

**Synthesis.** Compare M24 with the finite devices. For parallel Hadamards show that R = d and derive the joint-to-separate ratios π and 2κ. For the three-level cycle compute R = 2 and d = 3/2 and mark the remaining gap. State why the limits require a budget large compared with n and d/n bounded away from zero.

Builds on M06, M12, M24, M29 · [Watrous §3.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=52) · [Theorem](../science/model.md#theorem-for-large-budgets) · [Examples and limits](../science/model.md#examples-and-boundary)

[Learning guide](README.md) · [Scientific guide](../science/README.md)
