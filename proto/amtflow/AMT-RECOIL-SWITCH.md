# Can interior changes of constitutive law rescue the cold edge?

## Freeze AT151

Extend [AT150](AMT-RECOIL-EDGE.md) to the source invariant
stress correction, including a smooth switch and both stress
raising choices. Keep the invariant contraction explicit.
Test ordinary and connection-cyclic skew closure and bound
the allowed closure defect. For a supercritical exterior
coefficient test the [AT149](AMT-RECOIL-FRONT.md) two-end
support inequality with spatial curvature. Audit the exact
source scope. Analytic only.

## Result · a change confined to the interior does not repair a smooth edge

For the hypotheses below only the **cold** hyperelastic
coefficient matters. If `h₀=8C₁(cold)/P_c≤1` is nonnegative,
there is no nonzero compact smooth pulse on any open slab.
This includes a correction switched off throughout the
weak exterior. If `h₀>1`, the two-end superlight support
cost persists for the joint spacetime support. The interior
need not admit the same constitutive expansion, or even
the same equations, as the edge.

### 1. Scope of the source reading

Use [AT150](AMT-RECOIL-EDGE.md) with its smooth D,A,u,
compact joint support on a finite slab and resting exterior.
Keep the four torsion/completion choices there. Normalize
the lower [PP invariant correction](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L230)
by `P_c` as

    J_low=U−η+(h/4)(I₂−4)U,    U=S+A,    h=8C₁/P_c.

Use **η for the invariant** `I₂=U:U` as in
[AT5](AMT-HYPER-PULSE.md); raise both indices of the
resulting current by either η or `S⁻¹`. These are distinct
choices. Take h constant or a smooth function of D and
the skew entries in a smooth tetrad, with constant cold
value. A smooth switch is a comparison motivated by the
printed transition language, not a derived switching law.

The [weak defect-free passage](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1852)
prints ordinary `∂_[μ A_νλ]=0`. Use the matrix statement
rather than silently mixing the [two curl conventions](AMT-CONNECTION.md#orientation-time-slots-and-the-lean-hypothesis).
In fact it suffices here that `|dA|=o(w)` at the edge,
`w=√D+|A|`. The alternative `∇_[μ A_νλ]=0` also suffices:
the difference is a sum of contractions of torsion with
A and `Γ=o(1)`. Neither exact version is inferred from
the printed spatial wedge alone. These hypotheses concern
only a neighbourhood of the smooth cold boundary.

### 2. Put only derivative-controlled errors in the force

Use the [AT150 derivative estimates](AMT-RECOIL-EDGE.md#2-exact-residual-near-a-cold-edge).
In particular `∂D=o(w)`, `∂A=o(1)`, `∂S=o(w)`.
In the local rest frame

    I₂−4=q²+3/q²−4+4Z=4(D+Z)+O(D²),
    Z=A:A/4,       ∂Z=o(w).

The invariant remainder is smooth in D with derivative
`O(D)|∂D|`. Replacing U by η in the correction costs
`O(w³)` with derivative `o(w²)`, since `U−η=O(w)`,
`∂U=o(1)`. The same bounds hold on replacing h by h₀
because `h−h₀=O(w)`, `∂h=o(1)`. Changing the current
raising from η to `S⁻¹` inserts at least one `O(D)`
factor with derivative `o(w)` multiplying `J_low=O(w)`
with derivative `o(1)`. Consequently in bath components

    J=B+A^♯+h₀(D+Z)η+E,       E=O(w³),    ∂E=o(w²).

This order for the **derivative** is needed; a pointwise
small perturbation of an indefinite tensor alone would
not suffice. The connection contractions of the new
`O(w²)` terms are `o(w²)`. The preliminary divergence
estimate for `A^♯` remains `o(w)` since `∂(D+Z)=o(w)`.
Thus the same trace improvement and free-index recoil
hold. The ordinary Maxwell divergence is bounded by
`C|A|(|div A^♯|+|dA|)=o(w²)` by the product rule.

Divide by `1+h₀` and add the Maxwell identity. The
symmetric tensor for scalar testing becomes

    Q=[B+h₀ D η]/(1+h₀)+Zη+M(A).

Its divergence up to a skew divergence is `o(w²)`.
In material rest coordinates the slots are those of
[AT149](AMT-RECOIL-FRONT.md#1-a-positive-normal-contraction-through-a-whole-range-of-slopes)
with `β=(1−h₀)/(1+h₀)`, except for the extra **positive**
spatial term `D(1/q−1)I/(1+h₀)`. The rest-frame square
completion is therefore still a lower bound. In particular
for a covector with spatial length bounded below and
absolute temporal/spatial ratio at most v, it controls
D uniformly for every finite v if `β≥0`, and for
`v<1/√(−β)` otherwise.

### 3. Curved cap with a prescribed velocity range

Let `R_n(t)` now be the support function of the time
section of the **closed spacetime support** of D,A, not
just the set of nonzero values on that slice. On a closed
subinterval inside the slab this upper semicontinuous
edge accounts for a zero instant adjoining nonzero data.
Take any smooth g strictly above these edges at the two
ends and with `|g′|≤v` strictly in the allowed range.
If `n·x−g(t)>0` somewhere on the support, the function

    f=n·x+ε|x|²/2−g(t)

for sufficiently small fixed positive ε still has a
positive maximum H on the support strictly away from
the ends. The endpoint inequalities persist by bounded
spatial support. Its spatial gradient stays away from
zero and the ratio of temporal to spatial lengths remains
strictly allowed. All maximizers border the open exterior
`f>H`, so the material tetrad approaches bath alignment
there. By taking a sufficiently thin cap the same normal
margin holds in material rest coordinates. This step
uses the moving-frame square completion, not a signed
small perturbation of a degenerate magnetic eigenvalue.

Thus `Q[df]≥cD`. At bath alignment
`Q:∂²f=ε tr Q_sp−g″ Q⁰⁰ ≥ 2ε |b|²−C D`.
For fixed ε and g, continuity of the frame with uniformly
`O(D+|b|²)` entries leaves `ε |b|²−C′D` as a lower
bound. Applying the [AT150 cap test](AMT-RECOIL-EDGE.md#4-close-the-cap)
to `(f−H+δ)₊^k` now absorbs the entire `o(w²)` force:
first fix ε, then shrink δ. This contradicts a positive
maximum on the support.

Approximating the maximum of the two endpoint lines as
in AT149 gives

    R_n(t) ≤ max_i { R_n(t_i)−v |t−t_i| },    i=0,1.

For nonnegative β send v to infinity. Otherwise let v
increase to `√((1+h₀)/(h₀−1))`. This is not an assertion
that both temporal directions are physically available;
the [directionality qualifications](AMT-RECOIL-FRONT.md#3-directionality-and-what-is-actually-ruled-out)
remain essential.

The result leaves open a nonsmooth edge, noncompact tails,
a moving cold exterior, a different invariant or connection,
or an order-w failure of closure. No claim about actual
switching at saturation is needed. The cap and limiting
material tetrads refer to one apparatus carried under joint
boosts. Analytic deduction after `479cd45`.
