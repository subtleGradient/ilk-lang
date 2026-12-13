# Independent challenge · does causal incremental feedback have to be constant?

**Verdict: yes under the full-domain hypotheses.** Gauss subtraction
helps the exclusion, not the proposed escape. Even an arbitrarily
small *one-sided* sequence of isotropic strains at each field suffices.
The conclusion applies to the dependence on the six field values
in the stated factorized action. It does not exclude a nonconstant
response on a finite operating domain, or establish that every
nearby strained state can be launched from the zero-strain sector.

**Stronger local result:** if small uniaxial strains are admissible,
the reciprocal longitudinal light gap is concave on each Maxwell
null segment where the gap is positive. This bounds the response
slope even when one does not assume unbounded fields.

## Freeze N-review · 2026-12-12

Test the conjecture for `ℒ=−e_SC1−g F:F/4+D f(E,B)`, smooth in a
regular comoving frame, with the [G1](LAW-GRADIENT.md) cold increment.
Attempt to defeat null-line convexity with the Gauss constraint,
anisotropic electric and magnetic response, moving frame, material
mixing, characteristic degeneracy and restricted admissible jets.
Require the physical reduced symbol, not positivity on a gauge direction.

* At fixed field derive a light test under arbitrarily small compression
  and rarefaction. Independently test the stronger longitudinal mixed
  condition `G f″ ≥ 2(f′)²`, `G=w₀−(1−f)k₀`, along a Maxwell null
  line, including a nonzero longitudinal field correction.
* Check exact Hessians with both masses, both strain signs, a moving
  frame and nonzero crossed background. Try a smooth bounded saturation,
  a null-affine invariant, and a finite-domain counterexample. Separate
  an everywhere theorem from a pointwise domain stop and field-only
  operation. Require an explicit span and a compact weak-entry
  construction for arbitrary field values, or identify the obstruction.
* Constructed analytic and rational controls only. No admission from
  samples, no claim that Maxwell focusing prepares arbitrary strain.

## Extension freeze · uniaxial challenge

After the initial three exact groups, test the stronger condition
`G f″ ≥ 2 k₀(f′)²` when the neighbourhood includes uniaxial strain
parallel to propagation. Compare the uniaxial shape energy to its
quadratic Taylor coefficient independently and construct a threshold
case satisfying the isotropic mixed bound strictly but failing the
uniaxial bound. Use both signs, both masses, rational cube stretches
and a locally affine-plus-quadratic response. This is a new necessary
test, not an assertion of sufficiency for any direction set.

## The adversarial cases

Use `−+++`, `g>0`, `α=1/137`, `w₀=m+1` at zero heat, and
`k₀=1+4α/3`. Assume the [G1](LAW-GRADIENT.md) material, compatible
label gradients and independent closed two-form, with the interaction
`D f` in place of `D Q`. Check the frozen variational principal
symbol; algebraic R1 transport does not enter at nonzero rest-frame
phase speeds. The field arguments are pointwise components, not
derivatives of F. Allow any `C²` f, including electric–magnetic
mixing and dependence on a material direction. A directional law
needs physical axes, not a choice of coordinates masquerading as
material structure. The proof works for a smooth label-tied tetrad;
an independently evolving director with new principal couplings
needs its own constraint analysis.

### 1. Can the material frame or an instability remove the upper bound?

At undeformed relaxed rest `D=D_Ψ=0`. Thus neither frame variation
nor field–label mixing survives in the Hessian except `f D_ΨΨ`.
As in [the exact rest symbol](LAW-G1-FOCUS.md), the squared speeds
are `1` for both field modes, `(1−f) α/w₀` for shear and
`(1−f) k₀/w₀` for longitudinal displacement. Hence

    1−w₀/k₀ ≤ f < 1,           G = w₀−k₀+k₀ f ≥ 0.

The strict upper sign uses strong hyperbolicity: at equality the
compatible gradient/rate equations have a zero-speed Jordan block.
Even the weak bound `f≤1` suffices for the main argument. If “causal”
means only *real* characteristics are checked for speed, an imaginary
mechanical mode does not justify the upper bound. Require real
propagation, or use the stronger mixed argument below. Knowing only
that the zero-strain solution itself is smooth would not suffice.

### 2. Could the negative direction be pure gauge?

Fix any finite rest field `Z=(E,B)`. Use a unit n and `p⊥n`,
and write `w=(p,n×p)`, `l=(n,0)`. At phase speed +1 these are
the field jets from a transverse potential and a longitudinal
electric amplitude. Reversing n covers the other magnetic sign.
There are two independent ways to do the test.

* **Temporal gauge.** At speed t near or above 1, `A₀=0` fixes
  the gauge of that Fourier mode completely. Keep all three spatial
  potentials. The missing field equation follows from contraction of
  `ξ_μ δH^μν` with `ξ_ν` and `ξ₀≠0`. The symmetric pencil has
  positive leading matrix near the chosen rest jet by continuity
  from `diag(w₀ I₃,g I₃)`. If there is any negative direction at
  t=1, an eigenvalue must pass through zero for some `t>1`. This
  gives a genuine characteristic satisfying Gauss. The trial vector
  itself need not solve Gauss at 1. No assumption about positivity
  of a singular four-potential determinant is needed.
* **Gauss elimination.** At zero label amplitude choose transverse
  spatial potential and an auxiliary longitudinal electric variable.
  The Maxwell transverse light entry is exactly zero. Write
  `f_{uv}=uᵀ f_ZZ v` at fixed frame. The physical trial entry is

      D f_ww − D² f_wl²/(g+D f_ll).

  The pivot is positive for small enough strain at **each** fixed
  field; no global bound on derivatives is needed. This correction
  has the subtractive sign exactly. Even a nominally zero null
  curvature can fail if `f_wl≠0` and the frame arguments are fixed.
  Eliminating mechanical variables as well would change the test;
  a material variation is physical, not a gauge constraint.

On isotropic strains `s=1+h`, `D=h²/2`. Take `h→0` through any
nonzero allowed sequence keeping comoving field components fixed
or converging to Z. Dividing the pure field entry by D gives
`f_ww≥0`. Derivatives of the frame do not enter since the trial
variation changes only F. An anisotropic f gives the same conclusion
in any regular material basis with the same limit. A singular
rule choosing axes by a repeated strain eigenvalue could invalidate
smoothness at rest; that is not a smooth implementation of this law.

Thus `f(Z+λw)` is convex on each complete physical null line. A
nonzero slope at any point violates the uniform upper bound in
one of the two directions by the tangent-line inequality. Finally
the six directions `(e_i,±e_{i+1})` with cyclic indices span the
six field coordinates by sums and differences. Each is realizable
by a Maxwell wave. Therefore `∇_Z f=0` on the full field space.
The remaining constant rescales the incremental elastic energy;
it does not produce reciprocal field feedback. Requiring the
original unloaded SC-1 coefficients further sets that constant to
zero. No invariance under electric–magnetic duality was assumed.

### 3. What if the pure field curvature is positive?

Let primes denote differentiation along w. Add a unit longitudinal
label amplitude at light speed along n. At isotropic strain
`s=1+h` its D variation is `s(s−1)=h+O(h²)`; all smooth frame terms
in the mixed entry come with D. The two-amplitude **unreduced**
temporal-gauge light minor has leading entries

    [ G+o(1)       h f′+o(h)          ]
    [              h² f″/2+o(h²)     ].

Gauss changes these entries by `O(h²),O(h³),O(h⁴)` respectively:
the material coupling to l is `O(h)` and the field coupling `O(h²)`.
Taking the determinant before passing to the limit gives

    G f″ ≥ 2(f′)².

This avoids dividing by a possibly vanishing mechanical gap G.
In particular `G=0` forces `f′=0`. A null-affine term such as
`E·B` has zero null curvature, yet its variable coefficient D
destroys the usual boundary-term escape wherever `f′≠0`.

For a neighbourhood admitting `P=I+h nnᵀ` at frozen memory,
`D=k₀ h²/2+o(h²)` and `D′_label=k₀ h+o(h)` by the longitudinal
acoustic form. The time variation of D is zero at each static
background. Equivalently `s=1+h`, `2Φ=s^(−4/3)+2s^(2/3)−3`.
The determinant now requires

    G f″ ≥ 2 k₀(f′)²,       or       G G″ ≥ 2(G′)².

This uses frozen jets, not an assertion that uniaxial elastic
strain with R1 is stationary. At `G>0`, `H=1/G` therefore satisfies
`H″≤0`. If both distances `L₋,L₊` along the allowed line from the
test point are available with G positive, positivity below the
tangent line implies

    −1/L₋ ≤ G′/G ≤ 1/L₊ .

For example a positive slope bounds the allowed forward distance
by `G/G′`. A positive component of G cannot approach zero at a
finite endpoint interior to the field domain: H would blow up
above its finite tangent. On an entire line either G vanishes
identically or H is positive concave on the whole line and hence
constant. This is a second global proof even without invoking the
mechanical upper bound on f. It uses the stronger strain premise.

## Is the full field space physically required?

**Arbitrary point values can be aimed at by weak incoming fields.**
At rest the free Maxwell restriction still holds since `D=D_Ψ=0`.
For desired values `U,V` choose a smooth radial cutoff η equal to
one near zero and zero outside a ball. At focus set

    E₀ = curl [η(x) U×x/2],       B₀ = curl [η(x) V×x/2].

These are compact, divergence-free, even in x, and equal U,V on
an open ball. There is no requirement `E·B=0` or `|E|=|B|` on
the background. If zero total momentum is required, add a distant,
disjoint translated copy with B reversed. The first packet's
integrated momentum P is canceled by the second. Intrinsic angular
momentum about each center vanishes by parity; put the separation
parallel to P (arbitrary for P zero) to cancel the orbital part too.
The original target ball is untouched. All charges vanish and
excess energy is finite.

Apply the [sphere formula](LAW-G1-FOCUS.md) to the two initial
fields with velocity data `−curl B₀, curl E₀`. Each term is uniformly
`O(1/|t|)` at large negative times by compact support and the
spherical cap estimate. The same holds for any fixed number of
derivatives. At fixed final values, shrinking the prepared profiles
scales energy as length cubed. Thus neither charge nor a small
pointwise launch cap enforces a finite accessible field ball if one
demands regular evolution of **every** such preparation. Entry
into a certified region additionally requires a genuine weak-field
neighbourhood of the law being tested; C2 itself is G1-specific.

This is **conditional reachability**. If there is an earlier physical
exit, a launch restriction on bandwidth or global norm, a field-value
boundary, or a new phase, the argument does not certify arrival.
The waves do not prepare nonzero strain: that is an extra robustness
requirement. Divergences alone do not obstruct nearby frozen states:
homogeneous constant field and homogeneous static label gradients
satisfy both constraints, and constrained variations were retained
above. Even local constant displacement and magnetic patches can
be extended using curls, with nearby electric inversion at a positive
pivot. A separate constitutive constraint removing a polarization,
or a singular dependence on the field split, changes the premise.

**A real finite-domain exception.** On the open patch around zero
certified by [C2](LAW-G1-CONE.md), `f=(E²−B²/2)/α` is nonconstant
and the coupled physical symbol is causal and strongly hyperbolic
on both strain sides. This refutes the conclusion if the hypothesis
only says “every jet *within the operating domain*.” It does not
give an invariant operating domain: [focusing](LAW-G1-FOCUS.md)
and [relaxation](LAW-G1-PATH.md) show why a continuation rule matters.
Changing the free Maxwell block itself or adding strain–field terms
not proportional to D also breaks the pure-null calculation.

## Exact controls · 2026-12-12

```sh
tools/ilk-remote --lane amt-gradient --no-merge cake -- nice -n 15 python3 -B -O proto/amtflow/shatter/g1_null_review_check.py -v
```

[Independent action checks](shatter/g1_null_review_check.py), cake,
freeze `3c43280`: **3/3** first run. The checks reuse scalar jet
arithmetic, not a previous symbol. A full longitudinal boost of the
two-form includes crossed background components. For
`f=E²/(1+E²)`, `E=(1/4,1/2,0)` and `B=(1/5,−1/7,1/3)`, the
Gauss subtraction is strictly nonzero. Both reduced diagonal entries
are positive at `s=1±10⁻⁴` yet the mixed determinant is negative
for both masses and signs. At `E=(1/4,1,0)` the pure curvature
itself is negative. The saturation is bounded at every rest jet
but cannot extend causally off rest. A directional quadratic detects
frozen-frame substitution; the invariant axion correctly does not.

Extension freeze `2c0e1b9`: **4/4** first run. At zero field take
`f=E_y+c E_y²/2`, `c=(1+k₀)/(w₀−k₀)`. This deliberately places the
test between the two necessary thresholds at that point. At
`s=(1±10⁻⁶)³` the isotropic minor is positive and the uniaxial minor
negative, both masses and both signs. This comparison tests a single
minor, not all-direction sufficiency. Span, global convexity, compact
preparation and finite-segment bounds are analytic arguments.

**Next discriminator:** on a proposed finite field domain, evaluate
the available null-line distances and the uniaxial slope inequality
before building an evolution. If the domain is defended by a global
preparation constraint, show how it controls the mixed strained data
and whether the evolution preserves it.
