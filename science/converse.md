# Lower bounds from two tagged inputs

Use the [model and error conventions](model.md). Write $`0 \le H \le nI`$, $`\Delta=U^\dagger H U-H`$ and let $`d`$ be half the spectral range of $`\Delta`$. Assume $`d\ge c_0 n\gt 0`$ for a fixed $`c_0`$. This includes each fixed gate with $`\Delta\ne 0`$. Every allowed implementation satisfies

```math
\varepsilon_G \ge (C^2-o(1))\frac{d^2}{D^2},
\qquad
\varepsilon_J \ge (C-o(1))\frac{d}{D}.
```

* For battery span at most $`L`$, take $`(D,C)=(L,\pi)`$ and let $`n/L\to0`$.
* For mean battery energy at most $`E`$ above ground, take $`(D,C)=(E,\kappa)`$ and let $`n/E\to0`$. Here $`\kappa=2(|a_1|/3)^{3/2}`$ and $`a_1`$ is the largest negative zero of the Airy function $`\mathrm{Ai}`$.

The remainders are uniform in the battery spectrum, dimension, state and conserving unitary. The [constructions](construction.md) attain the gate coefficient in both cases and the joint coefficient when $`R=\|\Delta\|=d`$. The lower bounds alone do not establish the optimum joint error for $`R\gt d`$.

## 1. Tag the energy changes

Choose unit eigenvectors $`u_s`$ for the largest ($`s=+1`$) and smallest ($`s=-1`$) eigenvalues of $`\Delta`$. Use orthogonal reference states $`|s\rangle`$ with zero Hamiltonian. Define

```math
|\psi\rangle=\frac{1}{\sqrt 2}\sum_s |u_s\rangle|s\rangle,
\qquad |\phi\rangle=(U\otimes I)|\psi\rangle .
```

On battery vectors define isometries $`Wb=V_{SB}(|\psi\rangle\otimes b)`$ and $`Tb=|\phi\rangle\otimes b`$. Split the actual output along and perpendicular to the ideal system and reference vector,

```math
P=TT^\dagger,\qquad A=T^\dagger W,\qquad Z=(I-P)W,
\qquad A^\dagger A+Z^\dagger Z=I.
```

The gate test can measure $`I-P`$ without access to the battery, since $`P=|\phi\rangle\langle\phi|\otimes I_B`$. Its rejection probability on the actual state is the leakage $`\ell`$. The ideal state always passes. Thus

```math
\begin{aligned}
&\varepsilon_G\ge \ell=\mathrm{Tr}(\beta Z^\dagger Z),\\
&\varepsilon_J\ge \tfrac12\|W\beta W^\dagger-T\beta T^\dagger\|_1
\ge \ell.
\end{aligned}
```

For a pure battery vector $`b`$ of norm one, write $`\alpha=\|Ab\|`$ and, if $`\alpha\gt 0`$, choose $`v=Ab/\alpha`$. Then $`\langle Tv,Wb\rangle=\alpha`$ and $`\|Zb\|^2=1-\alpha^2`$. This choice lets the comparison battery change freely. Bounding even this overlap will suffice. The case $`\alpha=0`$ already gives unit leakage.

## 2. A scalar bound on the overlap

Let $`X_s,Y_s`$ denote the results of measuring $`H`$ on $`u_s,Uu_s`$ respectively, with means $`a_s,b_s`$. Put $`D_a=a_+-a_-`$ and $`D_b=b_+-b_-`$. The choice of vectors implies

```math
D_b-D_a=2d .
```

Let $`p,q`$ be the energy laws of $`b,v`$ under $`H_B`$. Measure the reference tag and total energy. Conditional on the tag, the laws $`P_s,Q_s`$ for $`Wb,Tv`$ are the laws of

```math
e+X_s\quad(e\sim p), \qquad e+Y_s\quad(e\sim q),
```

with independent summands. Indeed, conservation leaves each input law unchanged and the reference is inert. Even if distinct pairs give the same sum, their joint energy eigenspaces are orthogonal. Cauchy–Schwarz in each measured subspace gives

```math
\alpha\le \tfrac12\sum_{s,t}\sqrt{P_s(t)Q_s(t)}.
```

For a real function $`h`$ of total energy, set $`k=-(D_a+D_b)h'/4`$ and $`F_s=sh+k`$. Use

```math
2\sqrt{P_s(t)Q_s(t)}
\le P_s(t)e^{F_s(t)}+Q_s(t)e^{-F_s(t)}.
```

Suppose $`\|h\|_\infty=O(r)`$, $`n\|h'\|_\infty=O(r^2)`$ and $`n^2\|h''\|_\infty=O(r^3)`$ on the whole energy interval, with $`r\to0`$. For $`0\le x\le n`$, uniformly over battery energies $`e`$,

```math
e^{\pm F_s(e+x)}
=1\pm s h \pm s x h' \pm k +\tfrac12 h^2+O(r^3),
```

where unshifted terms on the right are evaluated at $`e`$. Indeed $`k=O(r^2)`$ and $`n k'=O(r^3)`$. After averaging over tags and system energies, the two linear corrections are identical,

```math
\tfrac12 D_a h'+k=-\tfrac12 D_b h'-k=-\tfrac12 d h'.
```

Consequently, with $`B_h=h^2-dh'`$,

```math
\alpha\le 1+\tfrac14\left(\mathbb E_p B_h+\mathbb E_q B_h\right)+O(r^3).
\qquad (1)
```

The sign of $`k`$ matters. It makes the two averages agree at each fixed energy even though the two battery laws may differ.

## 3. Span constraint

Shift the battery ground to zero. All total energies lie in $`[0,L+n]`$. Choose

```math
\begin{aligned}
&w=L(n/L)^{1/4},\qquad \omega=\frac{\pi}{L+n+2w},\\
& h(t)=d\omega\tan\!\left(\omega(t-(L+n)/2)\right).
\end{aligned}
```

The nearest poles are a distance $`w`$ outside the interval. The bounds for (1) hold with $`r=n/w`$ since $`h,h',h''`$ are bounded by constants times $`d/w,d/w^2,d/w^3`$. Direct differentiation gives $`B_h=-d^2\omega^2`$. Hence

```math
\alpha\le 1-\tfrac12 d^2\omega^2+O((n/L)^{9/4}),
\qquad
\|Zb\|\ge (\pi-o(1))d/L .
\qquad (2)
```

Here $`\omega L\to\pi`$ and the remainder is $`o(d^2/L^2)`$ by the hypothesis on $`d`$. The estimate holds on the entire unit sphere of the battery.

## 4. Mean constraint without a spectral cutoff

The mean $`m=\langle b,H_B b\rangle`$ of a pure vector in a mixture may be much larger than $`E`$. We prove the following bound uniformly for **all** $`m\ge0`$,

```math
\|Zb\|\ge (\kappa-o(1))\frac{d}{m+\sqrt{nE}} .
\qquad (3)
```

The small addition in the denominator makes the expansion valid even for vectors near the ground.

### A bounded Airy test

Set $`a=2|a_1|/3`$ and $`f(x)=\mathrm{Ai}(a x+a_1)`$. This function is positive on $`x\gt0`$ and decays to zero. The Airy equation and the definition $`g_0=-f'/f`$ give

```math
f''=u f,\qquad u(x)=\kappa^2(2x-3),
\qquad g_0^2-g_0'=u .
```

We need a bound on the derivative at large $`x`$. Differentiating $`f'^2-u f^2`$ and integrating to infinity gives

```math
g_0'(x)=2\kappa^2\int_x^\infty \frac{f(y)^2}{f(x)^2}\,dy .
```

To check the boundary term, $`f`$ is eventually convex and decreasing with $`f'\to0`$. Thus $`u f=f''`$ is integrable there. Its integral on $`[x-1,x]`$ dominates $`u(x-1)f(x)`$, so $`u f^2\to0`$. The identity implies $`g_0'\ge0`$ and hence $`g_0\ge\sqrt{u}`$ for large $`x`$. Integrating the logarithmic derivative now bounds $`f(y)/f(x)`$ by $`\exp(-\sqrt{u(x)}(y-x))`$ for $`y\ge x`$. In particular $`g_0'(x)\le\kappa^2/\sqrt{u(x)}=O(x^{-1/2})`$.

Fix a small $`\eta\gt0`$ and a large $`J`$. Choose a smooth $`\chi`$ equal to $`x`$ up to $`J`$, constant past $`J+1`$, with $`0\le\chi'\le1`$ everywhere. Such a function is the integral from zero of a smooth decreasing cutoff. Put $`g(x)=g_0(\chi(x)+\eta)`$ for $`x\ge0`$. This removes the pole at the origin and bounds $`g,g',g''`$ at fixed cutoffs. The key estimate holds on the whole half-line,

```math
\begin{aligned}
g^2-g' &= u(\chi+\eta)+(1-\chi')g_0'(\chi+\eta)\\
&\le \kappa^2(2x-3+2\eta)+O(J^{-1/2}).
\end{aligned}
```

Indeed $`\chi(x)\le x`$ and the second term vanishes until $`\chi(x)\ge J`$. The test is modified at large arguments. No battery probability is discarded.

### Control of the comparison energy

For every unnormalized battery vector $`z`$ and either $`K=A`$ or $`K=A^\dagger`$,

```math
\langle Kz,H_B Kz\rangle
\le \langle z,H_B z\rangle+n\|z\|^2 .
\qquad (4)
```

For $`A`$, attach $`\psi`$, apply $`V`$ and project onto $`\phi`$. The attachment adds at most $`n\|z\|^2`$ to total energy and the unitary preserves it. Battery energy is bounded above by total energy since $`H\ge0`$. Projection on system and reference commutes with $`H_B`$ and can only decrease its unnormalized expectation. For $`A^\dagger`$ interchange $`\psi,\phi`$ and use $`V^\dagger`$. In particular $`\mathbb E_q e\le(m+n)/\alpha^2`$.

### Uniform expansion

Let $`M=m+\sqrt{nE}`$, $`r=n/M\le\sqrt{n/E}`$ and $`h(t)=(d/M)g(t/M)`$. If $`1-\alpha^2\ge r`$, (3) follows for large $`E/n`$ because $`d/M\le r`$. Otherwise

```math
\frac{\mathbb E_p e}{M}\le1,\qquad
\frac{\mathbb E_q e}{M}\le\frac{1+r}{1-r}=1+O(r).
```

The hypotheses of (1) hold with constants depending only on $`\eta,J`$. Substituting $`B_h(e)=(d/M)^2(g^2-g')(e/M)`$ into (1) yields

```math
\alpha\le 1-\frac{d^2}{2M^2}
\left[\kappa^2(1-2\eta)-O(J^{-1/2})-O_{\eta,J,c_0}(r)\right].
```

The last term absorbs $`O(r^3)`$ in (1) since $`d/M\ge c_0 r`$. For fixed cutoffs take $`n/E\to0`$, then let $`\eta\downarrow0`$ and $`J\to\infty`$. Using $`1-\alpha^2=(1-\alpha)(1+\alpha)`$ with $`\alpha^2\gt1-r`$ proves (3). All bounds used only the two first moments and uniform derivative estimates.

## 5. The gate error and a trap for the joint error

In any pure ensemble of $`\beta`$, the leakage is the average of $`\|Zb\|^2`$. Under the span constraint (2) immediately gives the stated gate bound. Under the mean constraint square (3) and use Jensen's inequality for the convex decreasing function $`m\mapsto(m+\sqrt{nE})^{-2}`$,

```math
\varepsilon_G\ge\ell\ge
(\kappa^2-o(1))\frac{d^2}{(E+\sqrt{nE})^2}.
```

For pure $`\beta`$ the joint trace distance is at least $`\sqrt{\ell}`$ by the pure-state distance formula. **This inference fails for mixtures**, even for a tagged bit flip. Use the [bit-flip construction](bit-flip.md) for integer $`L\ge1`$ with its pure sine packet. For the tagged input the ideal projection has battery amplitude $`\cos(\pi/(L+2))`$ times that same packet. The joint half-diamond error is $`a=\sin(\pi/(L+2))`$ and leakage is $`a^2`$.

Add one orthogonal battery state at energy zero and let the device act as the identity on this extra sector. Give the new state probability $`0\lt\lambda\lt1`$ and the original packet probability $`1-\lambda`$. The tagged input and ideal flipped state are orthogonal, so the extra sector has both error and leakage one. Trace norms add on the orthogonal sectors, and the tagged input maximizes both sector errors. Thus

```math
\varepsilon_J=(1-\lambda)a+\lambda
\lt\sqrt{(1-\lambda)a^2+\lambda}=\sqrt{\ell}.
```

We will also use the coherence between the passing and failing subspaces.

## 6. The joint error for an arbitrary mixed state

### Keep an off-diagonal block

For $`D_0=W\beta W^\dagger-T\beta T^\dagger`$ put $`S_0=2P-I`$. The off-diagonal part $`(D_0-S_0 D_0 S_0)/2`$ has trace norm at most $`\|D_0\|_1`$ by the triangle inequality. Its two blocks are $`Z\beta A^\dagger T^\dagger`$ and its adjoint, so its norm is twice $`\|Z\beta A^\dagger\|_1`$. Hence

```math
\begin{aligned}
&\varepsilon_J\ge \|Z\beta A^\dagger\|_1
\ge \|Z\sigma\|_1,\\
&Q=A^\dagger A,\quad \sigma=Q\beta Q .
\qquad (5)
\end{aligned}
```

To check the second inequality, right multiplication by $`A`$ gives $`Z\beta Q`$. There is also a left contraction taking $`Zz`$ to $`ZQz`$ for every $`z`$. Indeed

```math
\|ZQz\|^2=\langle z,Q^2(I-Q)z\rangle\le \|Zz\|^2,
```

so the map is well defined on the range of $`Z`$ and can be extended by zero. Applying it gives $`ZQ\beta Q`$.

The compressed positive matrix $`\sigma`$ retains almost all the mass whenever the error is small. Its trace $`p_*`$ obeys

```math
1-p_*=\mathrm{Tr}\big(\beta(I-Q^2)\big)
\le 2\ell\le 2\varepsilon_J .
```

Under the mean constraint, apply (4) first to $`A`$ and then to $`A^\dagger`$ and use $`\|Az\|\le\|z\|`$. Averaging over an ensemble of $`\beta`$ gives

```math
\mathrm{Tr}(H_B\sigma)\le E+2n.
\qquad (6)
```

This is an **unnormalized** bound. It requires no commutation of $`Q`$ with battery energy.

### Choose an ensemble that realizes the trace norm

For every positive semidefinite $`\sigma`$ one has the exact identity

```math
\begin{aligned}
&\|Z\sigma\|_1=\min\sum_i p_i\|Zb_i\|,\\
&\sigma=\sum_i p_i |b_i\rangle\langle b_i|,
\quad \|b_i\|=1 .
\qquad (7)
\end{aligned}
```

Here $`p_i\ge0`$ sum to $`p_*`$. The triangle inequality bounds the left side by the sum for each decomposition. To attain it, restrict inverses to the support of $`\sigma`$ and set

```math
C_*=(\sigma Z^\dagger Z\sigma)^{1/2},
\qquad F=\sigma^{-1/2}C_*\sigma^{-1/2}.
```

Take an orthonormal eigenbasis $`v_i`$ of $`F`$ there with eigenvalues $`\gamma_i\ge0`$. Define $`\sqrt{p_i}\,b_i=\sqrt{\sigma}\,v_i`$ by normalization. These vectors give the required ensemble. Since $`C_*`$ is supported on that same subspace,

```math
p_i\|Zb_i\|^2
=\langle v_i,F\sigma F v_i\rangle
=\gamma_i^2 p_i .
```

It follows that the sum in (7) is $`\mathrm{Tr}(F\sigma)=\mathrm{Tr}(C_*)=\|Z\sigma\|_1`$.

### Finish both bounds

If $`\varepsilon_J\ge\sqrt{n/D}`$ the claimed leading bound already holds for small $`n/D`$ since $`d\le n`$. Otherwise $`p_*=1-o(1)`$. For span $`L`$, insert (2) into (5) and (7) to get $`\varepsilon_J\ge p_*(\pi-o(1))d/L`$.

For mean $`E`$, write $`m_i=\langle b_i,H_B b_i\rangle`$ for the minimizing ensemble. Apply (3) and Jensen's inequality with weights $`p_i/p_*`$, followed by (6),

```math
\begin{aligned}
\varepsilon_J
&\ge (\kappa-o(1))d\sum_i\frac{p_i}{m_i+\sqrt{nE}}\\
&\ge (\kappa-o(1))d\frac{p_*^2}{E+2n+p_*\sqrt{nE}} .
\end{aligned}
```

Since $`n/E\to0`$ and $`p_*\to1`$, this proves the stated joint bound even for mixtures with large-energy components of very small weight.
