# Independent check of the longitudinal and rotational split

## Freeze · AT107

Audit [AT107](AMT-WEDGE-SPLIT.md), working blob
`be4316c43e492dccc543d4ce8ea0a1d694bf9ed3`. Analytic only.
Try to retain a temporal derivative of h under axial slip, check
both ranks and the magnetic normalization directly in the moving
control, and attempt a second ordering, offset or sign at fixed
tensor. Require an actual local potential for the budget-only
alternative and a rejection control for the strict test. Distinguish
open-patch recovery from event data and from evolution.

## Verdict · passes locally under the stated extra constraints

Take constant `α>0`, known background and resolved `u,V,B` as in
the [budget and tensor](AMT-CHANNELS.md#L77). Require a passing
[closed extension](AMT-WEDGE-TRANSPORT.md#2-exact-transport-and-a-finite-test)
and [orthogonal factorization](AMT-WEDGE-ORTHOGONAL.md#1-the-directions-and-the-density);
the two rank conditions alone guarantee neither.

### A direct integrability test

For `R=(P+c₁)Q′ D b ≠ 0`, pairwise perpendicularity and nonzero
`V∥B` give `B(h)=0` and `D h` along `D a`, including zero. Thus
`dh=χ da+τ θ`. Both `dh` and `da` are Lie invariant along B:
`ℒ_B dh=d(B(h))=0`, and likewise for a. If τ differs from zero
anywhere, on a neighbourhood `θ=(dh−χ da)/τ`. Every iteration of
`ℒ_B−div B` on θ then belongs to the span of those same two
differentials, contradicting rank three. So `dh=χ da` and in
coordinates starting with a, all other partials vanish. This proves
`h=H(a)` without assuming integrable rest planes. Exchange a,b for
the other ordering. At a regular zero of R the same differential
constraint extends by continuity from the dense nonzero set.
For oblique slip `V(b)=0` is necessary on this branch but no longer
implies `B(h)=0`; the argument needs axial slip.

### Independent rank and normalization check

In the [moving control](AMT-WEDGE-ORTHOGONAL.md#3-moving-controls-with-uniquely-determined-f)
put `k=c₀`, `p=exp z`, `w=εΓ`. Then `B=w ∂z` and the extension
vector `X=∂t/Γ` satisfies `θ(X)=1` and
`i_B i_X vol=ε dx∧dy`. In transverse `t,x,y` coordinates the
three transport rows have determinant

    w³ det[θ; ∂zθ; ∂z²θ] = w³ k (−2)(Γ″−Γ) = 2 k w³/Γ³.

Indeed `θ=(Γ,−p,−k(p+1/p))`; divergence subtraction only adds
lower rows, and for `Γ²=A p²+C+D/p²` one gets
`Γ³(Γ″−Γ)=4AD−C²=−1` with `A=1+k²,C=1+2k²,D=k²`.
On a fixed x,y leaf `u(a)=p`, `u(b)=k/p`, cancelling the
baseline cross term `−k`. Hence `g_a=1+p²` strictly increases
and `g_b=1+k²+k²/p²` strictly decreases. Any two distinct z
samples give an invertible coefficient fit.

### What the fit recovers

Write `M=A g_a+C g_b` now using A,C for the fitted functions.
On the first branch `∂b A=0` while
`∂a(C/Q′²)/(2P′)=P+c₁`; on the second `∂a C=0` while
`∂b(A/P′²)/(2Q′)=Q+c₂`. Thus neither a second ordering nor a
reflected offset survives on an open rectangle. Check the recovered
offset is constant and substitute back: differentiation alone
loses an additive function. The second branch gives
`R=−(Q+c₂)P′ D a` with the minus fixed by F. A smooth signed root
of the remaining coefficient divided by α integrates in one
variable. In particular `h=±δ a` gives opposite longitudinal
velocities on the same positive control. Only the speed is fixed;
signs across zeros must still give a smooth root.

For a negative control on `a,b>0` replace the example's M by

    M=α δ²(1+b) g_a + ε² a² g_b.

Both coefficients are positive and the leaf fit is exact, but
`∂b A=α δ²` and `∂a C=2ε² a` exclude both strict orderings.
Small positive amplitudes and small nonzero axial slip on a bounded
patch keep q positive with zero background.

### Budget alone passes both controls

Set `R_s=ε(a+s) D b`. The primitive changes by `ε s db`, an
exact form. Write `S_s=(M−|R_s|²)/α`; at `s=0` this is strictly
positive in both examples. Prescribe `h=0` on `z=z₀`. Since
`uᶻ=0`, the equation there gives `h_z=+√S_s` and has normal
derivative in momentum `2√S_s≠0`. Nearby it solves for `h_z`
as a smooth function of position, tangential derivatives and s.
The characteristic flow starts with identity tangential map and
unit z speed in this solved form. Local inversion with parameter
s yields smooth potentials on a common smaller patch for all
s near zero. These particular gradients initially point along
slip, showing exactly which strict condition was dropped.
The wedge, q, u and V agree as fields, hence so does the full
tensor. This is local spacetime identifiability, neither inversion
of one sample nor an evolution or feedback law.
