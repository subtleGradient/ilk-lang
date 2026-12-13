# Independent audit of the cold launch ball

## Freeze · AT146

Audit [AT146](AMT-CONE-HOLE.md), working-tree blob
`e5e28cf7ad8d106f1adede1c1cc263b731a95b82`. Recompute the normal
bound and curvature cost at arbitrary boost. Check whether relative
pressure suffices, both examples, the launch slots and signs, test
regularity at the center and ends, and the passage from open caps to
slice supports. Distinguish failure of an estimate from failure of
propagation and arbitrary skew from PP slip. Analytic only.

## Verdict · passes with the local q margin

The conclusion is exclusion of deviation energy in the **open** inner
cone. The q margin suffices for this proof. The countertest does not
show it is necessary for the conclusion.

### Normal and curvature

In [AT136 notation](AMT-CONE-RESIDENCE.md#1-statement-and-scope),
put `D=h²−|z|²`. In material coordinates the contraction is
`e D+(e+p)|ξ′_sp|²`. In lab coordinates it is
`(ρ+p)(h−w·z)²−pD`. Since `h−w·z≥h(1−1/σ)`, the latter is at least
`(2bρ−p)h²` for the stated b. For `p≤bρ` this pays `bσ²ρ`;
otherwise the rest expression pays `q₀ b(σ²−1)ρ`. Neither estimate
divides by a vanishing load.

Write `r=|x−x₀|`, `a=√(r²+ε²)`, `s=T′−t`. The eigenvalues of
`−Hess f` are `2δ/s³`, `ε²/a³`, `1/a`, `1/a`, continuous through
the center. On `f≥0`, `s≥δ/R′`, so one may take
`M=max(2R′³/δ²,1/ε)`. The rest diagonal `(e,p,p,p)` stays positive
semidefinite under real congruence. Thus the loss is at most
`M tr S=M(2ρ+3p−e)≤M(2+3/q₀)ρ`. The compact cap fixes q₀ before
choosing k. Any integer `k≥3` with `(k−1)c>R′ M(2+3/q₀)` makes
the Hessian pairing strictly positive on `f>0, ρ>0`.

### What relative pressure buys

With unit z and `w=z/σ`, `γ²=σ²/(σ²−1)` and `ξ′_sp=0`. Hence
`ρ=e+(e+p)/(σ²−1)` and `p/ρ=(σ²−1)/(1+qσ²)`. As q tends to zero,
`e→P_c` and `S(ξ,ξ)/ρ→0`. For **any** fixed `C>0`, choose
`1<σ≤√(1+C)` to keep `p≤Cρ`. Even a strictly shorter spatial
gradient can exhibit this loss: take `w=z/h` and replace σ in the
ratio by `h/|z|` when `1<h/|z|≤√(1+C)`.

There is a weaker result for a fixed C on the patch. Positivity of S
gives `S_sp(z,z)≥(m·z)²/ρ` at positive load, while
`|m|²=(ρ+p)(ρ−e)≤(1+C)ρ²`. Completing the square yields

    S(df,df) ≥ ρ(h−m·z/ρ)² ≥ ρ(σ−√(1+C))²    for σ>√(1+C).

With trace cost `2+3C` the same argument protects `r+√(1+C)t<R`.
This leaves the full light-speed question open under that hypothesis.

### Launch and slices

Use the [local launch identity](AMT-CONE-LAUNCH.md#1-boundary-condition-and-estimate)
with the whole J locally integrable through launch and locally finite
normal traces. The positive part power extends by zero through a
neighborhood of T′. Extend smoothly in the time variable of f just
past launch, cut off outside the patch and approximate Φ in C².
The boundary term after skew cancellation is

    −⟨ρ₀,∂tΦ(0)⟩ + ⟨div j₀,Φ(0)⟩,     j₀ⁱ = trace J⁰ⁱ.

Both terms vanish. No energy flux trace enters. The positive bulk
weight therefore excludes ρ almost everywhere in the cap. Each
strict event has enough slack to choose T′ after it, then σ, R′,
ε and δ; no common k or limiting test is required. A countable
cover gives spacetime exclusion.

For compact spatial g, `d⟨ρ,g⟩/dt=∫Jⁱ⁰ ∂ᵢg dx` is locally
integrable. The absolutely continuous representatives are positive
on nonnegative tests by continuity; a cutoff dominating one on any
compact gives local mass control. These measure traces vanish on
every interior slice of the open cone by testing in small cylinders.
For initial support F this gives **containment** in `dist(x,F)≤t`,
not equality. It says nothing about uniqueness on a loaded background,
vanishing of arbitrary skew, or a front value at `r+t=R`.

### Launch control

In the rest example `∂ᵢJⁱ⁰=−λ` cancels `∂t e=λ`; spatially uniform
p and time-independent `J⁰ⁱ` give momentum conservation. The launch
term is `+λ∫Φ(0) dx`, consistent with positive bulk. Conversely,
if the cone were empty then S would vanish there; testing in a short
cylinder above any compact subset of the ball would force `div j₀=0`
there for zero initial energy. Thus the trace condition is necessary
for that emptiness. The example shows independence for arbitrary
skew only: the [PP rest slots](AMT-CHANNELS.md#force-energy-and-moving-faces)
require slip for this momentum, but `|V|²≤α c²(1−q)` forces it to
zero at regular cold launch. No PP evolution or causal admission
follows from the control or the support bound.
