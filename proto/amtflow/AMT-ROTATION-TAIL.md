# Can the slowest exponential tail carry mixed polarization?

## Freeze AT93

For [AT89](AMT-ROTATION-LONGITUDINAL.md) with largest frequency
strictly below one, test a nonzero smooth Yukawa far amplitude
against the top energy and axis constraints. Derive the angular
transport through second subleading order and test global
regularity on the sphere, including zeros and phase winding.
Separate the assumed expansion from its automatic existence and
keep gap-threshold tails separate. Analytic comparison only.

## Result · there is no nonzero analytic Yukawa amplitude

Use the [AT89](AMT-ROTATION-LONGITUDINAL.md) rest-frame
comparison, `0<ω<1` the highest frequency, `κ=√(1−ω²)`,
`R=|x|`, `n=x/R`, `u=exp(−κR)/R`. Assume the top coefficients
have expansions

    Z=u(A+B/R+C/R²+O(R⁻³)),   W=u(F+G/R+J/R²+O(R⁻³))

with smooth angular coefficients, differentiable remainders
(radial derivatives of the parenthesized error gain one power
each through order two), and real analytic A. Assume g−1 and
its first two spatial derivatives decay exponentially and
`∂R g≠0` eventually locally on directions with A nonzero.
Under these assumptions A must vanish. Analyticity matters
in the treatment of angular zeros below. These hypotheses
are not part of the original spectral test.

### 1. The scalar has no leading amplitude

Use complex bilinear products. Write `aₙ=n·A`. At leading
order `iω W=g div(g Z)` gives `F=iκ aₙ/ω`. The electric
and magnetic amplitudes are `e₀=iω A+κ F n`, `b₀=−κ n×A`.
Thus `n·e₀=i aₙ/ω` and the top axis equation becomes

    0=−κ n(e₀·A)+(2iκ/ω) aₙ A.

If `aₙ≠0`, A is radial, so b₀ vanishes and `F A=0`,
impossible. Hence F vanishes, and A is tangent with `A·A=0`.
The factor two uses the plus sign of the temporal potential
in the axis response. No real-polarization assumption was made.

The [wave rows](AMT-ROTATION-LONGITUDINAL.md#1-keep-the-temporal-component-in-the-wave-operator)
reduce through all algebraic orders displayed to the componentwise
modified Helmholtz equation: the corrections have another
exponential factor. Acting on `u R⁻ʲ D(n)` with `Δ−κ²`
gives u times

    2κj R^(−j−1) D + R^(−j−2) [Δ_S+j(j+1)]D,

where Δ_S acts on Cartesian components. Consequently G and
J vanish, `B=−Δ_S A/(2κ)`, `C=−(Δ_S+2)B/(4κ)`.

### 2. Why the spatial polarization stays null to second order

On the open set `W≠0`, `Z·Z=Z·∇W/(iω)` by AT89. On the
interior of `W=0` the selected mode alone satisfies both
weighted divergence equations and `Z×curl Z=0`. At every
regular point of g there the [AT84 local argument](AMT-ROTATION-HARMONIC.md#2-ellipticity-of-polarization-is-not-an-escape-on-a-regular-level)
gives `Z·Z=0`. Continuity covers the boundary. Thus in each
nonzero angular patch at large R, `Z·Z=O(u² R⁻³)`. Merely
setting W to zero in the leading energy identity would not
give this: a complex curl eigenfield can cancel that identity.

Let `D=div_S A`. The ambient spherical Laplacian of a tangent
field A has normal component `−2D` and tangent component
`Δ_cov A−A`, by differentiating the unit normal n. On a
nonzero patch A lies in one complex null tangent line, an
eigenspace of `n×` preserved by the surface connection. Thus
the tangent part of B lies in the same line and `n·B=D/κ`.
The tangent part of `Δ_S(n D)` is `2∇_S D`. It follows that

    B·B=D²/κ²,      2A·C=−A·∇_S D/κ².

The order `R⁻²` constraint is therefore `A·∇_S D=D²`.

### 3. Angular zeros cannot supply the missing curvature

If A is not identically zero, real analyticity extends the
choice of helicity on one patch to the entire connected sphere
by the identity theorem. Choose the orientation so in conformal
coordinates z we have `A=f ∂bar`, with `∂bar=∂/∂z̄`. Write ρ
for the positive area density in a stereographic chart. Then

    L=ρ f,    D=ρ⁻¹ ∂bar L,    f ∂bar D=D².

In particular `∂bar(D/L)=0` off the zeros. Although L can
vanish, this quotient h extends holomorphically locally at
every point. To see this, complexify the real analytic germs
in independent variables z and w replacing z̄, centered at
the point. The quotient has zero w derivative as a meromorphic
identity. Restriction at a nearby fixed w where L is not
identically zero thus represents it by a meromorphic function
of z alone (use connected punctured w discs at generic z).
It cannot have a pole: `∂w L=ρ h L`, and removing the maximal
common power of z from L leaves a germ not identically zero
on `z=0`. Its w derivative is regular there, whereas the right
side would have a pole since ρ is a unit. This also treats
nonisolated candidate zeros without assuming their index.

Now `∂bar L=ρ h L` implies locally that L is a nonvanishing
smooth factor times a holomorphic function: integrate the
analytic germ ρh in w and exponentiate its negative as an
integrating factor. Hence all zeros are isolated with positive
winding. But `L dz` is a global section of the canonical
line bundle (up to a constant it is the metric dual of A).
Its total zero index is −2: in the second chart `ζ=1/z`
its coefficient is `−ζ⁻² L(1/ζ)`, so the windings on the
two positively oriented chart boundaries sum to −2. Choose
the separating circle away from the finitely many zeros.
This contradicts nonnegative total winding, even with no zeros.

Thus a mixed top mode cannot have the stated nonzero analytic
tail. For merely smooth angular data the transport identity
still holds but the germ argument is not justified. The next
question is whether a nonzero subgap mode must have such a
tail. This calculation uses the bath rest slice and proper
frequency together; it says nothing about a gap-edge power
law or a nonperiodic transient. Analytic deduction after `4242288`.
