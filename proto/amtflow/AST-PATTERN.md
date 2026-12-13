# Can a fast pattern keep replacing its material?

**No fixed-radius, fixed-energy pattern on ballistic windows under the
compactness assumptions below.** This includes isolated late peaks,
not just persistent tubes. The new ingredient is a backward Maxwell
test on the original solution. Dispersion of each extracted free limit
would exclude a persistent tube, but would not exclude a focus at the
center time of that limit.

## Freeze · 2026-12-12

Before checks. Work under the smooth [AST-HEAT](AST-HEAT.md) witness
`c=χ`, both masses, finite lab relative energy and heat budgets,
uniform regular density, Lorentz factor and spatial material metric,
and sublinear transport as in [AST-REMODEL](AST-REMODEL.md). No physical
run. Separate compactness hypotheses from conclusions.

* Try extracting entire cold limits on late ballistic windows: prove
  heat escape bounds in material coordinates, control products without
  assuming uniform heat, handle advected memory, and test which
  compactness gives mechanical arrest via [SC1-LIMIT](SC1-LIMIT.md).
* Predict no persistent moving tube via free-field dispersion in the
  limit. Challenge isolated refocusing: an entire free field can be
  focused at time zero. Try an independent backward free-wave test
  against the exact Maxwell equation. Candidate mechanism: an optical
  constitutive error bounded by `const·√(heat × field energy)` and an
  integrable heat exposure on a light shell crossing timelike parcels.
* Keep analytic countercontrols for concentration, free refocusing and
  failure of strong compactness. Distinguish a subsequence, persistent
  moving center and local energy loss from global scattering. Paper
  argument only; no numerical propagation.

## 1. Conditional statement

Use the smooth intact [heat law](AST-HEAT.md), `c(χ)=χ`, constant
positive Maxwell normalization κ, either SC-1 mass, no external currents
or drive. Assume the [remodeling bounds](AST-REMODEL.md#1-a-cheap-and-a-costly-part-of-each-flow-map):
positive bounded lab density `ρ=sΓ`, bounded Γ, uniformly elliptic
bounded spatial material metric G, uniform finite integral of the
nonnegative total relative energy R, and the positive thermal branch.
Use the far-rest η frame, all space, and complete compatible flow.
Write `H=ρχ`, `W=T_f⁰⁰` in **material rest** (the densitized field
energy), and `w` for lab material velocity. Thus `|w|≤w_*<1`,
`∫H+∫W≤C` on every slice. Constants may depend on these bounds.

Assume heat-bearing labels have sublinear net displacement almost
everywhere in the initial label measure. The [fixed-window theorem](AST-REMODEL.md#2-from-small-exceptional-volume-to-sublinear-travel)
gives more under uniform velocity regularity. Alternatively the only
transport consequence needed is (1) below.

For any sequence `t_j→∞`, `|x_j|≥δ t_j`, δ positive, consider
translations by `(t_j,x_j)`, **not boosts**. For strong local energy
decay require subsequential compactness on every compact spacetime box:

* four-velocity u in `C¹`, density s in `C⁰`;
* the cold portion of the lab Maxwell pair `1_{χ≤1}(𝒟,B)` in **spacetime
  L²**, with 𝒟 the electric displacement divided by κ, defined below.
  One can replace the indicator by a smooth cutoff equal to one near
  zero and zero above one. Strong local L² compactness of the lab two-form
  itself suffices as well. In fact only a spatial fine-scale tail bound
  on the cold pair is needed (§3).

The result, for each fixed `δ,L>0`, is

    sup_{|y|≥δt} ∫_{|x−y|<L} R(t,x) dx → 0.                     (P)

No compactness of the material labels, χ, the raw memory or derivatives
of the electromagnetic fields is assumed. Nor is the result a proof
that smooth solutions stay in this class. The Maxwell weak test in §3
requires **none** of the translated compactness hypotheses.

## 2. Heat and the actual constitutive error

Along labels starting at a, `χ(t,X(t,a))` increases to an integrable
`χ∞(a)` in `dν=ρ(0,a)da`, by monotone convergence. Its tail dominates
all heat produced after any late time. Thus by dominated convergence,

    ∫_{|x|≥δt} H(t,x) dx
       ≤ ∫ 1_{|X(t,a)|≥δt} χ∞(a) dν → 0.                      (1)

In particular every fixed translated box is cold in L¹, uniformly
on its time slices. This statement is about heat **mass**, not the
maximum temperature. It also follows by separating the already heated
labels at a fixed time from the vanishing production tail.

Use `E_i=F₀i`, `B_i=F_jk` cyclic, `𝒟_i=−V F_m^{0i}`,
`ℋ_i=V F_m^{jk}`, `V=√−det m`. For the pair `X=(𝒟,B)` the two
divergences vanish and the exact equations are

    ∂t X = A(X+Z),       A(D,B)=(−curl B,curl D),
    Z=(E−𝒟,ℋ−B).

X hereafter denotes this pair, not the flow. A is skew-adjoint. In
material rest put `M=I+χ PᵀγP` and `N=√det(M) M⁻¹`. Then

    𝒟=N E,      ℋ=N⁻¹ B,      2W/κ=E·N E+B·N⁻¹ B.

The eigenvalues l of N are comparable to `√(1+χ)` by the material
metric and boost bounds, and `|l−1|≤Cχ` for `χ≤1`. Hence
`(l−1)²/l≤Cχ`. The mismatch is the boosted difference of the optical
and flat excitation tensors, with bounded boost. This gives in the lab

    |Z|² ≤ C H W,        |X|² ≤ C(1+χ)^(1/2) W.               (2)

In particular X initially is a sum of L² (`χ≤1`) and L¹ (`χ>1`)
data, and its hot part vanishes locally in L¹ on the translated boxes.
No derivative of the metric or of χ appears in (2).

## 3. Backward shell test: why even a single focus needs an input

At time t and center y test X against a translate of a fixed smooth
compact **divergence-free pair** f. Propagate the test backward by
the free group, `g(s)=exp((s−t)A) f(·−y)`. With `r=t−s`, both
g and Ag are supported on `||x−y|−r|≤L_f` and bounded by
`C_f/(1+r)`. These are the three-dimensional Huygens formula and
the [sphere estimate](LAW-G1-RETURN.md#4-free-fields-cannot-return-even-at-light-speed)
applied also to curls. Both data and first time derivative are compact.
Integration by parts on the finite slab gives

    ⟨X(t),f(·−y)⟩ = ⟨X(0),g(0)⟩ − ∫₀ᵗ ⟨Z(s),Ag(s)⟩ ds.

The initial term tends to zero uniformly in y. For the L¹ part use
the sup bound; for the L² part first approximate by compact L¹∩L²
data and use the uniform L² norm of g on the error.

Let `h(s)` be the heat mass in the test shell at s. The crucial
estimate, uniform even if y changes with the terminal time, is

    ∫₀ᵗ h(s) ds ≤ 2L_f ‖χ∞‖_{L¹(dν)}/(1−w_*).                 (3)

Indeed on each material trajectory `|X_flow(s,a)−y|+s−t` increases
at least at rate `1−w_*` in the difference-quotient sense, including
at the center. Weight its shell residence by the final heat bound
χ∞, not by a bound on the number of cold labels crossing.

By (2) and the W budget the source integral for `r≥R₀` is bounded by

    C_f ∫_{r≥R₀} √h(s)/(1+r) ds ≤ C'_f /√(1+R₀)

by (3). For `0≤r≤R₀` the shell lies in a fixed box about y. Its
heat vanishes by (1) if `|y|≥δt`. Take t large **first**, then R₀
large. Thus all these pairings vanish, uniformly over ballistic
centers. The same argument works whenever all fixed backward windows
are cold. No rate on the heat tail is required. Merely bounding h
by total heat would leave a logarithmic time integral.

**Identification of the limit.** On any translated sequence the hot
part of X tends to zero in local L¹; the cold part is bounded globally
in `L∞_time L²_space`. Extract on expanding boxes and time intervals.
By (2), Z tends to zero locally in L¹. Thus every distributional
limit is an **entire finite-energy free Maxwell pair** with both
Gauss constraints. The preceding test applies also at bounded time
offsets, and kills its pairings against compact solenoidal tests.
Equivalently test against curls: each limit component is curl-free as
well as divergence-free, hence harmonic and zero by global spatial
L². This last condition excludes a spurious constant local limit.

**Fixed spatial resolution without compactness.** The same argument
at a single terminal slice uses weak spatial L² extraction of the cold
pair and the two Gauss constraints. The hot part vanishes locally in
L¹ by (1)–(2); solenoidal tests again identify the only weak limit as
zero. Thus the cold pair smoothed with *any fixed smooth compact*
spatial kernel tends uniformly to zero on ballistic centers, by applying
the slice argument to a violating sequence. The same holds for the
unsplit X and the lab two-form since the hot part and Z tend to zero
locally in L¹. This is linear smoothing, not smoothing the squared
amplitude. For strong decay it suffices that on each fixed
translated spacetime box Q the cold pairs `X_j^c` satisfy

    lim_{ε↓0} limsup_j ‖X_j^c − φ_ε *_space X_j^c‖_{L²(Q)} = 0

for a spatial approximate identity. First send j to infinity at fixed
ε, then remove the smoothing. This permits rapid time oscillations
and makes explicit the remaining high-frequency loophole.

## 4. Why the quadratic stress has no hidden hot term

Weak field decay does not pass Maxwell stress. Nor does mere
`χ→0` in L¹ justify multiplying it by an energy density. Use the
[total memory force](AST-HEAT.md#2-reciprocal-work-not-a-passive-optical-display)
`A_m=dev(μY/2+Jγ)` in the γ-orthonormal frame. The heat rate gives
on every translated compact spacetime box

    ∫ |A_m| ≤ C (∫ production)^(1/2) (∫ d)^(1/2) → 0.

Here production is `∂t H+div(Hw)≥0`, integrable over the whole future;
the thermal denominator satisfies `0<d≤C(1+W)` by [the rate bound](AST-REMODEL.md#why-s-becomes-small).
The same estimate controls `γ⁻¹Dγ` in its own frame. No lower margin
on d is used.

For clarity, in material rest write the optical orthonormal spatial
stress as S, including V. Its eigenvalues are `W,λW,−λW`,
`0≤λ≤1`. In the natural frame

    γ^(1/2) J γ^(1/2) = K S Kᵀ/2,      K=√χ γ^(1/2) P M⁻¹/².

The squared singular values of K are comparable to `min(χ,1)`.
For `χ>0` the congruence still has a nonpositive direction and its
largest eigenvalue is at least `σ_min(K)² W/2`. Thus with fixed
comparison constants,

    min(χ,1) W ≲ |dev(Jγ)|_γ ≲ min(χ,1) W.

The lower bound matters: there is no unobserved isotropic Maxwell
pressure large enough to defeat this test. On `χ≥ε>0` the integral
of W is bounded by `C_ε ∫ (|A_m|+1_{χ≥ε})` on the box, using bounded
elastic strain. It vanishes by (1) and the rate estimate. On `χ<ε`
the product `min(χ,1) W` costs at most ε times the W budget. Hence
that product vanishes in spacetime L¹. In particular `dev Y→0` there
in natural-frame norm, and the determinant-one elastic tensor tends
to I by bounded ellipticity.

Now invoke cold-field compactness. Its strong L² limit must be zero
by §3. At `χ≤1` the field energy is uniformly comparable to `|X|²`:
the lab map `(E,B)→(𝒟,B)` has invertible electric block
`V(−m⁰⁰ mⁱʲ+m⁰ⁱm⁰ʲ)` since dt is timelike for the inverse metric.
The coefficients and inverses range over a compact regular set.
Thus W vanishes in local spacetime
L¹, including the hot part just controlled. The full field stress
therefore vanishes in distributions. The same reasoning works with
compactness of the lab two-form, since on this set its norm controls W
and the difference between the two pairs vanishes in measure.

## 5. Entire mechanics and the return to slices

The intrinsic elastic equation from [SC1-LIMIT §3](SC1-LIMIT.md#3-translate-to-late-times-without-compactifying-the-memory)
still follows by differentiating `B₄=s^(2/3) X_b γ⁻¹ X_bᵀ`,
`X_b=η⁻¹ Ψᵀ h⁻¹` with h the label Gram matrix. Replace the last
R1 relaxation term there by

    −s^(2/3) X_b γ⁻¹ (Dγ) γ⁻¹ X_bᵀ.

It vanishes in local L¹ by §4, since `s^(1/3) X_b γ⁻¹/²` has bounded
norm by the intrinsic strain and boost bounds. No convergence of a
label chart is needed. The remaining terms pass by C¹ compactness of u
and strong local L¹ convergence of B₄ to `η⁻¹+u∞u∞ᵀ`. Use divergence
form for the material derivative. Projecting onto the limit rest
space gives zero symmetric trace-free velocity gradient.

The relative budget gives a uniform-in-time spatial L² bound on
`u∞−(1,0)` by Fatou. The [entire shear-free argument](SC1-LIMIT.md#4-entire-shear-free-limits-have-no-motion)
therefore gives `u∞=(1,0)` everywhere, not just at the center. It uses
expanding spacetime cutoffs to kill expansion and rotation and then
intersecting orthogonal hyperplanes to kill acceleration. This velocity
step does not need the cold-field compactness.

With the field stress gone, total momentum balance reduces in the
limit to `∇(s∞²/2)=0`: the thermal current is bounded by a constant
times H, the shear vanishes, and the pressure is the SC-1 one.
Spatial constancy and the finite `∫(ρ−1)²` budget give `s∞=1` at every
time. Density compactness here is substantive; weak convergence of
pressure alone would not justify convergence of its stored excess.
The [relative energy formula](SC1-LIMIT.md#2-close-the-global-budgets-from-initial-data)
now gives `R→0` in local spacetime L¹.

To get **one-time** energy, the total relative current is conserved
and `|flux|≤C R`: use the mechanical flux bound in the same formula
and Maxwell dominant energy, since the optical cone lies inside η.
Integrate on expanding balls at that finite bound C. For every `0≤a≤1`,

    ∫_{B_L(y)} R(t) ≤ ∫_{B_{L+C}(y)} R(t+a).

Average a over this unit interval. Any sequence contradicting (P)
would contradict the spacetime result on the larger box. This last
step needs no field compactness on individual slices. C is a flux
estimate, not a proposed physical propagation speed.

## 6. Persistent tube versus isolated focus

There is a shorter, weaker test that locates the quantifier issue.
Omit the backward argument. With the same compactness, (1), (2) and
§4 give an entire free field in the limit and convergence of its stress:
discard `χ≥ε`, then on `χ<ε` the lab constitutive and stress coefficients
differ from the flat ones by `O(ε)` uniformly. The free stress is
separately conserved (approximate its L² data by smooth data), so the
same mechanical argument applies. Suppose a center y(t) has bounded
Lipschitz constant, stays ballistic, and its fixed-radius ball carries
positive energy bounded away from zero throughout arbitrarily long
late intervals. Translate about their midpoints. The centered paths
subconverge uniformly on bounded times by Arzelà–Ascoli. Even without
slice convergence the limiting field must retain a fixed lower energy
on each unit interval along that path, by enlarging the radius and
using spacetime convergence. This contradicts [free dispersion uniformly
in the center](LAW-G1-RETURN.md#4-free-fields-cannot-return-even-at-light-speed).
The same argument works for a fixed positive duty requirement on
every bounded-length time block in the long tube.

But a smooth, compact, divergence-free nonzero free datum at time zero
extends to an entire finite-energy solution dispersing in **both**
time directions. Its time-zero peak is perfectly legal. A sequence
of limits centered on isolated peaks is not ruled out by that dispersion
argument. Section 3 tests the actual common initial data and the cost
of feeding each focus from its past. Consequently (P) needs no
Lipschitz assumption on the sequence of centers, and covers both cases.

### Countercontrols and scope

* **Heat spikes:** at isotropic rest a set of volume `ε²` with
  `χ=ε⁻¹`, `|E|²=ε^(−3/2)`, B zero, has vanishing heat and bare
  field L² mass but order-one integral of `√(1+χ)|E|²`. This algebraic
  example is not a solution. It explains why §4 uses the memory force
  rather than multiplying two weak limits.
* **Weak fields:** for a nonzero compact free datum the rescalings
  `j^(3/2) F(jt,jx)` are bounded in energy, converge weakly to zero
  on fixed boxes and retain the same energy in a unit ball at time
  zero for large j. They fail strong spacetime L² compactness: finite
  propagation keeps that energy inside a fixed larger ball for a unit
  interval. This family of distinct solutions does not show repeated
  refocusing of a single solution.
* The conclusion controls fixed-radius energy, not pointwise field
  amplitude or total radiated energy. It gives no scattering theorem,
  decay rate or exclusion of sublinear drift, expanding patterns,
  unresolved fine-scale defects or loss of the regular domain. More
  generally the argument applies to **any** translated sequence cold
  on all bounded windows, not just `|x_j|≥δt_j`.

Analytic review under freeze `12c65f1`; no physical or numerical runs.
