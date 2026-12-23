# A bit flip with a finite battery

Take a qubit with energies 0 and 1. Flipping it raises one input by one unit and lowers the other by one unit. A battery must accommodate both possibilities while preserving superpositions. Here the [joint return error](model.md) is exactly solvable at every energy span.

**Theorem.** Allow arbitrary finite spectra of span at most $`L\ge0`$, arbitrary mixed initial batteries and one conserving unitary. Put $`m=\lfloor L\rfloor`$. The least joint half-diamond error of the bit flip is

```math
\varepsilon_J^\star=\sin\!\left(\frac{\pi}{m+2}\right).
```

The number of possible steps of length one matters. Adding many levels between the rungs cannot extend a chain of unit steps.

## Lower bound from a reference qubit

Use an input $`|\psi\rangle=(|00\rangle+|11\rangle)/\sqrt2`$ on the system and an inert reference. Let $`|\phi\rangle=(X\otimes I)|\psi\rangle`$. Write $`V_{ij}=\langle i|V|j\rangle`$ for the battery blocks of the implementation. The maps from battery vectors to the complete output are isometries,

```math
Wb=V_{SB}(|\psi\rangle\otimes b),\qquad
Tb=|\phi\rangle\otimes b .
```

The tag removes the amplitudes that leave the bit unchanged from the overlap. In particular,

```math
T^\dagger W=(V_{10}+V_{01})/2 .
```

The two blocks shift energy by minus one and plus one, respectively. Each has norm at most one. Group battery eigenspaces into maximal chains of consecutive unit steps, splitting at every gap. In a chain with $`q`$ eigenspaces let $`x_j`$ be the norm of the component of $`b`$ on the $`j`$th eigenspace. By the triangle inequality the output component norm of $`T^\dagger W b`$ there is at most $`(x_{j-1}+x_{j+1})/2`$, with zero boundary values.

The real symmetric matrix for this averaging has eigenvectors with coordinates $`\sin(jr\pi/(q+1))`$ and eigenvalues $`\cos(r\pi/(q+1))`$ for $`1\le r\le q`$, by the sine addition formula. Since $`q\le m+1`$, summing squared norms over the chains gives

```math
\|T^\dagger W\|\le\cos\theta,\qquad
\theta=\frac{\pi}{m+2}.
```

### Why the bound survives mixing

Let $`P=WW^\dagger`$ and $`Q=TT^\dagger`$. Singular vectors of $`T^\dagger W`$ give orthonormal bases $`w_i,t_i`$ of the two ranges with $`\langle t_i,w_j\rangle=c_i\delta_{ij}`$ and $`0\le c_i\le\cos\theta`$. Their paired two-dimensional planes are mutually orthogonal. In each plane $`(P-Q)^2=(1-c_i^2)I`$. The observable

```math
D_i=(P-Q)/\sqrt{1-c_i^2}
```

on that plane has norm one and expectations $`+\sqrt{1-c_i^2}`$ on $`w_i`$ and $`-\sqrt{1-c_i^2}`$ on $`t_i`$. Take the direct sum and extend by zero. This one observable separates **any** two density matrices supported on the respective ranges by at least $`2\sin\theta`$ in expectation, since it has no cross terms between planes. Trace-norm duality proves the joint lower bound for the tagged input, including mixed batteries.

## Matching battery and interaction

Use energies $`k=0,\ldots,m`$ and the real amplitudes

```math
b_k=\sqrt{\frac{2}{m+2}}\sin((k+1)\theta).
```

Swap $`|1,k\rangle`$ with $`|0,k+1\rangle`$ for each $`0\le k\lt m`$. Multiply both remaining states $`|0,0\rangle`$ and $`|1,m\rangle`$ by $`i`$. This is a unitary within each total energy sector. The shifted packet overlaps the original by $`\sum_{k=0}^{m-1} b_k b_{k+1}=\cos\theta`$, by the same eigenvector identity. Since $`b_0=b_m`$,

```math
X^\dagger\langle b|V|b\rangle
=\cos\theta\,I+i b_0^2 X .
```

For every pure system and reference input, the real part of the overlap with the product target is therefore $`\cos\theta`$. The half trace distance of the two pure outputs is at most $`\sin\theta`$. Purification and partial trace cover all inputs. The endpoint phases protect the real part, which a reference-tagged input alone would not test.

## A battery that passes the separate tests

For $`m\ge 3`$, choose an integer $`1\le w\le m/2`$. Take a normalized sine packet $`u_j=\sqrt{2/(w+1)}\sin(j\pi/(w+1))`$ for $`1\le j\le w`$, zero elsewhere. Uniformly mix its $`M=m-w`$ translates starting at levels $`1,\ldots,M`$. All occupied levels are interior. Use the same swaps. Write $`P_t`$ for the packet projector starting at $`t`$.

* On an energy eigenstate the battery shifts one step. Its difference from the initial mixture telescopes to $`(P_0-P_M)/M`$ or $`(P_{M+1}-P_1)/M`$. The endpoint packets in each difference are orthogonal. Tracing the system kills the cross terms between the two paths. Even with a reference, the output is a sum of conditional battery states tensored with positive reference blocks whose traces sum to one. Hence the battery half-diamond error is exactly $`1/M`$.
* Undoing the ideal flip leaves the populations intact and multiplies the off-diagonal by $`c=\sum_j u_j u_{j+2}`$. This is a phase flip with probability $`(1-c)/2`$. Its half-diamond error equals that probability, since a plus input detects a phase flip perfectly. The norm of a two-step difference is at most twice the one-step norm, so $`1-c\le 4(1-\cos(\pi/(w+1)))`$.

For $`\sqrt m\ll w\ll m`$ the gate error is negligible compared with $`1/m`$. The [energy bound](marginal.md) then shows that this mixture attains the best leading separate error. The two tests optimize over different implementations.

## A finite separation

With $`L=16`$ and $`w=7`$ the mixture gives battery error $`1/9`$ and gate error $`0.128141`$ to six decimal places. Its larger error is below the **universal** joint minimum $`\sin(\pi/18)\simeq 0.173648`$. Thus no implementation at this budget can meet a joint tolerance of 0.15, although the mixture passes both separate tests at that tolerance. See the [matrix checks](../verification/README.md).

[Return to the scientific guide](README.md)
