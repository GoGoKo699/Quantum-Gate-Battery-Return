# Building finite batteries for all three tests

Use the [model and error conventions](model.md). The system Hamiltonian satisfies $`0\le H\le nI`$. Write $`A=U^\dagger HU`$, $`\Delta=A-H`$, $`R=\|\Delta\|`$ and let $`d`$ be half the spectral range of $`\Delta`$. The following are achievable half-diamond errors, with each entry giving an upper bound to leading order.

| Budget | Gate $`\varepsilon_G`$ | Separate tests $`\varepsilon_M`$ | Joint test $`\varepsilon_J`$ |
| --- | --- | --- | --- |
| Span $`L`$ | $`\pi^2 d^2/L^2`$ | $`R/L`$ | $`\pi R/L`$ |
| Mean $`E`$ | $`\kappa^2 d^2/E^2`$ | $`R/(2E)`$ | $`\kappa R/E`$ |

Here $`\kappa=2(|a_1|/3)^{3/2}\approx 1.37608`$ comes from the [Airy profile](#mean). Each entry allows a factor $`1+o(1)`$ as $`n/L`$ or $`n/E`$ tends to zero with $`d/n`$ bounded below by a positive constant. This includes a fixed noncommuting gate. The [converse](converse.md) explains the role of $`d`$ in the joint lower bound. When $`R\gt d`$, the joint column here makes no claim of optimality.

A single broad pure packet gives the gate and joint columns together. For the separate tests we mix narrower packets over many starting energies. This cancels the first-order change of the battery throughout the interior of the mixture. Only the two ends contribute at first order.

The proof first calculates with translations on a line. The [finite realization](#finite-realization) below replaces that calculation with one finite battery and one exactly conserving unitary for any prescribed accuracy.

## The translation rule

Let $`H=\sum_{a=1}^r e_a P_a`$ use distinct energies and the full eigenspace projectors. If the system goes from energy $`e_b`$ to $`e_a`$, the battery must gain $`e_b-e_a`$. On $`L^2(\mathbb R)`$ write $`T_s f(x)=f(x-s)`$. For any system unitary $`D`$ use

```math
V_D=\sum_{a,b}P_a D P_b\otimes T_{e_b-e_a}.
```

Take the unitary Fourier transform with kernel $`e^{-iqx}/\sqrt{2\pi}`$. At each $`q`$ this rule acts by $`e^{iqH}D e^{-iqH}`$, a unitary. Undo the ideal output $`U`$ on the system for the error calculation. With $`D=UC`$, the resulting matrix is

```math
M_C(q)=e^{iqA} C e^{-iqH}.
```

For a normalized real smooth packet $`f`$ of compact support, set $`m_j=\int |q|^j |\widehat f(q)|^2\,dq`$. In particular $`m_2=\|f'\|_2^2`$ and $`m_4=\|f''\|_2^2`$. The joint isometry sends an input vector $`v`$ to the function $`q\mapsto\widehat f(q) M_C(q)v`$. Tracing out the battery therefore averages the corresponding unitary channels against $`|\widehat f|^2`$. All norm bounds below allow an identity on an arbitrary reference.

## The joint error measures an amplitude

First set $`C=I`$ and abbreviate $`M=M_I`$. Differentiating gives

```math
M'(q)=i e^{iqA}\Delta e^{-iqH},
\qquad \|M(q)-I\|\le R|q|.
```

The joint isometry differs from the ideal one by at most $`R\sqrt{m_2}`$ in operator norm. Indeed, square the pointwise estimate and integrate. For two isometries $`W,J`$, the half-diamond distance between their channels is at most $`\|W-J\|`$, by expanding $`W\rho W^\dagger-J\rho J^\dagger`$ in two differences and applying the trace norm inequality for products. Allowing a correction $`C`$ adds at most $`\|C-I\|`$. Thus

```math
\varepsilon_J\le R\sqrt{m_2}+\|C-I\|.
```

## Removing the coherent error in the reduced gate

For a matrix $`X`$, let $`\mathcal K_X(\rho)=[X,\rho]`$. Its diamond norm is at most $`2\|X\|`$ by the same product inequality. Write $`\Omega=[A,H]`$. The relative channel at $`q`$ with $`C=I`$ is the product of two exponentials. Multiplication to second order gives

```math
\begin{aligned}
e^{iq\mathcal K_A}e^{-iq\mathcal K_H}
&=\mathrm{id}+iq\mathcal K_\Delta\\
&\quad+\tfrac{q^2}{2}(\mathcal K_\Omega-\mathcal K_\Delta^2)
+\mathcal R(q).
\end{aligned}
```

Here $`[\mathcal K_A,\mathcal K_H]=\mathcal K_\Omega`$. The third derivative has diamond norm at most $`(4n)^3`$, since the exponential factors are unitary channels and each differentiated factor costs at most $`2n`$. Taylor's integral bound therefore gives $`\|\mathcal R(q)\|_\diamond\le (4n|q|)^3/6`$ for every real $`q`$. Real $`f`$ makes the Fourier probability density even, so the linear term integrates to zero.

The commutator $`\Omega`$ is skew-Hermitian. Choose the unitary used in the translation rule to be

```math
D=UC,\qquad C=\exp(-m_2 \Omega/2).
```

This changes the matrix of the conserving interaction. There is no extra physical gate on the system. We have $`\|C-I\|\le m_2 n^2`$ since $`\|\Omega\|\le 2n^2`$. In the channel product the correction inserts $`e^{-m_2\mathcal K_\Omega/2}`$ between the two exponentials. Its linear part is $`-m_2\mathcal K_\Omega/2`$, with diamond remainder $`O(m_2^2 n^4)`$ by the second derivative bound for this unitary channel path. Replacing the two outer factors around that linear part by identities costs $`O(m_2 n^3 |q|)`$, since each outer factor differs from identity by at most $`2n|q|`$.

Consequently the corrected relative gate $`\Phi`$ obeys

```math
\left\|\Phi-\mathrm{id}+\tfrac{m_2}{2}\mathcal K_\Delta^2
\right\|_\diamond
=O(n^3m_3+n^4m_2^2).
```

We used $`m_1 m_2\le m_3`$ by Hölder's inequality. Subtracting the midpoint of the spectrum times the identity from $`\Delta`$ preserves its commutator and reduces its norm to $`d`$. Thus $`\|\mathcal K_\Delta^2\|_\diamond\le 4d^2`$. Including the half in the error convention yields

```math
\varepsilon_G\le m_2 d^2+O(n^3m_3+n^4m_2^2).
```

The two different coefficients $`R`$ and $`d`$ have a physical origin. A common shift of the battery is visible in the joint output. A scalar phase at each Fourier variable disappears from the reduced channel.

## Choosing the pure packet

Write $`s=L`$ in the span problem and $`s=E`$ in the mean problem. For a fixed real normalized smooth profile $`u`$ of compact support, put $`f(x)=s^{-1/2}u(x/s)`$. Then $`m_2=\|u'\|_2^2/s^2`$ and $`m_3=O_u(s^{-3})`$. The joint correction is $`O_u((n/s)^2)`$ and the gate remainder is $`O_u((n/s)^3)`$ for $`n/s\le 1`$.

### Span

On the unit interval the normalized function $`\sqrt{2}\sin(\pi x)`$ has derivative norm $`\pi`$. Use smooth normalized approximations supported strictly inside $`(0,1)`$. One can cut off within distance $`2\delta`$ of each endpoint with cutoff slope $`O(1/\delta)`$. The function vanishes linearly at the endpoints, so the squared derivative error is $`O(\delta)`$. For each fixed approximation and sufficiently small $`n/L`$, the scaled support lies in $`[n,L-n]`$, leaving space for every energy transfer.

### Mean

Let $`a_1`$ be the negative zero of $`\mathrm{Ai}`$ closest to zero. Set $`b=2|a_1|/3`$, $`\kappa=2(|a_1|/3)^{3/2}`$, and normalize $`u_*(x)=c\,\mathrm{Ai}(bx+a_1)`$ on the positive half-line. The [Airy equation](https://dlmf.nist.gov/9.2.E1), [zero convention](https://dlmf.nist.gov/9.9.i) and [decay of the function and derivative](https://dlmf.nist.gov/9.7.ii) give $`u_*(0)=0`$, exponential decay at infinity, and

```math
-u_*''+2\kappa^2 x u_*=3\kappa^2 u_*.
```

Write $`K=\|u_*'\|_2^2`$ and $`\mu=\int_0^\infty x |u_*|^2\,dx`$. Multiplying by $`u_*`$ and integrating gives $`K+2\kappa^2\mu=3\kappa^2`$. Multiplying instead by $`x u_*'`$ and integrating by parts gives $`K/2-2\kappa^2\mu=-3\kappa^2/2`$. The boundary terms vanish by the stated endpoint behavior. Hence $`\mu=1`$ and $`\sqrt K=\kappa`$.

Cut off near zero as above and at a distance tending to infinity with bounded cutoff slope. The normalized approximations $`u_j`$ and their derivatives converge in $`L^2`$, and the first moments converge as well. For an approximation of mean $`\mu_j`$, compress or dilate the coordinate by $`t_j=(1-1/j)/\mu_j`$ for $`j\ge 2`$, replacing the profile by $`t_j^{-1/2}u_j(x/t_j)`$. Since $`t_j\to1`$, the derivative norm still tends to $`\kappa`$ and the mean lies strictly below one. After scaling by $`E`$, each fixed profile has support above $`n`$ for sufficiently small $`n/E`$. The strict mean slack accommodates sampling.

In both cases take the small-ratio limit for a fixed profile first, then let the profile approach the indicated shape. Equivalently, use successive profiles only once their support and remainder estimates hold at the desired tolerance. Since $`R\ge d`$ and $`d/n`$ stays bounded away from zero, this proves the gate and joint entries in the table, subject to the finite realization below.

## A mixture for the separate tests

Fix a real normalized smooth $`u`$ supported compactly in $`(0,1)`$. For width $`w`$ define $`f_y(x)=w^{-1/2}u((x-y)/w)`$ and $`\beta_y=|f_y\rangle\langle f_y|`$. Use $`D=U`$ for **every** translate. The initial battery state is the uniform mixture over $`n\le y\le n+\ell`$. There is no record of the chosen translate available to the interaction.

Write $`W_y`$ for the joint isometry in the frame with $`U`$ undone, and set

```math
J_y v=v\otimes f_y,\qquad
K_y v=\Delta v\otimes f_y'.
```

Here the prime means the derivative in $`x`$. Since $`M'(0)=i\Delta`$ and $`\widehat{f_y'}(q)=iq\widehat f_y(q)`$, the first-order term in $`W_y`$ is $`K_y`$. The derivative formula above gives $`\|M''(q)\|\le 2nR`$. Integrating the squared Taylor bounds yields

```math
\begin{aligned}
\|W_y-J_y\|&\le R\|f_y'\|_2,\\
\|W_y-J_y-K_y\|&\le nR\|f_y''\|_2.
\end{aligned}
```

For an input $`\rho`$ on the system and any reference, the difference from the ideal joint output has linear terms $`K_y\rho J_y^\dagger+J_y\rho K_y^\dagger`$. The trace norm of the remainder is at most

```math
2nR\|f_y''\|_2+R^2\|f_y'\|_2^2
=O_u(n^2/w^2).
```

Indeed, pair the isometry remainder with $`J_y`$ twice and keep the quadratic term in $`W_y-J_y`$. The same bound holds after either partial trace.

Tracing out the battery kills both linear terms since $`\langle f_y,f_y'\rangle=0`$. Tracing out the system gives a different result. Let $`X_\rho=\mathrm{Tr}_S((\Delta\otimes I)\rho)`$. Cyclicity on the traced factor gives the same $`X_\rho`$ for right multiplication. Trace norm contractivity and the product inequality give $`\|X_\rho\|_1\le R`$, even for entangled inputs. With the reference written first, the linear contribution becomes

```math
X_\rho\otimes
\big(|f_y'\rangle\langle f_y|+|f_y\rangle\langle f_y'|\big)
=-X_\rho\otimes\partial_y\beta_y .
```

The derivative integrates in trace norm, leaving $`X_\rho\otimes(\beta_n-\beta_{n+\ell})/\ell`$. Its half trace norm is at most $`R/\ell`$. We have proved

```math
\varepsilon_G=O_u(n^2/w^2),\qquad
\varepsilon_M\le R/\ell+O_u(n^2/w^2).
```

Choose $`w=s(n/s)^{1/3}`$. This gives $`w/s\to 0`$ and $`n^2/w^2=(n/s)^{4/3}`$, negligible compared with $`R/s`$. For sufficiently small $`n/s`$ take the following positive lengths.

- For span $`L`$, use $`\ell=L-2n-w`$. Every starting packet lies in $`[n,L-n]`$.
- For mean $`E`$, use $`\ell=2(E-n-w)`$. The mean of the mixture is strictly below $`n+\ell/2+w=E`$ since each profile has mean strictly below its upper endpoint.

These choices yield the separate-test column. To replace the integral by a finite mixture, use equally weighted midpoints of uniform subintervals. Their mean position is exactly $`n+\ell/2`$, and the mixtures converge in trace norm by continuity of $`y\mapsto\beta_y`$. Changing the initial state by trace norm $`\eta`$ changes each actual or ideal channel by at most $`\eta`$ in diamond norm, by tensoring with the input and applying the channel. Thus each score changes by at most $`\eta`$.

## Finite realization

We now remove the line from the construction. Fix a finite system, its unitary $`D`$ in the translation rule, and a finite collection of normalized packets $`f_i`$ with mixture weights $`p_i`$. In the span problem put $`F=L`$. In the mean problem choose $`F`$ finite and large enough that all packet supports lie below $`F-n`$. In both cases each packet is supported in $`[n,F-n]`$. We approximate the packets while keeping every energy transfer exact.

### Labels and the interaction

Let $`e=(e_1,\ldots,e_r)`$, and write $`z_a`$ for the $`a`$th coordinate vector in $`\mathbb Z^r`$. For a positive mesh $`h`$ and integer $`N\ge 1`$, put $`Q_N=\{-N,\ldots,N\}^r`$. The battery has orthonormal basis labels $`(j,k)`$ with

```math
j\in\mathbb Z,\quad k\in Q_{N+1},\qquad
0\le x_{jk}=jh+k\cdot e\le F.
```

The eigenvalue of $`H_B`$ at the label is $`x_{jk}`$. The set is finite and contains a ground level $`(0,0)`$. Distinct labels remain orthogonal even if they have the same energy. The mesh controls sampling and places no arithmetic restriction on the $`e_a`$.

Call a label active if $`k\in Q_N`$ and $`n\le x_{jk}\le F-n`$. For a system vector $`v_b`$ with $`P_b v_b=v_b`$, prescribe on active labels

```math
V(v_b\otimes |j,k\rangle)
=\sum_a P_a D v_b\otimes |j,k+z_b-z_a\rangle.
```

All output labels are present. Each term has total energy $`e_b+x_{jk}`$. To check inner products against the image of $`v'_{b'}\otimes |j',k'\rangle`$, orthogonality of different $`P_a`$ leaves one sum over $`a`$. Its label condition is $`j=j'`$ and $`k+z_b=k'+z_{b'}`$, independent of $`a`$. When this condition holds the sum is $`\langle Dv_b,Dv'_{b'}\rangle=\langle v_b,v'_{b'}\rangle`$. It vanishes for different $`b,b'`$, and for equal indices the condition requires identical labels. This proves isometry on the prescribed domain, including degenerate eigenspaces. In each total energy sector, extend orthonormal bases of the domain and image to bases of that sector and match the complements. The resulting $`V`$ is unitary on the entire system and battery and conserves additive energy exactly.

### Sampling the state

Sample $`f_i`$ on the active labels with amplitudes

```math
b_i(j,k)=\sqrt{h/|Q_N|}\ f_i(x_{jk})
```

and use zero elsewhere. Normalize each sampled vector $`\widetilde b_i=b_i/\|b_i\|`$ and take $`\beta=\sum_i p_i |\widetilde b_i\rangle\langle\widetilde b_i|`$. To compare outputs we need the joint Gram matrix of all sampled vectors and their label shifts $`\delta=z_b-z_a`$, including $`\delta=0`$. The corresponding continuous vectors are $`T_{\delta\cdot e}f_i`$.

For the unnormalized samples, shift $`k`$ by $`\delta`$ in the first vector and by $`\gamma`$ in the second. A common output index $`k`$ must belong to $`(Q_N+\delta)\cap(Q_N+\gamma)`$. For each such index, the contribution to the inner product is

```math
\frac{h}{|Q_N|}\sum_{j\in\mathbb Z} g(jh+k\cdot e),
\qquad
g=\overline{T_{\delta\cdot e}f_i}\,T_{\gamma\cdot e}f_l.
```

The support margins justify summing over all $`j`$. For every offset $`t`$, integration over consecutive mesh cells gives

```math
\left|h\sum_j g(jh+t)-\int g(x)\,dx\right|
\le h\int |g'(x)|\,dx.
```

The intersection size divided by $`|Q_N|`$ tends to one as $`N\to\infty`$ for each fixed pair of shifts, by counting overlapping intervals in each coordinate. The Gram entries thus converge as $`h\to0`$ and $`N\to\infty`$. In particular every norm tends to one, so normalization preserves convergence. Using $`g(x)=x|f_i(x)|^2`$ in the same mesh estimate proves convergence of the initial means. The strict mean slack gives an admissible finite mixture for all sufficiently fine samples. The span bound holds exactly by the label definition.

### Why the error metrics converge

Take the positive matrix square root of each Gram matrix. Its columns are representatives of all listed vectors in a common finite coordinate space. Equality of Gram matrices gives an isometry from the span of the original list onto the span of its representatives, by extending the correspondence linearly. Using this **same** isometry for actual and ideal battery outputs preserves every score, including the battery return test. The coordinate change serves only to compare norms.

For fixed lists the square roots converge in operator norm by continuity of the matrix square root, for example by uniform polynomial approximation on a common bounded spectral interval. Suppose corresponding columns differ by at most $`\xi`$ in Euclidean norm. For each mixture component the actual output isometries in these coordinates differ by at most $`r^2\xi`$. This follows by summing the $`r^2`$ terms of the translation rule, since $`\|P_a D P_b\|\le1`$. The ideal isometries differ by at most $`\xi`$. The isometry bound, convexity and partial trace contractivity now put every score within $`(r^2+1)\xi`$ of its continuous counterpart.

For each instance choose the mixture quadrature and then the mesh and box so the combined error is at most $`(n/s)^3`$. This is negligible even for the gate column. The analytic estimates are independent of the system dimension. The finite approximation can be refined separately at each size, however fast the multiplicities or the number of energies grow. We impose no bound on battery dimension, preparation cost or circuit complexity.
