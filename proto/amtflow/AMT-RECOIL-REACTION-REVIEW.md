# Independent audit of added stress at a cold boundary

## Analytic freeze · AT157

Check [AT157](AMT-RECOIL-REACTION.md) under the
[AT153 tensor bounds](AMT-RECOIL-FRAMELESS.md#1-what-regularity-is-measured)
and [AT156 support hypothesis](AMT-RECOIL-COMPLETION.md), with finite
`h₀≥0`. Analytic only; no evolution or physical admission.

Track the added divergence and connection terms through the trace
estimate. Reject any loss of order or use of an uncontrolled frame
derivative. Recover both cap limits with one denominator, including
arbitrarily flat contact. Test null rejection independently on magnetic
remainders. Recompute the sublight coefficients for both signs of speed
and flux, arbitrary bounded boosts and an isotropic saturation control.
Distinguish normal contraction from laboratory pressure and check the
separately conserved case.

## Verdict · passes under the stated hypotheses

Reviewed [AT157](AMT-RECOIL-REACTION.md) blob `f2c0a49`. Interpret the
derivative bound on R weakly, excluding singular jump terms. The
conclusions concern exposed contacts of the joint spacetime support.
The causal estimate with matching support is an independent assumption.

### Orders in the balance

In the [current expansion](AMT-RECOIL-REFLECTION.md#1-bounds-needed-at-the-boundary)
both new connection contractions cost `O(w²)` since `Γ=O(1)`.
Initially `∂B,∂D,∂Z,∂R=O(w)` and the whole current is `O(w)`,
so conservation gives `div A^♯=O(w)`. The torsion trace is therefore
`O(w)`, as is the connection trace. Its product with the current
costs `O(w²)`. In the other contraction only the skew can contribute
at first order, giving `∂^ν Z+O(w²)`. This adds one to the Z
coefficient, leaving R with coefficient one in Q. Maxwell divergence
costs `O(|A|)(|div A^♯|+|dA|)=O(w²)`. No derivative of u enters.
If `div R=O(w²)`, including separate covariant conservation, deleting
R from the divergence estimate recovers AT156 regardless of its sign.

### One shrinking cap

The smaller empty ball touches support only at the chosen point.
Use a positively rescaled radius squared minus squared distance for f.
On occupied points with `p=(f+δ)₊>0`, compactness gives `df→ξ`
uniformly and `p≤δ`. For timelike df the two-sided energy test with
`p^k` gives `kc∫p^(k−1)E≤Cδ∫p^(k−1)E` for some `c>0` by the
strict time margin, impossible by matching support.

Otherwise `I=∫p^(k−2)w²>0` since p is positive around contact.
The compact C² test `p^k` is admissible by smoothing. Its Hessian
annihilates the skew exactly. After division by `k(k−1)I`, terms
involving `∂²f` or the divergence errors cost `O(δ)`; replacing df
in the leading term costs `O(sup|df−ξ|)` on the occupied cap since
`|Q|+|M|≤Cw²`. Thus `⟨Q[ξ]⟩→0`. Testing M with `L d(p^k)` for
constant L gives `⟨M(ξ,Lξ)⟩→0`; choosing Lξ successively as each
coordinate covector gives the vector limit. Neither test divides by
an independent field norm or assumes a rate of decay for I.

### Independent null check using only the energy row

For `|s|=1`, `|τ|=γ|s−v·n|≥1−V>0`. Since `1/q−q≥2D`,
the scalar limit and null inequality force `⟨D⟩→0`, hence
`⟨|e|²⟩→0` in material components. In bath components write
`U=M⁰⁰`, `P=M⁰ⁱ` (the flux vector). The vector limit gives
`⟨U−s n·P⟩→0`. Directly from the field energy and cross product,

    Z² ≤ U²−|P|² ≤ 2U(U−s n·P).

Thus `⟨|Z|⟩→0` by Cauchy–Schwarz since `U=O(w²)`. Invariance
gives `|b|²=2Z+|e|²` in each material frame. Bounded boosts imply
`w²≤C(D+|b|²)`, contradicting `⟨w²⟩=1`. This includes magnetic
dominance without a reflection multiplier or a limit of the frames.

### Sublight cost and sharpness

For fixed `l=1−s²>0`, put `r=R⁰⁰`, `j=R⁰ⁿ`. Both null tests give
`R_nn+r≥2|j|`, hence `R[ξ]≥−lr+2(1−|s|)|j|`. The scalar limit yields

    ⟨r⟩ ≥ ⟨(1/q+h₀)D + (1+h₀)Z + (1/q−q)τ²/l
              + 2|j|/(1+|s|)⟩ − o(1).

Using `1/q≥1`, `1/q−q=2D+D²/q` and `|e|²≤aD` gives exactly
AT157's bound. Before the flux term the simplified integrand exceeds
`c w²` for some `c>0`, so `limsup ⟨R[ξ]⟩≤−lc`. This is tension
along the spacelike conormal (divide by l for a unit normal), not
necessarily `R_nn<0` in the bath. For either sign of s,
`|τ|≥max(|s|−V,0)`; at rest `τ²=s²`. The near-light cost uses
fixed-speed cap limits first, with a common boost bound and nonvanishing
load share for divergence as `|s|→1`.

At rest with `A=0`, `D>0`, `R=−λDη` saturates both null tests.
Then `Q[ξ]/D=l(1/q+h₀−λ)+(1/q−q)s²/D`, confirming the stated
sharp value for the unsimplified inequality. This algebraic equality
does not establish a conserved coupled history or sufficient conditions
for a front.
