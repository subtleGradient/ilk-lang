# CI3 independent review · does removing drift repair the force?

## Freeze · 2026-12-12

Review [CI3](AST-CUBIC-PAIR-WORK.md) at `97487c6` on the exact flat,
material-rest [CI1](AST-CUBIC-PAIR.md) branch. Check coefficients and
both derivatives, including the first nonzero initial pressure at
quadrature. Compare the fixed-charge scalar invariant mass with twice
the isolated rest energy, accounting for **total** momentum. Test
integrability of the two measured initial rates independently of the
choice of energy. Reject exact agreement for any nonzero signed
discrepancy; require errors smaller than the terms deciding each sign.
Analytic reverse control only under [relativistic admission](../../.tasks/task-shatter-relativity.md);
no campaign, material feedback or physical admission inferred.

## Verdict

CI3 passes. Removing total drift **increases** the inward energy
gradient at quadrature. The measured initial pressure is outward.
Moreover, the two CI1 rates cannot be the negative partial derivatives
of any one smooth function on the preparation family.

### Overlap and gradient checks

Use CI3 notation, `s=sin θ`, `t=exp(−κD)` (not time), and
`I_pq=∫L^p F^q`. At a fixed field the kinetic and charge terms in
`E−ωQ` complete the square `∫|u_t−iωu|²/2−ω²N/2`. Projection onto
`iu` at prescribed charge therefore adds `2ω²c²S²/N` to W. Reflection
gives `I_31=I_13` and `I_51=I_15`. Expanding the potential gives

    W = −cJ − g(1/2+c²) I_22
        + λ(1/2+2c²)(I_42+I_24) + λ(2c+4c³/3) I_33.

In particular there is one positive quadratic cross term `cJ`
against **two** nonlinear terms `−cJ` each.

For an independent normalization check let `Y(r)=exp(−κr)/r`.
The radial Green formula gives `F=AY+R` with R exponentially faster
at infinity and at worst `1/r` at zero. Since `Y/(4π)` is the
resolvent kernel of `−Δ+κ²`, differentiating in κ² gives
`Y*Y=(2π/κ)Y D` at distance D. The mixed convolution is `O(t/D)`:
inside radius `D/2` about R use its finite exponential moment,
outside use its excess decay and local integrability of the other
pole. The same bound holds with one derivative on Y or R (the
`1/r²` singularity is locally integrable and the poles separated).
Thus

    S = (2πA²/κ)t + O(t/D),    S′ = −2πA² t + O(t/D).

For `J=∫L N_f(F)` the angular moment is
`∫exp(−κy₁)N_f(F)=(4π/κ)∫r sinh(κr)N_f(F)dr=4πA`.
The same limit for the differentiated distant tail carries `−κ`;
CI3's integrable majorant works for both. Hence `J~4πA²t/D`,
`J′~−κJ`. Also the profile equation gives the exact radial identity
`S″+2S′/D=κ²S−J`, so `S″~2πκA²t` without differentiating an
asymptotic equivalence.

Since `|F′|≤CF`, each higher overlap and its D derivative are
`O(I_22)`, with `I_22≤sup(LF) S=O(t²/D)`. Phase differentiation
only changes bounded coefficients. The projection cost and both
derivatives are `O(t²)` since N stays away from zero. Thus the
negative gradient in `(D,θ)` is `(cJ′,−sJ)+o(t/D)` uniformly,
including the sign of the charge rate. The raw energy adds
`−2ω²cS′` to the separation force, positive and dominant at θ zero.

The adjusted rate differs by `O(t)`; the plane integral of `f²` is
`O(t/D)`, giving `O(t²/D)` pressure change and no initial current
change. For [CI2](AST-CUBIC-PAIR-CORE.md) the relevant small quantity
is the mixed variation `O_{R,H}(t²/D)` after subtracting the radial
control. Radial symmetry kills the isolated first moment even for
the changed rate; it does not kill finite-window charge transport.
CI3's fixed-cone argument suffices in the stated order of limits.

### Quadrature: three distinct orders

In the two-focus integral for `I_22`, at fixed `z=r₁+r₂−D` the
tail product after the Jacobian contributes `A⁴/(r₁r₂)` apart
from the exponential. Each endpoint region from a fixed large radius
to the midpoint contributes one logarithm divided by `D+z`.
Explicitly, with `B(r)=r exp(κr)F(r)`, reflection reduces the inner
integral to

    2/(D+z) ∫[z/2,D+z/2] B(r)² B(D+z−r)² dr/r.

The integral is `A⁴ log D+O_z(1)` by exponential convergence of B
and regularity at zero. It is uniformly `O(log(2+D))`, with bounded
D derivative by integrability of `(B²)′` and boundedness of `B²/r`.
Multiplying by `2πt²/D` and integrating against `exp(−2κz)` gives
`I_22~(2πA⁴/κ)t² log D/D²`, `I_22′~−2κ I_22`. Here log D uses
fixed length units. For `I_42` use `sup(LF)² ∫L²=O(t²/D²)`,
also sufficient for its derivative and reflection. At `c=0` the
projection cost and its gradient vanish. Consequently

    −∂D W_fixed ~ −2πgA⁴ t² log D/D²,
    P_right′(0) ~ +2πgA⁴ t²/(κ D³).

The latter uses `(g/2)∫plane f⁴` with `a=D/2`; the sextic pressure
is relatively `O(F(a)²)`. The signed ratio is asymptotic to
`−κD log D`. This is a comparison at the initial instant only.

### Invariant mass at the same total charge

The scalar stress is separately conserved here. Its integrated
four-momentum is finite; the uniform bath is excluded. Reflection
does **not** set the axial momentum to zero. Keeping the right
center fixed gives `∫F ∂₁L=S′`, and integration by parts gives
`∫L ∂₁F=−S′`. Hence on the adjusted data

    P_total = 2ω_D s S′,       E_pair = 2E₀+W_fixed,
    U = √(E_pair²−P_total²) − 2E₀
      = W_fixed − P_total²/(E_pair+√(E_pair²−P_total²)).

Transverse momentum vanishes. The denominator tends to `4E₀>0`;
the correction and both derivatives are `O(t²)` by the S identities.
Thus the first harmonic survives. At quadrature `ω_D=ω` along the
whole D path, so `P_total~−4πωsA²t`, `∂D P_total~−κP_total`.
The drift subtraction now dominates the logarithmic term:

    −∂D U ~ −(8π²κω²A⁴/E₀)t².

This scalar comparison still labels data by bath-slice separation.
It neither redefines simultaneity nor equates a boosted half-space
flux with a bath-frame one.

### Exact obstruction independent of the energy choice

For the original CI1 rates exactness requires
`∂θ P_right′(0)=∂D Q_right′(0)`. The right side is purely first
harmonic. On the left, `−λ(m³−m)∫plane f⁶/6`, `m=2(1+c)`,
contributes `+λ sin(3θ)∫plane f⁶` after differentiation, with no
other third harmonic. This is nonzero as a Fourier coefficient at
every finite positive D.

For adjusted data the extra pressure is
`(ω_D²−ω²)(1+c)∫plane f²`, while charge flux stays unchanged.
Exactness would require pressure affine in c. The extra rational
term has an uncancelled double pole at `c=−N₀/S<−1` since
`0<S<N₀` by strict Cauchy–Schwarz. It cannot equal a polynomial
on an interval (multiply through by the denominator). Thus neither
preparation admits the proposed exact gradient law. This excludes
that identification of observables, not dynamics with additional
variables or a different relation between flux and generalized force.
