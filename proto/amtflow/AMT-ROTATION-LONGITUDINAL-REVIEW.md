# Independent longitudinal spectral audit

## Analytic freeze · AT89

Check [AT89](AMT-ROTATION-LONGITUDINAL.md), draft blob
`6dc3bae25e7ef8a547f8886bc64f96ddd5a310e6`, accepting the stationary
return in [AT88](AMT-ROTATION-RETURN.md). Reconstruct from the
first-order constraints with `exp(iωt)`. Require the free and
transverse limits, both conjugation signs, one-slice control of
every matrix entry, and a valid non-Hermitian handoff to
[AT87](AMT-ROTATION-SPECTRUM.md). Test zero and threshold separately.
Check the doubled top coefficient against the signed axis variation,
including cold points, zeros of the scalar and curl-free and
single-polarization controls. Reject any silent global derivative,
phase, decay or transversality assumption. Exact identities only;
no run or [physical admission](../../.tasks/task-shatter-relativity.md).

**Pass.** The remaining frequencies are finite, nonzero and at
most one in magnitude. The top spatial coefficient must have curl
and cannot lie along a single fixed real direction. This leaves
variable polarizations open.

## Sign audit in the bath frame

Use [AT65](AMT-ROTATION-RECOIL.md) with stationary `g`, write
`q=∇log g`, `e=iωZ−∇W`, `C=curl Z`. In particular `p̂=−W/g`,
so `div d=p` and `p_t=−div(g r)` give

    div e − q·e = −W,       div Z + q·Z = iω W/g².
    iω e/g² = −curl C − q×C − Z.

The last row follows from [AT64](AMT-ROTATION-MASS.md) by dividing
the d equation by g. Substitution in the first row gives

    (Δ−q·∇+ω²/g²−1)W = −2iω q·Z.

In the last row replace `−∇ div Z` from `−curl C` by
`∇(q·Z)−iω∇W/g²+2iω Wq/g²`. The gradient of W cancels
the one on the left. In `∇(q·Z)−q×C` the surviving terms are
`(Dq)Z+(q·∇)Z`. Thus

    (Δ+q·∇+ω²/g²−1)Z = −(Dq)Z−2iω Wq/g².

For `σ=±1`, conjugating `Δ+σq·∇` by left multiplication by
`g^(σ/2)` and right multiplication by its inverse adds to Δ
`−σ div q/2−|q|²/4`. With plus for Z and minus for W, both
off-diagonal blocks on the right of the negative Laplacian
equation carry `+2iω/g`. Complex conjugation reverses ω.
At constant g the dispersion is `ω²=g²(1+|k|²)`; at `W=0`,
`ω≠0`, the first two constraints give `div Z=q·Z=0` and the
vector row agrees with AT87. Neither test licenses dropping a
constraint from the original problem.

## One slice and the spectral endpoints

On the specified slice `X=(r,d,b,p)` is L² and bounded since
`a|X|²=1−g<1/3`. Bounded Hessians bound first derivatives by
unit differences with Taylor remainder. For a smooth ball cutoff
`v=χ(x/R)X_j`, `R≥1`, integration of `−v div(|∇v|²∇v)` gives

    ‖∇v‖₄⁴ ≤ c ‖v‖₂ ‖D²v‖∞ ‖∇v‖₄².

The first two norms on the right are uniformly bounded. Exhaustion
gives `∇X∈L⁴`, so both `X D²X` and `∇X ∇X` are L². In particular
`g⁻²−1,q/g,Dq,|q|²` are bounded and L²; for q itself use
`X∇X` with the derivative bounded. Stationarity transfers these
coefficient bounds, without transporting any Hessian bound on X.

Period averaging puts `U=(√g Z,W/√g)` in L². The bounded matrix
M gives `ΔU∈L²`, hence global H² by Plancherel. For each fixed
`ω²>1` the [AT87 cutoff proof](AMT-ROTATION-SPECTRUM-REVIEW.md)
applies to the eight real rows: the real block matrix has Frobenius
norm `√2 |M|_F`, so its L² tail still absorbs by `L²·L⁴⊂L^(4/3)`
with the same scalar weight on each row. Global H¹ removes the
outer cutoff before unflattening the weight. The final slab
estimate uses only `|MU|≤|M|_F |U|`. No Hermitian sign enters.
This argument gives nothing at `ω²=1`.

At zero, `e=−∇W` and `curl(g C)=−g Z`. Integrating the scalar
divergence and vector curl equations against cutoff conjugates
gives, for `χ_R=χ(x/R)` equal to one on the radius R ball,

    ∫ χ_R² [(|∇W|²+|W|²)/g + g(|C|²+|Z|²)]
      ≤ c/R (‖W‖₂ ‖e‖₂ + ‖Z‖₂ ‖C‖₂).

Only derivatives of the cutoff contribute on the right, since
curl is formally self-adjoint and gradient is minus the divergence
adjoint. All norms are finite by the original fields. This kills
the entire static coefficient even in a time-dependent solution.
Only `1≤|j|≤floor(T/(2π))` remains, empty for `T<2π`.

## Highest harmonic and two exclusions

At twice the largest positive frequency only the top pair
contributes. The stationary `|X|²` gives
`Z·Z+C·C+(e·e+W²)/g²=0`. The AT65 axis variation contains
`C·(v×e)+W v·Z`, so stationary axis momentum gives
`e×C=−W Z` wherever `g<1`; at `g=1` all coefficients vanish.
These products are bilinear, not absolute squares. Dotting with
e and C gives `Z·e=Z·C=0` on `{W≠0}`, hence `Z·∇W=iω Z·Z`
there. No division by `Z·Z` is justified.

* If `C=0` everywhere, Z vanishes on `{W≠0}`. The weighted
  divergence then makes that open set empty. Now `div Z=0`
  as above; its spatial Fourier transform is parallel and
  perpendicular to each nonzero wave vector, hence zero in L².
* Even allowing curl, suppose `Z=f n` for a **fixed real** unit
  vector n, with arbitrary complex f. Write prime for `n·∇`.
  Everywhere `(gf)'=iω W/g`. On `{W≠0}`, `f≠0` is dense by
  this equation, so `Z·e=0` implies `W'=iω f` by continuity.
  Consequently `(|gf|²+|W|²)'=0` there by taking real parts.
  On the interior of `{W=0}` the same derivative vanishes by
  the first equation alone, and continuity covers the boundary.
  This nonnegative integrable sum is constant on whole parallel
  lines, hence zero by Fubini and smoothness. No restriction on
  transverse spatial dependence was needed.

The second control needs a fixed direction in the material rest
slice. A varying direction would contribute derivatives of n.
Neither exclusion settles general mixed modes or a nonperiodic
return.
