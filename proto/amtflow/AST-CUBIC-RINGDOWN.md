# Can freely evolving sound seed both quadratures of a massive field?

## Freeze CR1

In [bounded C3](AST-CUBIC.md), flat η, both masses, fixed M and
positive proper R1 time, start from cold neutral rest and give only
a brief smooth longitudinal velocity launch. After release prescribe
no motion. Test two standing acoustic harmonics k and 2k near
`4c_L k=M`. Predict a common zero-spatial-mode resonance in the
cubic and quartic channels at distinct temporal phases, a signed
total charge, reversal on changing the second mode, and loss of
the leading signal for a single harmonic. Require finite positive
relaxation, nonzero modes, transient terms, compact 3D cutoff,
actual nonlinear error control and a comparison to the free cost.
Test whether the leading linear-acoustic response leaves charge
after acoustic decay. Distinguish ordered perturbative limits from
global survival. Analytic manufactured control, not discovery.

## Result · a charged free response, not binding

A brief velocity launch suffices. The two field components are
generated at different orders in launch strength. They can be in
temporal quadrature without prescribing any scalar rate, and the
charge need not average away after the sound fades. The latter
statement is about the leading perturbation coefficients; the actual
nonlinear conclusion below is at arbitrarily late **finite** times
with the launch strength chosen last.

### 1. Preparation and first nonzero derivatives

Put `ν=1/τ`, `w=m+1`, `c²=(1+4α/3)/w`, `α=1/137`,
`ω=ck=M/4`, with light speed one. First compute the bulk coefficient
for identity labels, natural metric I, zero heat and scalar data,
and an initial material velocity

    v₁=−ε c [A sin(kx₁)+B sin(2kx₁)],       v₂=v₃=0.

Use `A=1`, `B=±1/4` for the sign test. The lab density is one;
proper density is `√(1−|v|²)`, so its initial departure is quadratic,
not identically zero. This slice is a short-launch limit, realized
smoothly below. There is no holding force. With `δ=s−1`, on each
fixed smooth interval the perturbation expansion gives

    δ=ε d+O(ε²),   φ=ε³ u+O(ε⁴),   ψ=ε⁴ z+O(ε⁵),
    (∂tt−Δ+M²)(u,z)=−(d³/3,d⁴/4).

The coefficients have zero field data. These are derivatives of the
coupled equations at rest: the cosines start at one, the self-force
starts cubic in the fields, and interaction pressure `sH_s−H` starts
at order five in ε. Heat production starts at second order. The
opposite scalar four-force and pressure are retained in the actual
problem, not removed by the expansion.

By the [proper-time acoustic equations](SC1-RELAX.md#4-linear-stress-modes-and-characteristics)
`d=A d₁(t)cos(kx₁)+B d₂(t)cos(2kx₁)`. For mode j, put `p=jk`.
The temporal polynomial is

    λ³+νλ²+c²p²λ+ν p²/w=0,
    d_j(0)=d_j″(0)=0,       d_j′(0)=jω.

In particular no independent prestress was used. At small positive ν
the sound roots are `±ijω−βν+O(ν²)` with
`β=(1−1/(wc²))/2>0`, and the third is `−ν/(wc²)+O(ν²)`.
The roots at zero rate are simple, and the third residue vanishes
there. Consequently

    d_j=e^(−βνt) sin(jωt)+O((ν+ν²t)e^(−bνt))

for some fixed `b>0`, uniformly for `t≥0`, at fixed M. This follows
by expanding the three exponential coefficients and integrating the
exponent difference along the connecting segment. The error is
bounded in time L¹ independently of small ν, including the slow
nonoscillatory mode. The same L¹ error bound holds in the cubic and
quartic source products.

### 2. Phase matching and the sign of charge

Use a spatial period mean. Dropping only terms with bounded L¹
error as above, the uniform field sources are

    S_u=−e^(−3βνt) A²B sin²(ωt) sin(2ωt)/4,
    S_z=−e^(−4βνt) [3A⁴ sin⁴(ωt)/32
           +3A²B² sin²(ωt)sin²(2ωt)/8 +3B⁴ sin⁴(2ωt)/32].

Their resonant terms are `C e^(−3βνt) sin(Mt)` and
`D e^(−4βνt) cos(Mt)` with

    C=A²B/16,      D=−3(A⁴−8A²B²−4B⁴)/256.

In particular D is negative for the selected pair. A product of a
single unidirectional nondispersive sound wave with itself would
only give harmonics on its sublight line. Here the opposite sound
directions supply frequency with zero net wave vector.

No nonzero spatial mode has a hidden resonance. Temporal harmonics
are integers times ω through order eight; at spatial mode n the
field frequency squared in units of ω² is `16+n²/c²`. For both
masses `1/c²=w·411/415` has reduced denominator divisible by 83,
which cannot divide `n²` for `1≤n≤8`. All detuned exponential
integrals are bounded uniformly as ν tends to zero by their fixed
frequency mismatch. In particular the nominal sound-speed formula
cannot be replaced by light speed.

For a uniform oscillator with source S define `I_c=∫₀^∞ S cos(Mt)dt`,
`I_s=∫₀^∞ S sin(Mt)dt`. Its asymptotic wave is
`(I_c sin(Mt)−I_s cos(Mt))/M` with the corresponding differentiated
rate. In the two channels

    I_s(u)=C/(6βν)+O(1),     I_c(z)=D/(8βν)+O(1),
    I_c(u)=O(1),             I_s(z)=O(1).

All nonzero modes have bounded final energy coefficients. Hence
the limiting period-mean coefficient of `Q=∫(φψ_t−ψφ_t)` at order
seven, and that of scalar energy at order six, are

    Q₇=−CD/(48 M β² ν²)+O(ν⁻¹),
    E₆=C²/(72 β² ν²)+O(ν⁻¹).

For each mode the free Wronskian is constant after the source
tail tends to zero; there is no late-time phase averaging assumption.
The leading Q sign reverses with B. At B zero odd spatial harmonics
alone drive u and even ones drive z, so the seventh-order mean is
exactly zero for every ν and every time. This parity assertion is
not all-orders charge cancellation. If k is changed to avoid all
the finitely many resonance equations, both final coefficients are
bounded as ν tends to zero. The large gain is therefore selective.

### 3. Transfer to a compact neutral launch

Choose one sufficiently small **positive** ν giving the strict
coefficient signs. At this fixed law take a finite time T sufficiently
late for the coefficient integrals to be as close to their limiting
values as desired. At any fixed such T one can replace the initial
rate prescription by a compact smooth spatial body force during
`−h<t<0` with time integral `w v₁` and a normalized smooth bump
in time. Set `f⁰=v·f_sp` with actual velocity. This starts from
unstrained, cold, fully occupied rest. For the linearized sound
system integrating its finite-mode propagator against the bump
gives the same initial rates up to `O(h)` and density and shear
of order h in the linear coefficient. The field coefficients during
this pulse tend to zero by their forced wave equations. Continuous
dependence at fixed ν,T therefore preserves both signs for a
sufficiently short **finite** pulse. No impulsive force is needed.

The original componentwise cube cutoff creates edge curl. For
longitudinal forcing use the [reviewed correction](AST-CUBIC-RINGDOWN-REVIEW.md#L97):
take the gradient **after** multiplying the potential
`ε w(c/k)[A cos(kx₁)+(B/2)cos(2kx₁)]` by the smooth cube cutoff,
constant inside and tapering over unit width. By finite propagation the
interior beyond distance `T+h` has the periodic coefficients.
Choose its length an integer number of wavelengths. The remaining
disturbed layer costs `O_{T,h,ν}(L²)` in coefficient integrals for
half-side L: linear finite-time local energy estimates with uniformly
bounded cutoff derivatives give bounded sound and forced wave
coefficients on each fixed ball. The interior scales as L³. Fix
one sufficiently large finite cube. The single-harmonic zero is
a bulk comparison, not an assertion about cutoff asymmetry.

Finally take ε small. The [compatible hyperbolic reduction](AST-CUBIC-REGULARITY.md#L105)
near rest gives smooth existence on the fixed slab by the high-order
energy estimate against rest, with `O_{T,h,L,ν}(ε)` first-order
state. The linear difference after subtracting ε times the tangent
has quadratic residual in one lower Sobolev order. Duhamel for the
two actual field equations then gives the displayed remainders in
energy and in sufficiently high Sobolev norms by starting smooth.
The acoustic margins and timelike motion hold by openness. Thus
the integrated nonlinear charge at T has the predicted sign for
each control. In this order of choices the available mechanical
energy is order ε² and the scalar energy is order ε⁶, whereas
`M|Q|` is only order ε⁷. The experiment does not cross the free
threshold or approach a finite-energy core at these fixed scales.
Nor is the expansion uniform as `T→∞` or `ν→0` at fixed ε.
This is a coherent mechanical ringdown mechanism inside the proposed
law, not a derivation of the field sector from AMT or a particle
launch. Analytic deduction after `0d6e96f`.
