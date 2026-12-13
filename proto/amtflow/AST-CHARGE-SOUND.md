# Can a rotating doublet pump sound in resting material?

## CS1 freeze · analytic only

OURS, flat η, `c=1`, [W1 bulk](AST-WEDGE-BIRTH.md) with κ zero,
[R1](SC1-RELAX.md) at relaxed cold unit density, both masses. Canonical
doublet with `V(r)=m_f²r²/2−g r⁴/4+λ r⁶/6`, `r²=φ²+ψ²`,
`g,λ>0`, `m_f²>3g²/(16λ)`. Test a homogeneous circular orbit of
radius F and frequency ω. Predict a causal principal parametric band
near half the drive frequency even with finite relaxation. Require a
quantitative sufficient growth condition controlling discarded harmonics,
a compatible example, and an unpumped control. Track exchange and
distinguish temporal growth on an infinite plateau from escape or
instability of a localized standing field. No campaign, source attribution
to PP, or physical admission; apply the [relativity audit](RELATIVITY.md).

## CS1 result · freeze `89d3d2b`

**Yes on an infinite plateau.** At the R1 test value `α=1/137`,
`F=0.02` suffices for an open band with amplitude growth rate greater
than `0.001 |ω|` for either mass and any constant `0<τ<∞`. The band
location depends on τ. This is an existence bound, not the onset
threshold. It does not decide stability of a finite object.

### Where the work comes from

In the material rest frame take `φ+iψ=F exp(iωt)`, `F>0`,
`ω²=m_f²−gF²+λF⁴>0` (the homogeneous field equation). There is no
material rotation. At `s=1` pressure is constant, enthalpy `w=m+1`
with `m=1/2` or `1`, and both W1 field sources vanish to first order.
The field perturbations can consistently be set to zero. But the
pressure increment is `K q`, with `q=δs=−div ξ` for displacement ξ,
`K=e_ss=1+F cos(ωt)`. The ψ coupling starts one order later in
pressure. With `v=ξ_t`, tensile shear σ and zero first-order heat,
the [R1 tangent](AST-SCALAR-RELAX.md) gives

    q_t = −div v,                  w v_t = −∇(K q) + div σ,
    σ_t + a σ = 2α dev sym ∇v,     a=1/τ,     b=4α/3.

These equations also hold for spatially varying standing amplitude
F(x), with K **inside** the gradient. The rest-frame frozen speeds
squared are `α/w` and `(K+b)/w`; the canonical fields have unit front
speed. Require `|F|<min(1,m−b)` everywhere for positive bulk modulus
and strict material cone margins throughout the cycle. This checks
the relaxed background tangent only. Its positive energy and flux obey

    E = (w |v|² + K q²)/2 + σ:σ/(4α),     J = K q v − σ v,
    E_t + div J = K_t q²/2 − a σ:σ/(2α).

The last loss goes into heat. The first term has either sign: the
reciprocal φ equation has source `−q²/2` in `∂tt−Δ` convention,
so its work on the background cancels the pump at quadratic order.
Exact rest needs no acoustic forcing; growth requires a perturbation.

### A sufficient band with no rotating-wave truncation

For longitudinal wave number `k>0` let `z=−σ_nn`, n the wave direction.
Then `w q_tt/k² + K q + z=0`, `z_t+a z=b q_t`. For F zero, the
characteristic cubic has coefficients `1,a,(1+b)k²/w,a k²/w`;
all roots strictly decay by the cubic Hurwitz criterion. Thus at fixed
k, τ and nonzero drive frequency there is also a small stable interval
by continuity of the period map.

Put `Ω=|ω|/2`, `h=F/2`, `L=w Ω²/k²`. Seek a real exponential rate
`u≥0` times an antiperiodic function over one pump period `π/Ω`.
For odd integers j the Fourier equations are

    p_j = u+i j Ω,      D_j(u)=1+L (p_j/Ω)²+b p_j/(a+p_j),
    D_j q_j + h(q_{j−2}+q_{j+2})=0,       z_j=b p_j q_j/(a+p_j).

For any proposed lower rate `u₀≥0`, sufficient conditions are

    B = 9L−1−b−F > 0,
    |D_1(u₀)| + h²/B < h.                                    (1)

Indeed for `|j|≥3`, `|D_j|≥L(j²+u²/Ω²)−1−b` since the relaxation
factor has modulus at most one. On each separate tail the shift
coupling has ℓ² norm at most F, so the inverse exists with norm at
most `1/B` by a Neumann series. Elimination changes the `j=1`
diagonal by a continuous correction of modulus at most `h²/B`,
the opposite diagonal by its conjugate, and leaves their mutual
coupling h intact. The reduced determinant `|D_1+correction|²−h²`
is negative at u₀ and positive for large u. A zero gives a true
mode with `u>u₀`: the tails reconstruct in ℓ² with `j² q_j` in ℓ²
by the equations, and conjugation with index reversal permits real
data. The period multiplier is `−exp(uπ/Ω)`. Strict inequalities
persist over a wave-number interval, permitting finite-energy growing
wave packets by Fourier superposition on the uniform background.

At zero trial rate choose

    L_* = 1+b Ω²/(a²+Ω²),      k_* = Ω √(w/L_*).

This cancels real detuning and leaves loss `b a Ω/(a²+Ω²)≤b/2`.
More generally `|D_1(0)|²=(L−L_*)²+[b a Ω/(a²+Ω²)]²`, giving an
explicit detuning test in (1). At `L=L_*`, `u₀=0.002 Ω`, write
`d=u₀/Ω`. The change in D is bounded by
`(1+b)(2d+d²)+b d/2` using `|a+u₀+iΩ|≥|a+iΩ|`.
For `b=4/411`, `F=0.02`, `B>7.96`, the left side of (1) is below
`0.009` versus `h=0.01`. Both masses satisfy the cone bound.
For example `λ=1`, `g=4F²/3`, `m_f²=1+gF²−F⁴` gives `|ω|=1`
and the required strict potential inequality. These are illustrative
constants, not measured inputs or a claim of a finite profile at
that frequency.

### What a finite plateau buys

If the standing solution were exactly uniform on a ball, data matching
a growing wave there would reproduce it at the center for times less
than the radius divided by `√[(1+F+b)/w]`, by the acoustic domain of
dependence. This is a transient comparison only. A smooth localized
standing solution generally has a varying core and a tail; its Fourier
modes mix, and the exterior `F→0` supports damped outgoing sound.
Neither periodic box feedback nor a plane wave filling space models
that loss.

For a real growing Floquet disturbance on a fixed region, with period
T chosen to repeat the shape up to sign, the integrated pump over T
must pay the integrated R1 heat, **plus** net outward J flux, **plus**
`(exp(2uT)−1)` times initial regional E. A packet amplified on one
pass can still leave a quiet core. To infer a localized linear
instability require, for example, a positive-rate mode regular inside
and matched to the no-incoming exterior for the actual F(x). The
plateau test supplies neither that match nor a nonlinear lifetime.
