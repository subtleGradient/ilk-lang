# Does a core keep the charge that crosses the gap?

## Freeze CS3

For the [unequal-frequency pair](AST-CUBIC-BEAT.md) test charge and
energy changes in smooth fixed-radius windows about each initial core.
Normalize each by its own incident tail, large separation first and
then large window. Predict full-beat cancellation under a tail-exponent
condition by subtracting the comparison current on the annulus. Test
partial beats separately, classify failure of absolute convergence,
and distinguish the constant cross term from secular absorption. No
prepared pair treated as a discovery. Analytic only.

## Result · no leading retained charge at the larger core

In fact that core's integrated charge **change**, on its own incident
scale, vanishes at every fixed time in the ordered window limit.
At the smaller core the partial-beat measurement depends strongly on
window size. The leading full-beat change there also vanishes if
`κ_R≤3κ_L`. The conclusions hold for both energy and charge.

### 1. Localize the exact conservation laws

Keep [CS2](AST-CUBIC-BEAT.md), both fixed charges, η bath slices,
zero material excitation, and the actual nonlinear scalar evolution.
Call the home profile F, its exponent k, its frequency ω, the distant
exponent h, and the incident scale `l=A_far exp(−hD)/D`. Place the
home center at the origin and the distant center at `−D e₁` by
reflection if necessary. In particular at the larger right core
`k=κ_R>h=κ_L`. Write `w_R(y)=w₀(y/R)` for a smooth radial cutoff
equal to one inside radius R and zero beyond 2R, nonincreasing and
not constant on the annulus. Here R denotes window radius, not the
right profile. Let `ΔQ_w,ΔE_w` be the changes of integrals against
this weight from zero to time t. Their derivatives are exactly
`∫∇w_R·j` and `∫∇w_R·p`, with j the charge current and p the
energy flux. No assumption on the field inside the window is needed
to integrate these identities.

Take D large first at fixed R and fixed horizon H of one beat.
On the annulus and its backward cones, for R large compared with H,
the home wave and first derivatives cost `C_H F(r)`, `r=|y|`.
The incident wave and first derivatives cost `C_H l exp(−h y₁)`
for D sufficiently large depending on R: use
`|y+D e₁|≥D+y₁` and `D/(D−2R−H)≤2`. In the limit its spatial
profile divided by l tends in C¹ there to `b=exp(−h y₁)`.
For each fixed annulus choose D so the incident bound is smaller
than the home bound. As in CS2 the sum's residual on each cone
and its first derivatives cost `C_H l b F²`. Thus the true
field and first derivatives differ from the rotating sum there
by at most `C_H l b F²`, by the zero-data retarded wave estimate.
The difference of either current costs `C_H l b F³`.

Consequently after normalization by l the error in either integrated
flux over any prefix through H has limsup at most

    C_H/R ∫_{R<r<2R} b F³ d³y
      ≤ C′_H/R ∫_R^{2R} exp[(h−3k)r] dr/r².

Here `∫sphere b dΩ=4π sinh(hr)/(hr)` and `F≤C exp(−kr)/r`.
This error tends to zero through equality `h=3k`. Even when
`h>3k` the error is smaller than the *absolute scale* of the
linear cross flux on each sufficiently remote shell by two
powers of F. That relative estimate does not bound a cancelled
full-beat signal in absolute terms.

### 2. What the comparison currents actually measure

Let `ϑ(t)` be the phase of the distant wave minus the home phase,
`ϑ′=ω_far−ω≠0`. The isolated currents vanish. For the rotating
sum the limiting normalized charge and energy currents are

    sin ϑ (b∇F−F∇b),        sin ϑ (ω_far b∇F−ω F∇b).

Both integrate to zero over a full beat at each point. By §1 this
proves full-beat cancellation on the incident scale for `h≤3k`.
For `h<k` even the absolute integrals against `|∇w_R|` tend to
zero, by the same angular estimate with F replacing F³. This
gives the stronger all-prefix assertion at the larger core.

For `h>k` the radial component of the first coefficient after
angular integration is

    4π sinh(hr)/(hr) [ F′(r) − F(r)(h coth(hr)−1/r) ].

The bracket is asymptotic to `−(k+h)F`. For energy the coefficient
is `−(ω_far k+ω h)F` instead. Both have one sign on the remote
annulus. After multiplication by the nonpositive radial derivative
of w and the volume factor, their integrals grow without bound:
on a subinterval of scaled radii where `−w₀′>c>0` they dominate
`c′ exp[(h−k)r]/R`. The nonlinear error on the same support is
relatively `O_H(sup_{r≥R} F²)` by retaining `|w₀′|` in §1.
Thus for a prefix with `∫₀ᵗ sin ϑ≠0` the normalized changes have
no finite window-independent limit there. This is a statement
about the coefficient after D tends to infinity, not infinite
charge in any finite solution.

### 3. Limits on the interpretation

Already at zero time the charge density includes
`(ω+ω_far)F F_far cos ϑ(0)`. For `h<k` its normalized integral
converges to `(ω+ω_far)cos ϑ(0) ∫F b`, generally nonzero.
Subtracting the initial measurement matters. During the beat, a
change in the rotating sum's overlap density need not equal an
actual change of integrated charge: the sum is not a solution.
The exact boundary current is what enforces the cancellation.

For `h>3k` at the smaller core the absolute error estimate for a
full beat remains unresolved. Neither the ordered limits nor this
fixed-H calculation rule out a smaller irreversible effect or
accumulation over many beats. No charge is assigned to a material
parcel or identified with electromagnetic charge. Analytic result
after `fb6b733`.
