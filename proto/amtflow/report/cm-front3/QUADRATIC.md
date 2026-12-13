# Independent quadratic conservation check

**Given → derive → compare.** Binyamin [charges squared motion to the
reserve](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149-L156)
and [projects the reciprocal response perpendicular to the normalized
motion](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L176).
He [subtracts flat strain to get stress, with an invariant correction
near saturation](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L226-L246).
It is [this stress whose covariant divergence vanishes](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435).
In [weak, defect-free vacuum](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873),
spatial momentum and cyclic closure give a transverse wave. Continuing
the flat divergence alone to quadratic order could miss a product of
two first-order quantities: [torsion comes from the skew gradient;
half-torsion contortion is conditional](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798).
See the [tensor guide](../../sources/wiki/tensor.md).

Our test starts with smooth tensor coefficients in one fixed chart
`t=x⁰=ct_physical`. Around unloaded rest, `q=1−ε²D` and spatial
four-velocity `O(ε)` give `S=q⁻¹η+(q⁻¹−q)uu=η+ε²D Id+O(ε³)`.
Take `A=εF+ε²B` through this order. `D` is an independent symmetric
sample coefficient here; the test does not reconstruct it from `F`.
Derive the residual, then compare to [the memo at e32245d](../../sources/TENSOR-MIXED-ORDER.md).
No observational input or physical evolution.

## Frozen criteria

Require exact zero differences for all four first divergence slots,
lower cyclic closure, both reconstructions of torsion, their respective
symmetries, trace, quadratic vector and its ordinary divergence. Use six
independent smooth `B_ab(t,x,y,z)` above the diagonal. Require cancellation
of their double divergence without imposing any equation on `B`.

Use `s=t−x`, `r=t+x`. For `F=f(s) ds∧dy`, `D=D(s)` require `2D″`.
Add `g(r) dr∧dy` for a non-null crossing and allow general `D`. Require
`I=−8fg` and the mixed derivative coefficient `4+16h` multiplying `f′g′`,
where `h=0` or symbolic `2C₁/Pc`. These are comparison targets only.

## Calculation

The [checker](../../shatter/amt_mixed_quadratic_check.py) forms the
ordered contraction of `U=S+A` with `ηUη` using the [mixed sign
rule](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701).
It extracts coefficients after assembling the stress. The invariant
starts at `4+ε²(4D+I)`; the subtracted stress has no constant term.
Thus `LC(S)=O(ε²)` cannot contribute through quadratic order.

With output lowered first and differentiation in the middle slot,
write `T_lab=∂_l F_ab`. Test `K_lab=T_lab/2` and separately impose
first-order metric compatibility `K_lab=−K_bal`. In the latter case
cycling `T_lab=K_lab−K_lba` gives `2K_lab=T_lab−T_abl+T_bla`.
Compatibility here is a test assumption. Raising the output, the
[v6.1 divergence slots](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4520-L4533)
give `K^a_al F^lb + K^b_al F^al`. The first term vanishes on these
profiles; the second equals `∂^b I/4`. Closure alone does not kill it.

Component `b` therefore tests `∂_a B^ab + ∂_b D + ∂^b[h(4D+I)+I/4]`
(`b` free). Commuting partials eliminates the skew term on contraction.
For the crossing, `F_ty=f+g`, `F_xy=g−f`, hence
`I=2[(g−f)²−(f+g)²]=−8fg`. On the profile product `□=−4∂s∂r`,
so `□I=32f′g′`. This exposes a factor-of-two error in **our frozen
crossing target** above, identified during hand review. The corrected
target from the memo is

```text
(∂t²+Δ)D + 4h(−∂t²+Δ)D + (8+32h)f′g′.
```

Both time and space derivatives contribute. For a single wave `I=0`
and `□D(s)=0`, while the sum of the two second derivatives is `2D″`.

## Receipt

Source checkout `6650e323`. First run: four null passes, then the
linear half-torsion crossing failed our target by `+4f′g′`. Retained
the original difference as a negative control and changed only the
comparison. Rerun: **8/8 exact passes** on tosh CPU, exit 0.

```sh
tools/ilk-remote --no-merge --lane cm-quad tosh -- nice -n 15 uv run --no-project --with sympy==1.14.0 python proto/amtflow/shatter/amt_mixed_quadratic_check.py
```

Both connections give `2D″` for either stress on the null profile,
and the crossing coefficient is `8` (linear) or `8+32h` (extension).
The memo passes these controls. A smooth localized co-travelling
`D(s)` must vanish because it must be affine; arbitrary skew `B`
cannot repair that scalar obstruction. This necessary condition
neither solves the vector equations nor excludes other profiles.
