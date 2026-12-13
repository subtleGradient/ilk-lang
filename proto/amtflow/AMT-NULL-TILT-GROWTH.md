# Does the tilt instability reach a seed-independent load?

## Freeze AT189

Use [AT188](AMT-NULL-TILT.md) at its fastest transverse
wave number with exact zero gauge data. Test a nonlinear
growth time logarithmic in inverse seed on the periodic
profile with affine clocks. Require control of derivative
loss and all generated harmonics, fixed nonzero magnetic
and q signals, continuation in the checked domain, and
precise compact detector scope. Distinguish departure
from equilibrium from saturation or persistent structure.
Analytic only.

## Result · small rate seeds reach a fixed nonzero skew and pressure change

For each fixed nonzero tilt and coupling in [AT188](AMT-NULL-TILT.md)
the instability reaches a small **seed-independent**
amplitude while the exact nonlinear history is still
smooth and causal in the local domain. This is departure
from a prepared background. It is not a final amplitude
or lifetime law.

### 1. Setting and measured threshold

Use the AT188 background and aligned bath with
`μ=κ g`, `k=k_max`, `γ=γ_max`, `ω=√λ+`. Take the
σ rate perturbation `δ cos(k z)` with no other changes.
All derivatives and field entries are periodic in z
with period `2π/k` and independent of x,y; the affine
part of χ is retained. The fundamental variables are
clock gradients and temporal momenta, D,b; no periodic
identification of the affine scalar itself is required.
The smooth equations preserve this reduction and the
exact initial constraints propagate by [AT181](AMT-NULL-PUMP.md#2-equations-constraints-and-reaction).

For a sufficiently small fixed positive η and
`0<|δ|<η` put

    Tδ=γ⁻¹ log(η/|δ|),    B*=−μ k²/[2γ(λ+−λ−)] ≠ 0.

At `(Tδ,0)` the actual bath entries satisfy

    b=sign(δ) η B* x̂ + O(η²+|δ|),      E=O(η²).

Indeed the only linear magnetic polarization is x and
the corresponding electric entry is a sine, zero at
the chosen cosine maximum. The freely propagating clock
combination does not contribute to linear skew. The
growing coefficient follows from the exact AT188
spectral formula. The uniform nonlinear error is proved
below; constants can depend on the fixed law and tilt.
For η sufficiently small and `|δ|≤η²` sufficiently
small relative to those constants, `|b|≥|B*|η/2`
and `|E|≤|B*|η/4`. Consequently

    R≥9 |B*|⁴ η⁴/1024,       1−q≥9 |B*|⁴ η⁴/2048

by the actual invariant and `q²=1−R`. No assumption
that magnetic amplitude by itself determines pressure
was used.

### 2. A controlled logarithmic interval

Work in a fixed smooth chart around the constant
background in [AT181's first-order system](AMT-NULL-PUMP.md#3-all-principal-modes).
Write the perturbation as U and the equation

    U_t+A(U) U_z=S(U),       S(0)=0.

The coefficients and metric-dependent initial momentum
map are smooth with a positive smooth symmetrizer in
this neighborhood. Let `L=−A(0)∂z+S′(0)`. The datum
has a Taylor expansion to every finite order; its j-th
coefficient has harmonics through j. It is important
not to set the higher temporal momentum coefficients
to zero when the **rate** was prescribed.

On each fixed finite set of Fourier harmonics the real
parts of the linear exponents are at most γ. To check
the unconstrained rows here, for nonzero z frequencies
the spatial clock gradients transverse to z are constant
in time by compatibility. Also the longitudinal b and
D are constant in time: the linear J is transverse on
compatible gradients, and any incompatible transverse
gradient can at most supply constant forcing of the
longitudinal D. Dropping these zero or triangular rows
leaves precisely the constrained modes of AT188. At
zero frequency b and the spatial gradients are constant;
the electric and clock momenta have at most linear growth
by the linear sources. Thus possible Jordan factors do
not exceed a fixed polynomial in time times `exp(γt)`
on any fixed finite set. The first-order solution has
the sharper `C exp(γt)` bound directly by AT188 since
the seed involves only the fastest nonzero harmonic.

Choose a fixed Sobolev order m at least four on this
circle. Construct a finite approximation

    U_app=Σ_{j=1}^N δ^j U_j,       a(t)=|δ| exp(γt)

by matching all coefficients through N in the equation
and the actual initial chart. For `j≥2` the equation
`(∂t−L)U_j=F_j` is forced by products of lower orders
whose indices sum to j, with at most one spatial
derivative. They occupy harmonics through j. On that
finite space derivatives are bounded at fixed j. By
induction the forcing is bounded by `C_j exp(jγt)`;
the polynomial linear bound is integrable after the
extra factor `exp(−(j−1)γt)` in Duhamel's formula.
Hence for every fixed j

    ‖U_j‖_{H^(m+1)} ≤ C_j exp(jγt).

There is no truncation of the actual evolution. For
`a(t)≤η` sufficiently small at fixed N, the smooth
Taylor remainder in the equation has H^m norm bounded
by `C_N a(t)^(N+1)`, and the initial error by
`C_N |δ|^(N+1)`. This follows by the product rule
on the finite approximation and smooth composition;
`‖U_app‖_{H^(m+1)}≤C_N a(t)`.

For clarity on derivative loss, the error equation
uses the **exact** principal matrix A(U) on the error,
with remaining principal difference multiplying only
`∂z U_app`. Under a bootstrap keeping the exact H^m
norm and approximate H^(m+1) norm below a fixed small
chart bound, symmetrized H^m energy of the error has
square root Y satisfying

    Y′≤K Y+C_N a(t)^(N+1).

Indeed the top spatial derivative integrates by parts;
commutators cost the bounded first derivatives and H^m
norms by Sobolev multiplication, and the time derivative
of the symmetrizer is bounded by the equation. The
growth constant K depends on the fixed bootstrap bound,
m and chart, **not N**. Choose N with `(N+1)γ>K`,
then η small enough for that N. Integration gives
`Y≤C′_N a(t)^(N+1)` through Tδ. Together with the
approximation bounds this improves the bootstrap for
small η, so continuation holds through Tδ. Subtracting
the linear term now costs `O(a(t)²)` in H^m and in
pointwise smooth readouts. This controls all harmonics
and proves §1, without extrapolating a fixed-time
linearization over a growing interval.

### 3. What is local and what is not

For sufficiently small fixed tilt the [AT188 compact cutoff](AMT-NULL-TILT.md#3-mechanical-access-and-finite-detector-control)
can contain the full unit-speed past of this event for
each δ by growing the prepared radius at least as fast
as Tδ. Within that domain the periodic solution itself
gives a smooth local history from the prescribed data.
Any global smooth solution from that cutoff must agree
there up to the event. A global compact-data lifespan
through Tδ is **not** inferred from a fixed-time
perturbation bound outside the detector. This is not
a fixed-support small-data instability or evidence of a
particle from homogeneous rest. The tilt, measured
threshold and detector are tied to the same jointly
boosted apparatus. Analytic deduction after `f9d6b54`.
