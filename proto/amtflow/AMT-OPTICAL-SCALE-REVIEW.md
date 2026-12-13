# Independent review of AT18: dynamic scale

## Analytic freeze · 2026-12-13

Take the [AT18 question](AMT-OPTICAL-SCALE.md#freeze-at18) at `85e518d`
and the working equations in blob `23b6d82`. Fix the supplied inertial
bath, matrix signs, positive constant κ and smooth constrained data on
`0<q≤1`. Require exact identities: check variation and a signed traveling
mode, all directional eigenvalues and the boundary estimate for differences,
both translation currents and rotations. Try to break the source ledger
even on initially matched data, remove the rate pole by a canonical change,
and escape through the upper endpoint from the interior. A wrong sign,
extra physical speed or uncontrolled incoming boundary term defeats the
corresponding mathematical claim. Missing source channels independently
block [admission](../../.tasks/task-shatter-relativity.md). No runs.

## Verdict

**Pass as a reciprocal common-cone control; reject as a material law.**
The lower exit is real for this domain, but divergence of the canonical
momentum is coordinate dependent. The upper exit needs no initial data
on the boundary. Neither example establishes a phase transition.

### What the sources fix

[PP 980–984](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L980)
states a coordinate phase velocity. [Lean 1018–1027](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L1018)
substitutes a prescribed index. Neither supplies a scalar mode, inertia
κ, or a common front speed on loaded solutions. The inverse of the
symmetric rest metric `diag(−q,1/q,1/q,1/q)` does give the claimed
wave covectors; transforming the bath with them gives AT18's boosted
equation. This tests the [symmetric cone](AST-CONES.md), not a second
Gordon correction or independently measured clocks.

With [matrix orientation and work units](AMT-WAVE-CURRENT.md#scope-and-conventions),
`e=q d` retains induction but gives

    div e = a·d,    e_t + curl b = q_t d + (1−q²) curl b − q a×b.

Even constant d along a nonzero gradient violates exact transverse slip.
Changing the sign of b reverses PP's linear spatial skew traction but
leaves both proposed spatial stresses fixed. No normalization restores
that term. At uniform unloaded derivatives and zero skew, AT18 gives
zero energy and stress for every q. The [PP diagonal map](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L250)
instead gives `P_c(1−q)` and `P_c(1/q−1)` respectively. For `q<1`
that comparison is of tensor maps; PP would require a load to realize
the state. No bulk velocity, relaxation or spin exchange closes the gap.

### Signs and stress from independent variables

Locally put `b=curl A` and use the canonical density
`d·A_t+π q_t−H`, with transverse d and gauge freedom in A. Integration
by parts gives `A_t=q d` modulo a gradient, `d_t=−curl(q b)` and
`δH/δq=W+K−κ div(q a)` at fixed momenta. Thus the negative forcing
is fixed. On freezing coefficients a right mover has `b=−n×d`,
so `F=+n|d|²` for transverse d. The flux sign follows also from
`div[(q d)×(q b)]=(q b)·curl(q d)−(q d)·curl(q b)`.

Eliminate π. The scalar Lagrangian is
`L=q_t²/(2q)−κq|a|²/2`. Its driven equation is
`∂t L_{q_t}+div L_a−L_q=−W`. Multiplying by `q_t` and `−a_i`
gives energy flux `−κq q_t a=q²P` and momentum flux
`δji L−L_{a_j}a_i`, with sources `−W q_t` and `+W a_i`.
For the wave momentum, each `v=d,b` contributes to `F_t` the term

    curl(q v)×v = q[(v·∇)v−∇(|v|²/2)] + v(a·v)−a|v|².

Adding `div[q(I|v|²/2−v⊗v)]` leaves `−a|v|²/2` when `div v=0`.
This recovers both stresses and cancellation. Dropping `−W` breaks
both balances on data with nonzero W, a and π. Spatial symmetry kills
orbital torque; for `M=F+P` the boost density `t M_i−x_i H` with flux
`t T_ji−x_i q² M_j` has residual `(1−q²)M_i`. A crossed equal-amplitude
orthogonal pair with `a=π=0` witnesses it instantly, even though π
cannot stay zero. This tests only the stated deviation current.

### Symmetric reduction and compact support

Write `r=π/√κ`, `s=√κ a`, `C v=n×v`. After replacing spatial
derivatives of q by a, the right-hand normal derivative matrix on
`(d,b,r,s,q)` is

    q diag( [0,−C; C,0], [0,nᵀ; n,0], 0 ).

It is symmetric since `Cᵀ=−C`. Squaring the first block projects
each vector transversely; squaring the second keeps r and longitudinal
s. Thus each sign has multiplicity three and zero has five slots.
The reduction is conditional: `D=a−grad q` obeys `D_t=(π/κ)D`
in the expanded system, and on `D=0` the original curls propagate
both divergences. No elliptic reconstruction is needed. The auxiliary
zero slots do not imply a fourth propagating polarization.

For a difference Z, use the first solution's matrix B and put the
coefficient difference times the second solution's gradient in the
source. On a compact smooth prefix this costs at most `const·|Z|`.
The boundary contribution to the derivative of `∫|Z|²/2` on a ball
shrinking at speed v is `Zᵀ(B(n)−vI)Z/2≤0` for `v≥q` on its boundary.
Interior coefficient derivatives cost a bounded multiple of the integral.
Hence equality on the initial ball persists inside; `v=1` suffices
throughout the admitted interval. Compact differences of original data
include the reconstructed gradient and momentum where q is positive.
In particular compare to uniform rest outside a disturbance, or use
`d=curl[χ(d₀×x)/2]` with χ one inside a plateau. This does not guarantee
smooth survival of the taper. Energy flux alone would miss constant q
offsets. For prescribed smooth q the wave block alone has the same
uniqueness estimate, excluding first skew from zero data.

### Endpoint attacks

On `q>0` put `Q=2√(κq)`, `p=π√(q/κ)`. Then `p dQ=π dq` and

    H = p²/2 + q²|grad Q|²/2 + W Q²/(4κ).

For homogeneous data d and b are constant. Starting at rest with
`W>0` gives a harmonic oscillator of frequency `√(W/(2κ))`.
At the first quarter period Q reaches zero with finite nonzero p;
`q_t` tends to zero while π diverges. The conserved quantity on
infinite uniform space is a **density**. The change of variables is
singular at zero, the spatial coefficient vanishes and the tensor's
`1/q` diverges. Continuing the oscillator would not justify continuing
the original law. Conversely at `W=0`, `0<Q₀<2√κ`, `p₀>0`, the
straight line `Q=Q₀+p₀t` crosses the ceiling at `(2√κ−Q₀)/p₀`.
With `p₀=0` it stays put.

Finally [PP 155](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L155)
and [701](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701)
give the pure-slip residual `R=1−q−q²|d|²/α³` when other loads vanish.
Choose the homogeneous electric oscillator with `R(0)=0`. Although
`R_t(0)=0`, `q_tt(0)=−q₀W/κ` gives `R_tt(0)=(2−q₀)W/κ>0`.
The ledger fails before either endpoint, independently of slip sign
and for every finite positive κ. This is an algebraic channel test,
not an assertion of a global Clebsch lift.
