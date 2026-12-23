# How much must the battery itself move?

A gate can shift the system energy by as much as $`R=\|U^\dagger H U-H\|`$ in expectation. Choose a pure input $`|v\rangle`$ attaining this absolute change. Write $`\tau=U|v\rangle\langle v|U^\dagger`$, $`\omega`$ for the actual joint output and $`\delta=\varepsilon_M`$ for the larger of the two [separate errors](model.md). Each reduced state is within trace distance $`\delta`$ of its target. This single input suffices for both lower bounds.

## A hard upper level

For a bounded observable the change of expectation between two states is at most its spectral span times their trace distance. Indeed, after subtracting its minimum and dividing by the span it is a measurement effect. Exact conservation then gives

```math
R\le n\varepsilon_G+L\varepsilon_B\le(n+L)\delta .
```

The [mixture construction](construction.md) attains $`R/L`$ to leading order. The same argument cannot use $`E`$ in place of $`L`$. At fixed mean, tiny probability changes on high levels can change energy by a finite amount.

## A bounded measurement for a mean budget

Let $`g(x)=\max(1-x/2,0)`$ for $`x\ge0`$ and let $`F(x)=\int_0^x g(t)\,dt`$. Then $`0\le F\le1`$, and $`g`$ is Lipschitz with constant $`1/2`$. Write $`Y=H_B/E`$. The operator $`F(Y)`$ measures the battery alone. The observable $`F(Y+H/E)`$ is conserved, suppressing identities on the other factor. Since the two operators inside commute,

```math
F(Y+H/E)=F(Y)+(H/E)g(Y)+K,
\qquad \|K\|\le n^2/(4E^2).
```

The remainder follows from integrating the Lipschitz estimate on each joint eigenvalue. It holds on the full spectrum, including arbitrarily high energies. Put $`q=\mathrm{Tr}(\beta g(Y))`$. The inequality $`g(x)\ge1-x/2`$ implies $`q\ge1/2`$.

To evaluate the product term in the output, project the system onto $`\tau`$. This succeeds with probability $`p\ge1-\delta`$. For $`\delta\lt1`$ the normalized projected state is $`\tau\otimes\gamma`$ for a battery state $`\gamma`$. Its trace distance from $`\omega`$ is at most $`\sqrt{1-p}`$, by applying the same projection to a purification and tracing out the purifier. By contraction and the battery test, the distance between $`\gamma`$ and $`\beta`$ is at most $`\sqrt\delta+\delta`$. Consequently

```math
\tfrac12\|\omega-\tau\otimes\beta\|_1
\le 2\sqrt\delta+\delta .
```

In the conserved expectation, replacing $`\omega`$ by $`\tau\otimes\beta`$ **only in the product term** thus costs at most $`(n/E)(2\sqrt\delta+\delta)`$. The battery-only term changes by at most $`\varepsilon_B`$. Taking absolute values gives

```math
\frac{R q}{E}\le \delta
 +\frac nE(2\sqrt\delta+\delta)
 +\frac{n^2}{2E^2}.
```

For $`\delta\ge n/E`$ the desired bound is immediate. Otherwise the last two terms are $`o(n/E)`$, so $`\delta\ge(1-o(1))R/(2E)`$ when $`R/n`$ stays bounded below. The uniform mixture in the [upper bound](construction.md) spreads its centers over almost twice the allowed mean, which explains the factor of two.

[Scientific guide](README.md) · [The joint test](converse.md)
