# Can an arbitrarily weak repair keep a single Clebsch pair?

## Freeze AT70

Use [AT69](AMT-WEDGE-RADIATION.md) on a fixed finite causal
domain. Bound the minimum change to the magnetic signal and
integrated free-equation residual of a smooth single-pair history.
Allow fast oscillations and nonuniform derivatives. Test weak
convergence at bounded energy, support dependence, pre-contact
errors and a countercontrol with escaping support. No campaign.

## Result · a leading-order change is required even in a weak norm

For a fixed helicity-producing collision the error cannot be
hidden in bounded-energy fine scales. Even with no uniform
derivative bound, the deviation from free propagation must be
of leading amplitude order in a negative spatial norm, or already
present in the incoming data. The constants below depend on the
chosen collision; no universal fraction for all waves is claimed.

### 1. A quantitative separation

Choose [AT69's free wave](AMT-WEDGE-RADIATION.md) on `[0,T]`
with terminal magnetic coefficient B, `H(B)≠0`, and normalize
the comparison by a positive leading amplitude δ. For example
δ is `|ε|⁴` for [AT68](AMT-DIRECTION-HELICITY.md). Assume the
actual spatial wedge divided by δ is b and both B and b are
supported in the same fixed ball of radius R at T. Finite η
support from fixed compact starts suffices. Use the same bath
and simultaneous slice, with a fixed conversion absorbed in b.
Both fields are divergence free. For a single-pair velocity with
no defects [the lift identity](AMT-TOPOLOGY.md#two-global-constraints-the-tensor-does-not-have)
gives `H(b)=0`.

Let `K=curl(−Δ)⁻¹` on three-space. It is symmetric on compact
test fields and is a right inverse of curl on solenoidal data.
Its kernel norm is bounded by `1/(4π|x|²)`; restricted between
the two balls its L² operator norm is at most `2R` by integrating
that kernel on the ball of pairwise differences. Write `D=b−B`,
`M=‖B‖₂`. Then

    |H(B)|=|⟨D,K(b+B)⟩| ≤ 2R ‖D‖₂ (2M+‖D‖₂),
    ‖D‖₂ ≥ √(M²+|H(B)|/(2R))−M > 0.

No energy bound on the candidate is needed for this estimate.
All norms use the physical bath spatial measure. The ratio
`|H(B)|/(R M²)` is unchanged by a common spatial dilation with
the same relative support, so a rescaling alone does not reduce
the relative lower bound.

### 2. Why bounded fine structure cannot repair it

Use the inhomogeneous dual norm to
`‖f‖_{1,R}²=R⁻²‖f‖₂²+‖∇f‖₂²` on all space, denoted `‖·‖_{−1,R}`.
The scale is the measured support radius, not a regularization
of a physical denominator. By Plancherel `‖∇Kf‖₂≤‖f‖₂`.
For f supported in the ball, center it at zero. On `|x|≤2R`
the same kernel estimate gives `‖Kf‖₂≤3R‖f‖₂` locally.
Outside, `|Kf(x)|≤‖f‖₁/(π|x|²)` by the triangle inequality,
so the squared tail norm is at most `(8/3)R²‖f‖₂²` by
Cauchy–Schwarz on the source ball. Hence `‖Kf‖_{1,R}≤4‖f‖₂`.
If `‖b‖₂≤M′` then

    ‖b−B‖_{−1,R} ≥ |H(B)|/[4(M+M′)].

Weak L² convergence of supported b to B is impossible as well.
The unit ball of `‖·‖_{1,R}` restricted to the source ball is
precompact in L² by Rellich compactness. Weak convergence against
each test and bounded L² norms therefore give uniform convergence
against that unit ball, contradicting this inequality. High-frequency
derivatives may grow without bound; only the field size enters.

### 3. What must change in evolution

In the fixed bath define the actual pair Y in the same units
as the free solution U, with physical amplitude retained, and
let

    ℛ = (∂t Y_E+curl Y_b, ∂t Y_b−curl Y_E).

The free generator is skew-adjoint in L² and commutes with
scalar Fourier weights, including that of `‖·‖_{−1,R}`. Its
flow preserves the pair norm (sum of squared component norms
under a square root), including longitudinal modes. Duhamel
therefore implies in either norm X, for any `0≤s≤T`,

    ‖Y(s)−δ U(s)‖_X + ∫ₛᵀ ‖ℛ(t)‖_X dt ≥ δ c_X,

where `c_X` is the corresponding terminal lower bound above.
For the weak norm the normalized terminal bound M′ must hold
uniformly. With incoming error `o(δ)` the residual must thus
cost at least `δ(c_X−o(1))`. If two isolated packets are
accurate until first contact, choose s there. Otherwise the
inequality charges the earlier error rather than attributing
it to a collision. The same proof after reversing one slot
covers the other paired induction sign.

In particular a curl or divergence of a flux correction with
time-integrated L² norm `o(δ)` cannot by itself suffice: a
spatial derivative maps L² into this dual norm with norm at
most one for curl or divergence. This conclusion does not
require a small L² norm of the differentiated correction.
Time derivative corrections must instead be integrated or
absorbed into the evolved variables with their endpoint costs
accounted for. The estimate does not presume that every
nonlinear constitutive law has a small residual.

### 4. Controls and limits

Without uniform support even **strong** L² convergence need
not preserve helicity. Take a reflected copy C of B, with
opposite helicity. Put `C_L(x)=L⁻² C((x−z_L)/L)` in a ball
disjoint from B and its compact potential. Its potential is
the correspondingly translated `L⁻¹` dilation of a compact
potential of C; separate the entire potential supports.
The helicity is unchanged by this dilation, the cross terms
vanish, and `‖C_L‖₂=L^(−1/2)‖C‖₂`. Thus `B+C_L` has zero
helicity and converges strongly to B. This is a control for
the invariant only, not a proof of single-pair liftability.
Such an escaping tail is unavailable at the same finite time
from fixed compact starts with the same relativistic speed cap.

The obstruction concerns the stated spatial curl of a global
regular velocity. It need not apply to a projection with an
uncontrolled temporal term, to noncompact incoming backgrounds,
or to a time horizon growing as amplitude decreases. A different
interaction at leading order or a different representation of
rotation remains possible. Analytic deduction after `54d2c37`.
