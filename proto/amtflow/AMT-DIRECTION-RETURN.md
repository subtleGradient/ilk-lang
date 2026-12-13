# Does the new zero-production condition permit a moving recurrent object?

## Freeze AT55

Test weak isolated recurrence up to a fixed sublight translation in
[AT53](AMT-REFERENCE-DIRECTION.md) even when the equilibrium shape
differs from identity. Use the actual entropy and momentum currents,
relative energy and a moving stress virial. Allow both masses and
arbitrary reference aspect ratios. Separate zero speed, speed bounded
away from endpoints, net entropy sign, local capture with outgoing
tails and recurrence of the full state. Analytic only.

## Result · weak whole-state recurrence still fails

For either mass and each fixed pattern velocity `|V|<1`, there
is a weak neighbourhood in which the directional law admits no
nontrivial isolated mechanical or gauge return up to translation
with nonnegative total entropy excess. The neighbourhood can be
chosen uniformly on compact speed intervals inside `(0,1)`.
The static and lab-periodic case has a separate proof at zero.
The estimates are independent of accumulated reference distortion.

The key step is to retain the **spatial entropy flux** in the
moving virial. A stress trace alone leaves a kinetic loophole at
`m=1/2`. The result does not require the new relaxation minimum
to be the identity, nor does it exclude a core separated from
an outgoing compensating disturbance.

### 1. Currents and exact integral identity

Take unforced smooth [AT54 solutions](AMT-DIRECTION-LOCAL.md)
in the far bath, `c=1`, repeating in the coordinate `x−Vt` with
period T. Require the observable currents to repeat, not individual
material labels. Assume the deviations of the full stress-energy
and entropy currents are absolutely integrable over a period on
all space. These hypotheses allow the cutoff tests below without
a first moment. A moving pattern is not a boost of the exterior.

Write `u=(Γ,w)`, `r=Γ−1`, `h=n−1`, `w₀=m+1` and use

    J=T_total−T_far,    N^μ=n u^μ−(1,0,0,0)^μ,
    R=J⁰⁰−w₀ N⁰,     F_i=J⁰ⁱ−w₀ Nⁱ,     D=tr₃ J−3N⁰.

Here N is entropy excess, **not** a conserved material label
count. Entropy balance integrated against a cutoff equal to one
on the moving ball of radius L and zero beyond twice L has no
end term by periodicity. Its derivative error is bounded by a
constant times the L¹ norm of N divided by L. Nonnegative
production must vanish, so N is divergence-free on this return.
For a finite compact drive from cold rest the total entropy
excess is nonnegative by the same balance with fixed-time ends,
provided no part of the disturbance is discarded.

Denote space integral and period mean by brackets, and
`𝒩=⟨N⁰⟩≥0`. For each conserved column test against
`(x_i−V_i t)` times the moving cutoff and let L grow. The annular
error tends to zero by absolute integrability. Symmetry gives

    ⟨J⁰ⁱ⟩=V_i ⟨J⁰⁰⟩,   ⟨tr₃ J⟩=|V|² ⟨J⁰⁰⟩,   ⟨Nⁱ⟩=V_i 𝒩.

Consequently

    ⟨D−2 V·F+|V|² R⟩ = (w₀ |V|²−3) 𝒩 ≤ 0.

Only the currents are needed. In particular the field angular
stress from the directional moment must not be omitted.

### 2. Positive quadratic form at nonzero speed

Use `C=log B`, traceless, and the comoving electric displacement
and magnetic field d,b of [AT53](AMT-REFERENCE-DIRECTION.md).
Set `W=(|d|²+|b|²)/2` and let the local size be
`a=|h|+|w|+|C|+|d|+|b|`. At fixed κ, the three balanced
quantities have expansions through second degree

    R₂=h²/2+w₀ |w|²/2+α |C|²/4+W,
    F₂=h w−α C w−d×b,
    D₂=3h²/2+(m−1/2)|w|²+3α |C|²/4+W.

To verify them, boost the [actual rest stress](AMT-ENTROPY-COMMUTATOR.md#2-the-required-change-in-work)
with the [directional replacement](AMT-REFERENCE-DIRECTION.md#2-uniform-derivatives-and-reciprocal-work).
The rest energy is `mn+n²/2+α|C|²/4+W` through this order.
The mechanical stress first variation is `h I−α C`; the
mechanical mean includes `α|C|²/4` at second order. The rest
energy flux starts with `−d×b`. The first-order boost of the
enthalpy tensor times w minus `w₀ n w` gives `h w−α C w`.
The field stress trace to this order is W: the L correction to
the energy is fourth degree, its density and shape derivatives
third or higher, and `J_dir·b` also starts at fourth degree.
The O(a³) remainders are uniform in reference shape by the unit
direction bounds. These are Taylor estimates on exact relativistic
currents, not dynamical substitutions.

Let `v=|V|`. The field contribution to `D₂−2V·F₂+v²R₂`
is at least `(1−v)² W`. The remaining form is

    (3+v²)h²/2 −2h V·w
      +[m−1/2+w₀ v²/2]|w|²
      +α(3+v²)|C|²/4 +2α V·C w.

Complete squares in h and C using `|V·C w|≤v |C| |w|`.
The remaining velocity coefficient is at least

    m−1/2+v² [w₀/2−(2+4α)/(3+v²)].

For `α=1/137` the bracket is strictly positive even for the
smaller mass (`3/4−(2+4/137)/3>0`). Thus for each `0<v<1`
the form controls a² and absorbs the uniform cubic remainder
for small enough a. The same holds uniformly on the stated
compact speed ranges. At v zero and m one this also suffices.

### 3. The missing kinetic square at zero speed

At `m=1/2,V=0`, keep the exact dependence on r, with
`|w|²=2r+r²`. For the material part of D one obtains

    D_m = (3/2)(h+2nr/3)²+n(m+n/3)r²
        +α n² [3Φ+2Φ|w|²−wᵀ dev B w].

This follows by boosting `S=b_mech I−α n² dev B` and
subtracting `3(nΓ−1)`. For small nonnegative Φ,
`‖dev B‖op≤4√Φ` by `B=exp C`, `Φ=|C|²/4+O(|C|³)`.
Choose `0≤r≤1` so `|w|²≤3r`. The bracket is bounded below by

    3Φ−12r√Φ ≥ Φ−18r².

The coefficient `n(m+n/3)−18α n²` stays strictly positive
near n one. This gives a positive lower bound times
`h²+r²+|C|²`, including the quartic kinetic cost.

For the remaining field-dependent stress, a generic O(a³)
error would not suffice. Put `z=|h|+|C|+|d|+|b|`. In the
rest frame all deviations of the field stress from vacuum
Maxwell are `O(z³)` by the degree count in §2. The boost of
its spatial trace contributes at most `O(|w| z²)` at small w,
including the mixed energy flux. Hence

    D−D_m = W + O(a z²).

This error is absorbed by the established bound plus W without
ever dividing by the velocity. The integral identity now forces
all five deviations to vanish in the zero-speed case too.

### 4. What still can return

At equality `n=1,u=U,B=I,d=b=0`. An arbitrary compatible
reference distortion can be invisible in these currents at this
state; the estimate does not say the original labels returned.
For a whole history from cold rest, zero integrated production
also restricts access to such distortions. A separated core
could have **negative** excess entropy relative to the bath
even though the total disturbance cannot. Nonperiodic dynamics,
a sequence of speeds approaching an endpoint together with
amplitude, and departures from the weak domain need separate
arguments. This exclusion uses neither radiation escape nor
the old premise `B=I` whenever production vanishes. Analytic
deduction after `3a792e7`.
