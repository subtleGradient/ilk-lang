# Independent review of AT218: oblique effort coupling

## Freeze

Read [AT218](AMT-NULL-DERIVATIVE-DUAL.md) before freeze, working blob
`0f7d0ee0f76df1f3c8892b7d5e20f76b42876afe`. Exact analytic test of an
OURS extension under [relativistic admission](../../.tasks/task-shatter-relativity.md).
No simulation or physical admission.

Vary the parent before reduction. Check both divergences, reconstruction,
clock recoil, the flux branch and both transverse polarizations. Derive
the mixed signs independently and check energy. Require a nonzero fast
projection in a physical observable for compatible localized data, control
the complementary block at complex frequency and justify the support
inference. Reject a gauge-only effect, hidden constraint, cancellation
or phase-speed-only proof. Controls: parallel and normal incidence relative
to the load, constant shift at fixed rate, and reversal of the coupling.
Distinguish slab support from compact three-dimensional data and state
the domain of any exclusion.

## Verdict · passes as a necessary linear signal test

The frozen blob matches `e85ed60`. A nonzero `h_Z` on a sufficiently
weak pure electric load gives a physical clock response of unbounded
range at every positive time. The exclusion is local in field space
and assumes the law admits these backgrounds and planar perturbations.

### Parent and constraints

Write `p=dφ`, `C=P^μν Y_μ p_ν`, `Y_μ=∂μY`, `L₀=P_clock−L*`.
With the [clock axis](AMT-NULL-CLOCK.md) varied, not held fixed, the
three parent rows are

    ∂μP^μν = 0,
    F = ∇_P L* − h K − h_Z C ∇_P Z,
    ∂α j^α = 0,
    j^α = ∂L₀/∂p_α + h P^μα Y_μ + h_Z C ∂Z/∂p_α
          − 2p^α [h_Y C − ∂μ(h P^μν p_ν)].

Here effort gradients use the signed pairing. The bracket follows by
integrating `h P^μν p_ν ∂μδY` by parts; on the first row it reduces to
`−h_Z P^μν (∂μZ) p_ν`. In particular one cannot generally reconstruct
by subtracting just `h K`. The extra term matters even when K is
longitudinal. The six-entry inverse exists near zero by the nonsingular
Maxwell Hessian. Eliminating A instead leaves the same scalar variation
because the effort constraint is independent of φ.

In slab coordinates the first row gives `D_n` constant and
`D_t=−n×H_x`, solved by AT218's **positive** `n×Q_t`. Varying Q in
the reduced action gives the integral of
`−E·δQ_x + b·(n×δQ_t)` with reconstructed fields. Thus
`E_T,x+n×b_t=0`, i.e. `b_t=n×E_x` on the transverse plane.
The other closure equations fix `b_n` constant in space and time.
Varying `H_n` freely selects the zero value, valid here, not a proof
that arbitrary flux vanishes. Its unit quadratic coefficient at rest
makes this elimination local. On collinear histories with H zero the
boost leaves Z fixed; the coupling integrates away at fixed D and
the changed longitudinal E is unconstrained by curl.

### Polarization and signs

Choose `a=D_T/|D_T|`, `c=n×a`, `Q=a q+c r`. Then
`δH_T=c q_t−a r_t`. A boost mixes the electric effort only with
background magnetic effort at first order, so `δZ=2|D_T|q_x`.
Also `δC=2s² D_n U_tx`. Subtracting the exact fixed-Z primitive
against conserved P leaves only `h_Z δZ δC` at quadratic order.
Reflection in the load plane leaves U,q even and r odd (H is axial);
the ordinary invariant density is reflection even. Thus r cannot
cancel the coupling. No truncation of the even sector is required.

Set `d=4s² h_Z D_n |D_T|`. Variation of `d q_x U_tx` contributes
`+d q_txx` to the action derivative in U and `−d U_txx` in q.
Moving to positive mass equations and taking `∂x=ik` gives
`+d k² q_t, −d k² U_t` respectively. The ordinary cross term gives
`ik(B+Bᵀ)w_t`. Hence the stated J and generator signs agree. The
energy metric `diag(S,M)` is positive by continuity from the
[matched clock](AMT-NULL-DERIVATIVE-RESIDUAL.md) and Maxwell blocks;
it makes G skew-adjoint for real k. The fast pair therefore signals
dispersion, not real-axis growth. Parallel or perpendicular load,
zero load or `h_Z=0` kills d; reversing d swaps the fast rotations.

### Physical projection and support

Let `A=−M⁻¹J`, `e` the clock unit vector in velocity space. The
leading velocity block is similar to a rank-two real skew matrix,
so `γ²=−tr(A²)/2>0`. Its fast projectors are explicitly

    Π = −A²/γ²,       Π± = (Π ± A/(iγ))/2.

Since `range(I−Π)=ker J` has zero U component, `eᵀΠ=eᵀ`.
Even without assuming diagonal M, `Re(eᵀΠ±e)=1/2`. At infinity
the gradient block is zero and decoupled. For `z=1/k`, the scaled
generator is polynomial in z. Fixed disjoint resolvent contours
around `0,±iγ` give projectors differing from their limits by
`O(|z|)`. The scaled generator times the zero-cluster projector
vanishes at z zero, hence is `O(|z|)` even if slow roots collide.
Exponentiating on that range costs at most `C exp(Ct|k|)`.
These estimates need no uniformity as d approaches zero.

Take zero initial displacements and only `U_t=f` smooth and compact
in x. Then `δD=δH_T=0`; `δH_n` is local and `δb_n=0`. Reconstruction
uses f and its derivative, not an inverse spatial derivative or a
free acceleration. The readout `δ√Y=U_t` for positive s is physical.
For fixed `t>0`, the rate multiplier is bounded on the real line and
entire by the matrix exponential. On `k=ρ exp(iπ/4)` the negative
imaginary fast branch grows as `exp(tγρ²+O(tρ))` with coefficient
bounded away from zero. Neither the decaying branch nor the slow
bound can cancel it.

A common finite propagation radius for these data would confine
the response to shrinking unit-integral bumps to a fixed interval.
Their distributional limit is the multiplier's inverse transform,
so that kernel would have compact support. Its Fourier transform
would then have at most polynomial times exponential growth in ρ,
by testing against the complex exponential on a fixed cutoff. By
analytic uniqueness this is the very same entire entry, a contradiction.
This argument tests the kernel, not a lower bound on every bump's
Fourier transform.

These are transversely infinite slabs. A finite domain of dependence
for smooth planar patches must respect their exterior; no compact
three-dimensional gluing theorem is used. Even the unit cone fails,
so the [narrower electric comparison](AMT-NULL-DERIVATIVE-LOADED.md)
cannot help. At each tested s one can tilt every sufficiently small
nonzero electric load. Smoothness extends the resulting `h_Z=0` to
zero. This removes only the tested dependence; it neither admits the
remaining law nor constrains general higher-derivative completions.
