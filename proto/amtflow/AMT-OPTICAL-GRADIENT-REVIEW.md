# Independent check of the optical gradient reaction

## Analytic freeze · AT23

Review [AT23](AMT-OPTICAL-GRADIENT.md), working-tree blob
`4c0fc8f30f12266c84934248e91c104b1fa02c98`. Keep its canonical
brackets, constant real γ and pure d load, with α positive. Check
the signed work exchange by differentiating the energy in time,
then test the [AT22 center](AMT-OPTICAL-CENTER.md) at release.

Independently eliminate to a single evolution equation for the
transverse perturbation on `0<q₀<1`. Test real growth for γ below
one and complex-frequency growth of the **matched** column at and
above one. Require compact, constrained original perturbations:
check whether transverse localization or zero mean removes the
obstruction. A canceled fast residue, an inadmissible initial
column or a phase-speed argument alone leaves support unresolved.
Check unloaded rest and distinguish initial matching from invariance.
Exact identities and fixed-time asymptotics only; this is a
[signal falsifier](../../.tasks/task-shatter-relativity.md), no run.

## Verdict · reaction confirmed, finite cone rejected

The completed square cancels the center deficit, but matching the
load and its first rate only suppresses the fast response by two
powers of wavenumber. Even compact three-dimensional curl data
detect that response.

### Signed exchange

Write `P=q²∇(q+χ)`, `Q=q²∇(q+γχ)`, `G=q²b` and let H denote
the energy density. The product rule gives

    H_t = div(P q_t + Q χ_t) + π π_t
          + [q(|b|²+L)−div P] q_t + G·b_t + E·d_t,
    E = d − (2d/α³) div Q.

The scalar terms cancel with AT23's `π_t` and `q_t=π`. The last
pair gives `div(E×G)` since `b_t=curl E`, `d_t=−curl G`.
Thus omitting the reaction from induction would generally leave
unpaid work. With `q=1−χ` initially, `P=0` and
`L=(γ−1)|∇χ|²`. At the center `q=1`, `∇χ=0`, so `q_tt=0`
for every γ: the added divergence contributes exactly
`2ε² tr(SᵀS)/α³`. Only at γ=1 does matching itself ensure `Q=0`
throughout. This tests the instantaneous budget, not pressure or
source fidelity.

### Elimination and the matched residue

For the x Fourier mode write `a=q₀²k²`, `l=2d₀/α³`, `h=s+lD`.
The linear electric variation is `D+la(s+γlD)`; taking the two
curls gives

    s''=−a h,    D''=−A D−l a² h,    A=a+(γ−1)l²a².

Apply `∂t²+a` to the second equation and use `h''+a h=lD''`:

    D''''+(2a+γl²a²)D''+a A D=0.

For matched data the odd derivatives through third order vanish
and `D''(0)=−A D(0)`. In particular at γ=1,
`h''(0)=−laD(0)`, generally nonzero. At `l=0` the original
second-order equations are independent waves of speed `q₀`.

For large real a and `l≠0`, the smaller squared frequency for
γ below one is asymptotic to `γl²a²` if γ is negative,
`−|l|a^(3/2)` if zero, and `−(1−γ)a/γ` if positive.
Each growth rate defeats any fixed polynomial loss of derivatives.
This is an instability test, separate from the support argument.

For γ at least one both squared frequencies are positive at real
`k≠0`. For unit matched D the time Laplace transform there is

    (p²+a+l²a²)/[(p²+λ_f)(p²+λ_s)].

The fast cosine therefore has weight
`(A−λ_s)/(λ_f−λ_s)`. Along `k=R exp(iπ/4)` the sum and product
give `λ_f=γl²a²+O(a)` and `λ_s=aA/λ_f=O(a)`. At γ=1 this
last expression tends to `1/l²`, so the weight is asymptotic to
`1/(l²a)`; above one it tends to `(γ−1)/γ`. The full multiplier
`m_t` is entire by the polynomial first-order time system, and
bounded on the real axis by continuity and the large-real-k
weights. For fixed `t>0` the fast cosine has modulus growing as
`exp(t√γ |l| q₀² R²+O(1))/2`; the slow term grows at most as
`exp(O(R))`. Neither the residue nor interference removes the
quadratic exponent.

### Compact original data without a planar plateau

Suppose a finite cone holds for the linearization. Take smooth
compact unit-integral bumps `f_n(x)` shrinking to δ and `g(y,z)`
fixed. Initialize

    δd=curl(0,0,−f_n g),    δq=−l δd_y,    δb=δπ=0.

These are tangents to exact matched starts obtained by adding a
small multiple of the curl to the constant load and setting
`q=1−χ`. The amplitude can be chosen separately for each n.
Both divergence constraints hold and the initial rates of q and
d vanish. Under the cone hypothesis transverse integration is
legitimate at every finite time. It kills all y and z derivatives
and leaves exactly the x system above with initial integrated
`D=f_n'`. Thus at fixed t the integrated responses have uniformly
bounded x support and Fourier transforms `ik m_t(k) f̂_n(k)`.

On the real axis these converge in tempered distributions to
`ik m_t(k)` by boundedness of `m_t` and unit bump mass. The
inverse transform must still have compact support. Its entire
Fourier transform would then grow at most polynomially times
`exp(C|Im k|)` by the finite-order distribution estimate on a
compact neighborhood of that support. Uniqueness of analytic
continuation identifies it with `ik m_t(k)` everywhere, contradicting
the ray estimate. The zero-mean condition costs just the factor `ik`.

This excludes even a finite slab bound on the loaded bath slice,
hence the physical η cone in any joint frame. It tests compact
perturbations of a uniform load, not formation from rest. The
linear obstruction transfers to a nonlinear finite-cone flow if
it differentiates to this evolution along these data. No such
regularity, exact ledger evolution, alternative slip identification
or changed symplectic structure is established here.
