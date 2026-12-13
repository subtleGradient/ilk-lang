# Independent check of the traveling phase resonance

## Freeze

Review [AT196](AMT-NULL-PHASE-TRAVEL.md), working blob
`6b13d0fe83a519abf663f56c8f707f9ea8b8cdd4` over `4fa2ec2`.
Analytic falsifier of the [OURS periodic action](AMT-NULL-PHASE.md)
only, under [relativistic admission](../../.tasks/task-shatter-relativity.md).

Reconstruct both signs from the quadratic action and check constraint
closure. Reject growth if any integer sideband spoils isolation, if the
full infinite tail can remove the growing zero at sufficiently small
positive a, or if reality removes the mode. Seek a quantitative rate
bound independent of p and κ after scaling. Check signed cell work
against the growing solution, with static phase as control. Test both
tilt signs, cone, affine boundary conditions and scope of the energy
floor. No simulation or physical admission.

## Verdict · passes for a prepared periodic linear mode

For the parameters of `76afb63`, put `r=d/(4√(lh))`. A sufficient
range and an explicit estimate in aligned bath time are

    0<a≤min(10⁻³, |κ|/(32p)),       |Im(pw)−par| < 40pa².

Here `0.10<r<0.11`. The small upper bound is for the proof, not a
spectral endpoint.

### Reconstruct the physical polarization

Use [AT181's orientation](AMT-NULL-PUMP.md#2-equations-constraints-and-reaction).
Write `y=δ(σ−φ)`, `ψ=p(x−vt)`, `f=a sin ψ`, `m=f_x`.
Since both F and dY vanish on the background, the entire quadratic
interaction is `−f δF∧dt∧dy`, or `+f b·∇y` in the density.
Spatial integration by parts gives `−m b_x y` (subscript x on b
denotes a component). There is no electric coupling or Gauss source.
The sum clock and χ are absent from this term. For real fields
independent of the second spatial coordinate, take the gauge potential
`A dy_lab` along that coordinate. Then `E_y=−A_t`,
`b=(A_z,0,−A_x)`. The gauge variation couples only this polarization
since the other term in `b_x` differentiates along the ignorable axis.
Both divergences vanish and induction holds identically.

With `Z=√(3/2)y` the reduced density is

    (A_t²−|∇A|²+Z_t²−|∇Z|²/3)/2 − √(2/3) m Z A_z.

Variation gives `+√(2/3)m Z_z` and `−√(2/3)m A_z` on the respective
right sides. Thus for `exp(i lp z)` the off-diagonal entries on the
left are conjugates at real parameters. Their product is positive.
It is the **opposite slopes** of the two diagonal zeros that make the
splitting imaginary; flipping one interaction sign would give real
splitting instead.

### Count a zero without discarding the tail

Use the integer harmonics of ψ and the common factor `exp(−iwpt)`.
At `w=l` the two diagonals are

    P_j=(1−v²)j²−2lvj,
    Q_j=−(v²−1/3)j²−2lvj−2l²/3.

Keep `P₀,Q_−1` (lab frequencies `l,−h` in p units). For
`|w−l|≤0.01` either diagonal changes by at most `0.0041+0.016|j|`.
Before this change, `|P_j|≥0.375j²−0.316|j|` for nonzero j;
`|Q₀|=2/75`, `|Q₁|>0.28`, and for `|j|≥2`,
`|Q_j|≥0.287j²−0.316|j|`. These follow from `0.788<v<0.790`.
Every eliminated entry therefore stays above 0.02 in modulus, with
quadratic growth at infinity. This includes the other parity chain.

On the two-component ℓ² space the shifts together cost at most `ad`.
The complement inverse has norm at most `50/(1−50ad)<100` by
Neumann series, holomorphic in w. Its range gains two derivatives
by the diagonal equation. Iteration with the shifts recovers a smooth
mode. The Schur correction costs at most `100a²d²` in operator norm.

Put `w=l+aζ` and divide the Schur matrix by a. On
`|ζ−ir|≤40a` we have `|ζ|<0.15`, so the preceding disk applies.
The result is `B+R` with

    B = [ −2lζ   −id/2 ]       ‖B‖ ≤ 2h|ζ|+d/2 < 0.27,
        [  id/2   2hζ  ]       ‖R‖ ≤ a(|ζ|²+100d²) < 3a.

The determinant changes by at most `2‖B‖‖R‖+‖R‖² < 1.7a`.
On the circle, `|det B|=4lh·40a·|ζ+ir|>3a`. Rouché's theorem
therefore gives exactly one zero counting multiplicity inside, proving
the estimate. Both off-diagonals stay nonzero, so both retained
amplitudes participate. The gap and simple zero persist locally at
fixed a under real transverse and longitudinal detuning: the diagonal
changes continuously as a map from two derivatives to ℓ². For the
longitudinal shift use `exp(iθpx)` outside the moving harmonics;
using `exp(iθψ)` instead merely translates w by a real constant.
At zero coupling the diagonal waves have real frequencies.

### Signed work and boundaries

The kinetic plus gradient energy U from the displayed density obeys
`U′=−∫m ∂t(y b_x)`. Thus

    H=U+∫m y b_x=U−∫f b·∇y,      H′=∫m_t y b_x=−∫f_t b·∇y.

Indeed `|f b·∇y|≤√2 a (|b|²/2+|∇y|²/4)`, so static f rules
out growth. For the moving mode take the real part, pairing the
opposite transverse harmonics. On a full transverse period the
terms with twice the transverse frequency integrate to zero; on a
full x period translation in ψ leaves the integral invariant.
Consequently `H(t)=H(0) exp(2 Im(pw)t)` with `H(0)>0`.
The work sign also follows directly at leading order: normalize
`A₀=1`, giving `Z_−1=−4lr/d+O(a)`. At time zero the transverse
average of `y b_x` is `2plr sin ψ+O(pa)` in cell mean absolute
error, while `m_t=ap²v sin ψ`. The cell mean input is therefore
`ap³vlr+O(a²p³)`, positive for sufficiently small a.

Only gradients, phase modulo its period and perturbations need be
periodic. χ itself changes by `2πa/κ` across the x cell. Equivalently
work on the covering space and integrate periodic densities. This
is not compact finite-total-work data about rest. The
[AT193 floor](AMT-NULL-PHASE.md#2-bound-the-metric-dependent-work-even-with-large-common-boosts)
is a bound relative to rest. The first variation of the clock work
at this affine state need not vanish on a second-order response:
conservation of full work does not imply conservation of H alone.

For either sign of g, `31/32≤χ_t≤33/32`, hence
`960/1024≤Y_χ≤1089/1024` and drift at most `1/31`.
The other rates are one, W vanishes and the repeated aligned factors
kill the background sources. The [principal cones](AMT-NULL-PUMP.md#3-all-principal-modes)
are unaffected by the algebraic exchange. The phase moves faster
than aligned sound but slower than light; neither drift nor a new
front speed equals that phase speed. Rates refer to the specified
bath and detector, transformed together under observer changes.
No conclusion follows about preparing the tilt, nonlinear survival
in the open domain, or growth from an initially field-free seed.
