# Does material recoil spoil the loaded massive-vector cone?

## Freeze AT65

Promote the [AT64](AMT-ROTATION-MASS.md) rest axis to the
[entropy medium](AMT-ENTROPY-CURRENT.md) by covariant action.
Include the temporal potential, longitudinal principal mode,
proper mechanical work and constraint propagation. Test the
two-load bound in all directions, including where its margin
vanishes. Distinguish the minimal radial coefficient from strict
slowing, and kinematic induction from the measured slot.
Analytic only. No onset or physical admission assumed.

## Result · the sharp bath coefficient fails when the bath can move

At the least radial coefficient of [AT64](AMT-ROTATION-MASS.md),
a transverse material perturbation couples to a light probe that
already saturates the loaded bound. The fastest speed increases
past q. Every fixed strictly larger coefficient has a sufficiently
weak coupled neighbourhood satisfying the two-load bound. This
is an inequality, not a derivation of a preferred coefficient.

### 1. Covariant completion and conjugate variables

Use [AT36 mechanics](AMT-ENTROPY-CURRENT.md) with no directional
coupling. In dimensionless η units take a spacetime one-form R,
`K=−dR`, and components in the material tetrad

    R=(w,r),    K_i0=E_i,    K_ij=−ε_ijk b_k.

Thus in a fixed instantaneous inertial frame `E=r_t−grad w`,
`b=curl r` at the event, using derivatives of the fixed-frame
components. Add to the scalar material action a fixed positive
energy conversion N times

    ℒ_f = (|E|²+w²)/(2g) − g(|b|²+|r|²)/2 − (1−g)²/(4a),
    ∂g ℒ_f=0,       g near one,       a>0.

The auxiliary g is evaluated algebraically, not propagated.
Its second derivative is `(|E|²+w²)/g³−1/(2a)<0` near rest.
The implicit solution has `d=E/g`, `p=−w/g` and
`g=1−a(|d|²+p²+|b|²+|r|²)`. The Legendre transform in E,w
is exactly AT64's H, with momenta d,−p. The action is a
scalar since all projections use the material u. The quadratic
part `(E²−b²+w²−r²)/2` is independent of that axis. The
measured slip in the test remains d, not the induction effort E.
Test `q=1−a₀(|d|²+|r|²)`, `a₀=α⁻³`.

Define `δℒ_f=D^{μν} δK_μν/2+j^μ δR_μ` at fixed material
state. Variation gives `∂μ D^{μν}+j^ν=0`, so `∂μ j^μ=0`.
In the rest tetrad `D^{i0}=d_i`, `j=(−p,−g r)`. In a constant
bath these reproduce `div d=p`, `p_t=−div(g r)` and the AT64
curl equations. In moving matter use the spacetime divergences,
not partial derivatives of components in a varying rest basis.

Use the symmetric metric stress of the entire action, including
the variation of u. The field action has no explicit ζ or γ
dependence at fixed labels and R,K. Hence [the time projection](AMT-ENTROPY-EXCHANGE.md#3-close-the-energy-projection-including-anisotropic-relaxation)
still cancels by the original AT36 rates, since the R Euler
term vanishes. Spatial label variation includes the field reaction.
This closes energy, momentum and orbital angular momentum of the
symmetric total current without a prescribed axis. For example,
at fixed inertial R,K under a small axis velocity v,
`δb=v×E`, `δw=v·r`. By stationarity in g and invariance of
`E²−b²,w²−r²`, the added axis derivative divided by N is

    (1/g−g)[b·(v×E)+w v·r].

Discarding it would change the principal answer below.

### 2. The longitudinal mode and the coupled support test

Use [AT54's extension](AMT-DIRECTION-LOCAL.md) with the spatial
projection of `div D+j=0`, the spatial projection of `div *K=0`,
the scalar `div j=0` and `i_u(dR+K)=0`. As there, the first two
residual currents are parallel to u with zero divergence; their
initial Gauss constraints propagate. Then `dK=0` and Cartan's
identity transports `dR+K` from zero. Keep label compatibility,
the same mechanical null correction and the six parameter rates.
The undifferentiated K in the R equation and j in the D equation
are lower order. This system uses four R and six K entries in
addition to the 18 material variables before constraints.

In the fixed rest tetrad append δw to the temporal amplitudes x
and δr to the spatial amplitudes y of AT54. Append the map
`δw↦l δw` to `T_l`; it follows from `r_t=grad w+E`.
The new momentum row is precisely `div j=0`, with positive
temporal derivative `∂²_w ℒ_f` near rest. The two rows descended
from the same R field thus have the required adjoint signs.
Use the full Hessian, including N. The stationary parameter
shift and symmetric matrices of [AT54 §3](AMT-DIRECTION-LOCAL.md#3-absorb-stationary-gradients-and-bound-the-cone)
apply verbatim with these enlarged blocks. At zero field the
extra time and spatial forms are N times identity, so positive
forms persist locally. For a speed bound q the completed-square
test uses `q time ± spatial`, with remainder q times the action
Hessian on `y=±T_l x/q`. This includes longitudinal electric
variations; testing all of them is sufficient without Gauss
elimination. A negative test for necessity must survive elimination.

### 3. Strict coefficients pass locally

Write `ρ²=|d|²+p²+|b|²+|r|²`. For the pure field Hessian at
fixed material state first hold g fixed. Eliminating g adds a
positive semidefinite square because `ℒ_gg<0`. On the graphs
above the fixed-g contribution is at least

    N(1/g−g/q²)(|δE|²+δw²).

Indeed `|δb|≤|δE|/q`, `|δr|=|δw|/q`. For `a>a₀`,
`q−g≥(a−a₀)ρ²`. The mechanical gap on the same graphs
is bounded below by a positive constant times `|v|²` near rest
since `c_L<1`. The field changes this material block by `O(ρ⁴)`
and contributes mixed entries `O(ρ³)` by axis independence of
the quadratic term. Completing the material square costs only
`O(ρ⁶)` on the field block. Thus both signs pass uniformly in
l for small enough state, including ρ zero by direct evaluation.
The radius can depend on a and N. The symmetric energy argument
gives local evolution and support inside this q cone on compact
regular ranges, with the tetrad and cone boosted together.
Even at `a=a₀` the same argument with target speed one gives
baseline η support.

### 4. Exact countertest at equality

Let `a=a₀`, `d=D l` nonzero and small, `b=r=p=0` at a material
rest event. Then `q=g`, `E=gD l`. Take a transverse unit
electric variation e and `δb=±l×e/q`, with δw and δr zero.
The fixed-g quadratic value is zero, and the g-elimination
square vanishes since `E·e=0`. Couple this to material velocity
`v=e` with the compatible rank-one displacement gradient.
The mixed bilinear value from §1 is

    N(1/g−g) δb·(e×E) = ∓ N(1/g−g) D ≠ 0.

No g correction enters since the first axis derivative is zero
for every g at this background. Hence the two-dimensional
restriction is indefinite. The longitudinal electric variation
has zero mixed entry with both probes (no magnetic increment,
and the electric cross derivative with e vanishes). Thus minimizing
over that direction for Gauss preserves the negative value.
At large positive speed the reduced wave pencil is positive
by kinetic positivity. Continuity gives a constrained speed
above q; the scalar gradient, magnetic curl and label constraints
are those of §2. These states are compatible initial data:
take material rest and a smooth compact solenoidal d constant
on a ball by curling a cut-off linear potential, R zero and
b zero. Gauss holds, and the electric entry determines the
initial spatial R rate. No cold-start access by mechanical
forcing is claimed.

The strict alternative introduces an undetermined response
strength and retains [AT64's source conflicts](AMT-ROTATION-MASS.md#3-spectrum-and-a-missing-mode-control).
With R,K initially zero they remain zero under arbitrary smooth
material motion by homogeneity and uniqueness. The improvement
is a reciprocal signal test only. Analytic deduction after `a31c1f6`.
