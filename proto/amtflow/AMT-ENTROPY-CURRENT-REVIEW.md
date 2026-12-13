# Independent audit of AT36: entropy as a mechanical variable

## Freeze

Reviewed target: [AT36](AMT-ENTROPY-CURRENT.md), working blob
`29d6014f377e0b3c282e742c981c07c9c8c9bde1` at parent HEAD `9d4514a`.
Exact identities only, no numerical tolerance or campaigns. Apply
[relativistic admission](../../.tasks/task-shatter-relativity.md) as a
scope limit; no physical admission from these checks.

1. Read the pinned TeX and Lean statements. Reject a promoted hypothesis,
   wrong density or omitted work. Recover the relaxed family independently
   by varying label count at fixed entropy; test the competing assignments.
2. Split a connector with nonzero time component on an accelerated line.
   Check rotation, volume normalization, relaxation, stress power and entropy
   by projection. A surviving acceleration artifact, determinant drift or
   unbalanced energy with the stated source fails the reduction.
3. Rebuild relaxed longitudinal and transverse modes. Follow the prescribed
   return through proper entropy production and the unforced initial response.
   Test equal pressure against unequal labels and distinguish static equilibrium
   from a turning instant. Flag any dependence on boundary flux, preparation
   or additional PP data. Report missing hypotheses separately from failures.

## Verdict

**Pass as a conditional mechanical reduction.** The relaxed equation of
state follows on the connected state range containing the reference.
The finite-shape law is a choice. The same prescribed return now needs
support; a comparison at equal pressure has zero mechanical contrast,
but cannot prepare a compact hot equilibrium from the stipulated cold start.

### What the source supplies

At upstream `02617fb` (subtree pull `5edc9cd`), the
[sheet](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1564)
asserts Euler for “any continuous extensive medium”.
[Lean theorem 116](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L5794)
uses `h_first_law`, `h_euler` and nonzero volume to cancel the volume
term for the supplied differentials. `T_val` in that step is distinct
from `T_cosmic`. Applying the cancellation to arbitrary relaxed variations
of a labeled material goes beyond the proof.

Indeed take `U=V e(S/V,N/V)` with entropy density `n=S/V` and label
density `s=N/V`. This is extensive even with a label potential `λ`:

    dU=e_n dS+e_s dN−(n e_n+s e_s−e)dV,
    Θ=e_n,   λ=e_s|n,   e+p−nΘ=sλ.

At positive s the extra Euler postulate sets λ to zero. Hence locally
`e=E(n)` and `p=nE′−E`. The [AT35 slope](AMT-MEMORY-PRESSURE.md#1-where-stored-heat-enters-the-current)
becomes `n p′=2p` at fixed ζ. Integrating gives `p=a n²`,
`E=c n+a n²`; the cold curve `n=s` fixes `a=1/2,c=m`, so `Θ=m+n`.
Equivalently λ in the AT35 family is
`B−ζB′+s(2A−ζA′)`. Fixed `A=1/2` leaves coefficient one on s;
fixed `B=m>0` leaves intercept m. Neither can vanish on an open
s interval at each ζ. A single path would not separate coefficients.
Normalizing a **positive** cold entropy by scaling is essential: shifting
the entropy by a constant per label changes λ.

### Projected transport and work

Write a commuting connector as `ξ=X+q u`, `X=Hξ`, `q=−u·ξ`,
`a=Du`. Then `H Dξ=LX+q a`, while `H D(X+q u)=H DX+q a`.
Thus even for accelerated flow `H DX=LX`; projecting only after
differentiating ξ would leave a spurious `q a`. In a Fermi–Walker
triad the columns of F therefore satisfy `DF=LF`, so
`D log det F=tr L=θ` for oriented labels. With unit reference
label measure `s det F=1`. A rotating triad needs its connection.

Put `M=s^(1/3)F`, `G=γ⁻¹`. Then `C=MᵀM`, `B=MGMᵀ` and the
[proper metric rate](SC1-RELAX.md#2-state-and-algebraic-rates) gives
`τ DG=jG−GCG`. The two M factors supply `LB+BLᵀ−2θB/3`;
the G factor supplies `(jB−B²)/τ`. Contraction with B inverse gives
`2θ−2θ+(3j−tr B)/τ=0`. Pure antisymmetric L contributes `[L,B]`,
which preserves all eigenvalues; preexisting distortion can still relax.
Conversely, given invertible transported M one recovers `γ=MᵀB⁻¹M`
with determinant one and the stated rate. This is a local lift given
initial labels, not a way to infer those labels from entropy.

For `Π=μ dev B`, contracting the spatial stress `bH−Π` against
`∇u` gives `bθ−Π:L`. Thus

    −u·div T = De+(e+b)θ−Π:L
             = Θ div(nu)+μ DΦ−Π:L = Θ div(nu)−Q.

Here `2DΦ=2 dev B:L−(tr B²−(tr B)²/3)/τ`. This checks both the
tensile sign and the half in Q. Suppressing production leaves `−Q`,
incompatible with orthogonal forcing at any distorted state for
`n,α,τ>0`. Positive unit-determinant B implies `Φ≥0`, hence `Θ>0`
for the stated masses. The work term in `de` is required when B varies.

### Fronts and quiet response

At uniform relaxed rest put `K=n²`, `w=n(m+n)`. In a unit direction d,
the principal velocity equation after one time derivative is

    w v_tt = [μ I+(K+μ/3)d⊗d] ∂²_d v.

The eigenvalues divided by w are `μ/w` twice and `(K+4μ/3)/w`
once. The quadratic energy `w|v|²/2+δp²/(2K)+σ:σ/(4μ)` has flux
`δp v−σ v` and free loss `σ:σ/(2μτ)`. The normal flux bound follows
by Cauchy–Schwarz since `K(v·d)²+2μ|dev sym(v⊗d)|²≤w c_L²|v|²`.
This verifies the strict rest margin `4α n/3<m`, not a loaded cone.

Reuse [AT34's solved motion](AMT-MEMORY-HEAT.md#1-return-the-shape-exactly),
not its force. M and γ still return to identity, since their prescribed
rates involve neither n nor Θ. Along each label,

    ζ(T)−1 = ∫₀ᵀ Q/(Γ s Θ) dt.

At the first bump maximum a nonzero radial profile derivative gives
unequal stretches at zero speed. Zero production throughout would require
`γ=C` throughout, hence constant γ and `C=I`, a contradiction. The
second bump cannot cancel the positive integral. The null motion gives
zero. At return `s=1`, so **the excess** `p−1/2`, not p itself, is
compact and positive somewhere. The supporting force is `∇p`; releasing
it gives `v_t=−∇p/w=−∇n/(m+n)` since B is identity across the slice.
The net work above the cold background is
`∫[m(n−1)+(n²−1)/2] d³x` with no boundary flux deviation.

For static unforced rest, `B²=jB` forces `B=I`, and `∇p=0` fixes
positive n on a connected region. At common n, varying s inversely
with ζ changes neither w nor μ nor the acceleration per unit force
density. But with cold exterior `n=1`, monotonic ζ implies `s≤1`.
Conservation integrates `Γs` on a lab slice; both endpoints are at
rest, so compact preparation without label exchange gives `∫(s−1)=0`.
Thus `s=ζ=1` everywhere and production was zero on every smooth
trajectory. Zero velocity at one instant alone gives no such conclusion.

The release distinguishes pressure from a velocity-only load, not from
every conceivable scale encoding. At isotropic rest a linear isotropic
map from either vector to symmetric trace-free shape vanishes (the only
rotation-invariant rank-three tensor is antisymmetric). This leaves PP
feedback, the optical cone and nonlinear admission unresolved.
