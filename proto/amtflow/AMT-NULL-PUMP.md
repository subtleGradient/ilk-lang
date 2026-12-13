# Can mechanical data start the closed two-form without changing its cone?

## Freeze AT181

Keep [AT179](AMT-NULL-EXCEPTIONAL.md). First test whether
a single shift clock can source the skew via a local
first-gradient term. As an OURS comparison try the
metric-independent four-form `F∧φ dχ∧dσ` with additional
acoustic gradients. Check minimal field count within this
class, principal part, both physical cones, parity, Gauss,
angular momentum and reciprocal work. Require compact
mechanical data with zero original skew and a discriminating
nonzero onset; distinguish radiation from local response.
Analytic only.

## Result · a reciprocal mechanical start, costing two more gradients

There is a local comparison with exact ordinary induction,
a symmetric conserved stress and the [AT179](AMT-NULL-EXCEPTIONAL.md)
mixed cone in a specified neighborhood, in which initial
compression rates alone start the skew. It requires three
independent scalar gradients in total. A single clock cannot
supply this coupling. The result is **onset**, not yet a
radiation, trapping or physical admission result.

### 1. Why three, and what changes

With only η, one scalar gradient and a two-form F, a
smooth Lorentz scalar first-gradient action has no term
linear in F at F zero. In the timelike gradient's rest
frame such a coefficient would require a nonzero invariant
spatial vector under all rotations. Thus for a homogeneous
gauge potential equation of this class, zero skew solves
the equation for every clock history. This argument does
not cover higher derivatives, a separately prescribed
axis or a direct charged current.

For a metric-independent coupling `F∧B` with B pulled
back from a target-space two-form of scalar coordinates,
the gauge source is its exterior derivative. On targets
of dimension at most two, `dB=0` and this coupling is
locally a boundary term. Three suffice. This count is
specific to this mechanism, not a proof of the minimum
number of fundamental fields in nature.

**OURS:** let `φ,χ,σ` be three copies of the exceptional
clock, each with [the matched P](AMT-NULL-EXCEPTIONAL.md#1-derive-the-acoustic-law-from-both-characteristics)
and its own Y. Use φ alone for the axis in the original
overlap term. Add to the covariant action

    κ ∫ F ∧ φ dχ ∧ dσ,       F=dA.

κ is a new real coupling. The explicit φ changes by a
boundary term under a constant shift. With all clocks
ordinary scalars and F an ordinary two-form, an orientation
reversal changes the sign of the interaction. One may
impose parity combined with exchange `χ↔σ` since their
kinetic laws coincide; ordinary parity fixing the two
labels separately is not a symmetry at fixed nonzero κ.

### 2. Equations, constraints and reaction

Use the oriented symbol `ε⁰¹²³=1`, lower entries
`F₀ᵢ=−E_i`, `F_ij=−ε_ijk b_k`. Write `L₀` for the
metric-dependent part and
`δL₀=½ P^μν δF_μν+Σ j_i^μ δ∂μ φ_i` where
`(φ₁,φ₂,φ₃)=(φ,χ,σ)`. Thus `P⁰ⁱ=−D_i`,
`P^ij=ε_ijk H_k`. Define

    J^μ=ε^μνρλ ∂νφ ∂ρχ ∂λσ,
    S_i d⁴x=F∧dφ_j∧dφ_k      (i,j,k cyclic).

Integration by parts, using `dF=0`, gives

    ∂μ P^μν=κ J^ν,      ∂μ j_i^μ=κ S_i,
    div D=κ J⁰,        Ḋ=−curl H−κ J_sp,
    div b=0,           ḃ=curl E.

No second derivatives remain in J or S. The identity
`∂μ J^μ=0` is exact by antisymmetry; it propagates
the modified Gauss constraint. The gradients evolve by
compatibility, without a nonlocal pressure projection.
Only the metric-dependent efforts are used in the
Legendre variables. The volume four-form coupling has
zero Hilbert stress. More explicitly,

    Σ S_i ∂ν φ_i + F_νμ J^μ=0

by antisymmetry in five slots (or contract
`F∧dφ∧dχ∧dσ=0` with a coordinate vector). Thus the
gauge power `−κ E·J_sp` cancels `κ Σ S_i ∂tφ_i`
pointwise, with the same cancellation for momentum.
The stress is the symmetric [AT175 translation tensor](AMT-NULL-CLOCK.md#1-a-scalar-medium-with-explicit-energy-and-reaction)
with the matched pressure and the two additional scalar
stresses `2P′ ∂^♯φ_i⊗∂^♯φ_i+Pη`. It conserves total
energy, momentum and orbital angular momentum. The
metric-independent term produces exchange, not a negative
energy store. The additional uniform backgrounds count
in this comparison; they cannot be identified without
cost with a single PP bath.

### 3. All principal modes

The source is algebraic in the closed first-order state.
The principal system in metric-dependent Legendre variables
is the direct sum of the AT179 mixed block and two
independent acoustic blocks. Keep `9/10<Y_i<11/10`,
`W<1/16`, and bound the magnitude of each additional
clock velocity **relative to φ** by `1/4`. In its own
frame each extra acoustic cone has speed below `√(2/5)`.
In the φ frame its largest ray speed is at most

    (√(2/5)+1/4)/(1+√(2/5)/4) < 0.77 < √(255/256) ≤ q.

This uses the collinear velocity maximum under a boost,
equivalently the largest relative rapidity by the
hyperbolic triangle inequality. All blocks fit the
reciprocal cone `q²=1−R` and the baseline cone, with
the original tight cone still rejected. The scalar
time matrices are positive in the common rest chart
by the sublight cone and positive kinetic coefficient.
Equivalently the tilted scalar spatial Hessian is negative
for drift below its rest sound speed, as holds here.
Hence there is a regular symmetric hyperbolic local
problem with these lower-order sources. This assertion
concerns the open neighborhood only. All clocks and the
detector transform together under a joint boost.

### 4. Exact release from coincident clock slices

On an initial bath slice take the three scalar values
constant in space and their time derivatives respectively

    1,      1+δ f(x),      1+δ h(x)

for smooth compact f,h with `∇f×∇h` nonzero in a patch.
Set E,b zero. There is no initial strain of the spatial
clock slices, gauge pulse, circulation or preassigned
wedge. These are prepared rate disturbances in the two
extra clocks, not a common drive of one material label.
The modified Gauss equation holds since `J⁰=0`. For
sufficiently small δ the initial state is strictly in
the domain and has a smooth local history. At small
positive bath time T Taylor expansion gives

    ∇χ=T δ∇f+O(T²),   ∇σ=T δ∇h+O(T²),   ∇φ=O(T²),
    J_sp=−T² δ² ∇f×∇h+O(T³).

The leading coefficient is fixed by gradient compatibility,
not by an applied gauge current. D,b and their first two
time derivatives initially vanish by the curl equations.
The electric inverse is identity at zero field for every
axis. Hence

    E(T)=κ δ² T³ (∇f×∇h)/3+O(T⁴),        b(T)=O(T⁴).

In particular `R=κ⁴δ⁸ T¹² |∇f×∇h|⁴/324+O(T¹³)`.
These remainders are bounded on each compact detector
patch by Taylor's theorem for fixed smooth launch and
coupling, not uniformly relative to arbitrarily small
cross products. This is an onset of the actual closed
two-form and the proposed load. Exchanging the two
launch profiles reverses the electric coefficient.
At κ zero there is no onset. For identical extra-clock
data the equal-clock, zero-skew history is exact by
uniqueness. A common single clock drive therefore still
does not generate this effect.

The law changes PP's Gauss equation, assigns no slip
or single rotational lift to the new fields, and needs
two new independent scalar states. Compact data ensure
local onset without asserting detached radiation or
species selection. Analytic deduction after `3d92905`.
