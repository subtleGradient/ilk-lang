# Does resonant production break the scalar cone?

## Freeze AT173

Take the unresolved [AT172](AMT-REACTION-SYMBOL.md)
gradient-free case first on a closed co-propagating
real transverse amplitude and one resonant scalar with
positive undifferentiated quadratic work. Allow arbitrary
smooth first-jet rates and higher nonlinear finite-jet
work. Classify cubic work at derivative weight three
modulo integrations by parts. Check both characteristic
directions on pure gradient data, including a possible
off-diagonal symmetrizer. Test sign controls and state
which additional modes are excluded by assumption.
Analytic only.

## Result · paying the transverse correction accelerates the scalar

For a closed co-propagating pair with positive derivative-free
quadratic energy the resonant cubic-work term can change
the transverse sign, but only by imposing the opposite
correction on the scalar speed. The scalar then exceeds
baseline light. This tests a subcase of [AT172](AMT-REACTION-SYMBOL.md),
not its general multimode exception.

### 1. Normal form at cold resonance

Write `Y=(s,z)`, `p=s_x`, `w=z_x`. Both cold speeds are
one. Use a smooth translation-invariant first-jet law

    Y_t=−Y_x+Q₂+Q₃+…,

where subscripts are amplitude degrees in the four
arguments. Require symmetry under `s↦−s` with z unchanged,
as for a collinear transverse amplitude and a scalar.
Keep arbitrary small compact profiles, a continuous
positive symmetrizer and the AT168 rest cone: no speed
above one and a strict quadratic reduction on pure slip
gradient data. Work is stationary at zero with quadratic
part `½∫(s²+z²)` after positive constant rescalings.
Average work and the symmetrizer over the sign symmetry;
the cold symmetrizer is then diagonal. This does not
require equal weights in the symmetrizer.

Since the entire cold principal matrix is I, the signed
first variation argument of [AT169](AMT-REACTION-COMPRESSION.md#2-check-the-resonant-row-first)
forces the gradient Jacobian of Q₂ to vanish identically.
Subtracting translation, cubic work conservation then
requires `∫Y·Q₂=0` for every profile. By parity and
localization this leaves exactly

    Q₂=g(−z s, s²).

The gradient-only part of Q₃ has the form

    (A p³+B p w²,   C w³+D w p²).

On `Y=0,w=0` the gradient Jacobian of this part is
`diag(3A,D) p²`. The speed matrix subtracts it from I
at second order. The loaded bound requires `A>0` and
at least `D≥0` even if only the transverse characteristic
is required to slow strictly. Cold mixing in H cannot
alter these diagonal tests: apply the Rayleigh inequality
to the two coordinate vectors and take the small-amplitude
limit. The actual positive narrowing coefficient depends
on the normalization of s.

### 2. Include the previously uncontrolled cubic work

In the quartic derivative of integrated work, the only
terms of spatial weight three are the quadratic variation
paired with the displayed gradient cubes, and cubic work
of weight three differentiated along Q₂. All higher
amplitude terms have zero translation contribution;
dilation separates the spatial weights. Modulo total
derivatives the even-in-s cubic functional at this weight
is

    ∫ (a w p² + b z_xxx s² + c w³) dx.

Indeed the pure scalar terms reduce to `w³` by parts.
In a mixed term integrate all z derivatives onto the
two s factors, leaving just `z s s_xxx` and `z p s_xx`;
the displayed first two mixed representatives span these
because `∂xxx(s²)=2s s_xxx+6p s_xx`.

Along Q₂ their derivatives, divided formally into
coefficients of g without needing g nonzero, are

    g a ∫ (2s p³−2s p w²−2z w p²),
    g b ∫ (−2 z z_xxx s²),
    g c ∫ 6 w² s p.

The missing b term integrates to zero since `∂xxx`
is skew-adjoint on `s²`. The quadratic variation adds
`∫(A s p³+B s p w²+C z w³+D z w p²)`.
Set z identically zero. The [asymmetric compact rise](AMT-REACTION-GRADIENT-SPEED.md#2-isolate-one-term-in-the-work-derivative)
then forces `A+2ga=0`.

For the opposite sign first isolate terms quadratic in
each field by independent amplitude scaling. On the
support of s take `z=1+εφ` with an exterior smooth
cutoff; this is a profile before the common small-amplitude
scaling. The coefficient linear in ε reads

    (D−2ga) ∫ φ_x p² − 2gb ∫ φ_xxx s² = 0.

Integrating onto s gives a pointwise identity for every
s. Only the b term contains `s s_xxx`, hence `gb=0`,
then `D−2ga=0`. Thus **`D=−A`**, incompatible with
the speed tests. The exterior cutoff introduces no
mixed term because s vanishes there.

### 3. Check sharpness of the sign bookkeeping

Set `g=1`, `a=−1/2`, `b=c=0` and
`(A,B,C,D)=(1,−1,0,−1)`. All displayed quartic
weight-three terms cancel, but the scalar speed at
the transverse node is `1+p²` for the polynomial
truncation. This is an algebraic control only. A closed
pair has no counterpropagating or slower fields, no
additional resonant polarizations and no scalar quadratic
derivative work. Removing those restrictions requires
checking the corresponding mixed terms. The signal test
is in the same jointly transported bath as AT168 and
does not rely on an extrapolation to large gradients.
Analytic deduction after `00a26ea`.
