# Reading the return cost

A qubit in a superposition can either take energy from a battery or give it back. A later observer sees a different experiment depending on which registers remain accessible. The distinction already appears for a single bit flip. No repeated-use limit is necessary.

## From one qubit to many levels

1. [The finite bit flip](bit-flip.md) gives an explicit device and an observable that witnesses the joint lower bound for every allowed initial state. Try the tolerance 0.15 before taking any limit.
2. [Model and theorem](model.md) define the three experiments. The gate-only cost sees the spread of possible energy changes. A battery measurement can also see their absolute size.
3. [Separate return](marginal.md) uses a bounded measurement of energy to handle spectra with arbitrarily high levels. Its sensitivity decreases linearly to zero. This makes the proof depend only on the first moment.
4. [Two tagged inputs](converse.md) reduce an arbitrary device to an overlap of total-energy distributions. The sine and Airy coefficients come from two different scalar bounds on that overlap. Sections 5 and 6 explain why taking the square root of an average leakage would give a false mixed-state argument.
5. [Constructions](construction.md) implement the matching upper bounds. A change to the interaction cancels a coherent second-order error for gates that mix energy levels. The last section replaces the continuous calculation with finite batteries even for irrational energy ratios.

## What the comparison means

A gate test that loses access to the battery can see leakage only as a probability on the tagged input. A joint measurement can detect an amplitude between the passing and failing subspaces. Measuring the battery in isolation loses that information too. Averaging packet locations exploits this loss while keeping each packet wide enough to preserve the gate.

The three experiments compare distances to specified channels. They do not estimate entanglement or mutual information directly. A finite joint error provides a composable one-use approximation to a product output. A separate error measures what each observer sees alone. Neither number certifies indefinite use. A repeated-use guarantee would need to specify the rest of the protocol and track accumulated error.

[Related work](../references/README.md) · [Reproduction](../verification/README.md) · [Learning route](../learning/README.md) · [Overview](../README.md)
