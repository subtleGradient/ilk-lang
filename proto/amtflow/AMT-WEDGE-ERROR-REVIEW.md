# Independent audit of the single-pair repair cost

## AT70 analytic freeze

Check [AT70](AMT-WEDGE-ERROR.md) at `ab582ab` for a fixed
[AT69](AMT-WEDGE-RADIATION.md) witness, time and bath. Test the
quadratic gap, low frequencies of inverse curl, oscillatory errors,
longitudinal modes, pre-contact costs and a remote compensating
field. Reject a bound that needs uniform derivatives, confuses
physical and normalized energy, or discards a boundary term.
Analytic only; no campaign.

## Verdict · passes on whole-space slices

The finite causal domain bounds the support, not the domain of the
Fourier operators. The estimates apply to whole-space histories
(including smooth zero extensions); a computational window with
unaccounted incoming flux would not suffice. The weak estimate
requires `‖Y_b(T)‖₂ ≤ δ M′`, not merely bounded physical energy.
Neither the free comparison nor these inequalities establish a
material evolution law.

### Terminal gap

Write `b=Y_b(T)/δ`, `B=U_b(T)` and `D=b−B`. For the stipulated
[global lift](AMT-TOPOLOGY.md#two-global-constraints-the-tensor-does-not-have),
the single-pair potential has zero dot product with its curl.
Changing to `K b` adds a gradient on three-space; its integral
against compact solenoidal b vanishes even if the gauge scalar
does not decay. This requires the actual spatial curl identification.

In unitary Fourier variables `K` has Hermitian symbol
`i ξ×/|ξ|²`; curl times this symbol is transverse projection.
Thus `⟨D,K(b+B)⟩=−H(B)`. On the common ball the difference
kernel majorant has integral `∫_0^{2R} dr=2R`. With `d=‖D‖₂`,
`M=‖B‖₂`, Young's inequality gives
`(d+M)² ≥ M²+|H(B)|/(2R)`. The positive-root bound is correct
without a candidate energy assumption. Under `B(x)↦a B(x/L)`,
both helicity magnitude and `R M²` scale by `a² L⁴`.

### Low frequencies and weak convergence

Inside twice the radius the same kernel integral is `3R`. Outside,
the squared bound integrates to `4‖f‖₁²/(2πR)`, hence at most
`(8/3)R²‖f‖₂²`. Including the gradient gives a squared constant
`9+8/3+1 < 16`. Independently, center the ball and apply the
three-dimensional Hardy inequality in frequency:

    ‖Kf‖₂ ≤ ‖f̂/|ξ|‖₂ ≤ 2‖∇ξ f̂‖₂ = 2‖|x|f‖₂ ≤ 2R‖f‖₂.

The middle inequality follows by integrating `divξ(ξ/|ξ|²)=1/|ξ|²`
against `|f̂|²` and using Cauchy–Schwarz, then density in H¹.
Since `‖∇Kf‖₂≤‖f‖₂`, duality even gives

    ‖D‖_{−1,R} ≥ |H(B)| / [√5 (M+M′)].

For weak L² convergence, test against a finite L² ε-net of the
restricted H¹ unit ball (Rellich). The missed pairing is at most
`ε(M+M′)` uniformly, so convergence on that net would force the
dual norm to zero. No uniform derivative cost enters.

### Evolution and endpoints

With `A(E,b)=(−curl b,curl E)`, each Fourier block is
skew-Hermitian, zero on longitudinal slots. Hence `S(t)=exp(tA)`
is isometric with either weight. For `Z=Y−δU`,

    Z(T)=S(T−s)Z(s)+∫ₛᵀ S(T−t)ℛ(t) dt.

The pair norm dominates the terminal magnetic norm `δ‖D‖_X`.
This proves the stated sum bound; it does not locate the cost
after contact unless the **pair** error there is small. Curl and
row divergence have symbol norm at most `|ξ|`, giving the claimed
unit flux bound with the Euclidean or Frobenius norm.

For `ℛ=∂t F`, the integral is exactly

    F(T)−S(T−s)F(s)+∫ₛᵀ S(T−t) A F(t) dt.

Even zero endpoints leave a bulk term: take `F(t)=χ(t)S(t−s)g`
with smooth interior bump of integral one and smooth compact g
with `Ag≠0`. The term equals `S(T−s)Ag`. Its weak norm in general
is bounded by `∫ₛᵀ ‖F(t)‖₂ dt`; small endpoints alone do not suffice.

### Escaping support

For a compact potential P of B and an orthogonal reflection Q,
take `P_C(x)=Q P(Qᵀx)`. Its curl is `C(x)=−Q B(Qᵀx)`, reversing
helicity. Translate and dilate both supports together beyond the
original enclosing ball. Potential, curl and volume factors are
`L⁻¹,L⁻²,L³`, so self helicity stays opposite, both cross terms
vanish and the added squared L² norm falls as `1/L`. Even ordinary
L² tail tightness follows from strong convergence and cannot replace
the support hypothesis by itself. This example cancels only the
global invariant; it supplies neither a lift nor a causal repair
from fixed compact data at fixed time.
