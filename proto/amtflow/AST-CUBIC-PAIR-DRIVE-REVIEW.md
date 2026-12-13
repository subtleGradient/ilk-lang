# CI4 independent review: what can a released pair distinguish?

## Freeze · 2026-12-12

Review [CI4](AST-CUBIC-PAIR-DRIVE.md) at `1af08a6` analytically.
Reject if any phase escapes the one-sided source cone (including at
the first peak), if the moment inverse requires M to shrink with
separation, or if energy approximation or smooth release cannot make
both endpoint errors and isolated drift smaller than the signed
finite-window signals at one common positive rate per finite list.
Check compact causal support against changing only a distant drive.
Distinguish local changes from transport between cores and finite
reachability from uniform preparation. No campaign or physical admission.

## Verdict · pass for finite, distributed reverse controls

One small M works throughout. One positive rate works **after** fixing
the horizon, separations, tolerances and finite list of actuators.
The signs concern changes in windowed scalar observables after release.
“Charge transfer” here cannot identify charge traveling from one core
to the other.

### Source cone

At release the ratio of right to left phase factors is `exp(−iΩs)`;
both rates are `iΩ` times the fields in scaled time. No rotation of
the mechanical coupling is required. With t the right slab fraction,
the [CP4 polynomials](AST-CUBIC-TARGET.md) give

    T²(b″+Ω²b)−3 = 3(1−t)(6t²−3t+1) ≥ 0.

For `u=r²≤1`, the multiplier correction
`(1−u)[x−8(1+u)x²]` is concave in `x=R²`; its minimum on
`[0,1/8]` is `−u(1−u)/8`. For `1<u≤97/81` drop the positive
quadratic term to get `≥−(u−1)/8`. Since `0≤b≤1`, the right
source alone has second component at most `−113R/384`.

The radial derivative of P at the left wave ranges from `−9/160`
to `1/4`, the transverse one from `−1/32` to zero. Subtracting
the pure right polynomial leaves, beyond the linear perturbation,
only monomials with at least one left and two right factors. Thus

    −source₂/R ≥ 113/384 − √97/36 − C sup(LR).

The constant gap exceeds 0.020; at every point one profile is at
least d/2 from its center, so the last cost vanishes uniformly.
Dropping the linear perturbation on separation grounds would fail.
Each cosine is at least `cos((1+√97/9)/√8)>0`. Both normalized
moments are bounded and the fourth stays strictly positive.

### Which estimates are uniform?

At zero carrier amplitude parameter p the [moment map](AST-CUBIC-TARGET.md#2-realize-both-moments-with-a-single-compatible-density)
has determinant `−3B⁵/32` in CP4's harmonic coefficients B,C.
The positive root stays away from zero on the compact closure of
the normalized moment range. Hence a common small M suffices for
inversion and small strain on both slabs. This uses values, not
uniform derivatives of ratios in the tails.

At fixed separation cut off the **primitive**. The averaged errors
are bounded by the decaying profiles on the discarded tails and
short time layers. There is no impulsive source: values and rates
join continuously. For fixed cutoffs the proper-density correction
is `O(k⁻¹)`; the remaining nonzero spatial harmonics and their time
derivatives gain `O(M/k)` in scaled `H⁻¹`. The phase is stationary
in time, so [CP4's time integration](AST-CUBIC-TARGET.md#3-convergence-of-true-fields-including-gradient-energy)
controls gradient and rate errors as well as values. The gap is
ordinary free scalar evolution. On `[0,H]` subdivide for small
`L⁵L¹⁰` of the smooth ideal pair as in the [critical estimate](AST-CUBIC-CONTROL.md#L146).
These steps need no uniform frequency, support radius, force norm
or high derivative bound as the desired error shrinks.

### Release and a sign budget

Identity labels in the gap do not reset memory. At fixed smooth
motion the memory deviation and heat from cold rest are `O_data(ν)`
through both slabs by smooth finite-time ODE dependence. At terminal
identity the zero-rate reference has no residual stress force:
the density coupling and its first derivative vanish there. For
positive rate taper the continued identity-hold spatial force inside
the last idle interval, using actual velocity for mechanical power.
Identity is no longer prescribed during taper. The force and initial
material discrepancy are `O_data(ν)` in the required smooth norms.
[CP2 continuation](AST-CUBIC-RELEASE.md#3-transfer-to-a-finite-positive-relaxation-rate)
with the [hot reduction](AST-CUBIC-DWELL-REVIEW.md) therefore costs
`C_data,H ν` through H, preserving the strict material margins.
Signed work includes heat and residual strain. Take the minimum
of finitely many positive rate thresholds only now.

For the [CI2 windows](AST-CUBIC-PAIR-CORE.md), use signal scales
`S_X=2πκ A_tail H² l_D/E_single` and `S_Q=4π A_tail H l_D`.
Choose the finite radius then D large so ideal changes differ by
less than `S/4` from `−S_X cos θ` at 0, π and `−S_Q sin θ` at
±π/2 respectively. The drift term vanishes at the center-test
phases by the [pair audit](AST-CUBIC-PAIR-REVIEW.md). Each isolated
wave is stationary in its own observables. Require each endpoint
error below `S/8` for both pair and corresponding isolated control:
bounded weights, `H¹→L²∩L⁶`, Hölder and a positive window energy
give this from energy accuracy. Even subtracting isolated drift
leaves more than `S/4` in the predicted direction. No derivative
of noisy data, exact scalar charge conservation in moving material,
or subleading pressure measurement is needed.

### Causal negative control

Let W bound the physical preparation duration `(s+T)/M` over the
list, and ρ denote the physical window radius parameter. From cold
rest a change of forcing confined outside `2ρ+H+W` from the right
center cannot change either right endpoint: the [material cones](AST-CUBIC.md#all-directions-including-anisotropic-material)
lie inside the unit scalar cone. In particular for
`D>2(2ρ+H+W)` even the two windows' full backward regions through
preparation are disjoint. Identical local force histories there
would give identical local solutions.

CI4 permits different histories there. The first carrier can seed
its tail near the second core; the second inverse explicitly uses
both profiles. Both supports can be compact for each test without
being confined to separate core neighborhoods. The phase information
is supplied locally in advance. The comparison resolves an unforced
response to prepared overlap, not remote signaling, spontaneous
assembly, or a fixed-rate large-distance scattering law.
