# Independent audit of the optical node (AT21)

## Analytic freeze

Review [AT21](AMT-OPTICAL-NODE.md) (freeze `8412a2b`, result
blob `3953309d` seen before this review). Reconstruct the scale and
load accelerations separately. Test an unrestricted smooth rate on
one angular patch at `ρ²=3/2,2,3` using a signed combination that
annihilates both radial modes. Reject the exclusion if a compatible
rate pays all three budgets. Check the leading coefficient separately,
including possible amplitude-dependent rates, and identify which
source readings and extra channels can evade the test. Exact algebra
in the common inertial bath; no simulation or physical admission.

## Verdict · both exclusions hold within the stated comparison

At each fixed angle, at least one of the three probes misses the
required squared rate by **at least `c_s² ε²/35`**. No assumption
about the angular dependence or a global choice of potential is needed.

### Independent reconstruction

On a contractible strip containing the probes, induction and the
spatial lift imply `p=e+grad χ`. Since `r=b=0` initially, the
coefficient of `t²` in `r·b` requires `p·curl e=0`. Here `curl e`
is ε times `−ρ̂+(z/ρ)ẑ` and e is already perpendicular to it. Thus

    (−∂ρ + (z/ρ)∂z)χ = 0,     χ = F(θ,ρz).

The characteristics follow constant `ρz`; shrink the strip around
the node as necessary. At zero z this gives `p=F_θ θ̂/ρ+ρ F₂ ẑ`,
where both derivatives are evaluated at `(θ,0)` and ₂ denotes the
second argument. Periods can change the local F but cannot add a
radial mode. Reversing induction replaces e by −e in the potential
decomposition with the same nodal result.

Independently, put `K=q²/A` in the [AT19 energy](AMT-OPTICAL-WORK.md#3-give-up-the-work-coefficient-instead).
At the node `π=d=b=grad q=0`, so the only surviving term in
`π_t=div(K grad q)−H_q` is `K(1)Δq`. In particular `V′(1)=0`
is needed. The initial field gives `Δq=−2ε²/α³` exactly, and hence
`q_tt=A(1)K(1)Δq`. The speed product is one here; the same argument
works for a common positive constant product `c_s²` across the node.
The initial zero b **on a neighbourhood** gives `d_t=0` by the curl
equation, so `e_t=0` as well. It follows directly from the velocity
load that `−α³ q_tt/2=|p|²` there. No unknown `e_tt` enters.

Write `x=ρ²`, `S=|p|²`, `T=c_s² ε²`. Then

    S(x)=F_θ²/x + F₂² x,
    10 S(3/2) − 18 S(2) + 7 S(3) = 0.

The weights sum to −1. Applied to `S−T` they give T, so the
triangle inequality gives the stated bound. For `χ=0` the residual
is `−T` everywhere on the node, despite a valid local lift
`r=t ερz grad θ` through first order. For zero slip the trivial
rate passes; zero scale speed likewise removes this particular test.

### Coefficients and escapes

For a regular expansion on the fixed patch, apply the potential
argument to `p₁=r₁,t(0)` and unit slip slope. With `D` the coefficient
of `1−q` at order ε², the node has `D=grad D=0`, `ΔD=2/α³`.
The [coefficient equation](AMT-OPTICAL-TRAVEL.md#1-the-reaction-is-fixed-on-a-null-wave)
therefore requires `α³ D_tt/2=c_s²`, whereas the ledger gives
`|p₁|²`. The same bound holds with ε replaced by one. This uses
the quadratic lift identity, not just linearized curl. With exact
spatial identities for each ε, even nonconverging rates cannot give
`o(ε²)` residuals at all three fixed points. Small field errors alone
would not control derivative errors for a changing spatial scale.

An extra load `U=α³(|L_t|²+v₀,t²)` from zero would need
`10 U(3/2)−18 U(2)+7 U(3)=−T` if the scale equation stays fixed.
In particular `U(2)≥T/18`. With `p=e`, a locally constant axial
longitudinal rate of magnitude `c_s |ε|/α^(3/2)` pays the entire
nodal budget algebraically. This supplies neither evolution nor
reciprocal work. Alternatively `|grad e|²=ε²` and `Δ|e|²=2ε²`
there: gradient sources or a constraint reaction can change the
scale test. Smoothness alone does not exclude them.

### Source boundary

At upstream `02617fb`, [PP 149–155](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149)
gives the velocity shear pressure and compliance. Scaling both shear
velocities by `α/c` gives the factor `α⁻³`. [Lean crosstalk](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L562)
assumes compliance and a radius identity; the [bivector conversion](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L433)
requires orthogonal gradients and nonzero squared λ gradient.
AT21 uses the velocity definition directly. The [single Clebsch form](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L379)
implies spatial `r·curl r=0` without either conversion hypothesis.
An independent exact velocity added to r while keeping its curl
but dropping this identity changes the lift; curl alone would allow
`χ=c_s εz` and pay the node.

The instantaneous ledger throughout evolution, the matched induction
convention, the separated canonical response and availability of this
start are comparison hypotheses. The proof tests smooth right
derivatives in the bath, with slice and axis transported jointly.
It establishes neither preparation from rest nor failure of every
source completion. [Relativistic admission](../../.tasks/task-shatter-relativity.md)
remains open.
