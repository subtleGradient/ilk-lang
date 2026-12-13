# Can a broad weak two-clock texture retain its work?

## Freeze AT236

For [AT229](AMT-NULL-TWO-CONE.md) and the [AT235 variant](AMT-NULL-TWO-SUBTRACTION.md)
test a spatial dilation identity after subtracting
the uniform clock backgrounds. Require finite positive
relative work, smooth evolution and uniformly small
pointwise state only, without small global derivatives
or small support. Seek a quantitative bound excluding
uniform tightness even for moving centers and periodic
or deforming patterns. Track the subtraction currents,
tails and drift speed threshold. This tests localization
in OURS, not PP shear, spin or fracture admission.
Analytic only.

## Result · every flat rate launch must leave work outside a moving core

For either action, a nontrivial global smooth solution
remaining uniformly weak cannot keep all its work
near a center of any bounded speed if launched from
flat clocks at zero field. This includes broad data
outside [AT231's scattering hypotheses](AMT-NULL-TWO-ESCAPE.md).
The key is a conserved **perturbation** momentum
that vanishes initially for these data. It is not
necessary to bound the drift by sound speed here.
For general data there is a momentum-dependent threshold.
The estimate allows partial trapping.

### 1. Subtract before taking the moment

Use [the G chart](AMT-NULL-TWO-ESCAPE.md#1-canonical-chart-and-nonlinear-estimates)
with `ψ_i=φ_i−t`, rates `a_i=∂t ψ_i`, gradients
`g_i=∇ψ_i`, and electric and magnetic slots E,b of G.
Let ℓ be the transformed action minus its constant
and `Σ a_i`. These are divergences locally and do
not affect the equations. Define

    π_i=ℓ_ai,  j_i=ℓ_gi,  D=ℓ_E,  H=−ℓ_b,
    e=Σ a_i π_i+D·E−ℓ,      m=−Σ π_i g_i−D×b.

Here m is the spatial translation density of this
subtracted problem, not a claim that the background
rest apparatus can be omitted from a boost. In
particular the spatial gradient linear term in the
unsubtracted momentum need not even be integrable.
For spatial indices k,l the local laws are

    ∂t e + div(Σ a_i j_i−E×H)=0,
    ∂t m_l + ∂k T_kl=0,
    T_kl=(ℓ+b·H)δ_kl−Σ j_ik g_il−b_k H_l−D_k E_l.

Indeed use `π_it=−div j_i`, `g_it=∇a_i` and both
constrained curls. For example the gauge part of
`∂t m_l` gives `b·∇H_l+D·∇E_l−b·∂l H−D·∂l E`.
No independent electric work is assigned to the
acoustic part of the original F.

Write `X=(a_i,g_i,E,b)` and

    e₂=[Σ(3a_i²+|g_i|²)+|E|²+|b|²]/2.

Both densities have the same quadratic action,
`ℓ₂=[Σ(3a_i²−|g_i|²)+|E|²−|b|²]/2`.
The [AT235 subtraction](AMT-NULL-TWO-SUBTRACTION.md)
and the nonlinear overlap start at fourth order.
For `|X|≤d` sufficiently small, `e≥e₂/2`. The
integrals `𝓔=∫e`, `𝓟=∫m` are constant for smooth
finite-work solutions (locally bounded work in time):
cut off at radius R and use the quadratic flux
bounds, with boundary error at most `C𝓔(t)/R`
per time before passing to the limit. The original
relative work differs locally by the improvement
in AT231; its integral is identical by L² orthogonality
of D to gradients. Both densities are comparable
pointwise by their positive Hessians near rest.

### 2. Restore the acoustic trace

Set `B=Σ π_i ψ_i`, `J=Σ j_i ψ_i`. Then

    ∂t B+div J=Σ(π_i a_i+j_i·g_i),
    Z=tr T−Σ(π_i a_i+j_i·g_i)=e₂+O(|X|³).

The acoustic trace before correction is
`Σ(9a_i²−|g_i|²)/2`; the Maxwell trace is already
its energy. For a quantitative bound take
`K=sup ‖D_X³(Z−e)‖` on a fixed small closed ball.
Then `Z≥(1−2Kd/3)e` by Taylor's theorem. Denote
this factor by α and shrink d so α is positive.
Also `|m|≤β e` with `β=√3+O(d)`: at quadratic
order use `3|a_i||g_i|≤√3(3a_i²+|g_i|²)/2`
and `|D×b|≤(|E|²+|b|²)/2` to leading order.
One may take β the supremum of the exact ratio
away from zero on the ball, bounded by Taylor
remainders as above. The acoustic speed is `1/√3`.

Choose each ψ in the homogeneous Sobolev representative
with `‖ψ_i‖₆≤C_S ‖g_i‖₂`. This choice respects its
rate: starting with this representative at time zero,
the time integral of a_i is L² on finite intervals,
so it cannot add a nonzero spatial constant to the
L⁶ representative at any later time. No assumption
of compact potentials or finite first moment enters.

### 3. A moving aperture

Let y(t) be absolutely continuous with `|y′|≤v`
in the exterior bath frame. Take `z=x−y(t)` and a
smooth radial cutoff χ equal to one on `|z|≤R`,
zero beyond `2R`, between zero and one with
`|∇χ|≤C/R`. Put

    V_R=∫χ(z) [z·m−B],       L_R(t)=∫_{|z|>R} e.

Hölder on the ball gives `|V_R|≤C₀ R 𝓔`.
Using the local laws, its derivative equals

    ∫χ(Z−y′·m)
      + ∫ ∂kχ [T_kl z_l−J_k−y′_k(z·m−B)].

The annular terms involving T,m cost at most
`C(1+v)L_R`. For B,J put the rate or gradient
factor in L² on the annulus and ψ in L⁶ globally;
the remaining volume factor is at most `C R`,
cancelling the cutoff derivative. Replacing the
first integral by its full-space version costs
at most `C(1+v)L_R`. Thus with finite constants
depending only on the chart, Sobolev and cutoff bounds,

    V_R′ ≥ α 𝓔−y′·𝓟−C₁(1+v) √(𝓔 L_R).

For any duration T and positive work, integration
and Cauchy–Schwarz give

    (1/T) ∫₀ᵀ L_R/𝓔 dt
      ≥ [α−(y(T)−y(0))·𝓟/(T𝓔)−2C₀ R/T]₊²
          / [C₁²(1+v)²].

The positive part is the logical one-sided bound
after rearranging the inequality, not a repair of
the dynamics or data. In particular a positive
gap survives even for `R=κT` with sufficiently small
fixed positive κ. For general data `vβ<α` suffices;
the sharper condition uses the actual mean drift
contracted with conserved momentum.

On flat initial clocks and F zero, both g_i and G
vanish. Thus **𝓟 is exactly zero**, irrespective of
the two temporal profiles. No finite v defeats the
bound. This excludes uniform tightness about such
a path, including a rigid translate or a periodic
return modulo translation with a continuous finite-work
orbit. It does not show that the remaining central
fraction decays, or resolve crossing, a strong core,
or a path with no bounded-speed representative.
The bath, trajectory, initial slice and integration
regions are jointly transformed for other inertial
observers; the relative work here is defined using
that bath. This is a relativistic comparison theorem,
not evidence of an admitted PP law. Analytic deduction
after `a700361`.
