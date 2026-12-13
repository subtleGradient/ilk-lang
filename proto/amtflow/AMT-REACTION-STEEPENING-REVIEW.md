# Independent audit of AT166

## Analytic freeze

Target: [AT166](AMT-REACTION-STEEPENING.md), working blob
`9b6ab5c42f92318d5457461b043b6bb1462275be`. Treat the fixed-bath
charge and primitive law as hypotheses. No physical admission or runs.

* Recompute the signed work change in characteristic coordinates.
  Bound the scaled remainder including its time derivative. Challenge
  necessity with unequal ramps and check constant speed as a control.
* Check what makes a cold eigenmode an admissible nonlinear family and
  which claims need that family. Test induction's integration constant,
  both speed signs and the strict cone margin.
* Check whether finite data can reproduce the planar argument locally,
  including constraint and boundary terms. Withhold any implication
  that requires additional extension or reachability hypotheses.

## Verdict

Both exclusions hold under the stated planar hypotheses. The node
test needs no work law. Neither result establishes that an arbitrary
cold polarization continues to an admissible simple wave, or that
arbitrary three-dimensional releases can prepare one.

### Signed estimate

Put `ε=1/L`, `y=εx`, `τ=εt`. From initial profile S, the characteristic
label z gives `y=z+τλ(S(z))`, `s=S(z)` and
`J=dy/dz=1+τλ′(S)S′`. For `|τ| sup|λ′S′| ≤ 1/2`, J is at least
one half. This proof interval is independent of L. After subtracting
cold, the integrated work is `L∫ J H dz`; time differentiation cancels
the L. Each spatial jet of order j in H is
`ε^j (J⁻¹∂z)^j S`. This scaling also holds after eliminating time
derivatives by the homogeneous transport equation.

Let K be a fixed label interval containing the support. The error in
the time rate through degree two in ε is bounded by
`|K| ε³ sup|∂ε³ ∂τ(JH)|/6`, with the supremum over K, the above
time interval and `0≤ε≤ε₀` inside the smooth jet domain. It is finite
for each fixed smooth S; no uniform bound over steep profiles is needed.
The constant term in the rate integrates a derivative in z,
`H(S,0)λ′(S)S′`; the linear work term is an endpoint difference.
After integrating the second derivative term by parts the quadratic
coefficient before τ differentiation is

    ∫ (B−C′)(S) S′² / J dz.

At zero time its derivative is exactly `−∫ G(S)λ′(S)S′³ dz`.
To test a possible nonzero `F=Gλ′`, connect cold to a value u, insert
a smooth increasing ramp R from u to v in an interval of strict fixed
sign of F, then return along the reversed ramp at twice the width.
Use flat ends and retrace the connector at its original width. The
connectors cancel; the ramps give `3/4 ∫ F(R)R′³ dz ≠ 0`. Even a
sign interval away from cold is detectable. Equal widths would miss
it. Smooth corners are unnecessary with flat-ended ramps. For constant
speed J is one and every local density simply translates.

### Which wave and which cone?

For `U_t+A(U,n)U_x=0` the needed relation is
`A(U(s),n)U′(s)=λ(s)U′(s)` all along a constraint-compatible curve.
A smooth tangent eigenvector field suffices when integration preserves
all constraints for freely variable profiles. A cold eigenvector alone
does not. Even a source tangent to the curve must vanish there for
this transport equation: a nonzero scalar source spoils the scaling.
In [AT163](AMT-REACTION-DOUBLET.md), take transverse unit h,
`l=sh`, `d=−λs n×h`, `λ=±1`, massive data zero. Both curl equations
hold and the two Maxwell densities sum to `s²+s_x²`, so `G=1`.
In general the positive integrated derivative coefficient is a separate
hypothesis; a positive zeroth-order density cannot establish it.

Induction gives `n×∂x(e−r_t)=0`. A cold exterior fixes the transverse
constant; an unspecified spatially uniform electric offset would defeat
that inference. With the stipulated charge, at a node the **minimum**
speed excess `|λ|−q` is bounded below by `|r′(0)|²p²/a` for either
sign. Equality needs no other load. On a nonzero small plateau the
work argument gives the bound `|r(s)|²/a` instead. For `0<q<1` a
baseline null vector `(1,±n)` has [symmetric metric](AST-CONES.md)
square `1/q−q>0`, invariant under joint frame changes. These are
local characteristic tests under the proposed identification of
the velocity channels, not a derivation of that identification.

### Planar locality

For any transverse planar primitive f vanishing outside a finite
interval, `A(x)=−n×∫_{−∞}^x f(u)du` has curl f. Although A can
approach a nonzero constant, `curl(χA)` is compact, solenoidal and
agrees with f throughout the ball where χ is identically one. Apply
this to independent solenoidal fields, then reconstruct their curls.
For broad profiles of width L a cutoff scaled with L keeps the extra
term `∇χ×A` of order the profile amplitude, since A grows at most
linearly in L. There is no uniform total-energy estimate here.

Choose the inner ball to contain the entire axial test interval with
cold ends. Local evolution fixes all needed initial time jets there.
Transverse flux derivatives vanish on the axis and the two axial
endpoint fluxes coincide. Thus the integrated identity uses no flux
estimate through the cutoff shell. This requires admissible extensions
and a local current; cutting off arbitrary constrained states or using
only global finite-energy conservation would leave a gap.
