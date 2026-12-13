# Can a spatial gradient rescue reciprocal response?

## Freeze G1 · 2026-12-12

**OURS.** Replace the [PP load-only interaction](SC1-RESPONSE.md)
by `D(E²−r B²)/α` in the Lagrangian with SC-1 cold increment D,
AC-W2 Maxwell kinetic term, and E and B measured by the dynamical
material u. No independent frame. Test r=1 (pure invariant) against
`0≤r<1` (allow a slower field); `r=1/2` a fixed contrast, not a fit.
Both masses, R1 where applicable. No PP skew momentum; require a
symmetric total stress and explicit reciprocal balance, including
frame variation. Count inputs and predictions lost.

* Test compatible plane data with transverse potential and longitudinal
material displacement, homogeneous compressed states and nonzero
transverse electric and/or magnetic jets. Derive the mixed null
Hessian and check the Gauss constraints before using it. Require
positive time kinetic form, hyperbolicity and no front faster than
light. One physical negative null direction with positive kinetic
form suffices for rejection of the tested domain. Include vanishing
strain and vanishing field controls.
* Seek a proof or counterexample on a two-sided neighbourhood of
rest in 3D, distinct from finite-load tests. Check both masses at
`s=1+α/2`, `α=1/137`, electric amplitudes `1/1000,1/20`, and
crossed fields. Compare exact action derivatives to independent
current or flux calculations; include joint boosts, wrong frozen
  frame and one-way controls. No campaign or admission by sampling.

## Result · freeze `18e593f`

**The invariant alone fails arbitrarily near rest.** Its uncoupled
wave is already on the light cone. At nonzero strain and field the
mixed derivative pushes a physical mode outside, even when both
diagonal tests pass. Gauss's law does not project this mode out.

**Allowing distinct coefficients works locally, not throughout even
the electric part of the PP budget.** For each fixed `0≤r<1` there
is a two-sided neighbourhood with causal, strongly hyperbolic frozen
physical symbol in 3D. Its size cannot be inferred from the unloaded
material test. For both masses, at arbitrarily small nonzero compression,
`|E|=1/20` already defeats **every** r in the frozen family. This is
a scoped constitutive test, not evolution from ordinary rest, a full
AMT reconstruction or a pass of the [law gate](../../.tasks/task-shatter-law.md).

### G1 · state and departures

Use flat `−+++`, `c=ρ_τ=n₀=t_p=1`, `P_c=1/2`, `g=P_c α`.
Use [SC-1 primary kinematics and R1](SC1-RELAX.md): three compatible
label gradients Ψ, `s=√det(Ψ η⁻¹ Ψᵀ)>0`, their future unit normal u,
unimodular natural metric γ, shape `Φ=(tr Y−3)/2`, specific heat
content χ. Use a closed two-form `F=dA` scaled so `F_0i=E_i`,
`F_ij=ε_ijk B_k` in **material** rest axes. Equivalently
`E_ν=u^μ F_μν`, `B²=E²+F:F/2`. This is a Maxwell extension of the
[AC-W2](AMT-WAVE-CURRENT.md) plane `V,B` normalization; the AMT skew
field there has the extra α factor. The potential is gauge, not an
additional stored field. In particular λ itself no longer carries a
load. The material **is** the physical frame; varying Ψ varies u. A
joint boost changes none of the scalar coefficients.

    D = (s−1)²/2 + α s² Φ,       e = (m+1+χ)s − P_c + D,
    Q = (E²−r B²)/α,            a = 1−Q,
    ℒ = −e − g F:F/4 + D Q = −e + (ε E²−ν B²)/2,
    ε = g+2D/α,                 ν = g+2rD/α.

The only background is SC-1. Retain the incremental slip coefficient
from [the response test](SC1-RESPONSE.md), replace the rotation-value
charge by opposite-sign curl work. At fixed fields a pure electric
load softens the incremental elastic coefficients; magnetic load
hardens them for `r>0`. The previously tested PP rotation softening,
PP budget, separate metric frame, Clebsch lift and linear skew momentum
are **not** recovered. In particular a is not PP q. This grants two
independent transverse wave modes, not a derivation of those modes
from the material or of all the AMT channels from F. Relative to the
[pinned source choices](AMT-JOINT-CURRENT.md#scope-and-conventions)
these are our changes. Keep both `m=1/2,1`, α and R1's τ. At `r=1`
the frame cancels from Q; otherwise r is a new dimensionless
constitutive choice, with no evidence selecting `1/2`.

### Currents, torque and initial constraints

Write `H^μν=−2 ∂ℒ/∂F_μν` (antisymmetric variation, summing both
indices), `P_A^μ=∂ℒ/∂Ψ^A_μ`. Use

    dF=0,       ∂μ H^μν=0,
    T^μ_ν = −P_A^μ Ψ^A_ν + H^μρ F_νρ + ℒ δ^μ_ν.

Thus `H^0i=−ε E_i`, `H^ij=ν F_ij` in u axes. Initial data on a
spacelike slice must satisfy spatial label compatibility and the two
divergences `∂i H^i0=0`, `∂[i F_jk]=0` in **slice** coordinates;
their propagation follows by antisymmetry and commuting derivatives.
Choose labels and rates, γ, χ and constrained magnetic and displacement
data; invert the electric constitutive relation locally (positive
electric Hessian near rest). In the rest frame the longitudinal magnetic
and displacement perturbations vanish for a nonzero Fourier direction,
not necessarily the longitudinal electric perturbation.

For frozen internal data use `∂μ P_A^μ=0`. In general impose the three
u-spatial projections of `∂μ T^μ_ν=0`. The product rule and Bianchi
identity give, on the field equation,

    ∂μ T^μ_ν = −Ψ^A_ν ∂μ P_A^μ − a D_γ[∂νγ] − s ∂νχ.

Use R1's `τ γ̇=C−γ tr(Y)/3`, `s χ̇=a α s² tr[(dev Y)²]/(2τ)`
with dot along u. Then `u·∂·T=0` since `D_γ[γ̇]=−αs² tr[(dev Y)²]/(2τ)`.
The rate is algebraic and heat production nonnegative for `a>0`.
This is a modified R1, not an extra sink. Splitting off just the
bare Maxwell tensor `T₀^μ_ν=g(F^μρ F_νρ−δ^μ_ν F:F/4)` gives the
explicit exchange

    ∂μ T₀^μ_ν = −F_νρ ∂μ(H−gF)^μρ = −∂μ(T−T₀)^μ_ν .

In particular dropping the material reaction is not the same law.
The interaction belongs to the remainder once. The following upper
components give a second way to evaluate the total current in u axes,
with `W=(ε E²+ν B²)/2`, `μ₀=α s²`, and R1's `B_el` the spatial
elastic shape (not the magnetic vector):

    T⁰⁰ = e+W,             T⁰ⁱ = Tⁱ⁰ = −ν (E×B)_i,
    T_sp = S_SC1 − Q [s D_s I − μ₀ dev B_el] + W I − ε EEᵀ − ν BBᵀ,
    S_SC1 = (s²/2+μ₀ Φ) I − μ₀ dev B_el.

Here `s D_s`, not `s D_s−D`, appears because W already includes the
interaction volume term. For spatial Ψ variations at u rest the normal
does not change. For temporal variations `δu_sp=−Ψ_sp⁻¹ δΨ_0`;
varying E and B supplies `+(ε−ν) E×B` to `T⁰ⁱ`, converting the field
term `−ε E×B` to `−ν E×B`. Freezing the frame would leave unequal
off-diagonal entries for crossed fields. Symmetry gives conservation
of `x^α T^μβ−x^β T^μα` without a separate spin store. It does not
rescue [PP's skew torque](AMT-SPIN-FLUX.md) or supply a boundary law.

### An exact constrained mixed mode

Choose homogeneous isotropic deformation at density s, `γ=I`, `χ=0`.
Set `ψ=s^(1/3)(f(t,x),y,z)` and `A_y=λ(t,x)` only. Write
`(T,X,V,B)=(f_t,f_x,λ_t,λ_x)` with background `(0,1,v,b)`.
Every constant jet here solves the equations: the stresses are uniform
and the background memory relaxed. Both divergence constraints hold
identically for the plane ansatz (electric displacement along y,
magnetic field along z). Reflection in z and reflection in y combined
with field reversal and corresponding label reflections leave the
longitudinal/transverse pair closed. Equivalently H has only `0y,xy`
and transverse material flux divergences vanish. The perturbations
are derivatives of actual potentials, not independent variations of
four arbitrary components. Small changes with x can be prepared on
the initial slice with the same constraints. No claim of finite-energy
global compression or production by a specific launch.

For `Z=√(X²−T²)` proper density becomes `sZ`, `2Φ=Z^(−4/3)+2Z^(2/3)−3`,
and the signed comoving amplitudes are `(XV−TB,XB−TV)/Z`. Put

    d=(s−1)²/2,  p=s(s−1),  k=s²(1+4α/3),  w=s(m+s),
    l=(v²−r b²)/α,   δ=1−r,   h=δ/α.

Here p denotes `D_Z` at unity, **not pressure**; `D_ZZ=k`.
Direct second variation gives the symmetric Hessian in `(T,X,V,B)`:

    [ w−pl+2hd(v²+b²)   −2h(p−d)vb     −2hdb      −2hdv  ]
    [                    −k(1−l)        2pv/α      −2prb/α]
    [                                    ε          0     ]
    [                                               −ν    ]

Insert `(tU,xU,tA,xA)` for wave covector `(t,x)` and amplitudes
`(U,A)`. A negative direction at `(1,±1)` with positive time block
forces a root beyond light speed by continuity at large t. At `b=0`,
`l=v²/α`, the `(1,1)` entries are

    M=w−k+(k−p+2δd)l,     C=2v(p−δd)/α,     N=2δd/α.

* **r=1.** `N=0`, so `MN−C²<0` whenever `vp≠0`. Kinetic positivity
  persists near rest. Even replacing the normalization by arbitrary
  smooth `G(s)` multiplying `−F:F/4` gives `C=sG′v`, `N=0`: no
  nonconstant density normalization on an open interval with these
  independent jets. At zero strain in G1 or zero field, C vanishes;
  a test there alone misses the effect.
* **r below one.** For `d>0` divide the determinant by `2d/α`.
  The result is `δM−2(p−δd)² l/d`. As `s→1`, it tends to
  `δ[w₀−k₀+k₀l]−4l`, `w₀=m+1`, `k₀=1+4α/3`. For the frozen
  `v=1/20`, `l=137/400`, this is negative even at its largest value
  `δ=1,m=1` (`2−k₀(1−l)−4l<0`). Continuity is uniform in δ on
  `[0,1]` after cancellation, since `(p−δd)²/d=2[s−δ(s−1)/2]²`.
  Time inertia is positive and the spatial block negative for these
  pure electric data sufficiently near rest. This is a causal failure,
  not a negative kinetic mode. Exactly at `s=1` the determinant is
  zero; one must not apply the divided expression there.

The limiting **necessary** electric bound is
`l≤δ(w₀−k₀)/(4−δk₀)`. It is not a sufficient domain cutoff. The
electric comparison uses the PP slip weight only; a homogeneous
electric jet is not asserted to keep PP's other loads zero in time.

### Why the slower family nevertheless has a local 3D cone

Work in current material rest axes. Fix `δ>0` and a unit propagation
direction n. Freeze memory and heat. For label variations use physical
displacement coordinates; for A choose transverse spatial amplitude
and retain its temporal component until imposing Gauss. At unit spatial
wavenumber the longitudinal electric variation is an auxiliary scalar
with Hessian ε, no cross term with transverse field variations
(`δE_T⊥n`, `δB=n×δA_T`). Eliminating it by its field equation subtracts
a positive semidefinite square from the material block only. Its
coupling to material is linear in the wave covector, so the reduced
five-mode pencil remains symmetric and quadratic. This is the physical
symbol, not the singular four-potential determinant.

At unloaded rest the time matrix is `diag(w₀ I₃,g I₂)` and the negative
spatial matrix has eigenvalues `α,α,k₀,g,g`. Both stay uniformly
positive near rest by continuity and compactness of directions. For
`P(t)=At²+2Ct−K`, `A,K>0`, the companion matrix with rows
`(0,I)` and `(A⁻¹K,−2A⁻¹C)` is symmetrized by `diag(K,A)`.
This proves real, uniformly diagonalizable physical speeds, separated
from zero locally. R1's six transport components add a triangular
zero-speed block; the separation prevents a Jordan chain there.

The subtle point is the light cone, where the rest field margin
vanishes. At `t=±1` the reduced material block is uniformly `≥c I`
for some `c>0` by the strict rest gap `w₀−k₀`; the field block is
**exactly** `2δD I/α`. The mixed block has norm
`≤C₁ √D (|E|+|B|)` uniformly. Indeed the free Maxwell term has no
Ψ derivative. Varying D costs `O(√D)` since density cost is quadratic
and `Φ` is a smooth positive quadratic minimum in traceless log shape
(`tr exp Z−3` starts at `tr Z²/2`); frame variation costs `O(D)`
with bounded `∂u/∂Ψ`. Each remaining field derivative is linear in
the background fields. The Gauss elimination does not alter the mixed
block. Thus the field Schur complement is bounded below by

    D [2δ/α − C₁² (|E|+|B|)²/c] I.

For sufficiently small fields this is nonnegative, including **exactly**
`D=0`. No division by a vanishing strain is needed. Each scalar
quadratic `zᵀP(t)z` has opposite-sign roots and is nonnegative at
both light speeds, hence no characteristic outside. This controls all
directions in an open two-sided local strain range (one-sided heat).
The criterion uses the physical u, not an externally fixed laboratory;
the covariant characteristic set transforms under joint boosts.
This is a local principal-symbol proof, not a quantitative invariant
domain, global smoothness result or proof of nonlinear stability.

### Checks and next discriminator

```sh
tools/ilk-remote --lane amt-gradient --no-merge cake -- nice -n 15 python3 -B -O proto/amtflow/shatter/law_gradient_check.py -v
```

[Rational checks](shatter/law_gradient_check.py), cake 2026-12-12.
First run **3/4**: independent stress differentiation left momentum
residual `11/197280000`. The check differentiated `s D_s` as though
it were `s D_s−D`, missing `−p l δX`. Corrected the derivative, not
the action or thresholds. Rerun **4/4 OK**. Directional second jets
and polarization recover the Hessian, including after a joint boost.
At `s=1+α/2` both light directions fail for `r=1` on the weak and
strong electric jets and the crossed `(v,b)=(1,−2)/1000`; `r=1/2`
passes the weak and crossed plane tests and fails the strong electric
one. Time and negative spatial blocks pass. The crossed-jet evolution
derivatives from the coupled Euler equations conserve both independently
differentiated current components with nonzero bare exchange. One-way
evolution fails momentum; freezing u fails torque for `r=1/2`.
These are point tests; the 3D result above is analytic.

**Next discriminator:** at matched weak nonzero deformation measure
the electric softening and transverse propagation independently.
Unloaded G1 predicts `c_field²=ν/ε` (zero background field) and
`1−c_field²=2δD/(αg+2D)`; the same δ bounds admissible mixed
electric load above. A luminal field at every compression together
with this nonzero softening rejects the entire family. For an intact
evolution test first certify an explicit all-direction domain and
locate the first lost cone under constrained data, stopping there;
do not treat `a>0` as that domain.

**Draft for Binyamin (unsent):** We tried replacing a rotation-value
charge by curl work in a reciprocal action. Equal rate and gradient
normalization leaves light luminal in the separated test but makes a
mixed mode faster than light. Does the transverse propagation speed
itself change in uniformly compressed material, or is the independent
transverse initial datum the wrong premise?
