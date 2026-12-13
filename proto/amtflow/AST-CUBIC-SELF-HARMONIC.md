# Can one sound harmonic generate the missing second harmonic?

## Freeze CR2

Use [CR1](AST-CUBIC-RINGDOWN.md) with B zero, A one. Test whether
relativistic material nonlinearity generates the second harmonic,
and hence nonzero **eighth** order mean charge even though the
seventh-order term vanishes. Predict positive charge for either
launch sign near `4c_L k=M` at long finite observation time, first
computing coefficients at zero rate and then continuing to small
positive R1 rate at fixed time. Check proper density, inertial
nonlinearity, all competing terms, detuning and boundary pollution
using a sign-paired compact control. No uniform long-time expansion
or discovery claim.

## Result · one launch mode suffices for a signed bulk response

The leading mean charge is even in the velocity amplitude and
positive for both material masses in the specified long but finite
time regime. The source of the second harmonic includes a relativistic
inertia term which survives even when the elastic shear coefficient
is taken small. The initial material data need no second harmonic.

### 1. Second-order sound in the bath frame

Use the same proposed bounded C3 law, `c_light=1`, planar interior
and normalization as CR1. At `ν=0` only for computing the reference
coefficient, heat stays zero and the natural metric I is fixed in
label coordinates. Put the first label equal to `x+ξ(t,x)` with
the other two unchanged, `p=ξ_x`, `r=ξ_t`. Thus

    s=√((1+p)²−r²),       v=−r/(1+p),
    s−1=p−r²/2+pr²/2+O((|p|+|r|)⁴).

The [shape matrix](SC1-RELAX.md#L61) has eigenvalues
`s^(−4/3),s^(2/3),s^(2/3)`, so before field feedback the energy is

    e(s)=ms+s²/2+(α/2)(s^(2/3)+2s^(8/3)−3s²).

Write `w=e′(1)=m+1`, `K=e″(1)=1+4α/3`, `C=e‴(1)=28α/9`,
`c²=K/w`, `B₁=K−w`. Up to a constant and spatial divergence
the Lagrangian `−e` through degree three is

    w r²/2−K p²/2+B₁ p r²/2−C p³/6.

The interaction starts too late to affect this coefficient. Expand
`ξ=εξ₁+ε²ξ₂+…` without factorials. The velocity initialization
in CR1 gives `ξ₁=sin(kx)sin(ωt)/k`, `ω=ck`, and zero data for ξ₂.
Varying the cubic action gives

    w ξ₂,tt−K ξ₂,xx = C p₁ p₁,x − B₁(2r₁ r₁,x + p₁ ξ₁,tt)
      = (k/4) sin(2kx) [−C−B₁c²+(C−3B₁c²)cos(2ωt)].

The second acoustic harmonic is exactly resonant in this reference
linear operator. Consequently for `δ=εd₁+ε²d₂+…`,

    d₁=cos(kx)sin(ωt),
    d₂=p₂−r₁²/2 = H t sin(2ωt)cos(2kx)+O(1),
    H=k²(C−3B₁c²)/(8ωw)>0.

The bounded remainder contains only spatial and temporal indices
zero and two. The proper-density correction is part of that
remainder. Replacing the kinetic coefficient by a constant and
using the spatial determinant as density would lose the `−3B₁c²`
contribution; it is positive and larger than C for both masses.

### 2. The charge coefficient, including the other channels

Write `φ=ε³u₃+ε⁴u₄+…`, `ψ=ε⁴z₄+ε⁵z₅+…`. Their zero-data
Klein–Gordon sources through the required orders are, respectively,

    −d₁³/3,     −d₁² d₂,     −d₁⁴/4,     −d₁³ d₂.

Neither the cosine derivatives nor the self-interaction contribute
at these orders. Use `4ω=M`. In the spatial mean the resonant
sources for u₄ and z₄ are

    (H/16)t sin(Mt),          D cos(Mt),        D=−3/256.

Indeed `mean(cos²(kx)cos(2kx))=1/4` and
`sin²(ωt)sin(2ωt)=sin(2ωt)/2−sin(4ωt)/4`.
The remaining mean forcing for u₄ includes detuned terms growing
linearly and bounded harmonics, so it costs at most `O(T)` in
oscillator amplitudes at time T. The mean z₄ remainder costs `O(1)`.
For the CR1 integrals up to T this yields

    I_s(u₄)=H T²/64+O(T),      I_c(u₄)=O(T),
    I_c(z₄)=D T/2+O(1),        I_s(z₄)=O(1).

All nonzero spatial modes are detuned by the same denominator
test as CR1 (indices at most five). Thus u₃ and z₄ there have
bounded amplitudes and rates, u₄ and z₅ at most `O(T)` by one
integration by parts for linearly growing harmonics. The spatial
means of u₃ and z₅ vanish by parity. The seventh-order mean charge
is zero. At order eight both `(u₄,z₄)` and `(u₃,z₅)` enter; only
the uniform first pair contributes at order T³. The resulting
charge per volume is

    Q₈(T)=−H D T³/(128 M)+O(T²).

The oscillator Wronskian identity holds also at finite T because
endpoint terms cancel on differentiating the retarded sine integral.
For k away from all temporal matches (including zero spatial mode)
the same argument gives `Q₈=O(T)`, losing the cubic gain. This
comparison concerns **coefficients**, not a prediction of unbounded
growth in a finite-energy solution.

### 3. Actual finite preparations and a boundary trap

Choose T large and finite for a positive eighth coefficient, then
choose one sufficiently small positive ν. At each fixed order
through eight the needed mechanical and field coefficients solve
finite systems of linear Fourier-mode ODEs forced by lower orders.
They are continuous at `ν=0` on this fixed interval. This retains
proper R1 and all nonlinear feedback at finite ν without assuming
that the limit is uniform in time.

Replace the initial rate by the [brief CR1 force](AST-CUBIC-RINGDOWN.md#3-transfer-to-a-compact-neutral-launch).
In the short pulse variable `t/h` the nonforce terms carry a factor
h. The impulsive limit integrates spatial momentum density exactly;
at identity labels with zero heat and fixed memory that momentum
is odd in velocity with tangent w. Hence it realizes the stated
velocity to second order, which is all d₂ needs. Label change,
memory change, heat and field data during the pulse vanish in the
limit at each needed coefficient by the scaled equations. Fix h
small enough for the sign. A half-wavelength translation changes
the sign of the periodic drive, so the bulk mean remains even.

A compact cutoff can introduce an order-seven edge signal that
dominates order eight at fixed volume as ε tends to zero. To
measure the even response use **two separate** cold starts with
opposite forcing signs and identical cutoff. Average their signed
integrated charges, not their field amplitudes. Odd terms cancel
exactly. At order eight the interior term grows as volume and
the edge as area by finite propagation and the fixed-order local
estimates of CR1. Fix a large enough cube and then ε small.
Smooth dependence to the required order follows by differentiating
the compatible hyperbolic system on the fixed slab, allowing one
extra spatial derivative per variation with smooth compact data.
This gives a strictly positive measured even part, not a guarantee
that both compact totals separately are positive.

For a single-start observable, integrate over any integer number
of periods strictly inside the common unaffected interior. There
the actual signed charge is positive for either launch sign at
sufficiently small amplitude. The observation is before any edge
signal arrives, not after infinite-time relaxation. The scalar
energy still includes the order-six response of the first field;
no binding, localized capture or asymptotic charge conservation
follows. Analytic result after `9edd0d9`.
