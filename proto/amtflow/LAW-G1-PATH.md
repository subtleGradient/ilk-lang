# G1 · can relaxation alone drive a cone exit?

**Yes, even with no velocity, spatial gradients of stress or imposed
electric work.** Relaxation lowers the dielectric coefficient. At
fixed displacement the field grows by a factor greater than 26 in
the formal relaxed limit. All three initial states pass C2. Their
outcomes differ for **both** masses:

| Field scale `E_*` | C2 along the path | Physical frozen modes |
|---|---|---|
| `1/1000` | Pass for all proper times | Causal and strongly hyperbolic |
| `7/1000` | Fails at finite time | Still causal and strongly hyperbolic for all time by a sharper bound |
| `1/20` | Fails strictly before the causal exit | A mixed mode becomes superluminal at finite time, still strongly hyperbolic |

Thus neither C2 nor the full causal domain is forward invariant for
all initially certified data. This is a **causality** failure, not
evidence of imaginary speeds, runaway homogeneous growth or loss of
smoothness. These are prepared anisotropic states with an independent
electric flux, not a way to create that flux from ordinary rest.

## Freeze P1 · 2026-12-12

Constructed homogeneous control only. Use [G1](LAW-GRADIENT.md) and
[C2](LAW-G1-CONE.md) with both masses, `α=1/137`, `r=1/2`,
`s=1+α/2`, fixed isotropic label gradient, zero velocity and B,
`χ_i=0`, inverse memory `diag(x⁻²,x,x)`, `x_i=5/4`. Prescribe
constant electric displacement along y, parameterized by the field
it would give at `x=1`: `1/1000`, `7/1000`, `1/20`.

Derive the proper-time path and verify the constraints, currents,
thermal and field work, including wrong fixed-E and uncoupled-heat
controls. Require strict all-time bounds, not time samples, for a
containment claim. Test C2 at entry, at `x=1001/1000` and in the
relaxed limit. Separate lost sufficient margins from genuine cone
failure using the pure electric spatial form and an independently
Gauss-reduced mixed light minor along x with positive time kinetic
form. No numerical continuation through a failed gate: compare
analytic states as necessary conditions on any proposed continuation.
No claim of reachability, localization or a campaign.

## Exact solution of the homogeneous equations

Use the [G1 current and rates](LAW-GRADIENT.md#currents-torque-and-initial-constraints)
in their normalized units. On an infinite uniform patch understood
as a homogeneous solution, take `ψ^A=s^(1/3) x^A_space` so `u=(1,0,0,0)`
and `C=I`. No time-dependent boundary tractions are posited. Work per
proper volume; finite total energy in infinite space is not claimed.
Use x below for the memory parameter, not a spatial coordinate:

    γ=diag(x²,1/x,1/x),       Y=B_el=γ⁻¹,
    T=tr Y=x⁻²+2x,            T−3=(x−1)²(2x+1)/x²,
    D=[(s−1)²+αs²(T−3)]/2,    ε=α/2+2D/α.

All three diagonal equations `τ γ̇=I−Tγ/3` give the same autonomous
rate. It preserves positivity and unit determinant:

    τ ẋ=(1−x³)/(3x),       t/τ=G(x_i)−G(x),
    G(x)=log(x−1)−½ log(x²+x+1)+√3 arctan((2x+1)/√3).

Indeed `G′=3x/(x³−1)`. Starting at `x_i=5/4`, x decreases strictly
through every `1<x<x_i` at finite proper time, tending to one only
as `t→∞`. In particular the witness `x_w=1001/1000` is at a known
finite time without a time integration. With dot denoting proper time,

    −Ḋ = αs² tr[(dev Y)²]/(2τ) = αs²(x−x⁻²)²/(3τ).

The spatially uniform two-form has only `F_0y=E(t)`. It is closed,
has zero magnetic divergence and satisfies electric Gauss. Ampère
requires `∂t(εE)=0`. Set the initial displacement to
`J=ε(1) E_*`, where `ε(1)` means evaluated at **x** equal to one.
This is an initial datum, not a time-varying source. Then

    E=J/ε,     Ė=−2E Ḋ/(αε),      q=E²/α,     a=1−q,
    W_field=J²/(2ε),               Ẇ_field=−q Ḋ,
    s χ̇=−a Ḋ,                    sχ=(D_i−D)(1−E_i E/α).

The last equality follows by integrating the field and material
energy together. `E_*/E_i=ε_i/ε(1)=1+s²(7/50)/(3α/4)` is between
26 and 27. Though E increases, `q≤137/400<1` even for the strong
formal path; both field energy and heat increase at the expense of
D. Neither holding E fixed (`∂t(εE)=2E Ḋ/α≠0`) nor putting the
entire release into heat (excess power `−q Ḋ`) solves these equations.

**All balances.** The label current is constant. The only changing
terms of `T⁰⁰` sum to `D+sχ+W_field=D_i+W_field,i`. In particular
the increase in the bare Maxwell energy `αE²/4` is paid by the
remainder of the same current. Since `B=0`, `T⁰ⁱ=Tⁱ⁰=0`; the
spatial stress changes but is homogeneous, hence every momentum
equation holds. Symmetry gives local angular momentum conservation.
The heat rate is nonnegative. These identities permit the fixed
labels without any hidden holding force. They do not provide a free
boundary for a finite body.

## All-time bounds, including the misleading C2 exit

Use [C2's notation and proof](LAW-G1-CONE.md#three-sufficient-signs).
For a segment with `E≤E_max`, let `R=E_max²`, `a₀=1−R/α`.
Use `T_i=157/50`, `D_i` and `L_i²,Klo_i` evaluated at `T_i`.
On `3≤T≤T_i`, D and `L²` are increasing functions of T; `Klo`
decreases because `T/H` increases and the shape bracket remains
positive. With `m≥1/2,χ≥0` put

    M₀=s/2+s²(1−2α),      gap₀=s/2−56αs²T_i/9.

These are positive lower bounds on `Mlo` and `Mlo−Khi`. Since
`ε≥2D/α`, `ν≥D/α` for `r=δ=1/2`, the following lower bounds hold
simultaneously for every propagation direction, dropping positive
`q W` terms:

    Alo ≥ min(α/4, a₀ M₀−D_i R/α),
    a Klo−Y_loss ≥ a₀ Klo_i−L_i² R/α,
    N ≥ a₀ gap₀−(3D_i+L_i²)R/(2α)−16(L_i²+D_i/4)R/α.

Here `Y_loss` denotes C2's magnetic mixing estimate, not the shape.
Its sign test controls the determinant used for `Slo`. **For a pure
electric background only**, the transverse spatial cross entry
vanishes: at zero temporal frequency `e_f=bn`, and the term with
`B·b_f` is zero. Eliminating longitudinal b adds positive stiffness.
Hence the exact same proof allows `Y_loss=0` here, without deleting
Gauss work or changing the physics. This sharper test is distinct
from the original C2 predicate.

| `E_max` | Time lower | Spatial determinant sign factor > | Light lower > |
|---|---:|---:|---:|
| `1/1000`, original C2 | `1/548` | .00180 | .353 |
| `7/1000`, pure electric | `1/548` | .00208 | .118 |
| `1/20`, pure electric | `1/548` | .00137 | inconclusive |

These are outward bounds from [exact expressions](shatter/g1_path.py).
The positive time and spatial signs suffice for a uniformly bounded
companion symmetrizer on the compact parameter interval including the
limit, even when the light test fails. Transport separation follows
from the invertible spatial block and compactness. The middle path
fails **original** C2's spatial sign at `x_w` and in the limit, but
passes the sharpened all-direction test throughout. Thus a negative
certificate margin alone does not diagnose a physical instability.

## Strong path · order of failure

The strong path starts with `E_i<7/1000` and exceeds `7/1000` by
`x_w`. At the unique crossing `E_c=7/1000`, the required increment
and original C2 loss obey

    D_c=α[J/E_c−α/2]/2,      ν_c=α/2+D_c/α,
    Y_loss ≥ 2s² D_c E_c²/(α² ν_c) > αs²/3 ≥ a Klo.

The middle all-direction bound applies up to and including this
crossing because it only needs `E≤E_c`, not a specific J. Original
C2 therefore fails **strictly before** the first causal loss. The
crossing does not itself mark the physical threshold.

For the actual failure take propagation along the first axis, electric
polarization along y and longitudinal label displacement. The background
is diagonal, `n·E=0`, and the chosen material polarization gives no
longitudinal electric source. With `j=x⁻²`, evaluate the rank-one
forms at unit light speed:

    M=s(m+χ)+s²[1−3α+4αT/3−αj],
    K=s²[1−3α+20αT/9−7αj/3],
    d=s(s−1)+αs²(4T/3−3−j),         q=E²/α,
    P₁₁=(1−q)(M−K)+q[(m+1+χ)s+D],
    P₁₂=E(2d−D)/α,                  P₂₂=D/α.

At `x_w` the [exact checks](shatter/g1_path_check.py) find both
diagonals positive but `P₁₁ P₂₂−P₁₂²<0` for the strong path and
both masses. Independent differentiation of the full metric and
two-form and Gauss elimination recover each entry. A negative
direction in the full light pencil, with positive leading matrix,
forces a real characteristic faster than light. The homogeneous
solution itself remains regular. This comparison proves a finite-time
obstruction to **any causal continuation following this law**. It
does not prescribe stepping past a failed certificate or locate the
earliest failing angle. Applying an operational C2 gate still means
stopping at its first unresolved sign.

## Replay · freeze `d1678c6`

```sh
tools/ilk-remote --lane amt-gradient --no-merge cake -- nice -n 15 python3 -B -O proto/amtflow/shatter/g1_path_check.py -v
```

2026-12-12, cake, rational arithmetic. Initial **3/3** groups passed.
Added the strict-order control and independent closed minor comparison;
final **4/4 OK**. Includes every metric rate, heat and field work,
wrong fixed-E and heat-only balances, endpoint C2 signs, uniform
bounds and finite mixed witness. No time stepping or launch evidence.

**Next discriminator:** determine whether any proposed operating
domain controls the *conserved displacement* relative to the minimum
attainable ε, not just the initial electric amplitude. In nonuniform
data displacement can itself change by curl flux; this homogeneous
estimate is not a pointwise conservation law there.

**Draft for Binyamin (unsent):** In our gradient-coupled variant,
uniform shear relaxation at fixed electric displacement raises the
field. Some initially causal data develop a superluminal mixed mode
even with no imposed drive. Is the conserved transverse quantity
during relaxation a displacement flux, or is a different constraint
intended?
