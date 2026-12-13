# Independent check of the magnetic node

## Analytic freeze · AT122 review

Review the [AT122](AMT-OPTICAL-MAGNETIC-NODE.md) draft seen after
`2db023c`. In the fixed [AT18](AMT-OPTICAL-SCALE.md) bath, check the
initial constraints, smooth slack and periodic equality control separately.
Retain every proper-rotation invariant cold Hessian block. Check the work
sign and reconstruct the measured acceleration and slip rate for both
curl signs, including a degenerate response control. Reject the obstruction
if an allowed mixed term can cover the slip cost or the witness fails
the stated initial conditions. Distinguish stronger source conditions
from the tested ones. Exact local mathematics only; no physical run or
[admission](../../.tasks/task-shatter-relativity.md).

## Verdict · the obstruction holds for the stated release class

Reviewed draft blob `8c88383`. The general witness satisfies the canonical
constraints and the scalar budget. It need not realize the full
[PP velocity split](AMT-CHANNELS.md#L77). The distinction matters even
for a quadratic Hamiltonian.

### Initial compatibility

On the planar patch, `curl(ε x² ŷ/2)=ε x ẑ` and both b and
`d=−Cb/A` are transverse. The spatial lift uses `β=y` directly,
including where `∇λ=0`. Solving `H_π=0` on the cold branch is regular
since `H_ππ>0`. Its x derivative at zero vanishes: q has zero slope
and a scalar has no invariant linear vector coefficient. Thus `π=O(x²)`.

In fact `e=O(x³)`. The linear d,b contribution cancels, `a=O(x³)`,
and the only possible quadratic vector made from the first slopes is
proportional to their cross product, zero for parallel slopes. Smooth
division gives `e=x³ f(x)` with f smooth. For fixed nonzero ε the slack is

    x⁴ [ε²(K−1/(4α³)) − x²|f(x)|²/α³].

The bracket is positive near zero. Its square root times x² gives a
smooth potential derivative in units of c. This completes initial
equality algebraically; it proves no independent evolution for that load.
For example adding `U a·d` to a constant quadratic skew energy gives
`e=U∇q` on these data, hence `div e=−12UK ε² x²`. Imposing exact
transverse slip everywhere would require another argument for that law.

### Work and the cold jet

Write `h=H_b`. The scalar part of `H_t` is `div(q_t H_a)` and the
skew part is `σ(h·curl e−e·curl h)=σ div(e×h)`. This gives the
stated outward flux with both minus signs. Put `s=q−1`. The complete
cold quadratic form for H is

    (P s² + 2R sπ + T π²)/2
    + (G|a|² + A|d|² + M|b|²)/2 + U a·d + V a·b + C d·b.

Only this Hessian enters the first derivatives of the efforts at the
cold event. In particular `π_t=G ∇²_scalar q + U div d + V div b=0`
where `∇²_scalar` denotes the Laplacian. Then `q_tt=R q_t+T π_t=0`.
No restriction on G is needed. Even a cubic triple product has zero
Hessian here.

Since `a_t=∇q_t=0` and `curl a=0`, one can eliminate d directly
from the measured rate **without** using the initial slope cancellation:

    e_t = A d_t + C b_t + U a_t
        = σ[−A curl(Cd+Mb) + C curl(Ad+Cb)]
        = −σ(AM−C²) curl b.

The C terms multiplying `curl d` cancel by reciprocity. The transverse
coefficient matrix `[−C,−M; A,C]` squares to `−Δ I`, consistent with
speed `√Δ`. At `Δ=0` the measured rate vanishes and this test loses
its sign. For `Δ>0`, `curl b=−ε ŷ` forces

    1−q−|e|²/α³ = −Δ² ε² t²/α³ + o(t²).

This is a time expansion at fixed ε, not a truncation in load. No
nonnegative omitted cost can restore the inequality for either σ.

### Equality controls

For the periodic [AT18](AMT-OPTICAL-SCALE.md) fields, `d=π=0` gives
`e=q_t=b_t=0` on the release slice. Thus `r_t=0` respects induction
and the first ledger derivative. The same control works with **nonzero C**
and V: use the displayed quadratic H exactly, set `U=0`, `T>0`,
`π=−R s/T`, `d=−Cb/A`, and keep
`r=ε(1−cos x) ŷ`, `b=curl r`, `q=1−|r|²/α³`.
Again `e=q_t=b_t=0` initially, with no longitudinal cost, and q has
quartic contact at zero. Periodicity concerns the fields; `β=y` is
a local potential or an angular coordinate on a periodic y direction.
Neither control requires a globally single-valued real y on a torus
for the local contradiction. A law excluding these releases or changing
the measured scale or bracket needs its own test.
