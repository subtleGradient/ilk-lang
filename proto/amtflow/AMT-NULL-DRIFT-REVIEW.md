# Independent rigid-drift audit · AT186

## Freeze

Check [AT186](AMT-NULL-DRIFT.md) (draft blob `3fbd79a`) against
[AT181](AMT-NULL-PUMP.md) and [AT179](AMT-NULL-EXCEPTIONAL.md)
at `9e7dbb0`. Reconstruct the moving equations, gauge constraints,
amplitude tests and directional virial including noncompact tails.
Check the mixed Maxwell coefficient before cancellation, the exact
clock domain and nonlinear bounds, and both mean and difference modes
at rest, at sound, above sound and approaching light speed. Require
control uniform through the sonic degeneracy and justify any kernel
removal. An omitted exchange, boundary term or uncontrolled sign blocks
the proof; it would not establish existence. Analytic comparison only,
no physical admission.

## Verdict · pass

For each fixed `V=|v|<1`, the stated smooth rigid profiles on all of
three-space have zero fields and zero clock gradients relative to the
bath. The hypotheses are `g_i,e,b ∈ L²` and a pointwise norm bound on
each by `h≤min(1/4096,√(1−V²)/128)`. No bound on the integral size
or on finite κ enters. The neighborhood shrinks at light speed, not
at sound speed. This tests the three-clock comparison, not evolving
shapes, oscillatory interiors or strong cores.

### Reduction and constrained tests

The stationary generator is `K=∂t+v·∇x` in bath coordinates.
Contracting the AT181 two-form with K gives spatial entries
`−E+v×b=−e`. Thus `E=e+v×b`; closure gives `curl e=div b=0`.
Use `e=∇A₀`, `b=−curl A` in the moving chart. A bath clock current
`j` now has spatial flux `j_sp−v j⁰`; this is precisely the derivative
of the reduced density with respect to its gradient, up to the constant
v from linear subtraction. In particular the rate `1−v·g_i` varies.
Likewise `L_b` includes the extra `L_E×v` at fixed e.

Put `X=ψ₂−ψ₁`, `Y=ψ₃−ψ₁`, `p=∇X`, `q=∇Y`, `m=Σg_i/3`.
The target two-form `−X d(mean clock)∧dY` has derivative
`dφ₁∧dφ₂∧dφ₃`, so compact tests with closed F give the original
exchange. Its two reduced densities are

    T₃=κ X b·q,       T₄=κ X e·(m×q).

Indeed `div L_e=κ m·(p×q)` and `curl L_b=−κ p×q`: the spatial
source is the bath current minus v times its charge. The sum of
clock sources including κ is `−κ e·(p×q)`, cancelling gauge work
along K. This representative has stationary momenta, so time cutoff
derivatives integrate to zero. Testing A, A₀, all clock profiles and
their common mean gives zero integrals respectively of

    B+T₃,   D+T₄,   U+2T₃+3T₄,   N+T₄

in AT186 notation. This yields both eliminated identities without
assuming either source vanishes.

Under compact spatial pullback the pump is an integrated top form.
For diagonal derivative `diag(w_j)` the covectors have weights `w_j`,
b has weights `w−w_j` by the cofactor formula, and the inverse
Jacobian contributes `−w`, `w=Σw_j`. Negating gives exactly `F_w`
of AT186. In the cutoff annulus the full derivative need not be
diagonal, but is bounded; its contraction costs `O(Σ|g_i|²+H²)`
since the subtracted L vanishes to second order. For amplitude tests
choose homogeneous H¹ potentials (Coulomb inversion for b), hence L⁶.
Every pump effort on a differentiated variable is in L² by
`L⁶·L³` with additional bounded factors, using `L²∩L∞ ⊂ L³`.
The paired undifferentiated X term is in L¹ by `L⁶·L³·L²`.
Cutoff errors vanish by the L⁶ and L² tails and scale-invariant L³
norm of the cutoff gradient. No finite first moment is required.

### Quadratic signs

Write `a=b₀`, so `w=2a−2`. After both amplitude additions the
coefficients on `e_j L_ej` and `b_j L_bj` are respectively

    c_j=3/2−w_j,       f_j=w_j−w−3/2.

In `I=(|e|²−|b_parallel|²−(1−V²)|b_perp|²)/2+e·(v×b)`,
each mixed monomial has coefficient `w+c_perp+f_perp=0`.
With unequal transverse weights it would instead have `w_k−w_j`
for `e_j b_k`; treating the mixed term as a square would miss this
check. The pure coefficients `w/2+c_j` and `−w/2−f_j` coincide:
`a+5/2` parallel and `1/2` transverse, with the original transverse
magnetic factor `1−V²`.

Orthogonally split clock-label space into the normalized mean
`√3 m` and its two differences. For `−Δ_i/2` the difference
coefficient is `w_j−w/2−3/4` times the directional metric entry;
the mean adds `15/4` inside this factor. Thus with `d=1−3V²`:

| Mode | Transverse | Parallel, a=−2 | Parallel, a=3 |
|---|---:|---:|---:|
| Difference | 1/4 | d/4 | −19d/4 |
| Mean | 4 | 4d | −d |

This recovers isotropy at rest and shows exactly why keeping the
rest weights fails above sound. Switching to 3 for `d<0` gives
at least `Σ S_i/4` throughout, including the semidefinite sonic case.

### Exact domain and remainders

`|Y_i−1|≤2h+h²` for the kinetic arguments, and bath clock speeds
are at most `s=h/(1−h)`. Relative speeds are at most `2s/(1+s²)<1/4`.
With `H²=|e|²+|b|²`, the bath field map has norm at most `√3`.
Thus `W≤[(1+s)/(1−s)] 3H²/2≤3H²<1/16` by the Maxwell boost bound.
These are the [AT181 domain tests](AMT-NULL-PUMP.md#3-all-principal-modes).

For `u=v·g`, let `A=1+2u`, `r=√(3−2Y_i)`. Direct substitution
gives `r²=A²+2Δ`, and the subtracted pressure is `(A−r)/2=−Δ/(A+r)`.
Since `|Δ|≤2h²`, `|∇Δ|≤4h`, one has `r>0.999`,
`|r−A|≤4h²/1.99`, and `|∇r|≤(2A+4h)/r`. Hence for `l=1/(A+r)`,
`|l−1/2|≤3h`, `|∇l|≤3`. In the seminorm with parallel weight
`|d|`, the map `g↦Z` in AT186 has norm at most `11/4+15/4=6.5`
by mean projection; also `|Z_i|≤6.5h`. Weighted Cauchy gives
`Σ|Z_i·∇Δ_i|≤13 Σ S_i`. The three errors from volume, differentiating
Δ and differentiating l therefore cost at most
`(18+39+19.5)h Σ S_i`, within the claimed 90. No division by d occurs.

For `z=(e,b)`, the orthogonal equal-length bath gradients of I,J
give `|∂z R|≤9H³`, `R≤9H⁴/4`. Positive quadratic W gives
`|∂z W|≤6H`. The derivative norm of `−g₁/(1−u₁)` is at most
`(1−h)⁻²`; the additional rapidity factor is at most `1/(1−s²)`.
Using twice the rest momentum bound as in [AT185](AMT-NULL-STATIC.md)
gives `|∂g₁ W|≤12H²`. With `1−W≥15/16`, the quotient rule bounds
`R/(1−W)` and its z and clock derivatives respectively by
`4H⁴,20H³,64H⁶`. Since `|c_j|,|f_j|≤7.5`, its cost is at most
`(24+150+6.5·64hH²)H⁴<512H⁴` for nonzero H, zero otherwise.

Thus the integrated zero density dominates
`(1/4−90/4096)Σ S_i + (7/16)(1−V²)H²`.
At sound the uncontrolled parallel gradients have zero transverse
derivatives by compatibility. An L² function constant across each
infinite transverse plane vanishes almost everywhere, hence everywhere
by smoothness. Plane waves violate this tail hypothesis. At `V=1`
the magnetic lower bound itself degenerates; no lightlike extension
follows.
