# Does a hidden returned stress change the next free motion?

## Freeze AT32

Use compact potential motions of [AT29](AMT-MEMORY-CENTER.md)
with nonuniform residual stress and the [AT31](AMT-MEMORY-PATH.md)
signed velocity reader. Test whether identical whole tensor slices
and first rates can require different free accelerations after
removing support. Require exact relativistic initial momentum balance,
a signed local witness and a check of the first visible tensor rates.
Distinguish a discontinuous drive switch from a smooth unforced
history and the reader from an AMT feedback law. Analytic only.

## Result · the same cold-looking slice releases in opposite directions

The hidden stress in the R1 comparison does more than change
traction on a virtual cut. It can accelerate an initially stationary
parcel in either direction even when the entire recorded tensor
and its first rate are identical. At the parcel the actual stress,
deformation and heat also agree. Their **spatial gradients** matter.

### 1. A driven return with an exact spatial derivative

Use the [AT29 controlled flow](AMT-MEMORY-CENTER.md#1-a-timelike-closed-motion)
but now take the bath potential `φ=ζ(x) x₁³/6` with radial compact
cutoff one near the origin. Let `v=a g′(t) grad φ` for a nonzero
signed a, small enough for the fixed smooth drive to be timelike
and stay in the regular acoustic neighbourhood of R1. The positive
bump g is supported strictly in `(0,T)`. The map returns exactly
to identity by autonomous flow reversal. In the core the first
coordinate of the trajectory of label X is

    x₁=X₁/(1−a g(t) X₁/2),    x₂=X₂,    x₃=X₃.

At the origin `F=I`, `v=0`, `∂₁F=a g e₁⊗e₁` in label coordinates.
The [proper strain and clock](AMT-MEMORY-PATH.md#3-follow-the-correct-particles-using-only-past-data)
therefore have

    s=1,    C=I,    Γ=1,    ∂₁Γ=0,
    ∂₁ C=2a g D,    D=e₁⊗e₁−I/3.

The velocity square terms have zero first spatial derivative
there; differentiating the density factor removes the trace.
The central memory metric γ is I and heat χ is zero throughout.
The trace in the proper R1 equation has zero first derivative
because both normalized metrics have determinant one and equal I
there. Hence `G=∂₁γ` satisfies the exact equation

    τ Ġ=2a g D−G,    G(T)=2a J D,
    J=(1/τ)∫₀ᵀ exp[−(T−t)/τ] g(t) dt > 0.

No small-amplitude terms have been dropped. The other two spatial
derivatives vanish in the core. Heat production is quadratic in
the departing elastic shape and has zero gradient at the origin.
At return label and spatial derivatives coincide.

### 2. Release momentum and work

Use the supporting four-force `div T` until T, then zero force.
As in AT29 its contraction with u vanishes by the heating law;
its integrated bath work equals the retained energy including heat.
Even in the interval where v is held zero, a spatial force may
balance stress divergence without performing work. Switching this
bounded force off has no impulsive momentum. The following are
**right** derivatives, not continuations of the held acceleration.

At simultaneous rest, [R1 momentum flux](SC1-RELAX.md#L116) is
`S=b I−μ dev γ⁻¹` because the map has returned everywhere.
Here `s=1`, `μ=α`, and `∂₁b=0` at the origin from the stationary
trace of γ⁻¹. Thus `∂₁S=α G(T)` there. For a stress-energy
tensor with no comoving energy flux, `T^{μν}u_ν=−e u^μ`
implies `T^{0i}=(e I+T_spatial)_{ij}v_j` exactly in the bath.
So at the central event the inertia is `(m+1)I`, including
pressure. The unforced momentum equation requires

    A=∂t v(T+,0)=−div S/(m+1)=−4α a J e₁/[3(m+1)].

This reverses exactly with a; the zero-drive control has A zero.
It is a necessary acceleration for any smooth right continuation
of the specified comparison. No long-time existence is used.
Rotating the entire drive by a half-turn taking e₁ to −e₁
interchanges the two returns. The measured component is in fixed
bath axes. A joint boost transforms the resulting four-acceleration,
which in the instantaneous rest tetrad is `(0,A)`.

### 3. What becomes visible and when

Use the [AT31 algebraic reader](AMT-MEMORY-PATH.md#4-a-compact-family-attaining-the-exponent)
on the driven histories. At release `U=η` on all space and all
left rates vanish. To test observability on the right, continue
the symmetric reader with material axis and `q=1−|v|²`. This
is a velocity diagnostic, **not** a claim that the subsequent
velocity stays longitudinal. For the full zero-skew reader on
the right we additionally stipulate zero skew; a law generating
an independent signed skew rate changes that test.

At every spatial point `M_t=0` at release, `M=sym U`, since
the velocity enters at least quadratically. At the center,
for elapsed bath time h and a smooth right solution,

    M₀₀=−1+|A|² h²+O(h³),   Mᵢⱼ=δᵢⱼ(1+|A|² h²)+O(h³),
    M₀ᵢ=−2|A|² A_i h³+O(h⁴).

The second derivatives at this event agree, but the third mixed
derivatives in time have opposite signs. These are derivatives
of the exact [metric formula](AMT-FRAME-RECOVERY.md#1-exact-inverse-and-image-test);
no inference uses the leading expansion at a finite speed. Second
rates need not agree across the whole slice. The history during
the drive distinguishes the two cases as in AT31.

This excludes deterministic restart from the terminal tensor and
its first rate alone for this comparison without drive history.
It does not exclude causal reconstruction from the past record,
a different map into the skew slots, or an independently specified
material memory. The compact potential cutoff can exceed unit
proper density; no added pressure ceiling, free preparation,
particle formation or AMT admission is claimed. Analytic deduction
after `884ea45`.
