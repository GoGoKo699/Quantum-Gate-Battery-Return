# What does a returned battery promise?

A device takes an unknown state on a finite system $`S`$ and a battery $`B`$ in a fixed independent state $`\beta`$. The device should perform a given unitary $`U`$ on the system. We ask how accurately it can do so if a second user expects the battery back.

## Physical resources

Set the ground energies to zero. The system Hamiltonian satisfies $`0\le H\le nI`$, where $`n`$ is its span. Choose any finite battery Hamiltonian $`H_B`$ and any state, including a mixed state. Real spectra and degeneracies are allowed. The only evolution is a joint unitary $`V`$ satisfying

```math
[V,H\otimes I+I\otimes H_B]=0 .
```

There is no postselection, auxiliary power source, discarded environment or external random choice of device. Any internal memory must be included in the battery and is scored with it. The initial state may be a mixture without an accessible preparation record. A purifying system of the battery is outside the specification. A reference **for the gate input** is always allowed.

Choose **one** energy budget.

* **Span.** The largest battery energy is at most $`L`$.
* **Mean.** The initial expectation $`\mathrm{Tr}(\beta H_B)`$ is at most $`E`$. There is no uniform cap on the highest level or variance.

These are requirements on the supplied battery. They do not measure dissipated work. Dimension, state preparation, control complexity and interaction time are unrestricted. Each implementation has finite dimension, which may grow with the requested accuracy.

## Three tests

Write $`\Phi(\rho)=V(\rho\otimes\beta)V^\dagger`$, $`\mathcal U(\rho)=U\rho U^\dagger`$ and $`\mathcal B(\rho)=\beta\,\mathrm{Tr}\rho`$. For channels write $`D(\Lambda,\Gamma)=\tfrac12\|\Lambda-\Gamma\|_\diamond`$. This is the largest output trace distance over input states including a reference as large as the input. Purifying the input suffices by convexity and the Schmidt decomposition. The reference passes through unchanged by the channel.

```math
\begin{aligned}
\varepsilon_G &= D(\mathrm{Tr}_B\circ\Phi,\mathcal U),\\
\varepsilon_B &= D(\mathrm{Tr}_S\circ\Phi,\mathcal B),\\
\varepsilon_M &= \max\{\varepsilon_G,\varepsilon_B\},\\
\varepsilon_J &= D(\Phi,\rho\mapsto\mathcal U(\rho)\otimes\beta).
\end{aligned}
```

The gate test $`G`$ ignores the battery. The separate tests $`M`$ demand both accurate computation and accurate battery return from **one device**. Each test keeps the reference. The joint test $`J`$ also detects correlations between the output and the battery. Discarding systems gives $`\varepsilon_G\le\varepsilon_M\le\varepsilon_J`$. A star denotes the separate infimum of each score over allowed implementations at the indicated budget.

## The energy changes that set the scale

Put $`\Delta=U^\dagger HU-H`$ and write

```math
d=\frac{\lambda_{\max}(\Delta)-\lambda_{\min}(\Delta)}{2},
\qquad R=\|\Delta\|.
```

The operator norm $`R`$ is the largest absolute change in expected energy over inputs. The half-range $`d`$ measures how differently the battery must respond to two inputs. Since $`\Delta`$ is traceless, $`d\le R\le 2d`$. If $`d=0`$, applying $`U`$ alone gives zero error. Call the changes balanced when the two extreme eigenvalues are opposite, equivalently $`R=d`$. Any involution satisfies this because conjugation by $`U`$ then sends $`\Delta`$ to its negative.

## Theorem for large budgets

Take $`s=L`$ for span or $`s=E`$ for mean. Let $`n/s\to0`$ with $`d/n`$ bounded below by a positive constant. This includes every fixed noncommuting finite gate. Define

```math
\kappa=2(|a_1|/3)^{3/2}\simeq 1.376084,
```

where $`a_1`$ is the negative zero of the Airy function closest to zero. Set $`(C,b)=(\pi,1)`$ for span and $`(C,b)=(\kappa,1/2)`$ for mean. Then

```math
\begin{aligned}
\varepsilon_G^\star &\sim C^2 d^2/s^2,\\
\varepsilon_M^\star &\sim bR/s,\\
(C-o(1))d/s &\le \varepsilon_J^\star
\le (C+o(1))R/s .
\end{aligned}
```

Here $`\sim`$ means ratio tending to one. For balanced changes the joint coefficient is sharp. Thus the joint-to-separate ratio tends to $`\pi`$ for span and $`2\kappa\simeq2.752167`$ for mean. At fixed gate these are also the asymptotic ratios of budgets needed for the same small tolerance, by monotonicity and inversion. A single pure construction attains both the gate and joint upper bounds. Optimizing the separate score uses a different, mixed battery.

**Proof map.** The [tagged inputs](converse.md) give both gate and joint lower bounds. A [bounded energy measurement](marginal.md) gives the separate lower bound. The [finite devices](construction.md) give every upper bound. A [single bit flip](bit-flip.md) also has an exact joint formula for every span.

## Examples and boundary

For $`N`$ unit-gap qubits with summed excitation number and a Hadamard on each, $`n=N`$. Each local change is $`(Z-X)/2`$ in Pauli notation, with eigenvalues $`\pm1/\sqrt2`$. The local terms commute across sites, giving $`R=d=N/\sqrt2`$. All three laws hold for the whole parallel gate, including entangled inputs, when the budget grows faster than $`N`$.

For a cyclic shift $`0\mapsto2,\ 1\mapsto0,\ 2\mapsto1`$ on three equally spaced levels, $`\Delta`$ has eigenvalues $`2,-1,-1`$. Here $`d=3/2`$ and $`R=2`$. The two joint bounds leave a gap. We do not assert that either coefficient is optimal in general. The theorems also give no uniform small-angle law as $`d/n\to0`$, or guarantee for repeated adaptive reuse with a fixed error.

[Scientific guide](README.md) · [Related work](../references/README.md)
