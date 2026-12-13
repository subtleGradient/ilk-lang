# Can handed derivative work change the cone obstruction?

## Freeze AT171

After [AT170](AMT-REACTION-PRODUCTION.md) include the
reflection-odd quadratic work permitted by proper rotations
in the outgoing transverse block. Test a spatially rotating
launch, the marginal positivity case, scalar production,
and the actual principal speed after twisting. Distinguish
a test polarization from a physical change of observer.
Analytic only.

## Result · handed first-derivative work cannot reverse the sign

The nonchiral quadratic restriction in [AT168](AMT-REACTION-BIDIRECTIONAL.md)
can be dropped for work through first spatial derivatives
of the outgoing field. The same is true with all the
scalar production of [AT170](AMT-REACTION-PRODUCTION.md).
The needed test is a compact envelope whose polarization
turns at the pitch minimizing its quadratic cost.

### 1. Select an actual launch, not a rotating observer

Use the AT170 hypotheses except that the integrated
quadratic outgoing work is now

    ½ ∫ (μ |u|²+2χ u_x·J u+ν |u_x|²) dx,      ν>0,

with `J h=n×h` on the transverse plane. This exhausts
proper-rotation-invariant quadratic forms in u and its
first derivative up to a boundary term: the two diagonal
blocks are scalar and the cross matrix is a combination
of I and J. The I term integrates to zero. A quadratic
cross with incoming data is still excluded by conservation
under independent translations.

Complete the square and put `κ=−χ/ν`, `μ_* = μ−χ²/ν`.
Take `h(x)=exp(κ x J) h₀` with unit transverse h₀.
Then

    u=s h,      u_x=p h+κ s J h,       p=s_x,
    E₂,out=½ ∫ (μ_* s²+ν p²) dx,
    δE₂,out/δu=(μ_* s−ν s_xx) h.

The last line is the **full vector variation**, since
the derivative square is `ν|u_x−κ J u|²` and
`(∂x−κJ)(s h)=p h`. Nonnegative integrated work on
compact data requires `μ_*≥0` by broadening s at fixed
κ. No division by `μ_*` is needed.

The bath is inertial throughout. Only the polarization
of the actual initial field rotates with x. The fixed
pitch is allowed because any fixed envelope and pitch
are tested at arbitrarily small signed amplitude. This
is not a local rotation symmetry of the evolution.

### 2. Run the co-moving test on the envelope

Use outgoing `δ s h(x)`, incoming zero, and scalar data
`δ² Z`. Evaluate every coefficient at the **actual**
outgoing gradient `δ(p h+κ s J h)`. By equivariance
under constant rotations the scalar quadratic source
on this jet is again `f=b s²+d s p+c p²` with constant
columns depending on κ. The h component of the reverse
coupling is `s(lᵀ Z+mᵀ Z_x)` because the principal test
on scalar jets eliminates outgoing gradient coupling.
When differentiating in p the added `κ s J h` is fixed.
The resonant row argument of [AT170 §1](AMT-REACTION-PRODUCTION.md#1-coefficients-and-two-launch-identities)
still applies. The plateau test now gives

    M b=−μ_* l,          M c=−ν l.

In particular at marginal positivity b vanishes, while
the second identity still removes resonant l and hence
resonant production. As in AT170 set `G=I−Λ` and use
`Z_x=−G⁻¹ f` on the wave for the strictly slower blocks
with a compact return off the wave.

Subtract right translation of **the whole profile**,
including the spatial rotation of h. This cancels the
linear outgoing rate exactly. No polarization derivatives
are neglected in the work variation by §1. The remaining
cubic h component takes the form `P(s,p)+s lᵀ Z`
as in [AT170 §2](AMT-REACTION-PRODUCTION.md#2-a-preparation-with-a-return-outside-the-wave).
Write A and C for the coefficients of `s²p` and `p³`
in P. The cone bound changes in a favorable direction:

    ∂p P ≥ [(1+κ²)s²+p²]/a.

Indeed `r_t=−δ(p h+κ s J h)+O(δ³)` at release, and
the principal test direction remains `(h,0,−δG⁻¹ f_p)`.
The scalar rows and their taper work are unchanged.
Applying [AT170 §3](AMT-REACTION-PRODUCTION.md#3-the-exterior-term-and-its-sign)
to the **envelope** dilation at fixed κ yields

    μ_* C + ν A + ν² lᵀ G⁻¹ M⁻¹ l = 0.

The middle term is strictly positive even at `μ_*=0`;
the others are nonnegative. With no scalar blocks simply
omit the last term and the scalar tests. Thus a handed
first-derivative energy cannot rescue this class.

Higher-derivative quadratic outgoing work, restrictions
on rotating preparations, or longitudinal modes with
independent clocks are outside the argument. The result
is a launch coefficient incompatibility, not an evolution
of a rotating material frame. Analytic deduction after
`9c61155`.
