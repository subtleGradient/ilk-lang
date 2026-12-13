# Independent review of AT231 · two-clock escape

## Freeze

Review [AT231](AMT-NULL-TWO-ESCAPE.md), working blob
`328e10f094a510ae0c9177ffcd861db7b65bf2ce` over `716e10b`.
Analytic check of the relativistic comparison in its exterior rest frame,
not [physical admission](../../.tasks/task-shatter-relativity.md).

1. Vary at fixed G and check both charge signs, stress and the local work
   difference, including whether Gauss suffices on a subregion.
2. Check the small compact data estimates against the commuted derivative
   budget, constraints, coincident speeds and continuation domain.
3. Require an integrable error uniform to infinite time in the actual
   Maxwell scattering variable. Test positivity and genericity separately.
4. Allocate both work integrals and the measured F on either side of an
   intermediate cone. Reject double counting or a survivor inferred from
   radiation. Flag any dependence on limit order, support or observer.

## Verdict · pass in the stated small compact chart

The limit is a partition of relative work at fixed drive, followed by
an amplitude expansion. Only the Maxwell estimate needs a remainder
uniform to infinity for that expansion. The acoustic readout can be
quantified separately below. No physical run or change of law.

### 1. Fixed-G variation and work signs

Use the lower electric slot `E_i=F_i0` of [AT229](AMT-NULL-TWO-CONE.md).
Write `Q=P_gauge`, so `Q⁰ⁱ=−D_i`. At fixed G,
`δF=−h(δp∧r+p∧δr)`. Antisymmetry cancels the half in the
two-form pairing. The two new currents are the pure ones plus
`N_p−h N_F r` and `+h N_F p` respectively. Subtracting the old
ones gives `−h Q r,+h Q p`. Their divergences vanish on the gauge
equation by symmetry of the clock Hessians. Conversely the gauge
row is identical; closedness of either field implies the other's.

With `a=φ_t,d=χ_t,g=∇φ,k=∇χ`, the charge changes are
`+h D·k,−h D·g`. Their rate-weighted sum cancels
`D·(E_G−E_F)=h D·(d g−a k)` exactly. This checks the unchanged
translation energy independently of the metric variation (the lower
wedge is metric independent). Subtracting both charges leaves

    W_new−W_old = −h div[(χ−φ) D].

Compact D kills the boundary term at infinity. Gauss alone does **not**
kill it at a finite detector. Both densities vanish quadratically at
rest, so integrating the pointwise estimate gives the asserted
`O_L(R³ ε²/(1+t)²)` for either, uniformly in the ball center.

### 2. Check the repeated speed and derivative count

For either clock use unscaled `s=ĵ⁰−1` and gradient g. Since F vanishes
at rest and is smooth in the new chart, N begins at degree four and
its first derivatives cannot change the quadratic flux. Inverting the
pure momentum `1+s=a/√(3−2a²+2|g|²)` gives, through degree two,

    a−1 = s/3 − s²/3 + |g|²/3,
    s_t = div[g + 2s g/3],      g_t = ∇a.

For an outgoing radial input `g=−c s n`, `c²=1/3`, the quadratic
flux pair in the direction n is `s²(−2c/3,−2n/9)`. The outgoing
left row `(1,−3c n)` annihilates it. The other clock receives zero.
Thus the correction of [AT180](AMT-NULL-DECAY.md) needs only the
individual block's complementary eigenvalues `0,−c` before subtracting
c. No division by a difference of equal speeds occurs.

The cold work is `Σ(s²/3+|g|²)/2+|M|²/2`. Its positive Hessian
persists locally, with the **full** perturbed symmetrizer used at top
order. The two curls of gradients and two Maxwell divergences vanish
also after joint rotations, scaling and translations. On the constrained
Fourier slice the cold spatial symbol has singular values at least
`c|ξ|`; cutting off inside the cone adds only cutoff derivatives
`O(1/t)` to these constraints. Outside, the nonoutgoing acoustic
radial denominators have magnitude at least r. These are precisely the
interior and exterior estimates needed in AT180.

In its norm notation the top commutator products have total order ≤21
after counting the spatial derivative. After retaining the principal
term the largest order is ≤20, next ≤10. At order 15 the total is ≤16,
next ≤8: a cubic flux derivative costs `C M_low² E₂₀` even with mixed
inputs. In the normal correction an extra undifferentiated factor
multiplies the transport error; two angular derivatives and one radial
derivative on order 15 still fit below 20. Thus the same bootstrap
`M_low≤Kε/(1+t)` gives top growth exponent `CKε≤1/16`.
The slowest corrected forcing is `E₂₀² t^(−3/2)≤C_L ε² t^(−11/8)`;
the correction itself costs `C_L ε² t^(−7/8)`. Integration gives
uniform order 15, improves the pointwise bootstrap and leaves the
`t^(−3/8)` scattering tail. Fixed support controls initial weights.
Smallness keeps the inverse chart inside AT229, with unit support
speed and a bounded Lipschitz norm on every finite interval.

### 3. Uniform Maxwell expansion

For the [AT230 drive](AMT-NULL-TWO-EMISSION.md), `M(0)=0`. At cubic
order the free χ variation u gives `P=h³|∇u|²∇u`. In `(D,b_G)`
the additive source is **`(0,−curl P)`**: `D₃=E₃+P` cancels the
electric time derivative of P. Both divergences stay zero. With
`S_M` free Maxwell evolution this identifies

    M₃,∞ = ∫₀^∞ S_M(−t)(0,−curl P(t)) dt.

The free and exact fields (including amplitude) and one derivative
cost `C_L |δ|/(1+t)` pointwise, by the linear version and §2.
The full nonlinear forcing in H¹ costs this times `O_L(|δ|)` by
H² control. Including initial inversion error, the difference from
the linear solution in H¹ therefore costs `C_L δ² log(2+t)`.
In the differentiated trilinear difference put that error in L²,
differentiated or not, and the other two factors in supremum norms.
The integrated error is bounded by a constant times

    |δ|⁴ ∫₀^∞ [log(2+t)/(1+t)² + (1+t)⁻³] dt.

The last term covers the smooth higher flux. In particular at any T,

    ‖S_M(−T)M(T)−δ³ M₃,∞‖₂ ≤ C_L (|δ|⁴ + |δ|³/(1+T)).

This uses the cubic source tail, not a uniform quadratic Taylor
estimate for the clocks. Since `‖P‖₂=O_L((1+t)⁻²)`, using E₃
instead of D₃ only at infinity gives the same limit.

On the nonzero AT230 patch P eventually vanishes. The electric and
magnetic radiation amplitudes have equal magnitude; integrating with
`r² dr dω` and `dr=−dτ` gives exactly the stated positive lower
bound `2∫|Π_T A″|²/(4π)²` on the squared scattering norm.
Polarizing the integrable cubic estimate gives continuity on the
fixed support H²⁰ space. Pair the polynomial along a radiating
direction with its leading coefficient: the scalar cubic has at most
three roots. This proves density as well as openness among smooth
profiles there. Radial profiles give a zero control; the positive
amplitude threshold depends on the profile.

### 4. Where the work goes

By [free shell separation](AMT-NULL-ESCAPE.md#3-energy-allocation-perturbations-and-scope)
and constrained L² scattering, for `c<ν<1` the inner Maxwell norm
and outer acoustic norm tend to zero. Split `∫|D||k−g|` there:
each product of regional L² norms has one vanishing factor. Higher
work terms cost `O(‖U‖∞ ‖U‖₂²)` globally. Hence for **either** work,

    outer limit = ‖M_∞‖₂²/2 = δ⁶ ‖M₃,∞‖₂²/2 + O_L(|δ|⁷),
    inner limit = initial total work − outer limit.

The initial total is `3δ²‖f‖₂²/2+O_L(|δ|³)` since `s_χ=3δf+O(δ²)`.
There is no stationary remainder: constrained free waves have no
L² zero-speed component, and every fixed-size moving ball empties.

Indeed `E_F=D+h(k−g)+o_L²(1)` and `b_F=b_G+o_L²(1)` by the
electric inverse and wedge. For an additional check, §2 scattering
at time zero puts the acoustic limiting data within `O_L(δ²)` of
the linear drive. For that drive `∇u` has Fourier magnitude
`|sin(c|ξ|t) f̂(ξ)|/c`; radial integration and Riemann–Lebesgue give
limiting squared norm `‖f‖₂²/(2c²)`. The same equipartition holds
for general free gradient data by expanding sine and cosine terms
with integrable Fourier products. Consequently

    lim ∫_{|x|≤νT} |E_F(T)|² dx = h² δ² ‖f‖₂²/(2c²) + O_L(|δ|³).

That leading signal is already paid for by the clock energy.
The exterior F instead agrees asymptotically with the independent
Maxwell pair. These are rest-apparatus limits under joint boosts,
not a uniform finite-time shell error as δ tends to zero.
