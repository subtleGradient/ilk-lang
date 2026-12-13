# Independent audit of the mixed filled branch

## Freeze · AT292

Audit [AT292](AMT-FILLED-MIXED.md) (blob `94bf0b6`) from
[AT287](AMT-FILLED-OVERLAP.md) and the [virial identity](AMT-NULL-TWO-VIRIAL.md).
Reconstruct the cold subtraction and trace, test the spatial Hessian
implication with arbitrary rate mixing, and seek a separate certificate
or counterexample to `Z ≥ N/32` for every bath-aligned `s>0` with
positive full Hamiltonian Hessian. Check both signs of the cross term,
degenerate loads, the magnetic limit, the stated arithmetic and whether
plane-wave constraints or a change of observer invalidate the inference.
Analytic OURS comparison only; no [physical admission](../../.tasks/task-shatter-relativity.md).

## Verdict · pass for the aligned full-Hessian test

### Reconstruct the contraction

Use potentials `φ−t,χ` and AT292 notation. Only the filled clock has
a cold tangent: subtract `1/2+(p₀−1)` from L. At `p=s dt` the result
is `ℓ=N/2−S+2Q²`. The spatial stress trace is
`3ℓ+2b·H−D·E−Σ j·g`. Subtracting the scalar current divergences
removes another `Σ j·g` and the scalar rate pairing. Thus the operator
on ℓ is `3−W`, where W counts rates and E once, gradients and b twice.
The filled spatial gradient multiplies its current by zero; varying
the positive filled rate leaves the observer fixed. Consequently

    WN=2N+2S,   WS=4S,   WC=3C,   WQ=2Q+2(S+C),
    Z=N/2−2Q²−8Q(S+C).

### Independent certificate from the largest spatial eigenvalue

Write `A=ℓ_UU`, `K=ℓ_UX` for rates including E and spatial entries X
including both gradients and b. In conjugate variables the Hamiltonian
second form is

    (δP−KδX)ᵀ A⁻¹ (δP−KδX) − δXᵀ ℓ_XX δX.

Choose `δP=KδX`. Holding the filled gradient fixed, the `(l,b)`
block of `ℓ_XX` is `(8Q−1)I+16vvᵀ`, with `v=(l+κE,b)`.
Hence `8Q+16|v|²<1`, including when v vanishes. This tests the
whole subblock rather than just the direction `(l,b)`.

At rest Z vanishes. Otherwise set `x=S/N`, `y=C/N`, `h=κ²|E|²/N`,
`u=1+2y`, `w=|v|²/N=x+2y+h`. The margin in the desired inequality is

    Z/N−1/32 = (15/32)(1−8Q−16|v|²) + N M,
    M = (15/32)(8u+16w)−u(2u+8x+8y)
      = 7/4−x/2+(13/2−16x)y−24y²+15h/2.

Drop the nonnegative h term. The constant part is at least `5/4`.
Since `16y²≤x(1−x)`, for `x≤13/16` the combined loss is at most
`(13/2)/8+24/64=19/16`. Above that split `x(1−x)≤39/256<4/25`,
so the loss is at most `19/20+24/100<5/4`. This works for either
sign and never divides by S. For `S=0` one also gets `8N<1` and
`Z>N/4` away from rest.

### Cross-check and limits

Projecting v onto `(l,b)` replaces h in M by `y²/x` for `x>0`,
recovering the draft polynomial. Its two loss estimates are
`137/128` and `223/200`, both below `5/4`. For pure magnetic load
the subblock requires `24N<1`; `Z/N=1/2−10N` tends to `1/12`
at that boundary, consistent with the [magnetic audit](AMT-FILLED-MAGNETIC-REVIEW.md).

The cancellation choice for δP need not obey displacement Gauss,
and a longitudinal gradient and transverse magnetic variation need
not share a wave normal. Neither proof establishes a constrained
speed criterion. Boosting a tilted state also transforms the cold
covector and bath dilation. The estimate gives no tilted-state or
partial-trapping verdict.
