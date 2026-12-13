# Independent review of the sonic threshold

## Freeze

Review [AT198](AMT-NULL-PHASE-SONIC.md), working blob
`6765eb25e96a1a82b7457f1514fd19820559ac14`, analytically.
Reconstruct signs from the constrained lab system, test the
no-growth side on every real Bloch cell including equality and
zero transverse frequency, and require a real positive root of
the full pencil on the other side. Check both rate constants
and bound the sonic return without a harmonic cutoff or a
uniform-in-index expansion at zero. Fail any inference from
negative work alone. Scope: prepared comparison in the aligned
bath, subject to [relativistic admission](../../.tasks/task-shatter-relativity.md);
no simulation or admission decision.

## Verdict · pass, with a stronger sonic bound

The subsonic iff concerns **existence** at some real wavevector.
Both quoted growth rates check out. In fact at sound, with
`l=a/2`, for every `0<a≤1/4` satisfying the background condition,
there is a rate `γ` with

    1/16 < γ/(p a²) < 1/4,    |γ/(p a²)−1/8| ≤ a²/2.

### Signs and constraints

Write `s=ξ−vτ`, `T=∂τ−v∂s` in moving coordinates. In
[AT188](AMT-NULL-TILT.md#1-linearize-a-genuine-background)
replace μ by `m=∂x f=ap cos s`: the temporal tilt wedges with
the aligned time differential, and the multiplier variation
hits zero. The [AT196](AMT-NULL-PHASE-TRAVEL.md) bound
`|g|≤1/32` still gives `0.9<(1−gv)²−g²<1.1` and subsonic
material drift `|g/(1−gv)|<1/4`.

Rotate the transverse vector to `lp ẑ`, `l>0`. Then
`(b_x,b_z,E_y)=p(i l A,−A_s,−T A)` satisfies both divergences
and induction. Since `x̂×ẑ=−ŷ`, Ampère has source `−i lp m y`
while the difference clock has `−2m b_x`. Dividing out p² gives

    (T²−∂s²+l²) A = i a l cos(s) y,
    (3T²−∂s²+l²) y = −2i a l cos(s) A.

Set `y=i√2 B`: both left off-diagonals are now `+a l C`,
`C=√2 cos s`. The lab interaction `+∫m y b_x` for real fields
leaves `+∫m_t y b_x=−∫f_t b·∇y` after reciprocal cancellation.
Thus the lab work and conserved moving form are different.
This uses a coordinate translation, not a boost or a change of
the parent characteristics. Rates use the aligned clock.

### Exclusion, including the endpoint

Expansion gives mass `M=diag(1,3)`, skew term `−2v M∂s`
and longitudinal stiffness coefficients `D=1−v²≥d=1−3v²`.
Taking the real inner product with the moving time derivative
conserves kinetic plus stiffness on any real Bloch cell.
Lower D to d and take normalized sum and difference. For each
component u, replacing Bloch coefficients by their moduli gives
w with unchanged norms and nonnegative second cosine moment.
Hence the absolute first cosine moment is bounded by
`2‖sin(s)w‖ ‖w′‖≤√2‖u‖ ‖u′‖` by periodic integration by parts,
as in [AT194](AMT-NULL-PHASE-BAND.md). The lower form is

    (√d ‖u′‖−l ‖u‖)² + 2l(√d−a) ‖u′‖ ‖u‖.

For `d≥a²` even a complex exponent with positive real part
would give strictly positive exponentially increasing kinetic
work and nonnegative stiffness, impossible. At `l=0` longitudinal
flux is constant by divergence and induction, so cannot enter
a growing mode; even resonant additive forcing is not exponential.
The other polarization and common and tilted acoustic waves
are free with real lab frequencies. This excludes exponential
modes, not all secular response.

### Exact return through the complement

For `exp(λτ+i j s)` the time square is `λ²−2ijvλ−j²v²`.
Thus for periodic even A and odd B the diagonals are

    P_j=D j²+l²+λ²−2ijvλ,    Q_j=d j²+l²+3λ²−6ijvλ.

At real `λ≥0`, `d≥0`, eliminate `B=−al Q⁻¹ C A`.
Write `L=a²l² C Q⁻¹ C`, R the nonconstant even projection,
`H=R(P−L)R` on its range. Since `‖C‖≤√2`,

    ‖L‖≤m₀=2a²l²/(d+l²),   ‖H⁻¹‖≤1/(4D−m₀)≤24/61.

This follows by Neumann inversion about the diagonal, including
at sound. With `A₀=1`, `RA=H⁻¹RL e₀`, so the scalar row is

    F=l²+λ²−a²l² Re(1/Q₁)+e,    e=−(L R H⁻¹ R L)₀₀.

Both connecting vectors (row and column) have entries only at
`±2`, equal to `a²l²/(2Q_{±1})` there. The matrix is symmetric
under transpose, not generally Hermitian. Consequently

    |e| ≤ a⁴l⁴ / [2 |Q₁|² (4D−m₀)] ≤ m₀²/[8(4D−m₀)].

No sign of e is assumed. Index reversal with conjugation fixes
the normalized solution and makes F real. For fixed positive l
the odd inverse converges strongly at zero by domination by
`1/l²`, even when `d=0`; the Neumann tails have ratio at most
`3/64`. This gives scalar continuity without norm continuity of
the sonic inverse. At a root, `P A=L A` gains two derivatives
repeatedly since shifts and the odd inverse preserve every
Sobolev order. Pair opposite transverse frequencies for real
fields; `b_x` is nonzero.

### Two brackets

For fixed `0<d<a²`, `λ=rl`, the return is `O(l⁴)` and
`Re(1/Q₁)=1/d+O(l²)` uniformly on bounded r intervals by
conjugate pairing. Thus `F/l²=r²−(a²/d−1)+O(l²)`. Opposite
signs on either side of the positive limiting root and division
by the sum of the roots give `γ=pl[√(a²/d−1)+O(l²)]`.
The threshold width in v is `(1−√(1−a²))/√3`. The estimate
is not uniform as d vanishes.

At sound put `λ=ra²`, `l=a/2`, `b=1/4+3r²a²`. Exactly,

    F/a²=1/4+r²a²−b/[4(b²+12r²)]+e/a²,    |e|/a²≤12a²/61.

On `1/16≤r≤1/4`, replacing b by `1/4` costs at most
`3r²a²/(48r²)=a²/16` by differentiation. Including `r²a²`
and the return, the total deviation from

    G(r)=3(r²−1/64)/(1/16+12r²)

is less than `a²/3`. Endpoint values `−9/28` and `9/52`
bracket zero even at `a=1/4`. At any intervening root,
`|r−1/8|≤(13/16)a²/[9(3/16)]<a²/2`, proving the stated
bound. This is a linear mode of a prepared comparison, not
evidence of preparation, persistence or signal speed change.
