# Independent audit of signed shear recovery

## Analytic checks · AT30

Review the [AT30 freeze](AMT-MEMORY-JETS.md#freeze-at30) at `405cbc2`
and its working derivation. Use exact identities only. Check the full
third differential and its kernel, exhibit a component separating the
[AT29 pair](AMT-MEMORY-CENTER.md), and compare the best uniform pairwise
exponent with the modulus at rest. Test whether identifying transport
alone suffices without quadratic load control. Trace the clock, strain,
initial state and support needed for [R1](SC1-RELAX.md). No campaigns.

## Verdict · conditional pass

[AT30](AMT-MEMORY-JETS.md) recovers the central R1 stress from a
continuous history of third spatial jets. Order three is necessary in
the worst case for this reader class. The cube-root exponent is sharp
**between records**, even arbitrarily close to rest. Neither the
material identification nor physical admissibility follows from this
inverse. Checks frozen in `3d63344`.

### Recovering a matrix, including singular directions

Use the [PP symmetric image](AMT-FRAME-RECOVERY.md#1-exact-inverse-and-image-test)
in the given bath, not arbitrary symmetric data passing the determinant
test. The mixed-index eigenvalues are `q,1/q,1/q,1/q`, so the positive
determinant branch is correct. Write `m=M₀·`. For a stationary center
at positive load, `∇m=−(1/q−q)J`; derivatives of the coefficient
multiply zero. At zero load, `∇D=0` and `∇²(1/q−q)=2H`. Leibniz gives

    m'''[a,b,c] = −2(H[a,b]Jc + H[b,c]Ja + H[c,a]Jb).

In particular the sign and factor `−6` are correct. If `H≠0`, choose
`H[n,n]>0`, recover `Jn` from the pure derivative, then recover **every**
`Jc` from `m'''[n,n,c]`, even for `c` in the kernel. Thus quadratic
control is stronger than needed for uniqueness at nonzero curvature.
It justifies the simpler pure-direction rule and closes `H=0`: the
minimum of `D−κ|v|²` gives `H≥2κJᵀJ`, forcing `J=0` then.

For a control dropping only the lower bound in the abstract reader,
keep the material axis but set `D=|v|⁴` on the AT29 motions. The axis
is still visible wherever `v≠0`. Yet `M−η` starts at order four and
the odd block at order five. Third jets miss the signed stress. This
is not the positive velocity ledger with the bath sum imposed.

### Sharp order and two different conditioning questions

For the stated quadratic reader put `b=a g′(t)` with g the AT29 bump.
On the x axis `v₁=bx`, `D=b²x²` and
`M₀₁=−2b³x³+O(x⁵)`. The signed difference of `∂₁³ M₀₁` is `−24b³`.
All mixed time derivatives of the lower spatial jets agree: the even
blocks agree as fields near the center and the odd block has no lower
terms. Since `g′` is not identically zero, the sup third-jet distance
is `Θ(a³)`. In contrast the difference of release stress contrasts is

    −(8αa/τ) ∫₀ᵀ exp(−(T−t)/τ) g(t) dt + o(a).

Indeed at rest the trace-free first variation obeys
`τ δγ̇+δγ=2g δS`, and at return `δσ′=−α δγ`. The coefficient is
nonzero for positive α and finite positive τ. Even a full terminal
field during the supported return cannot distinguish these records.

Take ε to be the sup norm of differences through spatial order three
in fixed units over a fixed interval, with both centers unloaded
throughout. For bounded compatible jets, `Δh` and `Δ(hJn)` are
`O(ε)` by the determinant and mixed block respectively. Putting the
larger curvature in front of `Δ(Jn)` therefore bounds their product
by `O(ε)`, while that curvature is at least `κ|Δ(Jn)|²/2`. This proves
the matching pairwise bound without dividing by zero. **Against the
constant rest record**, `H=O(ε)` directly gives `J=O(√ε)`. This too
is sharp: `∂₁²M₀₀=2b²` for the example, so its distance to rest is
`Θ(a²)`. No such estimate here covers arbitrary sample noise or a
change of load stratum.

### What makes it mechanical

* [PP's pressure ledger](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149)
  bounds the squared norm of the common-bath sum by `(1+2α)D` by
  Cauchy–Schwarz, using the direct rotational velocity norm. The
  [wedge replacement](AMT-FRAME-RECOVERY.md#L96) has extra hypotheses.
  Equating that sum to transport and transport to the metric axis
  requires additional input. For example, a fixed bath axis with
  `D=|v_material|²` would discard the sign at **all** orders.
* In the flat baseline the central proper clock is bath time and
  `h_body=F⁻¹(I−vvᵀ)F⁻ᵀ=F⁻¹F⁻ᵀ` there. Integrate `Ḟ=JF` from I,
  retaining rotation, and start R1 at `γ=I, χ=0` (zero memory strain,
  not a zero metric). The [stress](SC1-RELAX.md#L113) uses
  `s^(2/3)Fγ⁻¹Fᵀ`. On compact regular ranges the coupled ODE and
  this output are smooth; Gronwall bounds stress differences by a
  constant times `∫|ΔJ|dt`, transferring both estimates. A joint
  boost must carry the bath derivative directions too.
* [AT29](AMT-MEMORY-CENTER.md#1-a-timelike-closed-motion) supplies
  a controlled motion with support `∂μT^{μν}`, not free evolution.
  In particular `s=1` with residual shear gives `b_mean>P_c` under
  R1. A separate full mean-pressure ceiling would exclude that
  witness. The inverse supplies neither the support nor a phase law
  or [relativistic admission](../../.tasks/task-shatter-relativity.md).
