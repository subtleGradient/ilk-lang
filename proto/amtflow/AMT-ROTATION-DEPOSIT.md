# Can irreversible entropy deposition start the massive mode?

## Freeze AT98

Test the neutral `s(ζ−1)u` exception of [AT97](AMT-ROTATION-SOURCE.md)
without a second spatial shape. Count the extra state and
coefficient. Require a covariant current, exact work and
production, constrained evolution and the coupled weak loaded
cone. Test actual field onset from initially homogeneous rest
under smooth compact potential forcing, distinguishing temporal
potential, slip, spatial curl and PP requirements. Include
the no-production control. Analytic comparison only.

## Result · a causal weak onset with an extra material distinction

There is an algebraic way for shear heating to start the
massive field, including nonzero comoving magnetic response,
without moving the principal cone at a given state. The cost
is a specific-entropy memory beyond the reduced n,B mechanics,
a new coupling, and longitudinal slip. This is **OURS**, not
a PP identification or evidence of a trapped object.

### 1. Coupling, work and the changed Gauss equation

Keep [AT65](AMT-ROTATION-RECOIL.md) with strict `a>α⁻³`,
and distinguish label density s from `n=sζ` as in
[AT36](AMT-ENTROPY-CURRENT.md). Use a signed constant k,
nonzero, and add

    ℒ_int=N k h w,    h=n−s=s(ζ−1),     w=R_μ u^μ.

Thus `h=0` at ζ one for any reversible compression. With
closed label coframes, `sqrt(−det η) s u` is the alternating
product of the three label gradients, independent of metric.
The interaction contributes **zero explicit Hilbert stress**,
not zero reaction. Keep AT65's T and require `div T=f_ext`
with force orthogonal to u. Denote the original field current
by j and the excitation by D as in AT65, divided by N. Use

    ∂μ D^{μν}+j^ν+k h u^ν=0,       ∂μ(j^μ+k h u^μ)=0,
    Θ_eff=Θ−N k w,     s D_u ζ=Q/Θ_eff,     div(s u)=0,
    div(h u)=Q/Θ_eff,      D_u=u·∂.

The second current equation is the divergence of the first.
At material rest Gauss is now `div d+w/g+k h=0` in the
instantaneously aligned **fixed** frame (differentiate the
lab excitation). In particular `p=−w/g` is no longer simply
the divergence of d. On an inertial initial slice Gauss fixes
the temporal conjugate, not an independent initial scalar wave.
The algebraic branch and temperature must stay regular and
`Θ_eff>0`; all hold sufficiently near the reference.

The shape rate and Q are exactly those of AT36: there is
no natural metric in the new term. In the [work identity](AMT-ENTROPY-EXCHANGE.md#3-close-the-energy-projection-including-anisotropic-relaxation)
the ζ derivative gains `N k s w`, leaving the time projection
`−s Θ_eff D_u ζ+Q=0`. Using the old temperature instead would
leave `N k w Q/Θ`. The symmetric total current thus accounts
for power and torque, including the imposed force. One must
solve the spatial momentum equation for that **total** stress
with the modified field evolution. Keeping the original material
acceleration would not enforce this identity.

### 2. Why the new current does not widen the front

Use the [AT65 first-order extension](AMT-ROTATION-RECOIL.md#2-the-longitudinal-mode-and-the-coupled-support-test).
In its scalar current row replace `div j=0` by
`div j=−k Q/Θ_eff`, an algebraic source. Add `k h u` to
the full field residual; its rest spatial projection is zero.
Its divergence vanishes by the scalar row and the h equation,
so the Gauss residual parallel to u propagates from zero.
The K closure and one-form compatibility proof is unchanged.
In the material rows one can use the **original** AT65 spatial
extension plus algebraic forces: the diffeomorphism identity
for the original action now has a nonzero R Euler residual
`−N k h u`. For clarity, contracting the Lie derivative
`ℒ_X R=i_X dR+d(i_X R)` against this residual J gives the
extra terms in `∇_μ T^μ_ν`:

    J^μ (dR)_νμ − R_ν div J,       J=−N k h u.

On compatible states `dR=−K`, `div J=−N k Q/Θ_eff`. Thus
subtract this spatial contribution from the prescribed force
in the old label rows. Its time projection is `N k w Q/Θ_eff`
as required. This construction avoids introducing gradients
of ζ as new propagating forces. Off constraint use these
algebraic expressions and the original closure corrections.

All changes are then lower order in that extension. The
specific entropy was already an advected parameter there;
in a reduced n,B description one must now distinguish one
more scalar, obtainable from the label Jacobian and n if
the labels are retained. Do not record h separately. The
[AT65 weak estimate](AMT-ROTATION-RECOIL.md#3-strict-coefficients-pass-locally)
therefore gives local smooth evolution and support inside
`q=1−α⁻³(|d|²+|r|²)` on a sufficiently weak regular range.
This is only the two-load comparison, not the full PP metric.

### 3. A compact gradient-force witness

Start on `t=0` in the homogeneous reference with ζ one,
zero field, no stored shape strain and material at rest.
Use a smooth lab spatial force `(m+1)A`, `A=∇φ` for compact
smooth φ, constant in time near the initial slice and smoothly
cut off later. The time component is velocity dotted into
the spatial force. This is smooth forward Cauchy forcing;
no smooth continuation by zero to negative time is claimed.
Its integrated spatial force and torque vanish by parts.
With lab velocity `v=t A+O(t²)` the leading strain and deposit are

    S=dev(∇A+A⊗A),       B=I+t² S+O(t³),
    h=t⁵ C+O(t⁶),         C=α tr(S²)/[10τ(m+1)].

Indeed in the comoving orthonormal frame the spatial derivative
leg at first order is `∂j+t A_j ∂t`. Acting on u gives
`t(∂j A_i+A_i A_j)` in the projected gradient. Dropping
the second term would miss a relativistic contribution at
the **same time order**. AT36's trace-free rate then gives
B and `Q=α t⁴ tr(S²)/(2τ)+O(t⁵)`. The expansion of h follows
from its sourced divergence.

Write inertial lab components with subscript L. Through the
leading orders the AT65 action is the axis-independent quadratic
one: corrections to j and D are cubic in field size. The
scalar divergence, one-form definition, spatial field equation
and magnetic closure then give successively

    w_L=−k C t⁵+O(t⁶),       r_L=−k ∇C t⁶/6+O(t⁷),
    E_L=k (C A+∇C/6) t⁷/7+O(t⁸),
    b_L=k (∇C×A) t⁸/56+O(t⁹).

In detail `∂t w_L=div r_L−k Q/Θ_eff` to leading order,
`∂t r_L=E_L+∇w_L`, `∂t E_L=−curl b_L−r_L+k h u_space`
to leading order, and `∂t b_L=curl E_L`. Smooth local
evolution permits Taylor comparison with spatial derivatives:
the source starts at fourth order in the scalar rate, so all
field entries vanish through fourth order, and differentiated
cubic terms cannot enter the displayed orders.

The rest magnetic component is **not** the lab value. Using
the [AT65 boost signs](AMT-ROTATION-RECOIL.md#1-covariant-completion-and-conjugate-variables),
`b=b_L+v×E_L+O(t⁹)`. With `U=C A+∇C/6` here only,

    b=−k (∇C×A) t⁸/168+O(t⁹),
    d=k U t⁷/7+O(t⁸),       r=−k U t⁶+O(t⁷).

The last line includes `r_L+v w_L`. For an explicit jet
take `φ=x+y²/2+y³/6` near the origin with a smooth compact
cutoff equal to one there. At zero A is the first unit
vector, S has diagonal `(1/3,1/3,−2/3)`, and
`∂y tr(S²)=2/3`; the off-diagonal derivative of `A⊗A`
does not enter that trace. Both U and `∇C×A` are nonzero.
The signs of the generated entries reverse with k.

### 4. Decision and failure controls

With Q identically zero and initially ζ one, h stays zero,
and the homogeneous field stays zero by uniqueness. The same
holds at k zero. With the witness above the leading rest
`d·r=−k² |U|² t¹³/7+O(t¹⁴)` is nonzero, so interpreting
these as slip perpendicular to rotational velocity fails
immediately. This is not a test of perpendicularity to curl.
The onset also changes Gauss, retains the gap and does not
establish a single Clebsch lift, outgoing radiation, persistence
or capture. The earlier periodic exclusion cannot simply be
copied: even at Q zero a previously deposited h can remain.
All rates are proper and the lab expansion uses its actual
moving rest frame, transformed jointly under observer changes.
Analytic deduction after `b84e6f8`.
