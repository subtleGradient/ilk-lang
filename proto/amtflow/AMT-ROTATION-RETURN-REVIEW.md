# Does the longitudinal work term evade the return obstruction?

## Independent analytic freeze · AT88

Audit [AT88](AMT-ROTATION-RETURN.md), blob
`020e16e59890adb646a2cea352baa9f37da56286`, on its stated smooth
whole-space domain. Require cancellation in **all four** relative
current entries, elimination of acceleration without a temporal
derivative bound, agreement between metric and axis variations,
and a translation argument valid even for a purely longitudinal
flux. Fail if any step needs separate finite entropy excess, label
recurrence, fixed-detector periodicity for nonzero displacement or
division by zero load. Analytic comparison only, under the
[relativistic admission rules](../../.tasks/task-shatter-relativity.md).

**Pass.** Nonzero displacement relative to the bath excludes the
entire returning field. Zero displacement gives stationary energy,
not vanishing longitudinal motion by this argument.

## Relative current and kinematics

Use signature `−+++`, `c=1`, and [AT36](AMT-ENTROPY-CURRENT.md).
Write `u=(Γ,V)` and `A=log B`. At the reference state `δΓ=0`,
`tr A=0` and the anisotropic stress is spatial. Thus the mechanical
time column varies by `((m+1)δn,(m+1)δV)`, precisely `(m+1)δ(nu)`.
The [AT65](AMT-ROTATION-RECOIL.md) metric variation at fixed labels
is algebraic in the tetrad fields: every variation of a projection
is linear in the projected tensor, and the `δg` of the auxiliary
scalar drops out by stationarity. Bounded boosts and `g>2/3` give
a uniform quadratic bound even for the axis contribution. Consequently

    J^μ = T^{μ0} − T_ref^{μ0} − (m+1)(n u^μ − U^μ)
    |J| ≤ C (|u−U|² + |n−1|² + |A|² + |(r,d,b,p)|²).

For `v=L/T`, test its divergence with `χ((x−vt)/R)` on one cycle.
The end caps agree by change of variables; the error involves
`J_space−v J⁰`, bounded in integral by `C T sup_t ‖J‖₁/R` after
differentiating the cutoff. Nonnegative `(m+1)Q/Θ` therefore
vanishes on every compact subset. Positive shear modulus and finite
positive relaxation time give `B=I`; maintaining it gives zero shear.

For `z=u−U`, take the divergence of
`2z^μ θ−∂ν(z^μ z^ν)`, `θ=div u`. Commuting derivatives leaves
`θ²−tr[(∂u)²]`. In the instantaneous rest basis the time row of
`∂u` vanishes, so the acceleration column contributes nothing and
the result is `2θ²/3+|Ω|²` for projected skew gradient Ω. Testing
with a squared spacetime cutoff, integrate the double derivative
twice and absorb the term linear in θ as in
[AT40](AMT-ENTROPY-DECAY.md#3-eliminate-rotation-and-expansion-without-a-period).
The bound is `C R⁻² ∫_{2 box}|z|²=O(R⁻¹)` using the extended
return in both time directions. Thus `∂νu^μ=−(Du^μ)u_ν`.
Along a fixed-time straight line of unit direction e normal to V
at its starting point, `h=e·V` solves `h′=−(e·DV)h`, with `DV`
the material derivative. Local smoothness suffices on each segment.
Hence h stays zero and u stays constant along the line. A nonzero
deviation would persist on infinitely many disjoint equal balls by
the spatial Lipschitz bound. This contradicts L². Now `u=U` and
entropy balance gives `n_t=0`.

## Two sign checks at exact rest

Hold the inertial one-form and two-form fixed. An infinitesimal
axis boost h changes the tetrad entries by

    δE=−h×b,    δb=h×E,    δw=h·r,    δr=w h.

Thus the coefficient of h in the normalized action is
`P=(1/g−g)(E×b+w r)`. For a virtual displacement ξ of stationary
labels X, `δX=−ξ·∇X` gives `δu_space=ξ_t` by differentiating
`u·∂X=0`. The field contribution to virtual work is `N P·ξ_t`.
Transporting the frozen material data with the labels gives
`δn=−div(nξ)` and the first shape variation of energy vanishes
at identity. Integrating `−(m+n)δn + N P·ξ_t` by parts therefore
gives **`grad(n²/2)+N P_t=0`**. This uses the spatial balance,
not independent stationarity of the field momentum. Since P is
uniformly bounded by the load bound, its constant-in-time slope
at each point is zero. Positivity and localization give `n=1`.

Independently perturb the background metric by `δη_0i=h_i` at
fixed labels. Now u stays fixed and the orthonormal spatial legs
change by `h_i U`. Only `δb=h×E` and `δr=w h` remain. Hence the
normalized metric energy flux is `F=−g(E×b+w r)`, with no factor
of two since both symmetric metric entries vary. This also follows
from [AT64 work balance](AMT-ROTATION-MASS.md#1-assumed-identification-and-canonical-signs):
`H_t=div(E×g b)−div(g² p r)` since `w=−gp`. In particular

    C = d×b − p r,    P=(1−g²) C,    F=−g² C.

With b zero the signs are opposite for nonzero `p r`; dropping
the scalar work would incorrectly predict zero flux. Cancellation
between the two parts of C is allowed.

## What the displacement buys

For `L≠0`, `P_t=0` and the return imply spatial L-periodicity.
Integrating `|P|≤|X_f|²/2`, `X_f=(r,d,b,p)`, over strips normal
to L forces P zero. Then C vanishes wherever `g<1`; at `g=1`
the load itself vanishes. Hence F is zero everywhere and H is
stationary. The same strip argument applies to
`H=(1+g)|X_f|²/4`, forcing zero field. No spectral input enters.

For `L=0` the strip argument fails. Instead `|F|≤H` and on
`P≠0` the same ratio `F=−(1/(4aH)−1)P` supplies exactly the
[AT86 transport hypotheses](AMT-ROTATION-CLOCK.md); elsewhere
F vanishes. This establishes stationary H and g. The further
[AT87 exclusion](AMT-ROTATION-SPECTRUM.md) invoked by AT88 uses
`p=0` and its one-slice derivative bound. Neither follows from
the flux identity. All displacements here are projections of the
return four-vector into the bath rest space; boosting both together
cannot turn a drifting return into a bath-stationary one.
