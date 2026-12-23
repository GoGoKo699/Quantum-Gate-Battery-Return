# Quantum Gate Battery Return

**Can a battery pass a return test and still carry a record of the gate it powered?** Yes. A device can pass separate checks on the gate output and the battery while failing a test of the two together. For a bit flip, demanding a product output costs **π times as much energy span** at high accuracy. If only the initial mean energy is limited, the factor is **2.752**.

## Try a 17-level battery

Give a qubit energies 0 and 1 and its battery energies 0 through 16. Ask for a bit flip with error at most 0.15. Errors are half-diamond distances, so a tester can keep a reference entangled with the input.

| What the tester can inspect | Error | Outcome |
| --- | ---: | --- |
| Gate output of the mixed battery design | 0.128141 | Pass |
| Returned battery of the same design | 0.111111 | Pass |
| Output and battery together, best possible device | 0.173648 | Fail |

The last line is a lower bound on **every** device with this energy span, even if it uses different levels or degeneracies. It is attained. For a span $`L`$ in units of the qubit gap, the [exact joint minimum](science/bit-flip.md) is

```math
\varepsilon_J^\star=\sin\!\left(\frac{\pi}{\lfloor L\rfloor+2}\right).
```

The device exchanges one energy unit with the battery as it flips the qubit. For the separate tests, mix a smooth packet over many starting levels. Moving the battery by one step changes the mixture only at the ends. For the joint test, use one broad coherent packet. Its overlap with a shifted copy controls the error.

## Which gates pay the same price?

Let $`R`$ be the largest absolute change in expected system energy caused by the gate. If the largest gain and loss have equal magnitude, the optimal errors have the following leading terms. This includes any number of parallel Hadamards on equal-gap qubits.

| Energy budget | Gate alone | Larger of separate errors | Joint return |
| --- | ---: | ---: | ---: |
| Span $`L`$ | $`\pi^2 R^2/L^2`$ | $`R/L`$ | $`\pi R/L`$ |
| Initial mean $`E`$ | $`\kappa^2 R^2/E^2`$ | $`R/(2E)`$ | $`\kappa R/E`$ |

Here $`\kappa\simeq1.376084`$ comes from the first Airy zero. Each column is optimized separately. The system energy span is small compared with the budget, and the gate's energy change remains a positive fraction of that span. With asymmetric changes we obtain sharp gate and separate costs and bounds on the joint cost. See the [full theorem and examples](science/model.md).

The battery is finite, can start mixed and is initially independent of the input. The only interaction is a closed energy-conserving unitary. No extra environment can take away correlations. The costs concern the energy supplied, with no bound on preparation effort, dimension or interaction time.

## Read and reproduce

* Start with the [scientific guide](science/README.md) or the [17-level example](science/bit-flip.md). The [lower bound](science/converse.md) explains how the result survives rare high-energy components.
* Build the [finite devices](science/construction.md) and compare them with [previous gate and coherence results](references/README.md).
* Follow the [learning guide](learning/README.md) and [30 milestones](learning/MILESTONES.md). The [retrieval guide](llms.txt) links questions to proofs.
* Run the [numerical checks](verification/README.md) from the repository root.

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
