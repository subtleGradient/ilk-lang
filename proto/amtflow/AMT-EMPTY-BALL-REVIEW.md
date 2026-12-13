# AT3 · independent empty-ball review

## Freeze

Review [AT3](AMT-EMPTY-BALL.md), working blob
`78a25ec212a5f38062a1828e1317a9f2d3cadacf` after `12cadb1`.
Reject if the pinned slots give the wrong sign after raising, if a
coordinate Hessian direction escapes the annulus estimate, or if a
weak jump or support boundary leaves an uncontrolled term. Test the
connection claim separately against a non-volume-compatible trace
and free-index torsion. Require loaded and rank-deficient controls
and distinguish a positive initial trace from assigned slice data.
Exact identities and inequalities only; no physical admission.

## Verdict

**Pass for the flat current and the relative-source estimate.** Read
“with smooth positive volume density” as **preserving** that density.
Mere existence of a density does not justify the connection step.
The counterexample below concerns that step, not existence of a pulse.

### Which current?

At [the pinned source](AMT-CHANNELS.md#source-and-assumption-ledger)
`02617fb` (subtree `7b8736a`), take the
[linear deviation](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L230)
and the [displayed translation balance](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L996)
as hypotheses. Translation invariance of a law does not make every
field homogeneous as the intervening prose suggests. This test extends
that flat balance to finite amplitude; it does not include the
hyperelastic correction at line 244. [Lean's divergence](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1175)
differentiates supplied entries without raising.

With `η=diag(−1,1,1,1)`, future unit u, `q=α_s²` and constant
`P_c>0`, [the covariant definition](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L655)
gives, after subtraction and raising **both** slots,

    sym J/P_c = (1/q−1)η + (1/q−q)u⊗u.

Thus in the rest frame the time entry is `1−q`, spatial entries
`1/q−1` in these units. Raising reverses both mixed signs of
[the rest slip pair](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L846);
it stays skew. No sign choice for a skew wedge affects the test.

### Weak test and controls

Test first-index divergence with the covector `∂νφ`. This gives
`∫S:D²φ=−∫f^ν∂νφ` without differentiating any frame or load.
On a closed ball compactly inside the domain, boost singular values
are `1,1,γ(1±|v|)`; the last two multiply to one. Congruence of
`diag(e,p,p,p)` therefore gives AT3's `a,b` for `0<q₀≤q≤1`,
`γ≤G` on the loaded set. No lower bound on positive e is needed.

For `d=R²−|X|²>0`, using **all four coordinate squares**,

    Dφ = −2k d^(k−1) X,
    D²φ = 2k d^(k−2) [2(k−1)XXᵀ − d I₄].

The tangential eigenvalues are negative. The radial contribution
dominates them on `r≤|X|<R` if
`2(k−1)a r² > 4bR² + L R³`, since `d|X|≤R³` and `|f|≤Le`.
Inside r both terms vanish a.e. For integer `k≥3` the zero extension
has continuous second derivatives; mollification inside the domain
converges uniformly through order two. Local integrability suffices,
including jumps satisfying full weak balance. A separately stored
surface stress is outside this argument. Zero integral forces zero
load a.e. on the enlarged ball. At a limit point with interior ball
of radius `3δ`, choose an empty center within `δ` and expand to `2δ`
if needed. Connectedness and a countable subcover give the a.e.
conclusion. Full support does not imply positivity a.e.

* Constant loaded S passes: the Hessian integrates to zero, with
  negative contribution near the center. For null dust, `k·∂f=0`
  by translation and `dt−dx` annihilates k. Even weighting by
  positive lab energy gives no coercivity. This is a control outside
  the PP constitutive class.
* In a finite release slab cut off spatially beyond the support of
  the whole current. The energy equation gives constant integrated
  `J⁰⁰=e+(e+p)(γ²−1)` distributionally. A positive one-sided trace
  contradicts an empty slab; arbitrary values assigned at release
  do not. An empty spatial slice alone is not a spacetime ball.
* Vanishing slip and `λDβ` require the [positive velocity ledger](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149)
  with `α>0`. For regular fields, wherever λ is nonzero, `Dβ=0`;
  inside its zero set `Dλ=0`, and continuity handles the boundary.
  Thus the projected wedge vanishes even without assuming integrable
  rest slices. The weak current test alone says nothing about skew
  on an unloaded patch.

### Connection stress test

Write `B_λ=Γ^μ_{μλ}`. For the same contravariant deviation and a
smooth positive density w, covariant conservation gives

    ∂μ(wJ^{μν}) = −w Γ^ν_{μλ} J^{μλ}
                   + w (∂λ log w − B_λ) J^{λν}.

With symmetric lower slots and `B=d log w` only S contributes.
Local boundedness of Γ and the upper quadratic bound give a source
bounded by a constant times `we`, precisely the weight for `wS`.
This includes a smooth Levi-Civita connection. A bounded contraction
of S alone also passes directly.

On a bounded coordinate box take only `Γ⁰_{01}=Γ⁰_{10}=y` nonzero
in `(t,x,y,z)`. This is torsion-free but `B=y dx` is not closed;
no such w exists. The trace term can see `J¹⁰` including slip,
which scales as `√e` for pure small slip at rest. Conversely even
with zero trace, `Γ²_{01}=−Γ²_{10}=1` alone couples to `2A⁰¹`.
Neither boundedness nor torsion freedom by itself supplies the
relative estimate. Changed raising, background exchange and
unbounded front states need separate arguments.
