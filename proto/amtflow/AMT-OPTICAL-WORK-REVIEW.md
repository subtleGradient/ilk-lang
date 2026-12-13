# Independent review of AT19: homogeneous slip work

## Analytic freeze · 2026-12-13

Review [AT19](AMT-OPTICAL-WORK.md) working blob `3225d36` after `ab00e80`.
Use exact identities in the supplied inertial bath, constant positive N,
κ and α, `0<q≤1`. Reconstruct the source coefficients and signs, including
what must be assumed to compare face powers. Test stationarity at fixed
displacement against prescribed slip, then release each normalization
separately. Derive momentum flux from local balance before specializing
to uniform fields. Check the restoring control by curvature, energy and
endpoint motion; seek a failure starting on the ledger. A coefficient,
sign or admissibility mismatch defeats the corresponding inference.
Mathematical falsifiers only; no campaigns or [physical admission](../../.tasks/task-shatter-relativity.md).

## Verdict

**The conditional obstruction holds.** The face power fixes too little
energy, and scalar pressure cannot remove the directional stress. The
control potential restores uniform equilibrium but fails even on initially
matched transverse data with zero scale rate. The last test below does
not require a kick or an endpoint prescription.

### Which coefficient is sourced?

At the [source pin](RELATIVITY.md#source-distinctions-at-upstream-02617fb),
[PP 151–155](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L151)
gives `P_shear=ρτ|V|²/2` for zero rotational velocity. This uses the
velocity itself, not a value assigned to an undefined wedge quotient.
With `P_c=ρτ c²/2` and [the matrix](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L191),
`1−q=|V|²/(αc²)=|e|²/α³`. The [ordinary deviation](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L250)
therefore has energy `P_c|e|²/α³` and spatial block `P_c(1/q−1)I`
at b=0 in the metric rest frame.

In [first-index flux conventions](AMT-WAVE-CURRENT.md), outward work
per area is `P_c n_j A^{ji} V_i=−(c P_c/α)n·(e×b)`. A right mover
`b=−n×e`, `e·n=0` gives positive power. Comparing with `−c N e×b`
at leading order gives `N=P_c/α` **if this is the entire quadratic
work flux**. Uniform pure slip has b=0 and cannot measure N itself.
[Lean 120](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L5889)
checks a contraction, not that identification. The linear energy column
is a separate flux.

### Stationarity and the two releases

Uniform curl evolution fixes d,b; it does not impose a rotational
velocity lift or prepare a nonzero harmonic mode from rest. At fixed d,
b=0, unconstrained equilibrium sets both `H_q` and `H_π` to zero.
For `e=x n`, put `y=n·d`. Then `H_eq′=x y′` even if d has transverse
components. Integrating from cold rest gives
`H_eq=x y−∫₀ˣ y(s) ds=x²/2+o(x²)` since `y=x+o(x)`.
The ratio to printed energy tends to `α²/2` at the work normalization
(one part in 37538 for α=1/137). This compares neighbouring equilibria,
not work done by the unforced homogeneous evolution. An active constraint
reaction or an additional changing charge invalidates the derivative
argument unless its work is accounted for.

* Keep printed energy: `N=2P_c/α³` and exact matching forces `y′=1`
  away from zero. In the separated family `y=x/a` so a=1 on the swept
  interval, π=0 and `V′=0`. At fixed d the whole interval is neutral.
* Keep work instead: for a=q the fixed-d potential is
  `U=q|d|²/2+V`. Substitution of `|d|²=α³(1−q)/q²` **after**
  differentiating gives `V′=−α³(1−q)/(2q²)`. Equivalently vary
  `U−e·d=V−|e|²/(2q)` at fixed e; varying `V+|e|²/(2q)` there would
  reverse the force. Integration from one gives
  `V=α³(1/q−1+log q)/2`, hence `U_eq=α³(1/q−1+log(q)/2)`.
  `U″=α³(2−q)/(2q³)>0` and `U′` runs from negative infinity to
  `|d|²/2`. An interior minimum has `ω²=q U″/κ`. At d=0 the minimum
  is at the upper endpoint. Since `q_t²=2q(H−U)/κ`, finite homogeneous
  energy excludes zero, and an inward kick from one returns with the
  opposite speed (simple lower turning point, integrable travel time).

### Momentum flux before taking the uniform limit

Write `g=∇q`, `h=q² b/a`, `W=(e·d+h·b)/2`, `C=q²/A`,
`S=Aπ²/2+C|g|²/2+V`. In [AT18 units](AMT-OPTICAL-SCALE.md), expanding
`(−d×b)_t=(curl h)×b−d×curl e` with both divergences zero gives

    (−d×b)_t + div(W I−d⊗e−b⊗h) = −W_q g.

Using `π_t=div(Cg)−S_q−W_q`, `g_t=∇(Aπ)` and symmetric spatial
derivatives of g gives

    (−πg)_t + div(C g⊗g + (π S_π−S)I) = W_q g.

Thus the potential enters with a minus sign. For uniform stationary
pure slip the parallel and perpendicular fluxes divided by N are
`−a|d|²/2−V` and `+a|d|²/2−V`. Their difference survives any isotropic
background. Uniform conservation alone would not determine this stress;
the contradiction concerns this translation current.

### A matched-data falsifier for the restoring control

On an interior patch take smooth `0<q(z)<1` with a nondegenerate local
minimum. Initially `e=E(z) x̂`, `E=√(α³(1−q))`, `d=e/q`, `π=b=0`.
Both divergence constraints and `div e=0` hold. All other ledger loads
start at zero. Define `R=1−q−|e|²/α³`; initially `R=R_t=0` everywhere
since `d_t=q_t=0`. At the minimum `q_z=E_z=0`. The local wave force
cancels `V′`, leaving `π_t=κ q q_zz`. Induction gives `b_t=E_z ŷ`.
Consequently at that point

    q_tt=q² q_zz,     d_tt=q E_zz x̂,     2E E_zz=−α³ q_zz,
    R_tt=−(1+2(1−q)/q)q_tt−2q² E E_zz/α³
        =−2q(1−q)q_zz < 0.

For sufficiently short positive time the slip alone exceeds available
load; adding nonnegative rotational or bulk loads cannot repair it.
Constant q gives the stationary control. This is a local test of the
proposed equations, not a claim of global Clebsch realizability or a
failure of every constrained completion.
