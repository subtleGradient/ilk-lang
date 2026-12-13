# Can a neutral mechanical pulse give the doublet net charge?

## CD1 freeze · analytic only

Change [W1](AST-WEDGE-BIRTH.md) to κ=0 and canonical fields
`U=(φ,ψ)`, `r=|U|`, `V=m_f²r²/2−g r⁴/4+λ r⁶/6`, with `g,λ>0`,
`m_f²>3g²/(16λ)`. Keep both density couplings and [R1](SC1-RELAX.md).
This is OURS, a change of law from [the massless rotor](AST-WEDGE-ROTOR.md).
The [source gaps](RELATIVITY.md) and [admission](../../.tasks/task-shatter-relativity.md)
remain open. No simulation.

In the η far-rest frame (`−+++`, `c=1`, R³), start intact at uniform
rest, zero fields and rates, relaxed memory and zero heat. Test opposite
weak compact radial body forces held constant for a short time then
removed. Predict opposite nonzero signs of `∫det(U,U_t)` at switch-off
at order 13 in duration. Require conserved labels including Lorentz
contraction, compensating density outside the center, full reciprocal
stress, heat, signed flux and torque controls. Test whether switching
off restores charge conservation and whether production proves binding.
Use exact identities and one-sided smooth solution jets only.

## CD1 result · freeze `ff43468`

**Yes at release.** The two source components grow at different
rates. Their common mechanical origin does not keep the field and
its velocity parallel. The price is explicit breaking of internal
rotation symmetry by the bulk, even with the actuator absent.

### What supplies the charge and pays for the motion?

Write `δ=s−1`, `H=(δ²/2,δ³/3)`, `L=U·H`. Add L to R1 material
energy `(m+χ)s+s²/2+αs²Φ`. In its rest stress add `(s L_s−L)I`,
leaving the deviator unchanged; transform the full stress as a tensor.
With external four-force density f, `u·f=0`, the equations are

    U_tt − ΔU + (m_f²−g r²+λ r⁴)U = −H,
    ∂μ T_mat^{μν} = f^ν − H·∂^ν U,
    T_U^{μν} = ∂^μ U·∂^ν U − η^{μν}(∂α U·∂^α U/2 + V),
    ∂μ T_U^{μν} = H·∂^ν U.

In momentum balance the explicit `−H·∇⊥U` contribution
from differentiating `−L` in the pressure cancels the same
term on the right, leaving the extra projected gradient `s∇⊥ L_s`
on the stress side, with the corresponding enthalpy increment `s L_s`.
The material energy receives `+H·U_t` in the lab in addition to
`f⁰=v·f_sp`. The comoving explicit field work cancels too: retain
`τ Dγ=C−tr(Y)γ/3`, `s Dχ=αs² tr[(dev Y)²]/(2τ)` in
[R1 notation](SC1-RELAX.md#2-state-and-algebraic-rates).
Thus the integral of total excess energy changes by actuator work
minus boundary flux; the actuator takes the opposite four-impulse.
Both stresses are symmetric. Physical angular momentum has only the
external moment and boundary flux, distinct from the following balance:

    q = det(U,U_t),     J_i = −det(U,∂i U),
    ∂t q + div J = −det(U,H) = ψδ²/2 − φδ³/3.

This follows by taking the determinant with U; the radial potential
drops out exactly. No opposite *internal* charge of R1 is implied:
rotating U alone changes L. A demand for an exactly conserved total
internal charge with a compensating reservoir would require another
law. Integrate on the specified lab slices; with a source the result
need not agree on differently tilted cuts.

### A compact signed drive

Take a nonnegative smooth radial bump b of unit integral inside
`|x|<1`, positive at zero. Take a smooth nonnegative radial unit-integral h
supported in `1<|x|<2` (an annulus). Set

    d(x) = b(x) − R⁻³ h(x/R),        R>1,
    a₀(x) = −2 x |x|⁻³ ∫₀^{|x|} ρ² d(ρ) dρ.

Use the smooth extension at zero. Then `div a₀=−2d`; the radial
field vanishes outside `2R` by equal integrals and is a gradient.
Choose R so `I=∫d⁵=∫b⁵−R⁻¹²∫h⁵>0`. For `0<t<T` set
`f_sp=(m+1) a`, `a=ε a₀` with either sign of ε; zero otherwise.
Its spatial integral and pointwise moment about the origin vanish.
This supplies neither a field kick nor an internal direction by hand.

Assume a smooth one-sided intact solution through the pulse with
uniform Taylor bounds on a common compact disturbance region, as
for finite propagation over a short fixed interval. Use a strict
rest margin `α>0`, `τ>0`, `(1+4α/3)/(m+1)<1`; field fronts are
luminal and H and the reciprocal first field derivatives are lower
order in first-order field variables. This calculation is local to
the regular branch, not a loaded material cone or continuation proof.
At rest the momentum derivative is `(m+1)v_t`, with zero stress
gradient. Thus `v=a t+O(t²)`; deformation and shear start at order
two, natural metric change at order three and heat at order five.
From `∂t(sΓ)+div(sΓv)=0`, `Γ=(1−|v|²)^(−1/2)`,

    sΓ = 1 + ε d t² + O(t³),
    δ = A t² + O(t³),       A = ε d − ε² |a₀|²/2.

It is `∫(sΓ−1)` that vanishes exactly, not `∫δ`. The fifth moment
`∫A⁵=ε⁵[I+O(ε)]` therefore has the requested sign for both sufficiently
small fixed nonzero amplitudes. Reversal is not exact odd symmetry.

Twice integrating the first nonzero wave sources gives

    φ = −A² t⁶/60 + O(t⁷),      ψ = −A³ t⁸/168 + O(t⁹).

Mass and Laplacian act two orders later in each field; higher radial
powers enter later still. The two differentiated terms in the determinant
carry factors 8 and 6 respectively, hence

    Q(T) = ∫q(T,x) dx = T¹³ ∫A⁵ / 5040 + O_ε(T¹⁴).

Independently the torque coefficient is `1/180−1/336=13/5040`
multiplying `A⁵ t¹²`, with no flux at infinity. Fix ε first, then
take the same sufficiently short positive T for both signs. A step
off contains no impulse, so this is also the release value on the
outgoing side. Removing the cubic coupling keeps ψ identically zero;
more generally a fixed source direction confines U to a line by
uniqueness. Neither control can produce charge from rest.

### What would have to survive?

Switch-off does not set δ to zero. In any fixed ball the subsequent
charge change is the spacetime integral of the torque **minus** the
outgoing J flux. Even the all-space derivative retains the displayed
leading torque at release. If the material reaches `s=1` everywhere,
the source vanishes there; while that holds global charge is conserved
under zero flux at infinity. A growing radiation shell can then carry
the entire integral while every fixed ball empties.

For example the free massive radiation energy obeys `E_lin≥m_f |Q|`
by `|q|≤r|U_t|`. At release the field kinetic energy alone starts
at `T¹⁰∫A⁴/200`, far above `m_f |Q(T)|` for short pulses; V is
nonnegative by the stated mass inequality. This does not exclude
radiation, and the field energy itself still exchanges with matter.
Binding would require separate late localized energy and signed
charge accounting, with the exterior and residual torque included.
No capture, asymptotic charge or stability follows from CD1.
