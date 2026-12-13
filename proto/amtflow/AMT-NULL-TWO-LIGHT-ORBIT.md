# Can a deforming finite-work core follow a light ray?

## Freeze AT245

Use [AT236 currents](AMT-NULL-TWO-VIRIAL.md) and
[AT243 null geometry](AMT-NULL-TWO-LIGHT.md) in
both weak actions. For time-dependent states test a
pointwise energy-flux deficit at speed one, the exact
kernel, and cumulative work in a moving light slab.
Seek an exclusion of even partial sustained residence
under translation compactness or quantitative frequency
control. Avoid assuming scattering, a first moment,
rigidity or zero momentum. Analytic only.

## Result · pointwise escape from a light detector unless fine scales persist

For either weak action the work in a fixed ball
following a straight light ray tends to zero if the
state has uniformly vanishing high-frequency L²
tails. This includes precompactness modulo any
translations, or a uniform positive Sobolev bound.
Only longitudinal frequency control is actually
needed. No such regularity is needed for the
integrated null deficit. This is not global scattering.

### 1. A local estimate that vanishes on the entire light kernel

Use [AT236](AMT-NULL-TWO-VIRIAL.md) with relative flux
`f=Σ a_i j_i−E×H`. For unit n put

    s²=Σ(a_i²+|g_i|²),    r²=|E−n×b|²+(n·b)²,
    L_n=e−n·f.

The quadratic part is the sum of `r²/2` and the
acoustic deficits `Σ[(3a_i²+|g_i|²)/2+a_i n·g_i]`,
at least `(1−1/√3)s²/2` for the latter. The pure
clock higher terms are bounded by `C d s²` on
`sup |X|≤d` by Taylor; the optional subtraction
costs `C d² s²`. In the overlap contribution the
clock derivatives are multiplied by a_i; they cost
at most `C d² (r+s)²` by
`|F−(n×b,b_T)|≤C(r+s)` and `|N_G|≤C d²(r+s)`
as in [AT243 §2](AMT-NULL-TWO-LIGHT.md#2-a-second-order-zero-in-the-null-distance).
The remaining part is exactly

    E·N_E−(n×E)·N_b−N
      = E·N_E+b·N_b−(b+n×E)·N_b−N.

The radial derivative is bounded by `C d²(r+s)²`
as there; `|b+n×E|≤r` by the transverse decomposition.
All these estimates are uniform in n by rotations.
With C the sum of these chart constants, take
`d≤1`, `C d≤(1−1/√3)/4`. Then

    L_n ≥ k (r²+s²),      k=(1−1/√3)/4.

In particular `|f|≤e` by testing all directions.
Equality along n requires both clocks at rest and
the exact transverse null field. This is a bound
on the actual conserved relative current, not an
assumption inferred from characteristic speeds.

### 2. A light slab spends a finite deficit budget

Write `z=n·x−t` (a constant offset is immaterial).
Test conservation with an increasing ramp of z
having derivative one on `|z|≤A` and zero outside,
with values in `[0,2A]`. Its work derivative is
minus the slab integral of L_n. Smooth approximation
and spatial cutoffs justify this for finite work
since `|f|≤e`. Thus

    ∫₀^∞ ∫_{|z|≤A} (s²+r²) dx dt ≤ 2A 𝓔/k.

This controls deviations from a plane null field
but not its unconstrained transverse amplitude.

### 3. Divergence constraints recover the missing amplitude locally

Suppose a sequence of times tending to infinity has
work at least b₀ positive inside radius R about
`x=tn`. By the energy cone inequality, throughout
the preceding unit time interval there is at least
that work in the radius `R+2` ball moving with the
ray: the backward unit-speed expanding ball contains
the required work and fits inside this larger ball.
By §2 choose times in those intervals with the L²
norm of s,r tending to zero on `|z|≤A=R+4`.
Translate each slice to its moving center.

Let `B=b_T` on each translated slice. In coordinates
`n=e₁`, the two constraints read

    div_T B=−∂₁ b₁,
    div_T(n×B)=−div(D−n×B).

Here `b₁` and `D−n×B` tend to zero in slab L²
by the deficit and the overlap effort bound. Choose
a smooth cutoff χ in z only, one on `|z|≤R+2`,
supported strictly inside the slab. Multiplying
the equations by χ gives

    div_T(χ B)→0,   div_T(n×χ B)→0    in H⁻¹(ℝ³).

Indeed every right side becomes a derivative of an
L²-small function plus an L²-small cutoff error.
Consequently by Plancherel, using spatial frequency
`(ξ,η)` longitudinal and transverse respectively,

    ∫ |η|²/(1+ξ²+|η|²) |widehat(χ B)|² → 0.

The inhomogeneous Sobolev norm here is a topology
for distributions, not a modified dispersion law.

For precision assume

    lim_{K→∞} sup_t ‖1_{|ξ|>K} b̂(t)‖₂=0.

Translations preserve this condition. Multiplication
by χ preserves it too: split the convolution in ξ
into input above K/2 and the L¹ tail of the cutoff
transform above K/2, using the uniform L² bound.
For fixed K and any `μ>0` the displayed weighted
integral controls the part `|ξ|≤K, |η|≥μ` by the
factor `(1+K²+μ²)/μ²`. The missing `|η|<μ` band
has L² norm in a transverse disk of radius `R+2`
at most `C(R+2) μ ‖χ B‖₂` by transverse Fourier
inversion and Cauchy–Schwarz at each z. First make
the longitudinal tail small, then choose μ small,
then pass along the sequence. This forces B to zero
in the detector in L². Together with r and s this
contradicts positive work there by quadratic upper
control of e. No uniform transverse derivative bound
was used.

Thus each fixed light detector empties at late
times under the stated tail hypothesis. Conversely
repeated positive returns require persistent energy
at arbitrarily high longitudinal frequencies, not
merely a narrow angular spread. This does not prove
that such a cascade exists or that a smooth history
has uniformly bounded derivatives. The conclusions
are on the specified bath slices with the detector
and frequencies carried under joint boosts. Analytic
deduction after `d32a15e`.
