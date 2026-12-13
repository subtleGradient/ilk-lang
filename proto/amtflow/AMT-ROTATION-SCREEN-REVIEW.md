# AT99 review · static screening and the missing labels

## Analytic freeze

Review the [AT99 draft](AMT-ROTATION-SCREEN.md) seen before this
freeze against [AT98](AMT-ROTATION-DEPOSIT.md) at `4c6c6ef`.
Exact identities in the inertial bath frame, on all of space;
OURS, no campaign or [physical admission](../../.tasks/task-shatter-relativity.md).

1. Recover both static constraints and force from the parent law.
   Reject an unbalanced component or a sign inconsistent with the
   integrated scalar equation tested on the potential.
2. Check the weak radial branch including hollow deposits, the center,
   positivity, natural metric and exterior Jacobian. Zero coupling
   must remove the induced field.
3. Independently recover the integrated pressure sign without radial
   symmetry. Check factors and boundary terms against label volume
   and moving currents. Reject an inference from local convergence
   to global capture, or from static compatibility to formation.

## Verdict · pass in the stated rest class

Reviewed blob `4451ac2` after freeze `d9274a0`. The field and
pressure signs agree. The obstruction concerns convergence of
integrated currents; it does not rule out a local static remnant.

### Constraints and reaction

With `u=(1,0,0,0)` and stationary n, positive finite effective
temperature gives `Q=0`. At positive density the [AT36 rate](AMT-ENTROPY-CURRENT.md)
then sets `dev B=0`; positivity and unit determinant give `B=I`.
The spatial variation of the [AT65 action](AMT-ROTATION-RECOIL.md)
against `χ²r` gives

    ∫χ² g (|curl r|²+|r|²) = −2∫χ g curl r · (∇χ × r).

For a cutoff at radius R the right side is `O(‖b‖₂ ‖r‖₂/R)`.
Thus `r=b=0`. The axis derivative vanishes, as does energy flux;
the remaining current is purely temporal and stationary. Closure
holds with `E=−∇w`. Gauss gives `div(∇w/g)−w/g=k h`, hence

    k ∫h w = −∫(|∇w|²+w²)/g.

The same cutoff argument applies since g is bounded away from
zero. This excludes a source-free static field. For the reaction,
use [AT98's Euler residual](AMT-ROTATION-DEPOSIT.md#2-why-the-new-current-does-not-widen-the-front):
`J⁰=−N k h`, `div J=0`, `(dR)ᵢ₀=∂ᵢw`. Its spatial contribution
is `−N k h ∂ᵢw`, so `∂ᵢ(n²/2)=+N k h ∂ᵢw`. A gradient of
`h w` instead would introduce an unsupported `w ∂ᵢh` term.
Taking the curl gives the stated alignment condition.

### Construction and controls

Put `X=|∇w|²+w²`. The root `g²(1−g)=aX` has derivative
`g(2−3g)` on the left, nonzero near one. For small `H⁴(ℝ³)`
data, `1/g−1=O(X)` in the algebra `H³`. Thus the scalar operator
is `Δ−1` plus a smooth odd remainder of cubic order into `H²`.
The inverse multiplier `−1/(1+|ξ|²)` gains two derivatives;
local uniqueness gives radial symmetry and the stated negative
Yukawa coefficient. The flux Jacobian is `I/g` plus a positive
semidefinite rank-at-most-one correction, uniformly bounded near
rest. Elliptic regularity yields smoothness. For `z=k w` the
source is `k²h≥0`; testing with `z₊` and applying the strong
maximum principle gives `z<0` for nonzero coupling and deposit.
This also raises `Θ_eff` relative to Θ.

No monotonicity of w is needed: even inside a hollow radial
deposit the integrated pressure is regular. Its derivative
`N h z′` is smooth odd through zero, compactly supported and
`O(ε²)`. Consequently `n=1+O(ε²)`, `s=n−εH>0`. At `k=0`
one gets `w=0,n=1,s=1−εH`; strict entropy deficit requires
a nonzero field.

For label radius A, `A/R=[3∫₀¹s(tR)t²dt]^(1/3)` extends
smoothly and evenly with value `s(0)^(1/3)`. The stretches
`A′,A/R,A/R` have product s and are positive. Thus the inverse
F exists globally, `det F=1/s`, and `γ=s^(2/3)FᵀF` has unit
determinant, gives `B=I` and solves the stationary metric rate.
This permits a relaxed natural metric without requiring a flat
one or specifying its past.

### Independent dilation and volume checks

Multiply Gauss by `x·∇w` with an expanding cutoff. For the
stationary field Lagrangian L, `L_w=w/g`, `L_∇w=∇w/g` by
auxiliary stationarity. Integrating by parts first on the flux
and then on `x·∇L` gives

    k ∫h x·∇w = ∫(3L−|∇w|²/g)
               = ∫[S(5g−3)/4 + w²/g] =: D.

Here the left side denotes a cutoff limit, not an assumption
of a finite first moment. The cutoff errors are bounded by a
constant times the annular integral of X. Applying the same
cutoff to the pressure gradient costs only the annular integral
of `|n²−1|`, finite for bounded n with integrable excess. Hence

    −3∫(n²−1)/2 = N D,
    M := ∫(s−1) = −∫h − ∫(n−1)²/2 − N D/3.

Since `5g−3>0`, `D>0` for a nonzero field, with no symmetry
assumption. In the radial construction, outside the support
of `s−1` one has exactly `4π(A³−R³)/3=M`. Thus
`A−R=M/(4πR²)+O(R⁻⁵)`: approaching identity still leaves the
finite missing volume. Imposing exact exterior identity would
invalidate this construction.

For compact causal launch from the reference, the lab label
excess integrates to zero at each finite time. The entropy
excess integrates to `∫h u⁰≥0`, whereas at static equilibrium
it is `M+∫h<0` for nonzero field. Either mismatch excludes
global L¹ convergence of the corresponding excess. Local L¹
convergence fixes the exterior label integral instead:

    lim(R→∞) lim(t→∞) ∫_{|x|>R}(s u⁰−1) = −M.

Reversing the limits gives zero. These are normal fluxes of
currents relative to the reference on the same spacelike slice;
transform slice, reference and currents together. No stability,
formation or escaping-energy estimate follows.
