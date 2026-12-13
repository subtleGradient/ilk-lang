# Independent audit of the null-ray limit

## Freeze · AT142

Audit [AT142](AMT-CONE-NULL.md) analytically. Check the dilation
normalization and vertex, both mixed slots and launch sign, the
boost weight for measures including atoms, and the passage from
spacetime tests to fixed interior tilted slices. Require explicit
trace semantics and identify any extra hypotheses. No simulation.

## Verdict · passes for interior energy traces

Reviewed [AT142](AMT-CONE-NULL.md) at working-tree blob
`3a939b917e7094f24ce1756a4d9623d372f38273`. The **whole symmetric
tensor** converges in spacetime. On a fixed tilted slice the result
is for **energy in that frame**, the normal-normal component. The
averaging argument does not supply traces of every tensor entry.

### Dilation and the vertex

Write `(s,z)=(t,x)/L` after translating the launch center to zero.
Four volume powers against three density powers leave `1/L` in
the original variables. For energy the pairing becomes

    ∫₀^∞ ds ∫ ψ(s,s x/(Ls)) dρ_{Ls}(x).

For each s positive use [AT141](AMT-CONE-ANGLES.md) on the fixed
test `v↦ψ(s,sv)`. The [constant mass](AMT-CONE-SHELL.md) gives
an integrable majorant on the compact time projection.

An independent tensor check uses the Euclidean projection `Q=I−nnᵀ`
of [AT141](AMT-CONE-ANGLES.md), `n=(t+b,x)/l`. On the box
`0≤t≤KL, |x|≤KL`, write `I_L` for integration divided by L.
Both `I_L p` and `I_L D`, `D=tr(QS)`, go to zero **on the whole
box**: the multipliers `|x|/L` and `l/L` times its indicator are
uniformly bounded for `L≥1` and vanish pointwise against the finite
[pressure](AMT-CONE-LAUNCH.md) and angular error measures `p/|x|`
and `D/l` times spacetime volume. With `T=tr S≤4(ρ+p)`, `I_L T`
is bounded. Positivity in the splitting along n gives

    ‖S−(nᵀSn)nnᵀ‖_F ≤ D + √(2TD).

Indeed the transverse block has norm at most its trace D and the
squared off-diagonal column norm is at most `(nᵀSn)D`. Integrated
error vanishes by Cauchy–Schwarz. For `s≥ε`, `n₀` is bounded away
from zero, so the 00 entry fixes the coefficient: replace S by
`ρ(n/n₀)⊗(n/n₀)` with vanishing integrated error. The direction
ratio tends uniformly to `(1,z/s)`, hence to `(1,ω)` on the rays.
On `s≤ε` the trace costs at most `4εE₀+o(1)` before any division
by `n₀`. This excludes a vertex atom and any other launch-plane
mass. No global unweighted pressure integral was used.

### Which momentum, and with what sign?

In the [boundary law](AMT-CONE-LAUNCH.md) take the covector
`∂ν[Lψ(t/L,x/L)]`. One derivative cancels L, the second leaves
`1/L`; symmetry of the Hessian removes the bulk skew. The boundary
term is minus the gradient paired with `(ρ₀,J⁰ⁱ₀)`, not `Jⁱ⁰₀`.
A solenoidal part annihilates the compact spatial gradient at each
L. Finite variation of the remainder permits dominated convergence
to `−E₀ψ_t(0)−P·∇ψ(0)`. P is independent of the subtraction:
the difference of two finite remainders is solenoidal and testing
with `x_i χ(x/L)` for a compact cutoff equal to one near zero
gives zero total component by bounded convergence.

On a ray the same pairing integrates `d²ψ(sk)/ds²`, giving
`−k·∂ψ(0)`. Arbitrary first jets therefore give `P=∫ω dν`.
For `E₀>0`, `∫|ω−P/E₀|² dν=E₀−|P|²/E₀` checks both the bound
and the single-direction equality case. The earlier radial budget
alone does not justify dominated convergence for vector data.

### Transforming the measure

Apply Λ to the zero-extended field and its domain together.
The volume Jacobian is one. A ray atom of weight a acquires two
factors of `D=(Λk)⁰` by congruence and loses one by changing
parameter to `s′=Ds`. It becomes weight `aD` at
`ω′=(Λk)_sp/D`. Integrating this calculation gives the stated
weighted pushforward ν′ even for singular angular measures:
`∫(1,ω′) dν′=Λ∫k dν`. The vertex carries no extra boundary
stress. This is not a new initial-value assertion on `t′=0`.

### Fixed interior tilted time

At `s′=a>0` take a smooth spatial f with compact support in the
open inverse-launch future. Enlarge support slightly and choose
a time interval around a still inside that domain. There the
[double-divergence identity](AMT-CONE-PEAKS.md) for the transformed
scaled tensor gives `(A′−2B)′=−C`, with A testing 00 against f,
B testing the mixed row against `∇f`, C testing the spatial block
against `∇²f`. Local integrability gives an absolutely continuous
A. Positivity extends from almost every time by continuity; a
nonnegative bump equal to one on the support bounds the functional
there by its bump value times `‖f‖∞`. Thus these are canonical local
measure traces without a uniform global boosted energy hypothesis.

On `[a−h,a+h]` the free affine term averages exactly to its center
value. The error is at most `2∫|B|+h∫|C|`, bounded by a constant
times the spacetime trace tested with the enlarged bump over that
interval for small h. At fixed h this last integral converges: the
limiting trace is `2 ds′ dν′` along rays, with zero endpoint mass.
Its cost is `O(h)`. The same endpoint argument gives convergence
of the time average of A. Now send h to zero, obtaining

    lim A_L(a) = ∫ f(aω′) dν′(ω′).

The bump bound also extends convergence to continuous compact
interior tests. The entire sphere qualifies since inverse time
there is `a/D`, uniformly positive for fixed Λ. No interchange of
limits at a moving launch boundary, global tilted tightness, skew
limit or existence of a physical solution follows.
