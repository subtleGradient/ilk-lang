# Independent audit of the first-arrival pressure cost

## Freeze · AT268

Audit [AT268](AMT-CONE-DUTY.md) analytically. Recompute the boost
split and curvature budget, checking which constants must precede
fiber selection. Verify the weighted comparison including zero
denominators, endpoint terms, localization and the limiting test.
Compute the sparse control at and between bursts, including coefficient
dependence. Separate necessary conditions from existence or sharpness.

## Verdict · passes (draft blob `69baa42`)

The bound holds almost everywhere in the spatial contact set E for
the fixed cap family, with the [flat launch hypotheses](AMT-CONE-HOLE.md).
The sparse comparison scales as claimed; it oscillates rather than
converging. Neither the constant nor the scalar example establishes
a sharp propagation threshold.

### Constants before selection

Take b strictly inside the [original tilt margin](AMT-CONE-TILTS.md)
and `M = sup ‖Hess F‖ + 2` in bath units. The tilt and vertical shift
do not change this Hessian bound. Put `d=1−(1−b)²`, `δ=1−(1−b/2)²`.
For `z=w−v` the exact normal contraction is

    N = (1−|v|²)e + μ[(1−|v|²)|z|² + (v·z)²].

If `|z|≥b/2`, then `μ≤4N/(db²)`. Otherwise `1−|w|²≥δ` and
`μ=(e+p)/(1−|w|²)≤2p/δ`. Thus the proposed C₁ and C₂ work without
a boost cutoff. Since `tr S_sp≤3μ`, `K=3(M+1)` covers the base
loss. Fix `λ=dδ/(8K)` now. Also fix `3Lδ/2>3M+1` for the
[convex correction](AMT-CONE-FIBERS-REVIEW.md#two-different-measures).
Only the radius and test power need adapt to the selected set.

Use the lower semicontinuous support time a, not a section's first
pointwise load. Fubini gives integrable shifted sections almost
everywhere, including at launch. With `1/n` below top slack, impose
`I(s)≤λD(s)` for rational `0<s<1/n`; continuity gives every such
real s. The measurable union covers all strict limsup failures,
since `D(s)=0` implies `p=0` almost everywhere up to s. Positive
failure volume therefore supplies one positive-volume A. At a density
point in A the correction has depth `o(r²)` and interior slopes `o(r)`,
so the reserved margin works and the corrected cap still contains
the contact strictly. On active load `f≤r²/4<1/n`.

### The comparison is signed before time integration

Divide the test density by k. On A, absorb `KC₁ f N` into half
of `(k−1)N` by taking `k≥3` large. Off A the same absorption
suffices for large mismatch; for small mismatch the correction
earns at least `3Lδμ/2`, exceeding the base loss. These are
statements about the ordinary limiting Hessian density.

For height h above arrival write `W_j=(h−u)^j` on `[0,h]`.
With `m=k−1≥2`, the time cost on A satisfies

    ∫ W_m p = m(m−1) ∫ W_(m−2) I
            ≤ λ m(m−1) ∫ W_(m−2) D = λ m ∫ W_(m−1) e.

The upper endpoint kills both polynomial boundary terms even for
`m=2`; the lower one kills P, I and D. There is no boundary value
of p in this calculation. Hence the integrated remainder is at least

    m (1/2 − KC₂λ/d) ∫ W_(m−1) N = (m/4) ∫ W_(m−1) N.

The [launch and Fatou argument](AMT-CONE-FIBERS-REVIEW.md#launch-and-fatou)
still applies: the entire cutoff gradient cancels skew, the collar
misses load, and the smooth densities have common lower bound
`−Cμ` by spatial positivity. Here `μ=ρ+p` is integrable through
launch since `3p≤tr S_sp`. Fatou bounds the limiting integral above
by zero. Its negative part is integrable, so section integration is
legitimate even before bounding the positive part. The preceding
estimate and strict positivity off A force zero active load, contrary
to relative spacetime support at the contact. No comparison at a
smoothed height or positive mass on the chosen line is needed.

For `D(s)>0`, monotonicity gives `I(s)/D(s)≤sP(s)/D(s)` and
`I(s)/D(s)≤∫₀ˢ P(v)/D(v) dv`, extending by zero on empty prefixes.
A finite integral near zero has vanishing tails, contradicting λ.
The little-o exclusion follows separately from the first inequality;
little-o alone need not make the ratio integrable.

### Sparse control: resolve the phase

Take `q=cu` on the indicated bursts, starting late enough for `q≤1`.
Let `r=2^(−j)≤s<2r`, `x=s/r`, and let θ be the fraction of the
burst at r already traversed. Smaller bursts start at `t=r/2,r/4,…`.
In units of `P_c` each complete burst contributes `t²+O_c(t³)` to D,
`t/c+O_c(t²)` to P and `t²/c+O_c(t³)` to the first time moment of
p. The current burst contributes the corresponding leading terms
times θ with the same error bounds. Summing and using `I=sP−∫u p` gives

    D/(P_c r²) = 1/3 + θ + O_c(r),
    c P/(P_c r) = 1 + θ + O_c(r),
    c I/(P_c r²) = x(1+θ) − (1/3+θ) + O_c(r).

During the burst `x=1+O(r)`, so `c I/D` falls from 2 to 1/2 up to
vanishing errors. In the gap `θ=1` and it rises as `3x/2−1`.
Thus the liminf and limsup are exactly `1/(2c)` and `2/c`.
Pressure is integrable and `D/s→0`, yet the inverse-time coefficient
can be arbitrarily large. This checks the scalar obstruction only;
no conserved incursion has been constructed.
