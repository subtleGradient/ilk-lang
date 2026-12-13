# Can a gradient-dependent speed satisfy the cone and conserve work?

## Freeze AT167

Drop the quasilinear restriction of [AT166](AMT-REACTION-STEEPENING.md).
Test a fully nonlinear planar one-way equation `s_t=F(s,s_x)`
through a cold light branch, with exact slip induction and
positive primitive and gradient work. Use the actual
characteristic, not the profile speed. Allow arbitrary
smooth local higher-order work terms and both signs of
the wave. Test if work constrains the cubic speed corrections,
and supply an exact sign control. Analytic only.

## Result · conservation forces the two slowing corrections to oppose

Allowing a local gradient-dependent speed repairs the
kinematic freedom missing in [AT166](AMT-REACTION-STEEPENING.md),
but not the combined work and signal requirements. On
the scalar branch below the two cubic coefficients needed
to slow the signal at a plateau and at a node must have
**opposite** signs if either is nonzero.

### 1. Characteristic test

Keep the planar rest-bath identification, arbitrary small
smooth compact profiles and local work assumptions of
AT166. Use a transverse primitive `r=r(s)`, `r(0)=0`,
`r′(0)≠0`, and ordinary induction `e_perp=r′(s)F(s,p)`,
`p=s_x`. Suppose F is smooth with cold linearization
`F=−p+O((|s|+|p|)²)`. The opposite direction is reduced
to this convention by reversing the coordinate along the
wave. The linearized transport speed is **`−F_p`**, also
seen by differentiating in x. Its magnitude near zero must
satisfy

    −F_p ≤ q ≤ 1−(|r|²+|r′|² F²)/a,       a=α³.

Consequently `F_p+1` has a minimum at zero, so all
quadratic terms of F containing p vanish. Write

    F=−p+d s²+j s³+A s²p+B s p²+C p³+O((|s|+|p|)⁴).

Taking the exact quadratic Taylor inequality for the
characteristic along each axis gives

    A ≥ |r′(0)|²/a,          3C ≥ |r′(0)|²/a.

This uses both signs of the data and no estimate of a
finite-amplitude duration. In particular even a small
departure in the wrong direction fails on sufficiently
small reachable states.

### 2. Isolate one term in the work derivative

Use a smooth translation-invariant finite-jet density
after eliminating time derivatives. Require zero first
variation of integrated work at cold rest and quadratic
part, after integration by parts,

    E₂=½ ∫ (μ s²+ν p²+Σ_{i≥2} c_i |∂x^i s|²) dx,
    μ>0,     ν>0.

The sum is finite. Cross terms with odd total derivative
count integrate to zero. Higher amplitude terms in the
work are unrestricted. On any fixed compact profile
the contribution of `−s_x` to the derivative of **every**
translation-invariant functional vanishes exactly. Thus
only `F+p` needs testing. Differentiation in the launch
amplitude at zero is legitimate on a fixed smooth profile
because the resulting local integral uses only finitely
many bounded jets with compact support.

At cubic amplitude the sole term is the pairing of the
variation of E₂ with `d s²`. On profiles `s=S(x/L)`
its derivative-free part is `L μ d ∫ S³ dy`, with
all derivative contributions `O_S(L⁻¹)` for `L≥1`.
Choose S nonnegative nonzero. Hence `d=0`. At quartic
amplitude only the pairing of the same quadratic work
with the cubic part of F remains. In this finite sum
every integrated term of total derivative weight w
scales as `L^(1−w)`. The weight-three coefficient must
vanish separately. Its only contributions are

    ∫ (μ C s p³−ν A s_xx s² p) dx
       = (μ C+ν A) ∫ s p³ dx.

Neither j nor B has odd derivative weight. The last
integral need not vanish: take a smooth rise from zero
to one, flat at the ends, followed by the reversed rise
stretched by a factor two. Its falling contribution is
minus one quarter of the rising one. Therefore

    μ C+ν A=0.

This contradicts §1. All amplitude and dilation tests
are identities of derivatives at launch, not a long-time
geometrical-optics approximation.

### 3. Sign and scope controls

Take exactly `F=−p+A(s²p−(ν/μ)p³)` and E₂ with no
higher derivatives. It conserves E₂ for every smooth
compact history: the two weight-three terms cancel,
`s³p` and `p³ s_xx` are total derivatives, and translation
contributes nothing. For A positive it slows the plateau
but speeds up the node, where `−F_p=1+3A(ν/μ)p²`.
Reversing A swaps the failure. This is a rejected analytic
control, not a physical prescription.

The result needs a closed scalar profile family through
the cold light characteristic. Transfer into another
polarization, a longitudinal response not slaved to s
and its local jets, or a dispersive or nonlocal equation
can change the calculation. The [planar scope](AMT-REACTION-STEEPENING.md#3-a-second-independent-zero-crossing-test)
and joint-boost convention of AT166 apply. Analytic
deduction after `58906d3`.
