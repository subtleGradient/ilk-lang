# Independent audit of the optical center (AT22)

## Analytic freeze

Review [AT22](AMT-OPTICAL-CENTER.md) (freeze `bb94d24`, draft blob
`89e2c468` seen before review). Use `S=diag(1,2,−3)` and its proper
rotates. Check the compact constraints and a local extension, derive
both central accelerations independently, then test general quadratic
gradient contractions. Reject the obstruction if an equivariant vector
rate pays the deficit; probe a single axis and an unsigned channel as
controls. Separate release data from reachability and the required
coefficient from an evolution law. Exact bath-frame algebra only;
no physical admission or run.

## Verdict · the signed-vector obstruction holds

At `4153695` the frozen probe requires a **positive** correction
`28 ε² c_s²/α³` to the right side of the q acceleration equation.
The test fixes one combination of gradient coefficients. It does not
force the existence of a new stress or rule out a scalar reservoir.

### Compact data and a lift through the cutoff

Take `a=1` for exact transverse slip. Write `s=|x|²/2`,
`Q=x·Sx/2`, and use a smooth compact plateau `ζ(s)`. Expanding the
curl in AT22 gives

    e/ε = f grad Q + g Q grad s,
    f = ζ + 2s ζ′/3,       g = −2ζ′/3.

Indeed `div(e/ε) = (2f′ + 2s g′ + 5g) Q = 0`, using `ΔQ=0`.
The scalar profiles respect all three half-turns. With small ε the
bounded field gives `0<q=1−|e|²/α³≤1`. Zero b and π on the slice
give `d_t=q_t=e_t=0`, so the first ledger derivative agrees.
For nonconstant a the same construction on d gives a smooth q near
one, but `div e=a′ grad q·d` need not vanish. Solenoidality of d
alone would not pass an exact slip constraint.

There is even a compact **first-rate** control for `a=1`. Subtract
`ε grad(f Q)` from e to get `p=ε(g−f′)Q grad s`. Then `curl p=curl e`.
Set `r=t p`, `b=t curl p` for the kinematic test: this is a single
Clebsch pair with β equal to s on the support and λ equal to
`t ε(g−f′)Q`. Both may be cut off beyond the support. Thus `r·b=0`
and induction holds at release, including the annulus. Inside the
plateau p vanishes and the static fields solve both skew curls with
the static ledger q. This does not extend the full dynamics through
the annulus or prove preparation from rest.

### Two accelerations and the symmetry actually needed

At the origin `grad e=ε S`, giving
`Hess q=−2ε² diag(1,4,9)/α³` exactly. Even for variable a this
jet is unchanged since d vanishes and `a(1)=1`. In the
[separated family](AMT-OPTICAL-WORK.md#3-give-up-the-work-coefficient-instead)
`q_t=Aπ`, `π_t=div(K grad q)−H_q`, `K=q²/A`. Every term in `H_q`
vanishes there by cold equilibrium and zero local entries, including
`grad q=0`. Thus `q_tt=A(1)K(1)Δq=−28ε²/α³`; replacing the cold
product one by `c_s²` multiplies this by `c_s²`.

In contrast, two perpendicular half-turns already suffice: their
fixed lines intersect only at zero. The third is their product.
This works for axial and polar vectors and survives conjugation by
any proper rotation. Even just a single-valued equivariant **rate**
for each separately transforming velocity on the full symmetric
start suffices. Each rate vanishes at the origin; from zero velocities
the squared loads are then `o(t²)`, so a twice differentiable ledger
has `q_tt=0`. Full trajectory uniqueness is stronger than necessary.
Symmetry of the tensor alone cannot ensure this if histories, charts
with physical data, or a boundary pick an axis, or if rotations can
permute channels instead of fixing each label.

For a control retaining only the z half-turn, a local longitudinal
velocity in units of c equal to `t h ẑ`, `h=√14 c_s ε/α^(3/2)`,
is a gradient and pays the exact central deficit. It violates the
x half-turn. With all rotations retained an independent scalar load
`h²t²` pays the same amount; an unsigned speed `|h|t` suffices for
right times. Neither example supplies an exchange law. The
[PP pressure definitions](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L146)
at `02617fb` give the shear factor `α⁻³` for `e=α V/c` but a
background **speed square** does not itself prescribe a signed vector
evolution. No [radius conversion](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L433)
at zero wedge is needed.

### What the coefficient measures

For `M=grad e` the isotropic quadratic scalar is
`u M:M + v tr(M²) + w (tr M)²`: the three index pairings exhaust
rank four even under proper rotations (paired alternating tensors
reduce to deltas). Here the first two contractions both give
`14 ε²` and the third vanishes. Hence **`u+v=2c_s²/α³`** if this
is the only correction at that order. The same ratio holds for
any nonzero symmetric trace-free S by replacing 14 by `S:S`.
Neither the trace nor the antisymmetric coefficient is measured.
Changing the principal part, admitting other gradient inputs or
evolving the ledger residual instead changes the inference. This is
a conditional compatibility check, not [physical admission](../../.tasks/task-shatter-relativity.md).
