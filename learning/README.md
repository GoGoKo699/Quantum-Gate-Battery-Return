# Learning guide · Which registers are visible?

Start with the [30 questions](MILESTONES.md). The first six define a fair experiment. The remaining 24 use it to compare what a particular device can do with what every device must pay. A useful first stopping point is M12, where the whole distinction can be seen with one qubit.

## One source to read alongside the proofs

Use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press, 2018. The links below open the author's freely available standard-layout manuscript. Page numbers refer to the printed numbering.

| Read when needed | How it enters this problem |
| --- | --- |
| [§1.1.3, p. 24](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf#page=24) | Singular vectors split two output subspaces into planes in the [bit-flip proof](../science/bit-flip.md). |
| [§2.1.3, p. 67](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=10) and [§2.2, p. 72](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=15) | Partial traces turn a single device into three experiments in the [model](../science/model.md). A purification can be used to bound a distance even when the laboratory has no access to the purifier. |
| [§3.1.1, p. 125](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=2) and [§3.2, p. 139](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=16) | A bounded measurement distinguishes states. The pure-state overlap formula is powerful, but M19 shows the danger of applying it directly to mixtures. |
| [§§3.3.2–3.3.3, pp. 166–175](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=43) | The completely bounded trace norm is the diamond norm used here. Each error includes a factor of one half. Keep a reference even when you discard one physical output. |

## Work through the first separation

**1. Follow the energy.** Label a basis state by the bit and the battery level. An input zero at level 8 can flip to a one at level 7. An input one at level 8 can flip to a zero at level 9. In superposition, the two battery paths end two steps apart. Their overlap matters even if the battery's mean barely changes.

**2. Choose the measurement.** For an interior battery packet, trace out the battery and undo the flip on the qubit. The two-step overlap multiplies the off-diagonal elements. A plus-state input makes this reduction in coherence visible. Now trace out the qubit instead. A uniform mixture of packet locations shifted one step shares every interior location with the original mixture. Only two terms remain in the difference. These are two tests of the same swaps.

**3. Change the claim.** An upper bound for one mixture cannot rule out a better joint device. For that, attach half of a Bell pair to the gate. Any conserving interaction must move amplitude along chains whose rungs are one energy unit apart. M07–M10 show how their lengths limit the overlap for every battery. At M12 check the three numbers against 0.15 using the [verification script](../verification/README.md).

## Where the research begins

For general gates, an energy eigenstate need not maximize the change in expected energy. Diagonalize the **difference** of the two Hamiltonians in the input frame. Tag the extremal eigenvectors coherently and read [the overlap argument](../science/converse.md). The reference labels the branches without requiring a measurement of which one occurred.

For a mean budget, a hard cutoff would omit precisely the high-energy components a competing design might use. Follow two separate fixes. The [battery measurement](../science/marginal.md) flattens at high energy. The [joint proof](../science/converse.md) instead bounds a weighted overlap for the entire energy distribution. To see why the constants are achievable, compare the derivatives of the sine and Airy packets in the [construction](../science/construction.md). These energy-dependent arguments are developed here. The textbook supplies the language of comparison.

At M30, compare the two extreme energy changes for a qubit flip and for a three-level cyclic gate. Explain why the joint bounds coincide for the flip and leave a gap for the cycle.

[Scientific guide](../science/README.md) · [Overview](../README.md)
