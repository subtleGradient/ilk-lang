# Independent audit of the axial scale rate

## Freeze · AT11 at `3cf70f4`

Analytic only. Test [AT11](AMT-SCALE-RATE.md) under the
[AT10](AMT-ORTHOGONAL-RADIATION.md) hypotheses. Require:

1. Recover the forcing sign and radial weight independently using a
   regular Cartesian amplitude. Check time-dependent axis jets.
2. Bound dependence in physical space including axis crossings and
   test whether compatible data can attain the unit front.
3. Give necessary and sufficient whole-slice lift conditions, prove
   propagation, and challenge them with smooth spurious data.
4. Recheck local ambiguity and distinguish sufficient Cauchy data
   from irreducible history, including zero crossings and release.

Any failed identity or compatible counterexample rejects the affected
claim. Exact continuum identities only; no finite-amplitude physical
admission under the [relativity gate](../../.tasks/task-shatter-relativity.md).

## Verdict · pass on the stated leading axial family

One scale rate suffices for local prediction of the reduced observables.
The obstruction is to dropping all extra local information at a restart,
not to reconstructing the rate from a complete slice. The result requires
the known axis, matched free pair, `r_t=e`, `b=curl r`, smooth compact
axial lifts and no other velocity loads.

### 1. Cartesian check and axis

Set `s=x²+y²`, `r=(-y,x,0)G(s,z,t)`. Applying the Cartesian wave
operator to each component gives `LG=0` by continuity, where

    L = ∂tt − ∂zz − 4s∂ss − 8∂s.

Direct curl gives `b=(-2xG_z,-2yG_z,2G+2sG_s)`. Product differentiation
without division gives

    L(sG²) = 2s(G_t²−G_z²−4sG_s²) − 8G² − 16sGG_s
           = 2(|e|²−|b|²).

Since `4s∂ss+8∂s = ∂ρρ+(3/ρ)∂ρ` off axis, this checks both coefficients.
Write `G=A(z,t)+sB(z,t)+O(s²)`. Then `A_tt−A_zz=8B`. On axis
`H=H_t=0` but `LH=−8A²`, exactly `−2b_z²`. At order s both sides
give `2(A_t²−A_z²)−32AB`. Thus the axis value stays zero through
cancellation with radial curvature, not by suppressing the forcing.

### 2. Cone and sharpness

For differences of two solutions, equality of initial reduced data on
a physical ball implies equality on all corresponding axial orbits,
including the spatial derivatives needed for `H_t` in its interior.
The free pair's difference energy density `(|δe|²+|δb|²)/2` has flux
`−δe×δb` bounded by that density. Hence the sources agree throughout
the shrinking ball. Rotating orbits in four transverse coordinates
leaves the nearest distance `√((ρ−ρ′)²+(z−z′)²)` unchanged. In that
auxiliary cone the difference wave is homogeneous; its energy flux
`−δH_t ∇δH` obeys the same bound. Zero initial difference fixes the
constant as well. Smoothness removes any inner boundary at the axis.

The bound is attained in the support sense. Launch `g=0`, `g_t=f(z)/ρ`
on an annular plateau with smooth compact radial cutoff, observation
radius more than T from either edge. Take smooth f supported on
`[−1,0]`, positive inside. For `0<t<T`, the exact local solution is
`g=(1/(2ρ))∫_{z−t}^{z+t} f(w) dw` since the radial vector operator
kills `1/ρ`. Thus H is positive arbitrarily close behind `z=t` and
zero ahead. No smaller speed works even though H and its rate started
zero. This tests the coupled prediction in the bath, not independent
scalar radiation. Jointly transport the slice, bath, axis and fields
under boosts; only the leading η cone has been checked.

### 3. Which reduced slices lift?

For smooth compact data on all space, require axial azimuthal slip
`e=u θ̂`. Form `J=∫₀^ρ λ b_z(λ,z) dλ` and `g=J/ρ` off axis. Check:

* `g θ̂` extends smoothly and compactly, `b_θ=0`, `b_ρ=−g_z`.
  The axial curl entry follows by differentiation. Compactness requires
  `J(∞,z)=0`; the axis rules out any added `C(z)/ρ`.
* With constant α and `e_t=−curl b`, require
  `α³D−|e|²=g²` and `α³D_t−2e·e_t=2gu`.

These are necessary and sufficient for a general instantaneous lift.
The vector wave with this displacement and rate preserves polarization
and zero divergence. Its rate and curl solve the same first-order pair,
so uniqueness fixes the forcing; wave uniqueness then fixes H. This
also proves positivity and compatibility propagate without dividing by
g. At a zero, `H_t=0` and `H_tt=2u²` even if the sign changes.
Reaching a specified earlier zero-r release additionally requires the
backward vector wave to vanish there.

Even axis regularity, positivity and local liftability everywhere can
miss a global mismatch. Let ψ be smooth, compact away from the axis
and one on a smaller open annulus. Take `g=Cψ/ρ`, `C≠0`, its true b,
and nonzero u supported strictly inside the plateau. Keep `H=g²`
but prescribe `H_t=−2gu`. Near the slip support the opposite lift
works because b vanishes there; elsewhere off that support the original
lift works. Yet J fixes the original sign globally, rejecting this rate.
Cone propagation of arbitrary smooth reduced data cannot certify a lift.

### 4. Restart versus recording

In [AT10's two releases](AMT-ORTHOGONAL-RADIATION.md#2-whole-slice-recovery-versus-local-prediction),
the integration window contains the entire bump while both endpoints
miss it. Its integral adjustment leaves `±2C` in the window and h at
both endpoints. Hence `g=±C/ρ`, `u=h/ρ`, `b=e_t=0` locally and
`α³δD_t=4Ch/ρ²` despite identical snapshot germs. This uses the
allowed zero-wedge plateau. A signed choice would already distinguish
these branches; the example does not establish a minimum number of
continuous degrees of freedom.

At known zero-r release `H=H_t=0`; at general local restart use either
scale and rate or H and rate alongside the pair. Neither needs to
encode a locally recoverable signed g when `u=0`. For complete compatible
slices **both** D and its rate are derivable from the pair via J;
the integral is a readout, not an evolution step. The forcing supplies
no mechanical reaction or joint stress. No extension to broken symmetry,
other loads or nonlinear signal speeds follows.
