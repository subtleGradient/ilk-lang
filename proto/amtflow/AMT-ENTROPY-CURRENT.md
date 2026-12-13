# Can entropy replace the separate thermal and density records?

## Freeze AT36

Apply the pinned vacuum Euler relation and first law to the
[AT35 family](AMT-MEMORY-PRESSURE.md). Distinguish Lean hypotheses
from material assumptions. Test exact reduction to entropy density
and physical elastic shape, deriving the relativistic exchange,
stress, clock, shape rate and relaxed fronts. Revisit the quiet
return and equal-pressure readout. Specify which data still cannot
be inferred from the instantaneous PP tensor. Analytic only.

## Result · a third thermal law, with one fewer material scalar

If the vacuum Euler identity holds over a range of relaxed material
states, neither previous assignment of heat works there for positive
m. Instead the two coefficients must vary together. The resulting
mechanical current can dispense with an independent conserved density
in its evolution. It still needs a signed material axis and an elastic
shape. Those are not a derivation of the PP skew dynamics.

### 1. Source scope and a unique relaxed equation of state

The [condensed sheet](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1541)
uses `e+p=Θ n` to cancel the volume differential, where n is entropy
per proper volume. [Lean v6.1](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L5794)
at `02617fb` takes **both** `h_first_law` and `h_euler` as hypotheses
of `thermodynamic_vacuum_and_particle_entropy`. It does not prove
the absence of chemical work in a labeled material. Here we test
that extrapolation, not the Unruh temperature or particle argument.

Use the [relaxed bulk slope](AMT-MEMORY-PRESSURE.md#1-where-stored-heat-enters-the-current)
and proper label density s. Normalize specific entropy ζ to one at
the cold reference, using reciprocal temperature units accordingly.
Take `n=sζ`, `ζ>0`. At fixed s the first law gives

    e=B(ζ)s+A(ζ)s²,    p=A(ζ)s²,    Θ=∂ζ e/s=B′+sA′.

Imposing Euler over an open range of s at each ζ gives
`ζ B′=B`, `ζ A′=2A`. With `B(1)=m`, `A(1)=1/2`, this forces

    B=mζ,    A=ζ²/2,    e=mn+n²/2,    p=n²/2,    Θ=m+n.

This is an exact coefficient comparison, not a choice of temperature
fit. A cold reference with **zero** entropy density and finite Θ
would instead contradict the positive rest enthalpy immediately.
R1 keeps A constant; AT35's pressure variant keeps B constant.
Neither satisfies the two differential identities for these masses.
One can retain them by allowing a chemical term or restricting the
vacuum relation to a different domain.

### 2. Proposed finite-shape extension in physical components

**OURS.** Work on the flat baseline η, `c=1`. Use future unit material
axis u, `D=u·∇`, spatial projector `H=I+u⊗u♭`, expansion `θ=∇·u`,
and spatial velocity gradient `L=H(∇u)H` with derivative in the
second slot. In an instantaneous orthonormal rest basis take B now
to mean a positive symmetric spatial shape of determinant one, not
the coefficient function above. Define

    Φ=(tr B−3)/2,      μ=α n²,       j=tr B/3,
    b=n²(1/2+α Φ),    e=mn+b,       Θ=m+n(1+2α Φ),
    T=e u⊗u+b H−μ dev B                   (both indices raised).

We extend the constant shear ratio to entropy density and keep
the [R1 relaxation time and geometry](SC1-RELAX.md#2-state-and-algebraic-rates).
This extension is not fixed by relaxed thermodynamics. At fixed
shape `Θ=e_n` and `e+b=nΘ`; at changing shape the differential
has the extra work `μ dΦ`. Omitting that term would misuse the
vacuum first law.

Let `D⊥ B` project both indices of the spacetime derivative D onto
the instantaneous rest space. Advance by

    D⊥ B = L B+B Lᵀ−(2/3)θ B−(B²−j B)/τ,
    Q=μ tr[(dev B)²]/(2τ),
    ∇·(n u)=Q/Θ,       H div T=H f,      u·f=0.

All rates are proper; transform u, gradient, shape and force together.
There is no separate heat flux, torque, fracture law or skew sector.
For a derivation use advected material labels initially and let
F map label increments to orthogonal rest separations. A connecting
vector transported with the flow has projected derivative L times
its spatial separation: for a commuting connector ξ, `Dξ=∇_ξ u`;
projecting `D(Hξ)` cancels its time component times acceleration.
Thus `D⊥ F=L F`. The conserved label density satisfies `Ds=−sθ`.
Set `C=s^(2/3)FᵀF` and `B=s^(2/3)F γ⁻¹ Fᵀ` as in R1.
Differentiating γ inverse with `τ Dγ=C−jγ` produces exactly
`−(B²−jB)/τ`. The trace of B inverse times the displayed shape
rate vanishes, preserving determinant one. The commutator with
the antisymmetric part of L rotates the shape, rather than creating
heat by rigid rotation.

### 3. Exchange and the reduction

Taking the trace gives

    DΦ=dev B:L−tr[(dev B)²]/(2τ).

Hence `De=Θ Dn+μ DΦ` and

    De+(e+b)θ−μ dev B:L = Θ(Dn+nθ)−Q = 0.

This is exactly the missing time projection of `div T=f`.
The current is symmetric and conserves orbital angular momentum
without intrinsic spin for f zero. The entropy source is nonnegative
and vanishes exactly at B identity. Dropping it leaves a comoving
energy deficit Q. Replacing n by s in just the inertia would spoil
the Euler cancellation.

Neither s, ζ, F nor γ occurs separately on the right of the closed
system. If label count matters, recover s by integrating expansion
from known initial s, then `ζ=n/s`. This reduction of the local
mechanical variables is distinct from representing γ by a compatible
displacement, which [can fail](AMT-MEMORY-CURVATURE-REVIEW.md).
No label count can be recovered from n alone at one event.

### 4. Front and release controls

At relaxed rest the entropy source is quadratic. Linear displacement
has `δp_t=−n² div v`, `σ_t+σ/τ=2μ dev sym grad v`, and
`w v_t=−grad δp+div σ` with `w=mn+n²`. Thus

    c_T²=α n/(m+n),     c_L²=(1+4α/3)n/(m+n).

The [positive rest energy and flux estimate](AMT-SHEAR-RETURN.md#2-compact-load-and-reversal)
applies with `K=n²`, giving finite linear dependence and strict
η margins when `4α n/3<m`. This is a rest result only. Positive
energy and proper time do not certify a nonlinear loaded cone.

Under [AT34's two pulses](AMT-MEMORY-HEAT.md) the prescribed motion
and unchanged shape law still give B identity at return. But
`s Dζ=Q/Θ`, so at unit returned density n exceeds one wherever
production occurred. The compact nonconstant `p=n²/2` requires
force, and release gives `∂t v=−grad n/(m+n)` at rest.
Conversely at equal static pressure with B identity, n is fixed;
neither the inertia nor the shear modulus distinguishes two label
counts. This is a **zero** equal-pressure contrast, alongside
[the two opposite signs](AMT-MEMORY-PRESSURE.md#4-static-comparison-and-accessibility).
At a compact simultaneous quiet return, stationarity forces B
identity and `n=1` throughout. With initially unit specific entropy
and conserved compact label count, `s≤n` then forces `s=1` and
no prior production along any trajectory.

The PP velocity ledger does not identify n with its metric scale.
Indeed the tested release has zero velocity but nonuniform pressure.
Nor do two skew vectors at isotropic rest supply an independent
symmetric trace-free strain response by a smooth isotropic linear
map. This is a reduced reciprocal mechanical comparison, not a
positive AMT law or evidence of formation. Analytic deduction
after `e762328`.
