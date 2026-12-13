# AT105 audit · Does the load determine a local velocity?

## Analytic freeze

Audit [AT105](AMT-WEDGE-LOAD.md) (blob `4800c80`) against the
[PP split](AMT-CHANNELS.md#L77) and [corrected AT104](AMT-WEDGE-TRANSPORT.md#L88)
(`7835fa0`). Check necessity and sufficiency in both directions,
sign and zero sets, the distinction between sample and jet rank,
orthogonality and each control including the volume normalization.
Require a counterexample or explicit qualification for any overclaim.
Local smooth kinematics only; no physical run, evolution inference
or classification of the intermediate rank.

## Verdict

**Pass for local full sample rank.** The derivative alternative in
[§2](AMT-WEDGE-LOAD.md#L59) is an equivalent *solve when its rows
span*, not an equivalent rank criterion at a chosen event. The
corrected AT104 amplitude works. Neither rank of the transport
system nor positivity of the load substitutes for the primitive test.

### Existence and uniqueness

For positive α, rearranging the budget gives exactly
`m=α[c²(1−q)−v₀²−|L|²]−|V|²`; dropping unknown L gives an upper
bound only. Assume resolved m and fixed oriented F. For each kernel
vector X, `0=i_X F=(Xλ)dβ−(Xβ)dλ` forces both coefficients to
vanish. Hence on a local product box the pair and its primitive
descend to the two-dimensional quotient. Projection there is
injective because the projected area is nonzero. Thus G is positive
definite and distinct quotient covectors give distinct rest velocities.

Three independent rows `(G¹¹,2G¹²,G²²)` on a leaf stay independent
on nearby leaves by taking sections through those points and shrinking
the quotient. The smooth solution Q must fit every other event.
For positive m it must have rank one and be positive semidefinite.
Conversely choose a positive diagonal `Qᵢᵢ` locally and take column
i divided by `√Qᵢᵢ` as A. Every other smooth factor differs by a
locally constant sign. Check

    ∂₁ A₂ − ∂₂ A₁ = f,        F=f dy¹∧dy²

on the box, reversing the factor if necessary. At most one sign
passes since f never vanishes. A passing nonzero A has a smooth
kernel line; a transverse coordinate β constant along that line
gives `A=λ dβ`, and differentiation gives the required independent
pair. This establishes local existence and velocity uniqueness,
not uniqueness of labels or a global choice of chart.

At zero load, A vanishes on the entire local leaf. For a regular
pair `m=λ² G(dβ,dβ)` has a quadratic transverse zero on the quotient
curve `λ=0`. For example `x dy` extends through x=0 although a
positive square root alone gives `|x| dy`. The nonzero proof does
not certify extension. Orthogonality would annihilate every row
against the same nonzero `sym(dλ⊗dβ)` (off-diagonal in pair
coordinates), impossible at full span. This excludes the radius
rewrite as a patch identity, not accidental equality at an event.

### Corrected controls and rank qualification

With `b=B∂z`, `dz/ds=B`, so `J=B`. For `B=Γ` the normalized
transport equation is `vᵗ−zvˣ−z²vʸ=1`. Its unique constant-in-s
solution `(1,0,0)` is divergence free; `V=∂t/Γ` modulo b gives
`i_b i_V ε=dx∧dy`. For a symmetric test matrix H,

    (1−z²−z⁴) G:H = tr H − H₂₂ z² + 2 H₁₂ z³ − H₁₁ z⁴.

Vanishing on an interval forces H=0. On `x>0`, `x² G²²` therefore
selects `±x dy` before differentiation and only `x dy` afterwards.
For `G²²` both `±dy` fail. Scaling F by a positive constant k
requires scaling b and A by k and m by k² at fixed u.

At zero z the first derivative of G vanishes; orders 0, 2 and 3
span. Even all orders at a specified point may miss sample rank:
replace z in the velocity profile by `h(z)=sign(z) exp(−1/z²)`
extended by zero, and use `B=Γ(h)`. The same polynomial argument
in h fixes both the transport solution and full metric span on
every interval about zero, yet G has constant Taylor series there.
AT104's finite row test also loses rank there; uniqueness follows
from transport on the interval. Derivative rows are valid because
Q is leaf-constant, provided **together with G** they span and all
measurements are checked.

Finally the static control has G=I (span one). Writing a for the
nonzero offset to avoid confusion with light speed,
`x d(y±a log x)=x dy±a dx` has derivative `dx∧dy` and squared
speed `x²+a²` for either sign. This demonstrates ambiguity with
supplied F only, not a general consequence of deficient rank.
