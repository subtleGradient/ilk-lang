# Independent audit of AT237: residence along moving paths

## Freeze

Target: [AT237](AMT-NULL-TWO-RESIDENCE.md), working blob
`361bbe586ca94665c7aa880eb96576efaaac4752` over `6dd5d3c`.
Analytic test of both OURS actions under [relativistic admission](../../.tasks/task-shatter-relativity.md).
Use the [AT236 currents](AMT-NULL-TWO-VIRIAL.md) as inputs.

1. Recompute the multiplier in moving coordinates, including the clock
   term, path regularity and inner boundary.
2. Derive weighted Hardy with a finite cutoff; check both ends without
   assuming a spatial moment or square-integrable potentials.
3. Exhibit constants for absorption, outer flux and endpoints independent
   of work, duration and path. Test the acoustic threshold.
4. Check the time and radius quantifiers, observables and frame. Separate
   a residence bound from pointwise escape or physical admission.

## Verdict · pass for the frozen text

The time-average estimate holds with the inherited AT236 hypotheses:
smooth constrained solutions in the small closed chart, locally bounded
finite work and absolutely continuous paths with the speed bound almost
everywhere. No additional smallness of total work is needed.

### Move the coordinates first

At fixed `z=x−y(t)` each conservation law for density p and flux f
has flux `f−u p`, `u=y′`. Apply this to momentum, multiply component l
by `z_l`, and subtract the balance for B. The derivative of z in the
spatial divergence supplies `tr T−u·m`. Thus

    ∂t|z V + div_z F = Z−u·m,
    F = Tz−J−u(z·m−B).

This checks the **plus** sign on `u B` and the positive sign of
`∫∇(χw)·F` in the moment derivative. No acceleration occurs. On a
compact time interval the moving origin sweeps a compact set, so F
is locally bounded uniformly almost everywhere. A cutoff changing on
`ε<r<2ε` costs `O(ε³ ε⁻¹ ε⁻σ)` there; the endpoint integral removed
is `O(ε^(3−σ))`. These vanishing errors need no uniform bound on ψ
over all solutions. Use the [AT236 representative](AMT-NULL-TWO-VIRIAL.md#2-restore-the-acoustic-trace)
throughout: resetting spatial constants independently could alter B's law.

### Hardy without assuming the conclusion

At fixed time set `H_A=∫χ_A w |ψ|²/r²`, `G=∫w |∇ψ|²≤4I`. Both are
finite before sending A to infinity: local smoothness handles the
origin and finite work controls G outside the unit ball. Integrating
`div(w z/r²)` against `χ_A |ψ|²` gives

    (1−σ) H_A ≤ 2 √(H_A G) + C A^(−σ) ‖ψ‖²_{L⁶(A<r<2A)}.

The inner surface costs `O(ε^(1−σ))`. The outer error uses
`A^(−2−σ)` times the annular integral of `|ψ|²`, with volume factor
`O(A²)` by Hölder. It tends to zero even at σ zero. The quadratic
inequality bounds `√H_A` uniformly as A grows; taking limsup then
Fatou gives `∫w |ψ|²/r²≤4G/(1−σ)²`. In particular

    ∫w √e |ψ|/r ≤ 4I/(1−σ) ≤ 8I,

with `4𝓔` sufficient at σ zero. Translation does not change the constants.

### One explicit constant

Let M and N bound the chart norms of the stress Hessian and combined
clock-current derivative respectively (Euclidean component norms).
The stress vanishes to second order and the currents vanish at rest.
Hence `‖T‖≤M|X|²/2≤2M e` and
`|B|+|J|≤√2 N|X||ψ|≤2√2 N √e |ψ|`. Thus `L=2M+4N` works.
Put `U=L+vβ`, `W=(1+v)L`, `h=sup A|∇χ_A|`. Then

    |F| ≤ U r e + W √e |ψ|,
    |∫χ_A ∇w·F| ≤ σ(U+8W) I,
    |∫w ∇χ_A·F| ≤ 2h(U+4W) A^(−σ) 𝓔,
    |∫χ_A w V| ≤ 2(β+4L) A^(1−σ) 𝓔.

The last two bounds use unweighted Hardy with `r/A≤2` on the
annulus and `r^(1−σ)≤(2A)^(1−σ)` on the support, respectively.
The source contributes at least `γ(I−A^(−σ)𝓔)`. With AT237's
absorption choice, two endpoints and `A=T` therefore permit

    C = (2/γ) [4(β+4L) + γ + 2h(U+4W)].

The [AT236 audit](AMT-NULL-TWO-VIRIAL-REVIEW.md) supplies the common
quadratic limit. For a right-moving linear acoustic profile along n,
`g=−√3 a n`, so `m₂=√3 e₂ n` and `Z₂=e₂`. This kills the gap at
`u=n/√3`; it does not construct a finite-work trapped solution.
Zero total momentum cannot cancel the **weighted** drift term in general.

### What vanishes

For `R(t)=o(t)` use `sup_{0≤t≤T} R(t)=o(T)` for locally bounded
radii, or discard a fixed initial interval at cost at most its duration
times 𝓔. The normalized time integral vanishes; so does the time
fraction above any fixed positive work threshold by Markov's inequality.
The bound is uniform over admissible paths, not a license to jump
between unrelated maxima at each time. Sparse returns remain possible
under this estimate. For original relative work use pointwise comparison,
not cancellation of a divergence on a ball. The speed margin is relative
to the exterior bath with matched slices and apertures under joint boosts.
No claim follows for strong states, continuation past breakdown or PP.
