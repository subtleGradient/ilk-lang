# Independent audit of AT227 · one-clock optics

## Freeze

Audit [AT227](AMT-NULL-HESSIAN-OPTICS.md) against the
[smooth jet proof](AMT-NULL-HESSIAN-SMOOTH.md) and
[flat release](AMT-NULL-HESSIAN-RELEASE.md). Exact identities only.
Reject the extension if any of these tests fails:

1. Recover the work, constrained speeds and mixed shift with arbitrary
   axion and unequal electric and magnetic coefficients.
2. Compute the tilted electric block directly. Match its singular locus
   and the full Schur transformation, including the derivative shift,
   density weight, physical cut domain and dependence on the clock.
3. Pull back original flat data, check the Gauss sign and prove local
   uniqueness with variable coefficients. Identify what stays zero.
4. Test both zero stiffness limits and the unstable sign on constrained
   modes. Separate failure of this proof from failure of the field gate.

This is a mathematical obstruction check, not physical admission.

## Verdict · pass within the AT226 hypotheses

Reviewed AT227 blob `8378767`. Strict positive cold work suffices for
the extension **with** smooth open-load, nearby-cut degeneracy and a
smooth weak-chart history. Neither positivity alone nor a rest-cut
degree count gives the conclusion.

### Work and removal of the mixed row

At fixed timelike p, rotations allow only scalar multiples of the
identity in each vector block. Per spatial component the Hessian of
the partial Legendre energy in `(D,b)` is

    [ 1/ε     −θ/ε     ]
    [−θ/ε   ν + θ²/ε   ],     determinant ν/ε.

Thus both leading minors are positive exactly for ε,ν positive.
At uniform p, closure cancels `θ b_t` against `θ curl E`; both
divergence constraints then leave transverse E,b. On that subspace
`ε E_tt=ν ΔE`, giving two polarizations with `ω²=(ν/ε)|k|²`.
This checks the gauge characteristics, not the scalar or loaded cone.

The only vector in S is its mixed time-space part, proportional to
the electric slot of `K=dY∧p` in the clock frame. Expanding the full
substitution `F=F̃−hK` at mixed order gives coefficients `α−εh` and
`β−θh`. Choose `h=α/ε`; retain the scalar square correction
`−α²|E_K|²/(2ε)`. The other pairing is a boundary since
`d(G(Y)p∧F̃)=G′(Y)K∧F̃` for closed F̃. This works at every p and
does not remove a variable axion multiplying `F̃∧F̃`.

### Two checks on the cut transformation

For `δS=r nn`, `δK=r (Y_p·n) n∧p`. Write the restricted quadratic
variation as `a r²+2r dᵀv+vᵀA v` with `δF=n∧v`, v modulo n.
The substitution translates v by `r w`, with `w=−h(Y_p·n)p`
modulo n. Hence `d→d+Aw`, `a→a+2dᵀw+wᵀAw`, leaving
`a−dᵀA⁻¹d` unchanged at corresponding jets. The boundary contributes
zero because both varied forms contain n. This needs the original
identity near `F=−hK`, not just at F zero.

Independently, put `n=(t,u)`, `t≠0`, and use representatives `v₀=0`.
The cold block follows from the electric and magnetic magnitudes
`|t v|, |u×v|`; their pairing vanishes. Thus

    A = (ε t²−ν |u|²) Id + ν uuᵀ.

Its longitudinal eigenvalue is `ε t²`, and the two transverse ones
vanish on the optical cone. For a leading mixed row represented by
`d=t e ± u×b` (coefficient slots, not background fields), inversion gives

    (ε t²−ν |u|²) dᵀA⁻¹d = |d|²−(ν/ε)(u·e)².

This independently recovers the transverse square at the optical
null limit. Only the cleared leading polynomial is continued; the
inverse is never evaluated there. The apparent `t=0` longitudinal
zero lies outside this representative chart.

Set `c=√(ν/ε)`. The time change sends `n→(t/c,u)` and transforms
both slots of S and F. Including volume and division by `√(εν)`
multiplies the pulled-back density by `1/(c√(εν))=1/ν`; the electric
square picks up `c²`, the magnetic square one. This gives unit Maxwell
coefficients and axion `θ/√(εν)`. For a block basis change
`(r,v)→(λr,Bv)` the Schur residual scales by `λ²/ν`; normal rescaling
by ρ contributes `λ=ρ²`. Neither physical unit normalization nor the
choice of electric basis changes its zero.

The two timelike domains intersect openly about the clock. There are
still unequal small nonparallel tilts for the [AT224 exchange](AMT-NULL-HESSIAN-QUADRATIC.md#3-exchange-the-background-and-the-acceleration-direction)
and ten spanning squares for AT225. The map preserves rank-one squares
and spatial rotations. At fixed p it is constant in S,F, including
when differentiating in all six loads. Thus AT225 kills the transformed
linear coefficient, including a flat remainder. A common small box
exists by continuity about the bath with those finitely many cuts.
No space-dependent time coordinate was used in the evolution.

### Original data and uniqueness

With `p=s dt`, `K₀ᵢ=−2s²∂ᵢs`, so original zero F gives `b̃=0`,
`Ẽ=∇U`, `U′=2s²h(s²)`, `U(1)=0`. The boundary displacement is
proportional to the magnetic slot of K, zero here. Integrating Gauss
against compact U gives `0=−∫Ẽ·D̃`. At fixed actual p,S integrate
the electric Hessian from zero to Ẽ: the integrand is at least
`ε_rest |Ẽ|²/2`. Hence Ẽ vanishes; a nonconstant compatible rate
requires h zero across its squared-rate interval.

Write `z=(D̃,b̃)` and R for the segment average of the Hamiltonian
Hessian from zero to z along the actual history. Both efforts vanish
at zero, so the curl system uses exactly `Rz`. For `e=zᵀRz/2`,
`m Id/2≤R≤2M Id`, the symmetric curl flux in any unit direction obeys

    |(Rz)ᵀJ_n(Rz)|/2 ≤ |Rz|²/2 ≤ 2M e,
    |zᵀR_t z|/2 ≤ (2/m) ‖R_t‖ e.

Spatial derivatives of R are already inside the flux divergence.
Shrinking balls at speed `2M` and Gronwall give zero z wherever the
smooth backward region reaches zero data without incoming boundary
terms. This bound proves uniqueness against zero, not physical signal
speed or existence of a clock solution. Original `F=−hK` can be
nonzero later but vanishes on affine clock patches.

### Degenerate controls

At ε zero, `D=θb` cannot determine E even transversely; for constant
coefficients the curl equation reduces to `ν curl b=0`. At ν zero
and ε positive, choose transverse unit Fourier E and initially zero b.
Both constraints hold, E stays fixed and `b=i t k×E` grows like
`t|k|`, ruling out a uniform same-order estimate. Negative ν with
positive ε gives a transverse growing branch `exp(t|k|√(−ν/ε))`.
Negative ε already fails the electric work test. None of these
exclusions extends the positive-chart no-emission proof through a
singularity or establishes an emitter there.
