# Independent audit of the flat PP residence estimate

## Analytic freeze · AT136

Audit the [AT136 draft](AMT-CONE-RESIDENCE.md) (worktree blob
`71a0053b6c680e97c82e4bc8ba00bb3bd9a08b56`). Reconstruct the moving
test from the raised slots, check the shell and infinity limits, and
close the constants including the pressure remainder. Check finite,
eternal and future windows separately, including the first and last
dyadic blocks and the acceleration charge. Flag any inference needing
extra hypotheses. Analytic only; no evolution or physical scoring.

## Verdict · pass with scope qualifications

The middle-half and eternal bounds hold as stated. The future logarithm
controls **ρ alone** from release. For curved paths the estimate excludes
positive time-average energy when accumulated acceleration is sublinear
in elapsed time (in particular, finite total variation suffices). A speed
cap alone does not make the acceleration charge sublinear.

### Moving test and limits

By [AT3](AMT-EMPTY-BALL.md#1-eliminate-the-skew-without-discarding-its-equations-of-motion)
the skew contracts to zero **before** removing any spatial cutoff.
Write `g=∇f`, `H=∇²f`, `b=c′`. At fixed x the three Hessian blocks of
`χ f(x−c)` are

    tt: χ″f − 2χ′ b·g + χ(b·Hb − c″·g)
    tx: χ′g − χ Hb
    xx: χ H.

Contract with `ρ, 2m, pI+K`, respectively. This gives exactly the
displayed moving identity, including the negative acceleration term.
The [AT2 slots](AMT-CONE-TRACE.md#1-hypotheses-and-the-mixed-slot-cancellation)
give `m=(ρ+p)w`, `K=(ρ+p)w⊗w`; hence completing the square leaves
`p(I−b⊗b)`, not `pI`. On unloaded points one can set w to zero.

The quadratic center is regular. At both joins the gradient is
continuous, including when `L=R`. Mollifying the spatially truncated
test gives bounded second derivatives converging almost everywhere.
Then remove the stationary cutoff: at fixed L its product terms are
bounded by a window-dependent constant times `ρ+p`, slab integrable.
No skew integrability at infinity or uniform-in-L pressure bound enters.

### Constant check

For `h=tr H`, the three values of `|g|²/h` are `s²/(3R)`, `s/2`
and `2L√(L/s)`, all at most `2L`. The tail integral
of f′ is `2L`, so `f≤3L`. Put `d=(1−v)²`.

* Inside R, `|m|²≤ρ(ρ+p)≤(ρ+p/2)²` gives
  `tr N≥dρ+(3−|b|)p−e≥dρ+p`. Reserving `ph/6=p/(2R)`
  leaves at least `d(ρ+p)/(8R)`.
* In the annulus the tangential trace of `I−b⊗b` is at least one,
  giving `ph/2` before reserving pressure.
* Outside L, `‖H‖=3h`. The K and `ρ b⊗b` losses together cost at
  most `6hρ`, the mixed loss `6h(ρ+√(ρp))`. Since
  `6√(ρp)≤p/2+18ρ`, the total leaves `ph/2−30hρ`.
  Here `30h≤15/L`. These estimates use no dominant energy condition.

The cutoff cross term costs `4|χ′|ρ` plus
`2|χ′||g|√(ρp)≤χph/12+12(χ′²/χ)(|g|²/h)ρ`.
Thus `ph/12` survives. For an explicit check on a window W of length
L, normalize time to `[0,1]`. Raise χ from zero to one on `[1/8,1/4]`
by `sin²(4π(t−1/8))`, reflect at the other end, and keep it constant
elsewhere. This compactly supported C¹ cutoff with bounded weak second
derivative is admissible by the same smoothing argument. In physical time

    ∫|χ′|=2,    L∫|χ″|=16π,    L∫χ′²/χ=8π²

with zero ratio on the zero set. Writing J for the middle half and
`A(W)=∫_W |c″|`, the resulting simultaneous estimate is

    d/(8R) ∫_{J,s≤R} (ρ+p) + (1/12) ∫_W χph
        ≤ E [23 + 48π + 192π² + A(W)].

Here spacetime integrals include all spatial points unless restricted.
The endpoint gap in χ allows W to be the entire finite interval even
when its endpoints are unavailable and `L=R`.

### Exhaustion and endpoints

On nested eternal windows restrict the pressure integral to J and
`s≤L`, replacing h there by the lower bound `1/max(R,s)`. These
restricted weights increase to the desired weight; χ and h themselves
need not be monotone. Now decrease R to zero. The center graph is
Lebesgue null. The pressure estimate is uniform even in d.

For `T≤R` the cost is at most `TE` for ρ. Otherwise take exactly
`ceil(log₂(T/R))` blocks starting at `a=R,2R,…<T`. The middle half
of `[a/2,5a/2]` is `[a,2a]`; truncate only the measured block at T.
This works at exact powers of two without another block. Each positive
time t belongs to at most three windows since `2t/5≤a≤2t`.
Their union lies in `(0,5T/2)`, so the stated `3T` charge suffices.
This uses a future half-line, including data beyond T. Slab pressure
integrability supplies no `RE` estimate for pressure on the initial
segment by the slice-energy argument.

Residence bounds concern integrated occupancy in the chosen frame.
They give neither pointwise evacuation nor finite total future residence
by this dyadic sum. They test a necessary flat whole-current identity,
not existence, causal evolution, or admission of a modified stress law.
