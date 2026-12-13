# Does magnetic self-stress turn attractive before loss of predictivity?

## Freeze AT291

For [AT287](AMT-FILLED-OVERLAP.md) test the exact homogeneous
bath branch `p=dt,r=0,E=0,b=B e₃`. Compare the corrected
spatial dilation trace with the first loss of Hamiltonian
convexity, constrained real characteristics and reciprocal
cone containment. Keep the moving-axis and relative-clock
couplings, all propagation angles, and the threshold itself.
A trace sign is only a local test for a possible change in
the [residence argument](AMT-FILLED-RESIDENCE.md), not
evidence of binding. Analytic OURS comparison only.

## Result · the magnetic branch loses predictivity first

Put `z=B²`. The first constrained breakdown is
`z=1/24`, a zero-speed Jordan block for propagation
perpendicular to the field. For `0<z<1/24` every
signal speed is strictly inside `q=1−2z`. Yet the
corrected dilation trace stays positive until `1/20`.
This route to a negative trace is already unstable.
The constant states are local symbol controls, not
finite-work preparations.

### Exact second form

Use the [AT287 variations](AMT-FILLED-OVERLAP.md#2-a-joint-hessian-estimate-including-every-axis-derivative)
and write `C` for the electric variation due to the
change of observer alone: `C_i=F_ij(−g_j)` so
`C=g×b`. Set `m=8z`. The Hessian on the variation is

    ρ²−|g|²+σ²−|l|²+|e|²−|h|² + m D + 2m h₃²,
    D=ρ²+σ²+|l|²+|h|²+|e|²+4e·C+2|C|²
      +2κ(e+C)·l.

Indeed twice the moving Maxwell energy equals the
invariant `|b_lab|²−|E_lab|²` plus twice the moving
electric square. The latter electric slot varies by
`e+C`. The other squared slots and electric pairing
are based at zero. Thus `Q′=2B h₃`, `Q″=2D`;
the formula includes the axis reaction.

The time block is `(1+m)Id`. The spatial magnetic
costs are `1−m,1−m,1−3m`. The negative spatial
scalar block is bounded below by

    (1−2mz−mκ√z)|g|² + (1−m−mκ√z)|l|²,

strictly positive through `z=1/20`. Hence the
first loss of strict Hamiltonian convexity is exactly
`1/24` by partial Legendre inversion. Below it the
constrained system is symmetric hyperbolic.

### No faster oblique mode intervenes

For a real mode with `|v|≥q`, the [compatibility relations](AMT-FILLED-OVERLAP.md#3-all-directions-including-the-mixed-sector)
give `l∥g∥n`, `|C|≤√z |ρ|/|v|`. Split e into
longitudinal and transverse parts. Then `C·l=0`,
`4|e_T·C|≤|e_T|²/2+8|C|²`, and
`2κ|e·l|≤κ(|e_L|²+|l|²)`. Thus

    D ≥ (1−6z/v²)ρ²+σ²+(1/2+1/v²)|e_T|²
        +(1−κ)(|e_L|²+|l|²).

For `z≤1/24`, `q≥11/12`. For `q≤|v|≤1`
this gives `D≥0.70(ρ²+σ²+|e|²)` whereas the
free deficit in those units is at most
`q⁻²−1=m(1−z)/(2q²)≤0.60m`. For `|v|>1`
both D and the free form are positive on nonzero
compatible amplitudes. This contradicts the zero
second form of a characteristic for nonzero load.
At cold rest the free modes saturate one. At the
threshold this speed calculation alone is insufficient.

### A constrained Jordan block and its continuation

Take normal `e₁`. Keep only the filled scalar and
one transverse potential with `e=e₂ e_y`, `h=e₃ h_z`
(here `e_y,h_z` denote signed amplitudes). This
subsystem closes: `C` is along the second axis, the
relative gradient is longitudinal, and the electric
Gauss slot is zero. The other magnetic and electric
polarization decouples. In potential coordinates with
`e_y=−A_t`, `h_z=−A_x`, write `a=1+m`,
`c=1−2mz`, `d=1−3m`. The restricted second form is

    a(ψ_t²+A_t²)−c ψ_x²−d A_x²+4mB A_t ψ_x.

Consequently the squared speeds λ solve

    (aλ−c)(aλ−d)−4m² z λ=0.

At `d=0` zero has multiplicity two in speed but only
one eigenvector in the four first-order slots:
compatibility sets both rates to zero and the static
equations then set only `ψ_x` to zero. This is a
physical gradient/field defect, not gauge freedom.
Above threshold through `1/20` the product `cd/a²`
is negative. An imaginary speed produces growth
proportional in exponent to spatial frequency.

Finally the subtracted action is `ℓ=−z/2+2z²`,
`H=(1−8z)b`. In the [corrected trace](AMT-NULL-TWO-VIRIAL.md#2-restore-the-acoustic-trace)
all scalar corrections vanish, giving
`3ℓ+2b·H=z/2−10z²`. Its nonzero root comes too
late. This does not exclude mixed load or prove a
global residence estimate at strong field. Analytic
deduction after `c94d571`.
