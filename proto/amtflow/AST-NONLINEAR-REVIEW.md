# Independent check: do nonlinearities reopen the unloaded metric?

**No missed transverse term found.** Both selected probes preserve the
[Maxwell rigidity rows](AST-UNLOADED.md#2-what-a-single-direction-can-see)
with the **loaded** coefficient `κ*=−L_F(h,F,G)`. The same holds for
simultaneous parallel electric and magnetic fields. The scalar constraint
itself changes, including an axion contribution; it does not feed back
into those rows. This conclusion concerns a necessary condition, not
causality of the nonlinear theory once C is constant.

## Freeze · 2026-12-12

Before code or checks. Attack the proposed extension of [unloaded
rigidity](AST-UNLOADED.md) to `√−m L(h,F_m,G_m)` with smooth L and
`−L_F(h,0,0)>0`. Keep `m=η+Ψᵀ C(h) Ψ`, `h=Ψη⁻¹Ψᵀ`, all small
uniform fields at each regular strain, and a fixed physical m-null test
normal at each background. OURS; no evolution or [admission](RELATIVITY.md).

* Independently differentiate the full action in η coordinates with
  rational second-order jets: both inverse factors, volume, metric
  derivatives, variable normalization and axion, `FF, FG, GG` curvatures
  and coefficient derivatives. Include off-diagonal strain, unequal
  metric eigenvalues, an oblique normal and both load signs.
* Predict the two transverse rows reduce to the Maxwell mixed rows
  weighted by **loaded** `−L_F`, unchanged by Gauss, for co-propagating
  null and parallel electric backgrounds. Also try parallel magnetic
  and simultaneous parallel E,B. Check the field variations themselves,
  scalar pivot and elimination, pure pullback and nonconstant C.
* Challenge overextension with counter-propagating and tilted controls;
  require an active nonlinear correction, an axion-slope effect and an
  active transverse Gauss subtraction somewhere off the selected probes.
  Record any missed terms. Exact identities and rational tests only.

## Direct reconstruction

The [independent jet](shatter/ast_nonlinear_review.py) never substitutes
a Maxwell current for the nonlinear action. In η coordinates use
`Ψ=(0,P)` and a fixed background spatial coframe R:

    P = [1 1/5 0; 0 9/10 −1/4; 0 0 6/5],
    R = diag(6/5,7/6,8/7) [3/5 −4/5 0; 4/5 3/5 0; 0 0 1].

Set `C₀=P⁻ᵀ(RᵀR−I)P⁻¹`. Both h and the spatial metric have off-diagonal
entries. Compare constant C₀ with `C=C₀+Δh+(Δh)²`, `Δh=h−PPᵀ`.
In the m tetrad use `n=(2,−2,1)/3`, `Y=(2,1,−2)/3`, `Z=n×Y`.
Map the covector `k=(−1,n)` and two-form back to η coordinates **before**
differentiation. Vary all three labels by `z⊗k`, the two transverse
potentials and the Coulomb scalar. Recompute h, m, the inverse, volume
`V=√−m`, `F=F_μν F^μν/4` and `G=Pfaffian(F_μν)/V` in the jet.
The tetrad is not reselected as the metric varies.

Use `u=Δh₁₁+Δh₂₃`, `w=Δh₃₃+Δh₁₂` (one-based), and

    L=−(1+u)F+(2+w)G+(1+w)F²/2+(3+u)FG+(2−u)G²/2+F³+G³.

The independent predicted mixed row is `−V κ* p·j` for `p=Y,Z` and
the projected Maxwell current j from the spatial remainder alone.
Here `κ*=1−F−3G−3F²` at the test states. In particular an FG interaction
does affect the coefficient on a simultaneous parallel load. Replacing
it by the zero-field normalization gives the wrong magnitude.

## Adversarial results

For `e=±1/100` the [checks](shatter/ast_nonlinear_review_check.py)
used each of `(E,B)=e(−Y,Z), e(n,0), e(0,n), e(n,−2n)` with both
choices of C. All 16 cases had the following exact results:

* Both transverse variations of each of the eight coordinates
  `X=(six independent h entries,F,G)` vanish. Each of the 36 separate
  Taylor terms `V (X_i−X_i₀)(X_j−X_j₀)` has zero transverse Hessian
  rows. This tests all second derivatives of L, including strain
  derivatives of both invariant coefficients.
* The linear G term has zero transverse rows: `VG` loses the metric
  and the potential waves share k. Linear h and constant terms have
  no potential dependence. The linear F term retains the mixed metric
  variation. The full rows agree with `−κ* Hess(VF)` with κ* held
  fixed in this comparison. The mixed block vanishes for the constant
  pullback and is nonzero for the varying C in every case.
* Both transverse rows into **all** potential slots vanish. The positive
  scalar pivot in tetrad amplitudes is
  `V[κ* + bᵀ L_(F,G)(F,G) b]` with `b=(n·E,−n·B)` and the 2×2
  invariant Hessian. It differs from `Vκ*` on all three parallel loads.
  The `w VG` term alone gives nonzero label–scalar mixing when `n·B≠0`.
  The full Schur subtraction nevertheless leaves both transverse rows
  unchanged. There is no implication that the material rows are unchanged.

**Controls that break the cancellation.** With `(E,B)=(Y,Z)/100`
(counter-propagating null) or `((n+Y)/100,0)` (tilted), both invariant
gradients have transverse components. The axion slope contributes to
the transverse rows and the potential block is nonzero. The tilted
case also has a strictly smaller YY diagonal after Gauss elimination.
Even `F=G=0` alone is insufficient: the relative wave direction matters.

The extension needs nonzero κ* and a regular constraint at the chosen
states. Smoothness and positive zero-field slope give these for
sufficiently small fields at each strain. Under the same background
freedom and kinetic assumptions as [AST-UNLOADED](AST-UNLOADED.md),
the two selected rows therefore impose the same `S n=0` test. No
counter-propagating probe is needed for that conclusion.

Freeze `4e83d49`; three exact checks passed on tosh in 1.710 s:

```sh
tools/ilk-remote --lane amt-split-resume --no-merge tosh -- nice -n 15 ilk-python proto/amtflow/shatter/ast_nonlinear_review_check.py
```
