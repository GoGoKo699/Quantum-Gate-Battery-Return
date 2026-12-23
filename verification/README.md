# Reproducing the numerical checks

Run from the repository root with Python 3.10 or newer. The checks use NumPy and SciPy and need no input data.

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

## Expected output

```text
Bit flip   passed spans 0, 1, 2, 3, 8, 16
17 levels   gate 0.128141   battery 0.111111   joint floor 0.173648
Compression   rank 9   trace norm 0.21189517   ensemble 0.21189517
Airy   mean 1.00000000   derivative norm 1.3760835433
Hadamard   corrected Bell distance / m2 0.499994
All checks passed
```

## What the checks establish

The [script](check.py) uses the [half trace distance convention](../science/model.md). For the 17-level battery, **both separate errors fall below 0.15**. The [bit-flip theorem](../science/bit-flip.md) rules out that joint tolerance for every device with the same span.

| Check | Numerical evidence |
| --- | --- |
| Bit flip | Build the full conserving swap matrix including the two endpoint phases. Check unitarity, conservation, the overlap operator and the tagged output distance. |
| Separate tests | Mix nine translates of a seven-level packet. Trace out each subsystem on all four input matrix units. Measure the gate error on the plus state and the battery error on both energy eigenstates. |
| [Mixed battery](../science/converse.md) | Use the same mixture to test the off-diagonal bound, compressed mass and energy. Diagonalize on the nine-dimensional support and reconstruct the minimizing ensemble in equation (7). |
| [Mean budget](../science/marginal.md) | Integrate the Airy profile and its derivative on the half-line. Check the bounded measurement on a distribution with a level at a trillion times the mean and a step crossing the cutoff. |
| [Hadamard correction](../science/construction.md) | Use a sine-squared packet on levels 0 through 512. Compare the normalized Choi matrix before and after correction with each predicted second-order term. The packet has derivative energy `m2 = 4π² / (3 × 512²)` in the continuous model. |

The absolute tolerance is `2e-12` for matrix identities and quadrature. The finite Hadamard expansion allows `1e-4` after division by `m2` for higher-order terms. The Bell distance checks one input. The analytic proofs supply the worst-case guarantees, the optimization over devices and the uniform limits.
