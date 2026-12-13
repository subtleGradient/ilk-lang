# AT29 independent review: what survives a closed shear?

## Analytic freeze

Target: [AT29](AMT-MEMORY-CENTER.md), working blob
`8a997bbe4c26f60eba5a6b0d82eadb2eac6393d3`. Use the
[PP slots](AMT-CHANNELS.md) and [proposed R1](SC1-RELAX.md)
in the flat bath. Exact identities only, no runs or physical admission.

1. Check the stabilizer on **all** slots and the relation between
   drives. Try a free symmetric spatial tensor and a scalar load.
2. Reconstruct the inverse map, proper clock, compact support and
   signed work including heat. Reject a lab-time substitution, a
   hidden density restriction or a claim of force-free return.
3. Recover traction from momentum flux on a fixed cut. Require strict
   sign at finite positive amplitude, reversal, and a zero control.
4. Compute terminal rank without differentiating eigenvectors. Separate
   pairwise nonuniqueness from a dimension bound and test what extra
   observations remove its premises.

Any missing hypothesis narrows the result; an undefined continuation
is unresolved under [relativistic admission](../../.tasks/task-shatter-relativity.md).

## Verdict · freeze `44ce304`

**Pass for the smooth forced R1 law on both sides of reference density.**
The central PP histories coincide, the shear tractions have opposite
signs, and the full terminal deviator has rank five at rest. **The
compact gradient drive necessarily exceeds `s=1` somewhere** for small
nonzero S. It cannot witness accessibility under a hard density ceiling.

### Which symmetry does the work?

For each proper rotation R, the gradient field for `RSRᵀ` at `Rx` is
R times that for S at x. Rotate labels as well as space. The flow,
initially isotropic memory, heat and resulting force transform together.
In principal axes the two half-turns fix only their respective axes
on vectors, hence only zero jointly. This kills the mixed skew vector
and the spatial two-form by duality, even with
nonlocal feedback respecting these symmetries. It also fixes the
assigned future unit frame at bath rest. At `q=1` the symmetric tensor
itself needs no frame choice.

Half-turns alone **allow unequal spatial diagonals**. It is the PP
reciprocal ansatz that removes them; an extra symmetric term proportional
to S would distinguish the histories. The quarter-turn conjugates S to
`−S` for the chosen pair, so any scalar q agrees pointwise in time,
even if it varies. Equality persists on the jointly boosted curve and
for every existing time derivative. Neither symmetry proves that a
coupled PP evolution admits the forced R1 paths in the first place.

### Clock, work and the cutoff

Write `W=∇(ζ x·Sx/2)` and `φ_r` for its autonomous flow. The inverse
label is `φ_{−g(t)}(x)`, with spacetime gradient `F⁻¹[−v | I]`.
Thus `h=F⁻¹(I−vvᵀ)F⁻ᵀ`, `s=λ/det F`, `λ=√(1−|v|²)`, and the
rate along a fixed label uses `D=λ⁻¹ d/dt`. The bound
`‖g′‖∞ ‖W‖∞<1` suffices. At zero, `λ=1`, `F=exp(gS)` and
`C=exp(2gS)` exactly. For fixed pulse and cutoff the state tends
uniformly to rest as S vanishes; strict positivity of both acoustic
stiffness and inertia minus stiffness persists in every direction
by compactness. This checks a local margin only.

At a positive maximum `r` of g the whole bath is stationary. For
`S=εS₀`, `ε>0`, let W₀ denote the unscaled field. Its divergence
integrates to zero and cannot vanish identically: a compact harmonic
potential would be zero. Choose a point of negative divergence. For
sufficiently small ε its trajectory stays in that open region for
flow parameters `0…r`. There

    log det F = ε ∫₀ʳ div W₀(φ_b(X)) db < 0.

Hence `s>1` there, despite exact central volume return. This distinguishes
the smooth extension from the [bounded scan domain](SC1-RELAX.md#L221).

For `f=div T`, the [current identity](SC1-RELAX.md#L125) gives
`u·f=Q−sDχ=0`, hence `f⁰=v·f_spatial`. Outside the cutoff the state
is unchanged. Integrating gives `Δ∫(T⁰⁰−e_rest) d³x=∫v·f_spatial d³x dt`.
At return the excess density is `χ+αΦ`, strictly positive near the
center by the contrast below and unimodularity. Zero central force
by symmetry does not imply zero energy transport into that region.
Support may continue during the hold; switching it off specifies a
release trace, not smooth matching of acceleration everywhere.

### Fixed-cut sign

Off-diagonal memory solves a homogeneous decay equation in principal
axes. For `d=γ₁−γ₂`, `τ d′+j d=2 sinh(2ag)`, `d(0)=0`. The positive
integrating kernel gives `d(T)>0` even after a finite quiet interval
for `a,τ>0`. At return `T_spatial=bI−α dev γ⁻¹`. With AT29's fixed
tangent m and normal n the tensile traction is

    −mᵀ T_spatial n = −α d(T)/(2γ₁γ₂) < 0.

Exchanging the first two principal values preserves heat and energy
and reverses this sign. Rotating the cut too would erase the test.
At zero amplitude the memory stays I and the traction vanishes.

### Rank of the observable

Vary S at zero by an arbitrary symmetric trace-free H in **fixed**
axes. `δC=2gH`, `tr δγ=0` by determinant one, hence `δj=0`.
Solving `τ δγ′+δγ=2gH` and varying the inverse gives

    δσ′(T) = −H (2α/τ) ∫₀ᵀ exp((t−T)/τ) g(t) dt.

The factor is nonzero. The inverse function theorem applies to the
five-component deviator, not to one traction reading. For velocity-only
loads every principal frame gives the same constant PP record. A
continuous extra state distinguishing this open family must have at
least five real coordinates: otherwise padding with zeros contradicts
invariance of domain. With smooth encoding and decoding, even a supplied
heat channel adds zero differential rank because Q is quadratic at rest.
Likewise a differentiable invariant scalar has zero linear variation on
trace-free H (average H over rotations), provided the whole record and
decoder are differentiable in the chosen history topology. Pairwise
ambiguity alone needs none of these smoothness assumptions. Access to
`∇v=g′S` when `g′≠0` bypasses the pointwise restriction immediately.
