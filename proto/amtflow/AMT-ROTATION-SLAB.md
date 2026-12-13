# Does the loaded rotation law support a localized real-vector cycle?

## Freeze AT82

Use the actual [AT64](AMT-ROTATION-MASS.md) radial polynomial
and three spatial components, no new charge field. Test a
transversely rotating standing profile localized along one spatial
axis. Require the full constraints, finite energy per area,
loaded front bound, frequency branch, exact tail and peak domain.
Test the single-pair identity, work, mechanical recoil and what
fails when attempting to infer a three-dimensional particle.
Constructed reverse test only.

## Result · an exact oscillating sheet with no added internal doublet

The gapped law has a continuous branch of smooth real-vector
cycles, localized in one direction. The rotation is in the two
physical directions parallel to the sheet. Its own nonlinear
response lowers the local oscillator frequency far enough to
trap a below-gap oscillation. The original single spatial pair
can describe the rotation on this solution. There is no selection
of a discrete energy, proof of stability or finite total energy
in three space dimensions.

### 1. Reduction of the full equations

Use [AT64](AMT-ROTATION-MASS.md) with
`a=α⁻³`, `g=1−a(|r|²+|d|²+|b|²+p²)`. The algebra below also
works for fixed `a>α⁻³` for the [moving-axis control](AMT-ROTATION-RECOIL.md).
In its inertial rest frame let z be the normal coordinate and
take `n=(cos ωt,sin ωt,0)`, `m=ẑ×n`, with positive ω. Set

    r=R(z)n,    d=D(z)m,    b=R′(z)m,    p=0.

Both velocities are solenoidal, `b=curl r`, and the scalar
constraint and its rate vanish. The two remaining equations
and the algebraic relation are exactly

    D=ω R/g,       (g R′)′=(g−ω²/g) R,
    g=1−a(R²+D²+R′²).

In particular `b_t=curl(g d)` with the signed orientation
of the full system. The rest energy density is
`H=(1−g²)/(4a)` and the energy flux vanishes because d and
b are parallel. The density is stationary while the vectors
rotate; no work is supplied through either end.

### 2. Pressure integral and exact branch

The first integral for a decaying profile is

    H−g(R′²+D²)=0.

Indeed `H′=g(R R′+D D′+R′R″)`; differentiating the left side
leaves `gR R′−R′(gR′)′−D(gD)′=0`. The constant vanishes
at vacuum. Eliminating R and D in favor of g gives

    R²=Y(g)=(1−g)(3g−1)/(4ag),
    R′²=W(g)=(1−g)[g²(1+g)−ω²(3g−1)]/(4ag³).

Throughout the strict convexity domain `g>2/3`,
`Y′=(1/g²−3)/(4a)<0`. A smooth peak requires

    ω²=f(g_*)=g_*²(1+g_*)/(3g_*−1).

Since `f′=2g(3g²−1)/(3g−1)²>0` here, there is a unique
peak value `2/3<g_*<1` precisely for

    20/27 < ω² < 1.

For each such choice take `R=√Y` positive, and define for
`z≥0`

    z=∫_{g_*}^{g(z)} [−Y′(s)]/[2√Y(s) √W(s)] ds.

W is positive to the right of its simple zero at the peak.
The integrand there is a smooth positive factor times
`(s−g_*)^(−1/2)`. Invert using `√(g−g_*)` and reflect evenly
to obtain a smooth peak. At the other end `W/Y→1−ω²`, with
analytic error `O(1−g)=O(R²)`. Thus the quadrature has infinite
range, and with `k=√(1−ω²)` one has

    R(z)=C exp(−k|z|)[1+O(exp(−2k|z|))],      C>0.

This follows by integrating `dz/dR=−1/(kR)+O(R)` on the
decreasing side. Differentiating the first integral recovers
the second-order equation where `R′≠0`, then by continuity
at the peak. This proves existence, not just a necessary
pressure condition. The physical angular frequency is `ω/t_p`
and tail length `ℓ/k`. Opposite rotation follows by reversing
the time orientation of the motion. The lower endpoint reaches
the excluded Hessian boundary; the upper endpoint has no
nonzero peak in the open domain.

The normalized energy per transverse area is `∫ H dz`,
positive and finite by the tail. As ω increases to one,
`1−g_*=k²+O(k⁴)` since `f′(1)=1`. Rescaling the quadrature
by `u=(1−g)/(1−g_*)` gives energy of order `k/a`: the
integrand for H dz is bounded above and below by positive
constants times `k du/(a√(1−u))` near this endpoint by the
simple-root factorization of f. Arbitrarily small per-area
energies are therefore possible, not a minimum quantum.

### 3. Which physical checks survive?

* The fixed-bath characteristic speed g satisfies
  `g≤q=1−α⁻³(R²+D²)` with equality at the peak for minimal
  a. This is the two-load comparison only. The rotation of
  vector components is not a pattern speed or a material boost.
  Transform the entire slab, axis and clock together under a
  joint boost.
* In dimensionless Clebsch units take `λ=R(z)` and
  `β=x cos ωt+y sin ωt`. Then `r=λ grad β`, the two spatial
  gradients are orthogonal and `d·r=0`. This is not the
  [orthogonal slip–vorticity case](AMT-DIRECTION-CROSSING.md):
  `d·b=D R′` generally differs from zero. At the peak
  `grad λ=0` with nonzero rotation, so a regular radius
  conversion is not available there. The temporal potential
  derivative can grow with transverse distance; the construction
  tests the spatial wedge, not an extra bounded clock postulate.
* In [AT65's action](AMT-ROTATION-RECOIL.md#1-covariant-completion-and-conjugate-variables)
  the temporal one-form entry is zero and `E=g d` is parallel
  to b. Hence `b·(v×E)+w v·r=0` for every virtual axis
  velocity v everywhere. The field's label derivative is
  identically zero along this solution. Constant cold mechanics
  therefore solves the full label, entropy and shape equations
  without a supporting force. The field equations reduce to
  those just solved. For fixed strictly larger a and sufficiently
  near-gap members the AT65 coupled **inequality** applies.
  At minimal a the fixed-bath result alone does not certify
  the coupled cone on this family.
* The measured d differs from the induction effort E. The
  gapped free spectrum, extra energy terms and unresolved PP
  identification of velocity with the material axis remain.
  No initiation from cold homogeneous zero data follows.

An infinite plane costs infinite total energy. A transverse
cutoff changes both curl and divergence and can introduce
material recoil. It is not a localized three-dimensional
solution. The nearest tests are stability of the exact slab
and whether any finite-energy extension of its polarization
exists. Analytic deduction after `3901faa`.
