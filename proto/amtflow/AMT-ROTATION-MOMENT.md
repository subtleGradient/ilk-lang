# Can nonradial quartic work cancel the instantaneous tail?

## Freeze AT74

Retain [AT73](AMT-ROTATION-CONSTRAINT.md)'s constraints and
exact-gradient freedom with general isotropic parity and time
reversal invariant smooth energy, cold massive tangent. Use
initially arbitrary compact solenoidal d with r zero. Derive
necessary integrated identities for causal evolution through
cubic amplitude order. Test access to independent phases via
frequency triads and determine whether velocity-dependent
optical slowing survives. Analytic only.

Fix the discrete symmetries explicitly: r,d polar, b axial;
canonical time reversal `d↦−d` with r,b fixed; simultaneous
field sign reversal. This excludes a cubic triple product.
Other time assignments without field reversal are outside this
freeze. Normalize the quadratic Hamiltonian to
`(|d|²+|r|²+|b|²)/2`.

## Result · only the magnetic fourth power survives

For the frozen symmetries, a causal smooth constrained flow
from **zero rotation and arbitrary solenoidal slip** requires
every fourth-degree energy term containing either velocity to
vanish. A pure magnetic fourth power survives this test but
does not slow the waves on a pure slip patch. The restriction
comes from a spatial integral of tangency, before imposing the
local stress or the exact PP optical equality.

### 1. What causality requires of the mean

Use the bath and work convention of [AT73](AMT-ROTATION-CONSTRAINT.md):

    r_t=H_d+grad φ,      d_t=−curl H_b−H_r,
    b=curl r,            div d=div H_r=0.

Assume smooth dependence through cubic order on small initial
amplitude on a fixed positive time interval for each smooth
compact start. Require finite support relative to cold rest
for the physical entries including the positive velocity load.
This implies compact r even if not directly stored, since
the load is zero outside. The multiplier gradient is therefore
compact too. It integrates to zero, as do d and H_r by their
divergences. Write `H=H₂+P+O(|X|⁶)` with X the three vectors
and P homogeneous quartic. The identity

    0 = ∫ [∂t(H_r−r)+(H_d−d)] dx

is exact. Divide by the cube of the amplitude and take the
limit on the fixed support. Thus

    ∫ [∂t P_r+P_d](d,r,curl r) dx=0                       (1)

on the **linear** trajectory alone. Its rates are
`r_t=d`, `d_t=Δr−r`: linear tangency forces the compact harmonic
gradient to vanish. Material pressure projection is not used.
The initial d is freely variable, r initially zero; the latter
indeed obeys the nonlinear constraint since P and the full
energy are even under `(r,b)↦(−r,−b)`.

### 2. Why independent phases are a valid test

Polarize (1) in the incoming d profiles. For a frequency triad
`k₁+k₂+k₃=0` with transverse vector coefficients h_i, test
three plane waves. This can be justified even if the nonlinear
lifespan depends on the profiles: take time derivatives of (1)
at zero first. For each derivative the linear recursion gives
a finite spatial differential identity on the initial data.
Use compact curls of plane potentials with a common smooth
nonnegative cutoff `χ(x/L)`; for nonzero k a potential is
`i k×h exp(i k·x)/|k|²`. Divide the trilinear integral by
`L³ ∫χ³` and let L grow. Terms differentiating the cutoff
are `O(1/L)` at each fixed derivative order. Complex tests
stand for polarization of real and imaginary parts.

The plane-wave trilinear expression is a finite trigonometric
polynomial with all derivatives zero at zero, hence identically
zero. Each incoming factor has `(d,r)=(cos ωt,sin(ωt)/ω) h`
with `ω=√(1+|k|²)`. For generic triads the eight signed sums
of the three frequencies are distinct: avoid equal lengths,
and one massive frequency is strictly less than the sum of
the other two by the triangle inequality with the mass component.
Each exponential coefficient must vanish. For each k the two
signs give independent pairs `(1,±1/(iω))` up to the common
factor one half. Since the expression is trilinear **after**
replacing all time derivatives by the linear rates, it vanishes
for arbitrary independent d and r amplitudes at those frequencies.
Continuity extends the identity to degenerate triads. In particular
a zero-frequency leg may carry any constant vector: approach
zero along a direction perpendicular to that vector and perturb
the other legs with their amplitudes projected transversely.
No constant infinite-energy launch is needed.

### 3. Eliminate the coefficients

The symmetries make each vector separately even in the scalar
energy (use inversion, time reversal and simultaneous reversal).
The general quartic is

    4P = A |d|⁴ + B |r|⁴ + C |b|⁴
         + 2D |d|²|r|² + 2E (d·r)²
         + 2F |d|²|b|² + 2G (d·b)²
         + 2I |r|²|b|² + 2J (r·b)².

At zero spatial derivative the vector in (1) is

    (A+D+E)|d|²d + (B+D−E)|r|²d + 2(B−D)(d·r)r.

Use collinear frequency triads shrinking to zero, with amplitudes
in their common transverse plane. Independent d,r in that plane
give `D=B`, `E=2B`, `A=−3B`. The [independent audit](AMT-ROTATION-MOMENT-REVIEW.md)
corrects `94a64e9`: the `−E(d·r)r` from differentiating P_r
cancels the term from P_d. The spatial derivative terms left
in (1) are

    2D(d·Δr)r + E[(Δr·r)d+(d·r)Δr]
      + 2I(b·curl d)r + (I+F)|b|²d
      + J[(r·curl d)b+(r·b)curl d] + (J+G)(d·b)b.

Take r legs U constant and V at unit frequency l, and d leg
W at −l. Here V,W are transverse and U arbitrary. Put
`L x=l×x`. The mixed coefficient is

    2(I−D)(V·W)U − E[(U·V)W+(U·W)V]
      + J[(U·LW)LV+(U·LV)LW].

Take V=W unit. Successively `U=l,V,LV` give `I=D`, `E=0`,
`J=0`. Hence `A=B=D=E=I=J=0`. Finally take d constant and
two opposite r frequencies with equal transverse magnetic
amplitude. Testing d perpendicular and parallel to that amplitude
forces `F=G=0`. Only C remains. This is a necessary identity;
for `H=H₂+C|b|⁴/4` the unmodified `r_t=d` actually propagates
both solenoidal conditions, a check that the test has not
eliminated all nonlinearities.

### 4. Can the surviving terms affect the tested cone?

On a compact solenoidal slip datum constant `d=D₀` on a ball
and zero r, the pure b quartic has zero Hessian. Higher terms
change the Hessian only by `O(|D₀|⁴)`. To see that the constraint
does not secretly restore a quadratic speed correction, freeze
there and use transverse unit normal l decomposition. The r,b
cross Hessian vanishes by separate parity, as do the d,r and
d,b blocks. Write `M=H_rr`, `A₀=H_dd`, `B₀=H_bb`, all identity
plus `O(|D₀|⁴)`. The principal frozen curl rows on transverse
amplitudes are

    δb_t=curl(A₀ δd),      δd_t=−curl(B₀ δb).

The multiplier disappears from induction. The constraint
`l·M δr=0` fixes the longitudinal part of the inverse-curl
amplitude regularly since `l·M l>0`; the restoring term is
lower order. Equivalently at nonzero speed the leading δr is
zero and its inverse-frequency correction supplies δb. These
positive transverse blocks give speeds `1+O(|D₀|⁴)` by symmetric
conjugation, strictly faster than `q≤1−|D₀|²/α³` for sufficiently
small nonzero D₀. The same conclusion holds if slip is H_d to
leading order. The direction and both cones transport together
under joint boosts.

Thus tuning the relative quartic coefficients cannot meet the
tested cone with both divergence constraints and causal compact
support. This is a necessary test of the specified canonical
family, not a prohibition of other brackets, field content,
nonregular branches, restricted incoming data or a different
optical requirement. Analytic deduction after `ca18942`.
