# AT27 review: can the measured slip rate carry the physical curl?

## Independent freeze · 2026-12-13

Review [AT27](AMT-OPTICAL-TANGENCY.md) as read at Git blob
`97f70a3263b4043019cbe5615bbdd925ac9d7e32` (result visible before
review). Use the [AT24 equations and primary parities](AMT-OPTICAL-COMMON.md#1-hamiltonian-and-discrete-symmetries)
and [AT26 local velocity data](AMT-OPTICAL-LIFT.md#1-exact-spatial-family).
Analytic only, in the specified inertial bath.

Reconstruct the axial compatibility condition by rotating the **unit
slip** in the plane. Check the finite spatial jets, physical shift,
sign and normalization against the asserted difference
`−m μ h_yy/(R C)`. Reject the argument if any free component can
cancel it or if the measured rate has the same difference. Check
robustness to lower derivatives of the energy and local changes of
profile. Require a smooth first-rate lift on the unmodulated patch,
including the divergence constraint and the physical wedge. Separate
first-order compatibility from persistence and physical admission.

## Verdict · confirmed for the stated class

The perturbed start itself fails. Its physical axial wedge rate is
zero at the event, but the velocity constraints require
`−m μ h_yy/(R C)`. The cylinder passes. This is a local obstruction
to admitting the whole family, independent of a dispersion test.

### Reconstruct the rate without choosing an inverse curl

Let `Jv=ẑ×v`, `n=d/U`, `s=Jn=r/m` initially. Write `D=d_t`.
On the slice `P=grad Q=0`, combined symmetry sets both `H_P` and
`H_a` to zero **as fields**. Thus `Q_t=0`, `P_t=−H_Q`.
The norm ledger fixes the length rate of r to zero. Differentiating
`d·r=0` fixes its remaining planar rate. Equivalently, for the
planar projection (subscript ∥),

    (r_t)∥ = m J (n_t)∥,      (n_t)∥ = s (s·D)/U,
    (b_t)_z = m div∥(s (s·D)/U).

Indeed `Js=−n` and `curl_z Jv=div∥ v` for planar v. These are
first-rate identities on the initial patch; they do not assume
planarity at later times. Even a z-dependent free axial rate
cannot enter. No derivative across a family of possible lifts
was taken.

### Finite jet and constitutive check

Replace μ by a smooth profile via `λ=f(ρ) θ²/(2m)` with `f(R)=0`,
`f′(R)=μ`. The divergence equation is noncharacteristic at R
locally (`cos λ>0`). With constant boundary value `U(R,θ)=C/R`,
on the entire zero-angle ray it gives

    ρ U=C,       ρ U_θ=(C/m) ∫[R,ρ] f(u)/u du.

Taking the angular derivative of the exact curl gives `Z_θ=−f/ρ`
there, with `Z=m/ρ`. Hence at R the angular derivatives of U and
Z vanish, while `U_ρθ=0`, `Z_ρθ=−μ/R`. All radial derivatives on
the ray coincide with the cylinder's. This uses finite f, not a
variation in f. Shrink the patch to keep U, Z and q positive.

At perpendicular d and B, reflection symmetry removes any term
linear in `d·B` from the energy. Thus on the patch `H_d=h_x n`,
`H_B=h_y ẑ`, with `x=U,y=Z` at fixed Q. The **physical** induction
rate is

    b_t = curl((h_x + 2 U H_Q/α³) n).

The plus sign comes from differentiating `−curl(P g)`; only the
term proportional to `P g_t` drops directly. At the event the
coefficient has zero angular derivative and `n_θ̂=−sin λ` vanishes
along the ray. This curl is zero for every f.

In contrast `D=J grad∥ h_y`. On the ray `s=θ̂`, `div∥ s=0`
since `λ_ρ=0` there, and `∂θ(s·D)=∂θ D_θ̂` since `λ_θ=0`
(both components are measured in the rotating basis). The
unit-slip identity therefore requires at the event

    (b_t)_z = m/(R U) ∂θ∂ρ h_y
            = m/C (h_yx U_ρθ + h_yy Z_ρθ)
            = −m μ h_yy/(R C).

Products containing first angular derivatives vanish separately.
Neither mixed susceptibility nor the scale force can tune this
coefficient away. Either sign of nonzero `h_yy` suffices; zero
leaves this test silent. Higher radial derivatives of f are free.
For smooth energies the nonzero residual is also open under small
smooth changes of admissible planar data (C³ in r and d suffices,
with Q fixed and P zero). This does not show that any particular
restricted evolution reaches such data.

### Control and boundary of the result

For `f≡0` put `A(ρ)=∂ρ h_y(C/ρ,m/ρ)`. Then `D=A θ̂` has zero
divergence and the physical and canonical curl rates both vanish.
Take `λ_t=−A/U`, `U_t=0`, so `r_t=−m A ρ̂/U` is curl-free.
In fact `λ=t λ_t(ρ)`, `U(t,ρ)=C/(ρ cos λ)` gives an exact local
divergence-free spatial path realizing these derivatives. The angle
ansatz preserves the norm and perpendicularities, `q_t=0`, and
`P_t g` is radial with zero curl. Thus the canonical shift is
compatible too. The path witnesses tangency only.

The contradiction needs maintained slip–rotation orthogonality
and the norm rate on a neighborhood. It does not presume that
orthogonal Clebsch gradients permit the perturbed start, or that
the primary parities cover a law with nonzero `div H_a` on this
slice. No conclusion about signal speeds or [physical admission](../../.tasks/task-shatter-relativity.md)
follows.
