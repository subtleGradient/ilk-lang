# Independent AT32 audit: removing support

## Freeze

Review [AT32](AMT-MEMORY-RELEASE.md) (working blob `4ee309a220d4`,
freeze `884ea45`) against [R1](SC1-RELAX.md) and the
[signed reader](AMT-MEMORY-PATH.md). Analytic identities only.

1. Compute the central spatial derivative from the exact longitudinal
   stretch and proper clock. Require the signed exponential moment,
   including decay during the hold, with no finite-amplitude remainder.
2. Test the full mean pressure and momentum density separately. Reject
   a surviving central pressure gradient, energy-only inertia or an
   impulse. Check zero drive and reversal in fixed axes.
3. Differentiate the reader on the free side. Test whole-slice first
   rates separately from central second and third rates. Identify what
   the switch, memory, skew convention and existence assumptions allow
   one to conclude under the [admission boundary](../../.tasks/task-shatter-relativity.md).

## Result · passes as a conditional release test (`f57b0ef`)

**The opposite accelerations follow from a gradient of shear stress.**
The pressure gradient vanishes at the witness, but pressure still
contributes to inertia. The tensor first rate misses this distinction
even on the free side.

### Exact scalar reduction

Write `X=X₁`. For labels sufficiently close to zero the entire path
stays inside the polynomial core. Integrating `ẋ₁=a g′ x₁²/2`
gives stretch `λ=∂X x₁=(1−a g X/2)⁻²`. The transverse stretches are
one. From the [proper strain](AMT-MEMORY-PATH.md#L82), put

    r = log(Γ λ),   s = exp(−r),   C = diag(exp(4r/3), exp(−2r/3), exp(−2r/3)).

At zero, `r=0`, `r_X=a g` since `v=0` makes `Γ_X=0`. In particular
`s_X=−a g` **during** loading; it need not vanish until return.
By symmetry and unit determinant, γ has the same diagonal form as C
with r replaced by z, initially zero. Subtracting transverse from
longitudinal logarithmic rates cancels the trace multiplier in
[R1](SC1-RELAX.md#L71):

    2τ Γ ż = exp(4(r−z)/3) − exp(−2(r−z)/3).

Thus `z(t,0)=0`, and differentiation there gives
`τ ∂t z_X + z_X = a g`. Hence `z_X(T,0)=a J` with AT32's positive
moment J. Extending the hold by Δ multiplies this by `exp(−Δ/τ)`.
The heat source and its first derivative vanish at `r=z=0` by the
square in R1. There is no transverse dependence locally. These are
exact derivatives for each allowed a, not a weak-drive approximation.

### Pressure, sign and switching

The autonomous flow parameter returns to zero everywhere, so at T
`s=1`, `r=0` locally and label derivatives equal bath derivatives.
Here `2Φ=exp(−4z/3)+2 exp(2z/3)−3`. Its derivative at zero cancels.
Thus `b=1/2+αΦ` has zero gradient there even though it can exceed
`1/2` nearby. From [the flux](SC1-RELAX.md#L116),

    S₁₁ = b − (2α/3)[exp(−4z/3)−exp(2z/3)],
    ∂₁ S₁₁(T,0) = 4α a J/3.

All off-diagonal terms vanish locally. Differentiating the spatial
part of `T u♭=−e u` at rest gives `∂t T⁰ⁱ=(e I+S)ᵢⱼ Aⱼ`.
Here `e=m+1/2` and `S=I/2`; using e alone would overstate the
acceleration. Free balance gives `A₁=−4α a J/[3(m+1)]`, transverse
zero. Reversing a reverses this component; zero drive gives zero.
At rest this is also the spatial proper acceleration.

During the hold the applied spatial force equals `div S`; its power
is zero since `f⁰=v·f` by [the heat balance](SC1-RELAX.md#L129).
Integrating the energy equation over all space uses energy **above
the uniform background** and zero flux at infinity. A bounded step
in f cannot jump `T⁰ν`. It can jump its time derivative: the held
left acceleration is zero. Requiring smooth acceleration through
the switch would invalidate this preparation for nonzero a.

### What the reader can distinguish

In AT32 notation let `M=sym U`, `q=1−|v|²`, `k=q⁻²−1`. The
[covariant formula](AMT-FRAME-RECOVERY.md#L67) gives exactly

    M₀₀ = −1/q+k,   M₀ᵢ = −k vᵢ,   Mᵢⱼ = δᵢⱼ/q+k vᵢ vⱼ.

At every point on the slice, `q′=k′=k=0` on the right, so `M′=0`.
At the center `q″=−2|A|²`, `k″=4|A|²`. Consequently

    M″₀₀ = 2|A|²,   M″ᵢⱼ = 2|A|² δᵢⱼ,   M″₀ᵢ = 0,
    ∂t³ M₀ᵢ(T+,0) = −12|A|² Aᵢ.

These are fixed-position right derivatives. The last sign distinguishes
the drives; the second-rate equality is central only. Two-sided second
derivatives of the changing diagonal entries do not exist.

Thus any sufficiently smooth right continuations require different
motion and different future readings from identical slice and first
rate. This is a necessary-data obstruction, not an existence proof.
It extends to full U only with the stipulated zero skew continuation.
It does not test free preparation, an independent skew response,
reconstruction from history, or a pressure-capped law. No AMT feedback
or physical admission follows.
