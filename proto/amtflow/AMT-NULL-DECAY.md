# Does the exceptional overlap system disperse in three dimensions?

## Freeze AT180

For [AT179](AMT-NULL-EXCEPTIONAL.md) test smooth compact
three-dimensional small perturbations with both scalar
and field data. Use first-order constrained variables,
not an indefinite potential gauge. Seek a closed weighted
energy estimate with rotations, translations and scaling,
checking every quadratic interaction and the constraint
rows. Require a continuation norm, time decay, scattering
or an explicit gap, and a quantitative local consequence
for moving cores. No unrestricted nonlinear claim.

## Result · small localized three-dimensional data scatter

In the exceptional comparison the only quadratic interaction
in the first-order equations is acoustic self-interaction.
Linear degeneracy cancels its outgoing projection, **not**
necessarily its entire vector. Removing the other projection
by a quadratic change in the estimate gives an integrable
source. The argument below is for the exact [AT179](AMT-NULL-EXCEPTIONAL.md)
system near uniform rest, not a truncation at quadratic order.

### 1. Statement and variables

In the launch bath use the first-order canonical variables

    U=(j⁰−1, ∇φ, D, b)

of [AT175](AMT-NULL-CLOCK.md#2-keep-the-moving-axis-hessian)
with the new pressure. Allow a fixed constant rescaling
of the blocks to make the cold energy matrix identity.
Require `curl ∇φ=0`, `div D=div b=0`. Take smooth data
supported relative to rest in a fixed radius L and of
H²⁰ norm ε sufficiently small depending on L and the
constitutive chart. Then the smooth forward solution
remains in that chart and

    ‖U(t)‖∞ + ‖∇U(t)‖∞ ≤ C_L ε/(1+t),
    ‖U(t)−exp(−t A·∇)U_∞‖₂ ≤ C_L ε² (1+t)^(−3/8).

Here A are the constant linear transport matrices below,
and the scattering state satisfies the linear constraints.
The integral of the relative energy in **any** radius r
ball is at most `C_L r³ ε²/(1+t)²`. Indeed the Legendre
energy with its tangent plane subtracted is comparable
to `|U|²` near rest. No path speed restriction is needed.
This is a weighted small-data statement, not a claim
about small pointwise amplitude with large support or
arbitrarily short spatial scales.

### 2. First-order structure and the null coefficient

The Legendre formulation has constant symmetric curl
and gradient/divergence transport matrices multiplying
the gradient of a smooth strictly convex energy. Thus
in the rescaled variables its equation takes the form

    L₀ U := (∂t+A·∇)U = B(U,∇U)+O(|U|²)∇U.

Here B is a constant bilinear contraction. The matrices
in the full principal part are symmetrized by the smooth
energy Hessian. At zero the acoustic block has speeds
`±c`, `c=1/√3`, and zero transverse speeds; Maxwell
has `±1` and zero longitudinal speeds. All A are symmetric.
The nonlinear flux is smooth in U and the linear constraints
propagate exactly. The unit support bound follows from
the [mixed cone](AMT-NULL-EXCEPTIONAL.md#2-verify-the-coupled-law-again)
and local uniqueness against rest.

In these variables B has only acoustic inputs and output:
the only correction to the Maxwell action is at least
quartic in the two-form for **every** nearby clock, and
the same orders survive the regular Legendre inverse.
No quadratic mixed term is being dropped. For a unit ω
write `A_ω=A·ω`, let P be the rank-one outgoing acoustic
projection and l a unit vector spanning it. With
`B_ω(x,y)=B(x,ω⊗y)` one has

    P B_ω(l,l)=0.

Indeed restrict to the longitudinal acoustic plane
with zero skew, where the outgoing eigenvalue is simple.
The derivative along l of that speed is the negative
of `lᵀ B_ω(l,l)` by cold symmetry; it vanishes by
[AT179 §1](AMT-NULL-EXCEPTIONAL.md#1-derive-the-acoustic-law-from-both-characteristics).
The radial eigendirection belongs to this plane and the
coordinate change to canonical data is nonsingular.
This holds in every direction. P and the inverse of
`A_ω−cI` on its orthogonal complement are smooth bounded
matrix functions of ω.

### 3. Commutations and the low-order pointwise bound

Let Z range over spatial translations, simultaneous
spatial and vector rotations, and `S=t∂t+x·∇`.
Use the sums `E_m=Σ_{|I|≤m} ‖Z^I U‖₂` (norms, not
squared energies). Initial values through order 20 are
at most `C_L ε`: replace time derivatives by the smooth
evolution on the initial ball. The constraints commute
up to constant multiples with these operations. Rotation
equivariance and `[S,∂]=−∂` give commuted right sides
consisting of the same B on `Z^J U,∇Z^K U` with
`|J|+|K|≤|I|` and smooth products with at least three
factors, one spatial derivative, and the same index
budget. In particular each quadratic term retains the
null coefficient; differentiating vector components
without rotating their indices would not suffice.

Here are details of the decay estimate to avoid assuming
a dispersive bound for the constrained zero speeds. Put
`M=Σ_{|I|≤10} ‖Z^I U‖∞`. Work under a provisional bound
`(1+t)M≤K ε` with fixed K and `K ε` small. In all
estimates constants other than the initial data bound
can be chosen independent of K. For `|I|≤14` put
`V=Z^I U`, `F=L₀ V`. Product estimates give

    t ‖F‖₂ ≤ C K ε E₁₅.

Indeed the factor with the largest derivative count goes
in L² and all others have at most ten Z derivatives
including any explicit translation. Use t large; bounded
times follow by Sobolev. In `|x|≤2η t` for a small
fixed η use a cutoff χ supported through `3η t`.
The spatial operator is elliptic on constrained slices:
on each Fourier direction its nonzero singular values
are at least c off the constraint violations. Plancherel
therefore bounds `‖∇(χV)‖₂` by a constant times
`‖A·∇(χV)‖₂` plus the L² norms of the acoustic curl
and two divergences of the cut-off vectors. The latter
cost only `C_η E₁₅/t`. Substitute
`t A·∇V=t F−S V+x·∇V`, absorb `3η t‖χ∇V‖₂`
by choosing η small, and obtain

    t ‖∇V‖₂(|x|≤2ηt) ≤ C E₁₅.

On `r=|x|≥ηt`, tangential derivatives are controlled
by rotations divided by r. The same scaling identity
gives

    ‖(t A_ω−r I)∂r V‖₂(r≥ηt) ≤ C E₁₅,     ω=x/r.

In particular the acoustic part orthogonal to P has
radial derivative bounded in L² there by `C E₁₅/t`.
This last assertion is about the acoustic block only;
outgoing Maxwell derivatives need no such improvement.

In the interior `‖χV‖∞≤C(‖∇(χV)‖₂+‖∇²(χV)‖₂)`
by Fourier splitting, with a smaller cutoff. Apply
the interior estimate also to translations. In the
exterior, sphere Sobolev through two rotations followed
by one radial integration gives `C E₁₅/r` for orders
through ten: integrate the squared sphere norms to
infinity and bound them by twice the product of radial
L² norms of the function and its derivative, converting
to volume by `r⁻²`. For the nonoutgoing acoustic part
the derivative estimate improves this to
`C E₁₅/(r√t)`. Simultaneous rotations commute with
the directional projection, so the improvement survives
the angular derivatives. In summary

    M ≤ C E₁₅/(1+t),
    ‖(I−P)V_ac‖∞(r≥ηt) ≤ C E₁₅ t^(−3/2)    (|I|≤10).

### 4. Top norm and the missing vector cancellation

At order 20 keep the term with the full spatial derivative
on the highest field in the exact principal part. The
symmetrizer energy estimate, after integration by parts,
has growth rate bounded by `C M`: derivatives of the
symmetrizer and coefficients cost `O(|∇U|)` by evolution.
In the other products total order including the explicit
derivative is at most 21, so the second largest order
is at most ten and the largest at most twenty. Consequently

    E₂₀(t) ≤ C_L ε (1+t)^(C K ε) ≤ C_L ε (1+t)^(1/8)

for sufficiently small ε. Norm equivalence is used only
at the endpoints of this energy estimate.

To control `E₁₅` without logarithmic growth, take a
commuted quadratic term `B(V,∇W)` at order at most 15.
In the interior its L² norm is `O(E₂₀²/t²)` by the
interior derivative estimate and pointwise bounds,
using the same estimates with 20 instead of 15 (through
order 16 for the L² derivative). Here even the highest
undifferentiated factor has pointwise bound `C E₂₀/t`
by the same Sobolev argument. In the exterior tangential
derivatives and the radial derivative of the nonoutgoing
acoustic part likewise give `O(E₂₀²/t²)`. A nonoutgoing
acoustic first factor costs `O(E₂₀²/t^(3/2))` by the
improved radial estimate, now through order 15 using
two further rotations. Cubic and higher terms are
`O(E₂₀³/t²)` by two pointwise factors (or `C M² E₂₀`
by the index budget).

It remains to handle `B_ω(PV,∂r PW)`. For this step
pair terms in the commuted Leibniz expansion with their
interchanges V,W, with the same multiplicity. This is
valid because each Z acts by the ordinary product rule
on the invariant contraction, and the scaling commutator
with the one spatial derivative cancels the commutator
on the left. Since P has rank one, the sum over ordered
terms equals the radial derivative of the corresponding
sum of `B_ω(PV,PW)/2`. These vectors lie in `P^⊥`.

For each ordered term subtract from the commuted unknown
the correction

    χ_ext(r/t) (A_ω−cI)⁻¹_(P^⊥) B_ω(PV,PW)/2,

with smooth cutoff zero below η and one above `2η`.
Use it only for `t≥1`. Applying L₀ gives exactly the
required radial derivative in the sum, modulo integrable
errors: derivatives of the cutoff or directional matrices
cost `C/t`, tangential derivatives cost a rotation over
r, and

    (∂t+c∂r)PV=P L₀V + O((|ΩV|+|V|)/r)

where Ω denotes the rotations. Thus each transport
remainder has L² norm `≤C(E₂₀+E₂₀²)/t` by the product
estimates, and is multiplied by a factor `≤C E₂₀/t`.
The cutoff transition is covered by the interior estimate.
No transformation of the physical stored state or of its
constraints is being made.

### 5. Close and scatter

The summed corrections have L² norm `≤C E₂₀²/t`.
The corrected commuted fields satisfy constant symmetric
linear equations with summed L² forcing bounded for
`t≥1` by

    C [E₂₀² t^(−3/2)+ (E₂₀²+E₂₀³)t^(−2)].

The top estimate makes this integrable, with tail
`O_L(ε² t^(−1/4))` using its displayed exponent.
Choose ε smaller so the top exponent is at most `1/16`;
then the tail is `O_L(ε² t^(−3/8))`. Linear energy
estimates give `E₁₅≤C_L ε+C_L ε²`; the interval through
one uses ordinary local existence. Choose K larger than
twice the resulting pointwise constant and then ε small.
This improves the provisional bound. Standard smooth
symmetric hyperbolic continuation applies since the
variables stay in the interior of the regular chart and
the Lipschitz norm is bounded on each finite interval.
Higher regularity propagates by the same local estimates.

Finally the corrected uncommuted field pulled back by
the unitary free group is Cauchy in L² with the stated
tail. Its correction tends to zero faster. The original
field is constrained, and the linear group preserves
the closed constrained subspace, so the limiting data
are constrained as well. This proves the stated decay
and scattering. It does not prove a nonlinear species
exclusion outside the small-data regime, or restore
mechanical access to skew from zero. All norms refer to
the specified launch bath transported with the detector
under a joint boost. Analytic deduction after `aff6db1`.
