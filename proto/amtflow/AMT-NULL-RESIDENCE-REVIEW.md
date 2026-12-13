# Independent check of AT176

## Analytic freeze

Review [AT176](AMT-NULL-RESIDENCE.md) (draft blob `c744f7412268d716025bc8e8bddc1fdef45aa275`)
against the full [AT175 action](AMT-NULL-CLOCK.md). Require local
translation subtractions, both virial signs, uniform nonlinear bounds
with the printed constants, and closure of the moving Hardy, cutoff and
endpoint estimates at the stated exponent. Fail any unsupported step;
distinguish loose bounds from false ones. Allow neither integrable
linear charges nor an L² potential as extra hypotheses. Analytic only;
no physical admission.

## Verdict: pass for the stated smooth, globally weak histories

The exponent `β/256` holds; for example `C(β)=4096/β` suffices.
The speed is relative to the uniform exterior clock. This excludes
positive long-time average energy in a fixed-radius moving ball under
one uniform margin β. It does not establish global existence or
pointwise decay.

### Local currents and the moving virial

Use AT176 notation. In the order energy, flux, momentum, stress, the
full AT175 currents **minus** the proposed relative ones are exactly

    (3/4+j, k, −g, (1/4+a) Id).

The two divergences vanish by the shift equation and `g_t=∇a`.
In particular subtracting just the constant background would leave
linear terms. No spatial integral of the difference is needed.
Directly, `dL₀=j da+k·dg+D·dE−B·db`; the
[curl signs](AMT-NULL-OVERLAP.md) give
`D_t=−curl B`, `b_t=curl E`, hence `H_t=−div(a k−E×B)`.
In momentum balance the gauge pair with pressure `L₀+b·B` leaves
`j ∂ᵢa+k·∂ᵢg` in component i after both Gauss constraints.
The pair `−j gᵢ, −k gᵢ` cancels it by gradient compatibility.

Differentiating `y·p` costs `−c′·p`; differentiating its spatial
flux contributes `tr T`. Subtracting the ψ-weighted shift current
therefore gives, before the velocity term,

    3L₀+2b·B−D·E−2g·k−a j.

At quadratic order this is Z: the scalar trace alone is
`(9a²−|g|²)/2`, corrected by `−3a²+|g|²`. Also
`3|a||g|≤√3(3a²+|g|²)/2` and `|E×b|≤W₀`.
The √3 loss is attained algebraically by pure clock data with
`|g|=√3|a|`.

### Uniform estimates

For `d≤1/16`, `(15/16)²−1/256≤Y≤(17/16)²`. Put
`r=|−g/(1+a)|≤1/15`. Unit state variations give
`|δv_clock|≤(1+r)16/15<2`, `|δγ²|≤4rγ⁴<1`.
The boosted bracket in W is at most `(1+r)²W₀` since the
Maxwell stress norm and cross product are bounded by W₀.
Thus `W≤(1+r)W₀/(1−r)`. Differentiating the bracket and
prefactor gives

    |δW| ≤ (1+r)²W₀ + γ²[(1+2r+4r²)d + 4(1+r)W₀] ≤ 10d.

Here the stress derivative costs at most `d+2d` by differentiating
`W₀ Id−E⊗E−b⊗b`. With `h=1−d²`, `|X|≤d²/2`,
`|δX|≤2d`, the exact remainder satisfies

    |N| ≤ d³+d⁴/4+d⁴/(4h) ≤ 2d³,
    |δN| ≤ 3d²+d³+2d³/h+10d⁵/(4h²) ≤ 10d².

Each effort error therefore costs at most `10d²`. In units of d³
the H error costs `10+2` by joint contraction, p and F each at
most 20, stress at most `2+10+30`, and the shift contraction
at most 10. The trace costs `6+20+10+10`, counting the net
two magnetic copies. Including shift and motion gives `76d³`
or less since `v≤1`. This is at most `152d Z`, covered by the
256 margin. On `d≤1/256`, H lies between `Z/2` and `2Z`;
quadratic stress has norm at most `Z+|g|²`, quadratic flux
at most Z, and `|j|+|k|≤4d+20d²`. These imply all printed
flux bounds. Fixed spatial cutoffs of scale L lose at most
`O(1/L)∫₀ᵀ∫H` in energy balance, giving conservation.

### Moving weight and explicit closure

One L⁶ representative persists: time integration of a gives an L²
difference on finite intervals, with L² gradient by subtraction.
For each center separately,

    div(w y/ρ²) = (w/ρ²)[3−(2+δ)|y|²/ρ²].

Integration against ψ² and Cauchy–Schwarz give the stated Hardy
constant `4/(1−δ)²`. Compact approximation costs at most
`C‖ψ‖²_{L⁶(annulus)}` in squared cutoff-gradient error by Hölder;
Fatou suffices on the left. This also works for weight one.
Consequently for `m=w` or `1`,

    ∫m |ψ|d/ρ ≤ 4∫m d² ≤ 8∫m Z,
    ∫m |J−c′V|/ρ ≤ 68∫m Z,     ∫m |V|/ρ ≤ 58∫m Z.

Write `A=∫wχ Z`, `q=(R₀/L)^δ`, `L=2T`, with `0≤χ≤1`.
Both weights translate, so their combined derivative pairs with
`J−c′V` almost everywhere even for Lipschitz c. The w derivative
costs at most `68δ(A+2qℰ)` per slice: apply Hardy globally **before**
splitting off `ρ>L`. On the cutoff annulus `ρ|∇χ|≤4`, giving
`544qℰ` per slice. Each endpoint costs at most `232Lqℰ`
by `ρw≤2Lq` and the unweighted V bound. Thus

    (β−68δ) ∫₀ᵀ A dt ≤ (928+544+136δ) T q ℰ.

On the ball `χ=1`, `H≤2·2^(δ/2) w Z`. Using
`q=2^(−δ)(R₀/T)^δ` gives the prefactor above. Neither the
Hardy step nor the exterior estimate requires a radiation sign.
