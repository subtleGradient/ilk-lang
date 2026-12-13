# Independent check of directional mechanical decay

## Analytic freeze · AT79

Audit [AT79](AMT-DIRECTION-DECAY.md) against the constrained
[AT54 equations](AMT-DIRECTION-LOCAL.md). Try to break the estimate
at zero density contrast with a nonzero field, and at zero field
with nonzero field gradient. Check the equilibrium derivative after
electric inversion, the full stress including reference gradients,
and the shear equation in a moving frame. Require a uniform real
symbol bound and a vanishing cutoff error without a spacetime energy
assumption. Separate translated limits from decay of the original
field. Analytic only; no admission or campaign.

## Verdict · passes with a fixed rest-frame convention

Use the rotation-free boost from the bath as the smooth rest triad
in the hypotheses, or any fixed smooth choice depending on w with
bounded derivatives on the patch. This matters for the **component**
bound on ∂A. An arbitrary spacetime-dependent rotation can hide a
large derivative of a physical direction: in a co-rotating frame a
rotated anisotropic matrix has constant entries. In that convention
one would need the connection terms too. All estimates below use the
boost choice. The conclusion concerns norms, independent of that choice.

### Equilibrium and the two vanishing tests

The [mobility](AMT-ENTROPY-EXCHANGE.md#3-close-the-energy-projection-including-anisotropic-relaxation)
has Q zero exactly when `G_B` is proportional to `B⁻¹`, hence Z zero.
The exponential maps the traceless symmetric tangent isomorphically
onto the determinant-one tangent at B. For a traceless symmetric
test X, differentiating **before** inserting `d=L⁻¹E` gives

    0 = (α n²/2) exp(C):X − (|d|²+|b|²) C:X
        + (h/2)(d⊗d+b⊗b):X
        + κ h² b·ax[M,Dexp(C)[X]].

Here the bracket inside ax is the commutator. After substitution
call this covector Φ(C). At zero material and field deviation its
C derivative is `α I/2`. On the compact A range the inverse of
`∫₀¹ Φ_C(sC) ds` is uniformly smooth for small arguments by continuity.
Thus `C=−(∫Φ_C)⁻¹ Φ(0)` at a root. Using the smooth implicit root in
the coefficients gives **exact** smooth contractions of `h K K` and
`h² K`. Differentiation costs at most `O(z²)` in U, `O(|h|z)` in K,
and `O(|h|z²)` in A, with `z=|h|+|K|`. In particular:

* At h zero, C vanishes even in a wave, but ∂C can contain `K K ∂h`.
* At K zero, C vanishes but `h² ∂K` can remain for anisotropic M.

Both fit (1) of [AT79](AMT-DIRECTION-DECAY.md); assuming C identically
zero on the whole production-free set would miss both tests.

### Momentum and kinematics

Check the conserved tensor directly, avoiding label gradients. Write
`q=(h,C)` and count factors with smooth coefficients. In the
[rest stress](AMT-ENTROPY-COMMUTATOR.md#2-the-required-change-in-work)
subtract mechanical and vacuum tensors. Since `L⁻¹−I=L⁻¹(I−L)`,
the remaining energy, mixed flux and dyadic terms have factors
`q² K²` or `h² C K`. The density derivative adds `q K², h C K`;
the B reaction adds `q K², h² K`. The [directional reaction](AMT-REFERENCE-DIRECTION.md#2-uniform-derivatives-and-reciprocal-work)
has `h² C K`: varying M commutes with the identity part of B.
Its fourth moment and first A derivative are bounded by smoothness
on the compact positive range. Boosting preserves these orders.
Consequently the entire remainder has form `q K² + q² K` in this
factor notation. Differentiate first, then use `|q|≤c|h|`:

    |∂T_rem| ≤ c δ² (|∂U|+|∂C|) + c |h| z (|∂K|+|∂A|).

For vacuum stress the closed-form identity gives a divergence of
size at most `c |K| |div K|` with indices raised by η. The constrained
gauge equation replaces div K by a constant times the divergence
of the effort correction `q² K + h² C`. Multiplication by K after
differentiation fits the same bound, including derivatives of the
boost. There is no isolated `K ∂K` forcing. This step requires the
full gauge constraints of the original solutions.

The mechanical mixed and spatial linear parts are `(m+1)w` and
`h I−α C`. On Q zero, entropy balance is exactly `div(nu)=0`.
The [projected shape rate](AMT-ENTROPY-COMMUTATOR.md#1-what-is-added-and-what-is-recoverable)
at identity is twice the trace-free symmetric velocity gradient.
Projection changes the bath gradient by `O(|w||∂w|)`; the triad
rotation acts by commutator on `B−I`, costing `O(|C||∂w|)`.
The remaining material derivative costs `O(|∂C|)`. Substitution
therefore gives (1) almost everywhere, without second derivatives.

### Compactness, symbol and window

The [relative current expansion](AMT-DIRECTION-RETURN.md#2-positive-quadratic-form-at-nonzero-speed)
has positive quadratic density and quadratic flux since `(d,b)` and
K are uniformly equivalent here. With speed bounding flux/density,
the shrinking-ball boundary term is nonpositive. Increasing the
initial radius at each fixed end time gives the slice bound and
then finite future production since Θ is bounded above and positive.
Thus late translated boxes have vanishing production. Uniform
Lipschitz compactness passes the algebraic Q and currents locally;
the projected first-order rates pass by strong coefficient and
weak-star derivative convergence. No derivative convergence in norm
or spatial tightness is needed.

For an explicit symbol check normalize `ω²+|k|²=1`, write r for
the norm of the three rows on a complex amplitude `(h,w)` and
`a=m+1≥1`. If `|k|≥1/2`, the shear row gives `|w|≤2√2 r`
and momentum gives `|h|≤2(r+a|w|)`. Otherwise the time diagonal
of the first two rows has least singular value at least `√3/2`
and their spatial perturbation has norm at most `1/2`. This covers
the acoustic cone and both axes. Plancherel applies to compact H¹
cutoffs of the Lipschitz limit.

For `Y=χU`, `P=‖U ∂χ‖₂` in spacetime, the product rule gives
`‖χ∂U‖₂≤‖∂Y‖₂+P`. Spatial Hölder and homogeneous Sobolev give
`‖z χh‖₂≤c sup_t ‖z(t)‖₃ ‖∂Y‖₂` after time integration.
The cubed supremum is at most `cδ E₀`. Hence

    ‖∂Y‖₂ ≤ c[δ+D₀(δ E₀)^(1/3)] ‖∂Y‖₂ + c(1+δ)P.

After absorption, `P²≤c R⁻² (4R) E₀` suffices on every fixed
interior box. Thus U is constant, spatial L² makes it zero, and
the equilibrium estimate removes C. Translations to any sequence
of late mechanical peaks would contradict this at the origin.

### Scope

This proves uniform mechanical decay for the stated small, global,
regular solutions in three spatial dimensions, for either mass.
It gives neither an integrated decay rate nor control of accumulated
reference distortion. With U and C zero the limit has static A and
free K. For example take magnetic data the curl of a compactly
supported vector potential equal to `(-y,x,0)` near zero and zero
electric data. These smooth vacuum data give a complete finite-energy
wave nonzero at the origin. This tests only the limiting inference;
it does not construct repeated late peaks in one solution. No
conclusion about gauge decay, strong states or physical admission
follows from this estimate alone.
