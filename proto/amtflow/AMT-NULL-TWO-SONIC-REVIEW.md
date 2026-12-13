# Independent review of AT238

## Freeze

Review [the sonic exclusion](AMT-NULL-TWO-SONIC.md), working blob
`53348cd1b8b703a3baea848721f53380ce6f7751` over `fd5437c`.
Reconstruct the transverse Maxwell inverse, moving and shift flux signs,
matched pressure and differentiated wedge estimate from the action.
Require uniform absorption on both sides of sound, including zero
contrast and the common sonic mode, using only weak pointwise size and
finite work on R³. Check what fails under subtraction. Reject any
uncontrolled longitudinal remainder or implicit boundary assumption.
Analytic model audit only; no physical admission.

## Verdict · passes for the original action

The smallness threshold can depend on the gap to light but need not
depend on the gap to sound or on total work. The key is that the only
longitudinal error unweighted by `|Δ|` is paid for by the **contrast**
quartic, never by a fourth power of the common gradient.

### Constrained response

Use [AT229](AMT-NULL-TWO-CONE.md) in the independent G chart
(`G=d(A+hφ dχ)`) and [AT236's subtracted variables](AMT-NULL-TWO-VIRIAL.md).
Positive quadratic work near rest gives `X∈L²`; compatibility gives
`∇(a_i+v l_i)=0`, hence zero mismatch. Put `w=v e₁`, `C=n×`,
`s=w·n`, `q=E−D`, `r=H−b`. From `Ḋ=−curl H`, `ḃ=curl E`
the Fourier equations away from zero are

    (s Id − M)(D,b) = (Cr,−Cq),    M(D,b)=(Cb,−CD).

Both rows are transverse by the two constraints. There `M*=M`,
`M²=Id`, so the inverse costs at most `1/(1−v_*)`. No L² mass
can sit at the origin. Returning to E costs one more `‖q‖₂`.
Since `(q,r)=−(N_E,N_b)` at fixed clocks, its size is `O(|F|³)`.
With `x=|hJ|`, `y=|G|+|t|`, the wedge gives `|F|≤x+C y`:
the 01 slot of K is `(1−v l₁)l₂−(1−v l₂)l₁=J` and every
other slot contains a transverse factor. Thus

    ‖G‖₂ ≤ C_* [d ‖x²‖₂ + d² (‖G‖₂+‖t‖₂)].

Absorb the last G term. This also bounds D and H by `O_*(d√B)`
in L², by the same effort estimate. Only exact rigid histories
were inverted.

### Signs and tails

Differentiating `−D×b` gives `(curl H)×b−D×curl E`.
Its first component is `b·∇H₁+D·∇E₁−b·∂₁H−D·∂₁E`.
Combining with `∂₁ℓ` and the scalar balances gives the AT236
stress. In the moving frame the first flux component is

    T₁₁−v m₁ = L−Σ l_i(j_i1−vπ_i)
                + b·H−b₁H₁−D₁E₁+v(D×b)₁.

Independent sign check: `curl(H+w×D)=curl(E−w×b)=0` by rigidity
and the constraints. Pairing the first with b gives
`∫[b·H+v(D×b)₁]=0`. All gauge products, including `I(G)`,
are individually `O_*(d²B)` in L¹.

The moving momentum flux is quadratic and integrable. Testing its
divergence with `x₁ χ(x/R)` costs only a bounded multiple of its
annular tail, so the displayed component integrates to zero.
The moving shift flux is `j_i−wπ_i=(L_li,L_ti)` by the chain
rule at fixed G. Its L² pairing with `g_i` vanishes by transverse
versus longitudinal Fourier support at each nonzero frequency.
Neither argument uses integrability of the potentials.

### Pressure and quartic

From [AT179](AMT-NULL-EXCEPTIONAL.md), `P(Y)−P(1)=(1−√(3−2Y))/2`.
Insert `Y=(1−vl)²−l²−|t|²` for one clock and subtract `a=−vl`.
With `A=1+2vl`, `Q=Δl²+|t|²`, `Δ=1−3v²`, this gives exactly

    (A−√(A²+2Q))/2 = −Q/(A+√(A²+2Q)).

The inverse denominator is smooth uniformly near rest, even for
negative Q. Its deviation from 1/2 and each radial derivative are
`O(d)`. Each radial derivative of Q is bounded by
`2(|Δ|l²+|t|²)`. In particular the pure common longitudinal pressure
at sound vanishes identically, not just to quadratic order.

For either radial operator R, write `F=F₀+Z` with F₀ purely electric
of signed strength `−hJ`. Then `|Z|+|RZ|≤C y` by the slot expansion.
The invariant quartic at F₀ is `U=x⁴/4`; its longitudinal and
transverse radial derivatives are `4U,0`. Every other monomial,
even after differentiation, costs at most `C(x³y+y⁴)`. The moving
axis has bounded radial derivatives, so `W,RW=O((x+y)²)` and
the denominator adds at most `C(x+y)⁶`. Integration closes because

    ∫x³y ≤ ‖x‖∞ ‖x²‖₂ ‖y‖₂,    ∫y⁴ ≤ ‖y‖∞² ‖y‖₂²,
    ∫(x+y)⁶ ≤ C d² ∫(x⁴+y⁴).

This proves the `O_*(dB)` error without dividing by J.

### Coercivity and scope

Adding λ times the shift identity to the moving stress gives coefficients
`(1/2−λ,−1/2−λ,−3+4λ)` on `(Δ|l|²,|t|²,U)`. For `Δ≤0` take
zero; for `Δ>0` any `1/2<λ<3/4` works. At `5/8` the weakest
negative coefficient against `(|Δ||l|²,|t|²,x⁴)` is `−1/8`.
Absorption forces `t=G=0`. At sound even the common gradient must
vanish: its Fourier transform would be supported on the longitudinal
axis, a null set in R³. This last step would fail for plane waves.

[AT235](AMT-NULL-TWO-SUBTRACTION.md) subtracts `U` on the longitudinal
slice to fourth order, removing the `x⁴` margin for every λ. The
estimate therefore leaves that sonic case open. The result concerns
smooth weak-amplitude rigid profiles in the exterior bath frame,
not deforming solutions or a uniform limit as drift approaches light.
