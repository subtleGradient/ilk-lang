# Independent check of the traveling load obstruction

## Freeze ATR20 · 2026-12-13

Audit [AT20](AMT-OPTICAL-TRAVEL.md) (working blob `457bdd560d39f3bfce5842ce971313223ad12795`)
against [AT19 §3](AMT-OPTICAL-WORK.md#3-give-up-the-work-coefficient-instead)
and upstream `02617fb`. Exact analytic coefficients only under the
[relativity gate](../../.tasks/task-shatter-relativity.md). Constant inertial
bath, `c=1`, joint boosts of slice, tetrad and data. No campaigns.

Reconstruct both curl signs, canonical reaction and velocity units.
Reject if a smooth allowed coefficient or cubic term cancels both
affine probes, if either traveling sign fails the leading equations,
or if the stated velocity reading excludes the zero-rotation start.
Check the restoring and flat-speed controls, separate the two
perpendicularities, and identify any stronger source assumptions
needed for an inference beyond this family.

## Verdict · freeze `d773329`

**Pass for the specified lift and Hamiltonian.** [AT20](AMT-OPTICAL-TRAVEL.md)
at `8412a2b` matches the frozen blob. On the affine patch the wave
drives scale uniformly, but the assigned rotational load varies.
No constant restoring curvature fits both events. This excludes a
smooth extension of these leading data, not all radiation in AMT.

### Which velocity enters?

Use time in `t_p`, space in `c t_p`, and put `V=v_perp`,
`R=λ grad β` in physical units. Then `e=αV/c`, `r=αR/c`,
`b=α t_p (Ω_yz,Ω_zx,Ω_xy)=curl r` in scaled coordinates.
[PP §2](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149)
charges `(V²+R²)/(α c²)` to `1−q` at zero other loads.
Thus `α³D=e₁²+r₁²`, neither `|e₁+r₁|²` nor `e₁²+b₁²`.
The latter substitution would erase the very test: on a null wave
it would let `V″(1)=α³/2` fit every profile.

[PP §1](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L100)
calls the components orthogonal. Interpreted as pointwise `V·R=0`,
this excludes the patch (`e₁·r₁=−σff′`) and even persistence after
release (`∂t(e₁·r₁)=4f′²` initially for the paired data).
[PP's determinant condition](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L365)
instead pairs slip with **vorticity**. That weaker reading and
`grad l·grad β=0` both hold. The scaled radius squared times `b₁²`
is `(f/f′)² f′²=f²` at the probes; at release use R directly.
[Lean theorem 13a](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L911)
assumes the scalar relation with a supplied radius. It supplies
neither a radius at zero gradient nor evolution for R.

### Signed propagation

Suppress order subscripts. With `A₀y=−e_y, A_xy=−b_z`, raised
divergence and closure give `∂t e_y=∂x b_z`, `∂t b_z=∂x e_y`.
Both sides are respectively `f″` and `−σf″`; the outgoing flux
`−e×b=σ f′² x̂` checks direction even where second derivatives
vanish. The paired solution starts at `r=b=0, e_y=−2f′` and
separates for compact f. Induction only fixes `curl(ṙ−e)=0`;
setting the difference to zero is a choice.

As in the [channel audit](AMT-CHANNELS.md#L175), the **printed**
[PP §13.1 pair](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1854)
has both signs reversed in these components. Keeping r,b and
negating e solves that pair with `ṙ=−e` and flux `+e×b`.
All load and reaction squares survive. Reversing only one sign
gives `e_tt=−e_xx`, failing on the taper. This is a bath-frame
test of the leading η-null phase; joint boosts preserve its null
covector and the bath contractions, not a claim about finite loads.

### Reaction and cubic terms

Write `π=ε²p+o(ε²)`, forced by `q_t=O(ε²)` and positive A₀.
Let L,M denote coefficients evaluated on the leading d,b in
AT20's two extra energy terms. Put `K=V″(1)` and
`S=(a′|d₁|²+c_b′|b₁|²)/2` at rest. Canonical variation gives

    −D_t = A₀p + L,
     p_t = −ΔD/A₀ + KD − S + div M,
     (∂tt−Δ)D + A₀KD = A₀S − ∂t L − A₀ div M.

The divergence enters p with a plus by integration by parts.
The q derivative holds **d**, not e, fixed. Kinetic and gradient
coefficient derivatives multiply squares of order four. In a
homogeneous isotropic parity-even bath L is a combination of
`d²,b²`, M a multiple of `d×b`; even constant anisotropic
quadratic maps have zero derivative on the open affine patch.
For `(q−1)` coupling, isotropy and parity leave only the two
squares. Pure skew cubics have no direct scale variation and
cannot change first-order skew. This count uses only the listed
local variables: e.g. `π d·r` with an independent r would give
`∂t(d₁·r₁)=f′²` there. The cubic conclusion cannot simply be
extended to that larger state.

For `a c_b=v²` with both coefficients one at rest, `S=v′(1)f′²`.
The ledger depends on one null argument so its wave operator is
zero. The two left-minus-right residuals in units `A₀/α³` are
`2K−α³v′` and `5K−α³v′`. Subtraction forces `K=0`, then `v′=0`;
these suffice only for this traveling coefficient test. At `v=q`
the [AT19 restoring control](AMT-OPTICAL-WORK.md#4-give-up-the-printed-energy-instead)
gives `(0,+3α³/2)` for either direction or amplitude sign.
Zero data give zero. No energy prefactor enters.

Finally, [Cavitation Mechanics](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L167)
assigns photons zero static depletion. That differs from charging
these waves instantaneously; setting D to zero alone would still
leave the nonzero reciprocal drive at `v=q`. Neither this drive
nor the canonical scale block follows from the weak PP wave pair.
