# AT247 · independent audit of moving finite-band residence

## Freeze

Review [AT247](AMT-NULL-TWO-BAND.md), working-tree blob
`d5395c1b6e6066c12d8ffa1c84cdcff12932f1a1` at HEAD `d4ceb64`.
Derive the constrained signed symbol and forcing for both actions.
Check the slab and cylinder restrictions, multiplicity, phase roots,
small frequencies, characteristic drifts and the cutoff limits. Fail
the bound if it loses an uncontrolled mode, derivative or parameter;
test the quantitative tail inference separately from the bound.
Analytic only, with the bath detector of [AT246](AMT-NULL-TWO-TUBE.md).

## Verdict · pass for both actions

The frozen text matches `5ebc0a6`. For global smooth solutions in the
uniformly weak [AT236 chart](AMT-NULL-TWO-VIRIAL.md) with positive
finite conserved work, the stated inequality and threshold follow.
The tail is global in space and averaged in time with a limsup. It
need not lie inside the detector or persist at every late time.

### Signed branches and exact residual

Write `u_i=π_i/√3`, so the energy-normalized state is
`Y=(u_i,g_i,D,b)`. For phase `k·x−Ωt`, the free eigenproblem is

    Ω(u_i,g_i) = −c(k·g_i,k u_i),
    Ω(D,b)     = (k×b,−k×D).

Both matrices are symmetric since cross product by k is skew.
For `n=k/|k|` and sign σ, the acoustic eigenspace at `σc|k|` has
`g_i=−σn u_i` for two independent rates. At `σ|k|` take arbitrary
`D⊥n` and `b=−σn×D`. These eight dimensions exhaust the constrained
space: the other six are four transverse gradient and two axial
Maxwell components. The time window and spatial translation preserve
the constraints; there is no spatial atom at zero for finite work.
The orthogonal projectors require no choice of smooth polarization.

In the exact equations the differentiated corrections come from
`j_i+g_i`, `a_i−π_i/3`, `H−b` and `E−D`. Smooth inversion at rest
and the quadratic action make each `O(d|Y|)` or smaller; both the
[overlap](AMT-NULL-TWO-ESCAPE.md#1-canonical-chart-and-nonlinear-estimates)
and [optional subtraction](AMT-NULL-TWO-SUBTRACTION.md#1-integrate-the-stationary-electric-work)
start at degree four. In `z=x−vt`, `Ω=ω+v·k`; the transport shift
is a scalar on every block. Windowing by θ adds only `θ′Y` in moving
coordinates. Its squared norm is `O(𝓔)` by the two unit intervals.
Projection on `|k|≤K` costs at most K on each spatial derivative
of a windowed flux, even for interactions of two high frequencies.
Thus for each projected A and `B=(ω−s|k|+v·k)A`,

    ‖A‖₂ ‖B‖₂ / (T𝓔) ≤ C(Kd + T⁻¹ᐟ²).

This uses the equations distributionally before restricting frequency;
no global derivative norm or smallness of v enters.

### Restrict after inversion

For an inverted frequency block q and the remaining frequencies h,
put `δ=ω−λ`. At fixed h, Cauchy–Schwarz bounds the squared partial
inverse uniformly in the dual position by a Fourier constant times

    (∫_piece dq/(b²+δ²)) (∫_piece (b²|A|²+|B|²) dq).

Here b is any positive proof parameter. Integrate over a position
section containing the ball's projection, leaving all complementary
positions and time unrestricted for Plancherel. This order avoids
commuting a spatial restriction with an eigenspace projection.

* **Slab.** `|s n−v|≥g`. Assign ties measurably to one largest
  component. On its piece, the inverse Jacobian along that coordinate
  is at most `√3/g` for positive g. With other spatial frequencies of
  length ρ, the second derivative is `sρ²/(q²+ρ²)^(3/2)`. Thus there
  are at most two monotone branches, even if the piece is disconnected.
  For `ρ=0` use the two affine half-lines; any flat part is excluded
  by the derivative test. The first integral is at most `2√3π/(bg)`.
  The position length is `2R`. A phase root at supersonic drift does
  not spoil this estimate.
* **Cylinder.** At fixed axial ξ along v (any axis at rest), invert
  the transverse pair together. The first integral is zero for
  `|ξ|>K`; otherwise it is
  `2π∫_[|ξ|,K] r dr/(b²+(ω+|v|ξ−sr)²) ≤ 2π²K/(b|s|)`.
  The radial Jacobian absorbs the degeneracy at the axis. The disk
  area is `πR²`. This works even at `|v|=c,1`, where one family
  has zero group velocity relative to the detector on a ray.

Sum pieces with finite squared-triangle loss, then minimize
`b‖A‖₂²+b⁻¹‖B‖₂²` to get `2‖A‖₂‖B‖₂` (infimum by limits if
either vanishes). The two costs are therefore `CR/g` and `CR²K`
times the norm product. Neither divides by a small spatial frequency
or alters a pole of the evolution.

### Limits and frequency interpretation

Let `F=min(R/g,R²K)` with only the second option at zero gap.
Write `p_R(T),H_K^all(T)` for the averages before limsup. In the
unnormalized chart `W−V=O(d|V|)` pointwise. Apply the high projection
to this difference in global L², then use its contraction and the
constant energy scaling. Translation preserves each spatial tail and
`0≤θ≤1`. Restoring the endpoints costs at most `2/T`. Local work
equivalence and the squared triangle inequality now give

    p_R(T) ≤ 2/T + C[H_K^all(T) + d² + F(Kd + T⁻¹ᐟ²)].

Take limsup for each solution at fixed `R,K,v` before varying d.
No common maximizing times or uniform convergence in K are needed.
If `p_R≥p>0` and `Cd²≤p/4`, the tail is at least `p/(2C)` at

    K = max{p g/(4CRd), √(p/(4Cd))/R}.

Indeed the larger threshold saturates one of the two available
costs at `p/4`; at zero gap it is always the second. Monotonicity
also gives AT247's stated example. For bounded radii this yields
the inverse-amplitude requirement at fixed positive gap and the
inverse-square-root requirement at either exceptional speed.
These are necessary bath spatial scales, not sharpness, sufficiency,
an axial frequency bound at the stronger scale, or a signal speed.
