# Does the mixed shape response have a reciprocal moving current?

## Freeze AT45

For the [AT44 countercontrol](AMT-ENTROPY-ANISOTROPY.md) use the
rest Legendre density `(E·L⁻¹E−b·L b)/2` with electric and magnetic
projections of a closed two-form onto the material axis. Derive
the covariant stress including the shift variation, entropy and
natural-metric reaction, and test whether the same shape gradient
both shifts relaxation and supplies the correct mechanical work.
Check zero-field and constant-vacuum limits, angular momentum and
whether shear can create the first wave. Keep finite-field cone
admission separate. Analytic only.

## Result · reciprocal work is possible, but the skew-free sector is invariant

One local moving current realizes the mixed energy and the changed
relaxation force together. It costs the assumption that the skew
wave is a source-free gauge field and that the material has the
[AT36 entropy and shape response](AMT-ENTROPY-CURRENT.md).
It can redistribute energy in a preexisting wave, but cannot
make the first wave by a purely mechanical disturbance.

### 1. Metric, clock and variations

**OURS.** Vary a spacetime metric g, evaluated finally at η of
signature `−+++`. Use [R1 advected labels](SC1-RELAX.md#2-state-and-algebraic-rates)
with proper density s and future unit material axis u. Let ζ be
entropy per label, `n=sζ`, γ the unimodular natural metric in
label coordinates and `B=s^(2/3)F γ⁻¹ Fᵀ` in an orthonormal
rest triad, F the inverse spatial label gradient. Set

    C=log B,    h=n−1,    L=(1−h²−tr C²)I+h C,
    e₀=mn+n²/2+μ(tr B−3)/2,       μ=α n².

Work where L is positive. For a closed two-form K, use rest
components `K_i0=E_i`, `K_ij=−ε_ijk b_k`. The local density
inside `√−g` for the reversible variations is

    ℒ=−e₀+ℒ_w,      ℒ_w=(E·L⁻¹ E−b·L b)/2,
    d=L⁻¹ E,       H=L b,
    W=E·d−ℒ_w=(d·L d+b·L b)/2.

Vary a local potential for K, not six arbitrary functions.
The equations are `d_ext K=0`, `∇_μ(∂ℒ/∂K_μν)=0` using the
antisymmetric derivative. For a constant material rest frame
they give `b_t=curl E`, `d_t=−curl H`, both divergences zero.
In moving frames use the spacetime equations, including derivatives
of projections. ζ and γ are held as material parameters for these
variations; they are not independently extremized.

Write `e=e₀+W`, `Θ=∂n e`, `G=∂B e` at fixed d,b. Only tangent
variations to determinant one enter, so adding a multiple of
`B⁻¹` to G is immaterial. At fixed E,b, parameter variations
of ℒ are **minus** those of e at fixed d,b by Legendre duality.
This sign applies to electric and magnetic contributions alike.

### 2. All components of the Hilbert current

Define T by `δ(√−g ℒ)=√−g T^{μν}δg_μν/2` at fixed labels,
ζ, γ and covariant K. Evaluate at a rest event. For
`δg_ij=2A_ij` symmetric, put `t=tr A`. The volume factor varies
by t, `δn=−nt`, `δB=A B+B A−2t B/3`. Orthonormal spatial
vectors change by `−A`, so `δE=−A E`, `δb=A b−t b`.
For `δg_0i=k_i`, the label worldline is unchanged and an
orthogonal triad is `∂i+k_i ∂0` to first order. Hence `δb=k×E`,
`δE=0`, with no density or shape variation. For `δg_00=2l`
the volume change is `−l` and `δE=l E` from normalization of u.
Combining gives

    T⁰⁰=e,      T⁰ⁱ=Tⁱ⁰=−(E×H)_i,
    S=T_spatial=(nΘ−e₀+W) I−sym(d⊗E+b⊗H)−2 dev sym(G B).

Here `sym` includes the factor one half. For example
`ℒ_w+b·H=W`; the `nΘ` term includes the density derivative
of W, not W itself. For shape-independent isotropic field
coefficients the wave part is exactly `R+n W_n I` of
[AT41](AMT-ENTROPY-SKEW.md). For the mixed response the last
term contains an additional signed shear stress. Omitting it
would give the wrong work under a trace-free spatial test A.
For `L≡I` one recovers the uncoupled symmetric Maxwell current
and AT36; for zero K one recovers AT36 alone. In a general frame
assemble the tensor with the two mixed legs along u and transform
the entire tetrad. This is symmetric, hence conserves orbital
angular momentum when conserved and unforced. It does not provide
the printed linear skew traction.

### 3. Close the energy projection, including anisotropic relaxation

Use `D=u·∇`. Split the projected material rate of B into the
kinematic part from AT36 and a change Z from γ alone:

    Z=−s^(2/3) F γ⁻¹ (Dγ) γ⁻¹ Fᵀ,
    J=dev(B^(1/2) G B^(1/2)),
    Z=−2 B^(1/2) J B^(1/2)/(μτ),
    Q=−G:Z=2 J:J/(μτ),      s Θ Dζ=Q.

This is a specified mobility, not derived from the vacuum Euler
identity. It preserves determinant because `tr(B⁻¹ Z)=0`. The
first line is invertible for Dγ; equivalently use Z directly in
the spatial shape equation. For `G=μ I/2` it reduces to the
original `−(B²−tr(B)B/3)/τ` with the AT36 production. Require
`Θ>0`, true near the reference, and use `div(nu)=Q/Θ`.

To check the time projection, vary all fields by a compact
infinitesimal diffeomorphism on the electromagnetic equations.
The metric term integrates to `−div T` contracted with the
generator. Label Euler terms multiply label gradients, annihilated
by u. The remaining parameters ζ and γ are spacetime scalars
with material indices. Their Lie variations therefore give

    u^ν ∇_μ T^μ_ν = ℒ_ζ Dζ + ℒ_γ:Dγ = −s Θ Dζ−G:Z = 0.

Impose the projected spatial momentum equation `H_u div T=0`
with `H_u` the material projector. These equations conserve the
whole current, without separately adding electromagnetic body
work. Keeping the old temperature or the old shape rate without
recalculating production would not implement this cancellation.

At shape identity, for a trace-free δB,

    W_B:δB=(h/2)(d⊗d+b⊗b):δB.

Thus off reference density a nonzero pair drives shape even
at identity; the same dyad enters S. At stationary shape the
equation is J zero, **not** necessarily B identity. For example
with uniform n slightly different from one, constant d,b and
the nearby minimizing shape of [AT44](AMT-ENTROPY-ANISOTROPY.md),
all fields can stay constant with zero production and a nonzero
distortion. This is a homogeneous check, not localized matter.
It explains exactly which step of [AT40](AMT-ENTROPY-DECAY.md)
would require a new proof.

### 4. Missing onset

At K zero all gauge equations are homogeneous. More precisely,
along any smooth candidate material history in the regular patch
the field equations are linear in K with prescribed coefficients.
With positive L in the comoving frame the curl block has energy
Hessian `diag(L,L)`; its flux magnitude is bounded by `‖L‖ W`
by weighted squares. Here `‖L‖≤1` by the AT44 inequality.
The moving-frame derivative terms in the projected curl equations
are bounded lower order on smooth compact patches. Thus the
field-only positive energy estimate on η cones gives uniqueness
of zero from zero data with no incident field or source. This
does not bound the **coupled** signal speed on a nonzero field.

No forcing of the first slip or wedge has been derived. This is
an exchange control, not a physical launch law. The entropy and
log-shape dependence, homogeneous gauge sector and its material
interpretation all go beyond the printed PP channels. Analytic
deduction after `7d23047`.
