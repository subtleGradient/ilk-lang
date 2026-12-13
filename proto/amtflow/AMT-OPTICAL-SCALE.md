# What if the tensor scale sets the cone dynamically?

## Freeze AT18

After [AT17](AMT-OPTICAL-HESSIAN.md) test an explicitly OURS
canonical Hamiltonian with q itself dynamic, one conjugate scale
rate, and the two skew vectors. Seek reciprocal work, translation
and rotation currents, exact common speed q for both skew and scale
on arbitrary smooth loaded backgrounds, and finite support.
Attempt to invalidate using the PP instantaneous ledger, traction,
boost momentum, cold creation of skew and the endpoints `0<q≤1`.
Keep arbitrary normalization explicit. No fitted parameters, new
independent species or physical runs.

## Result · reciprocal common-cone control, rejected as a full law

The same scalar factor can set both characteristic cones **and**
transfer energy without an added doublet. The simplest construction
also predicts finite-time exhaustion on a homogeneous shear load,
fails the instantaneous load rule and lacks a source of the first
skew wave. It is useful for testing the accounting, not a candidate
for physical admission.

### 1. Specify the changed physics

In the [AT17 rest tetrad](AMT-OPTICAL-HESSIAN.md) use dimensionless
`(ct,x)/ℓ`, with a fixed supplied inertial bath and η light speed
one. Normalize energy density to the Maxwell work coefficient
`P_c/α` of [AC-W2](AMT-WAVE-CURRENT.md). This is a choice of
normalization, not proof that the linear traction is present. Put

    a=grad q,    W=(|d|²+|b|²)/2,    K=π²/(2κ)+κ|a|²/2,
    H=q(W+K),     κ>0.

Here κ is an unspecified dimensionless scale inertia, not tuned.
Use d as a displacement variable; the skew entries in matrix
orientation are `e=q d`, b, with `q=α_s²`. Thus d reconstructs
from the tensor wherever `q>0`. π is conjugate to q, recoverable
from its time rate; a is a spatial derivative, not physical
history. No Clebsch lift for arbitrary waves is assumed. **OURS:**
q is dynamical rather than the instantaneous velocity ledger,
the energy is a deviation without background pressure, and
`div d=0` replaces exact `div e=0`. In fact `div e=a·d`.
There is no natural-metric memory, dissipation or matter velocity
law. These differences are explicit failures of source completeness.

Canonical variation gives

    d_t=−curl(q b),     b_t=curl(q d),     div d=div b=0,
    q_t=qπ/κ,           π_t=κ div(q a)−W−K,
    a_t=grad(qπ/κ).

The divergences and `a=grad q` propagate exactly. The forcing
`−W` in the π equation is required by the q dependence of the
wave energy. One cannot use q as a speed dial for free.

### 2. Work, force and angular momentum

Let `F=−d×b`, `P=−π a`, with momentum fluxes

    T_w=q[W I−d⊗d−b⊗b],
    T_s=q[κ a⊗a+(π²/(2κ)−κ|a|²/2) I].

The two component balances are

    ∂t(qW)+div(q²F)= W q_t,    ∂t F+div T_w=−W a,
    ∂t(qK)+div(q²P)=−W q_t,    ∂t P+div T_s= W a.

For the first row use the curl product identity and both divergence
constraints. In particular the gradient terms in `F_t` are
`b(a·b)+d(a·d)−2W a`; differentiating the coefficient of T_w
leaves `−W a`. For the second row `K_t=ππ_t/κ+κa·grad q_t`;
the `−K` in π_t cancels the derivative of the energy prefactor.
Differentiating `−πa` uses `∂i a_j=∂j a_i`. Removing the wave
force from π_t gives residuals `W q_t` and `−W a` in the total
balances, an explicit mutation check.

Thus H and `F+P` are conserved with no unspecified exchange.
The spatial stresses are symmetric, so crossing the total momentum
equation with x gives the ordinary rotation current without
intrinsic torque. This does not reproduce PP's linear skew
traction or its spin exchange. The energy flux is `q²(F+P)`,
not `F+P`. The first-index current does not conserve the naive
orbital boost current in η: the antisymmetric mixed difference
is `(1−q²)(F+P)` up to index order. For a pure null skew state
`|F|=W`, `K=0`, even the bath momentum magnitude exceeds H if
`q<1`. These are deviation-current statements. A preferred bath
can be transformed with the experiment but does not supply a
missing dynamical recoil. A closed symmetric η stress cannot be
claimed.

### 3. Cone and support

In first-order variables use the q equation to write the principal
terms of `(π/√κ,√κ a)` as q times divergence and gradient, with
both signs positive on the right. Derivatives of q in products are
the state a. Likewise the Maxwell principal block is q times
the free curl pair. These blocks are symmetric hyperbolic with
unit symmetrizer after this rescaling, with speeds `±q` and zero
constraint or rate slots. Thus the scalar and both transverse
polarizations have the [PP symmetric metric cone](AST-CONES.md)
even with nonzero gradients and crossed backgrounds. The joint
boosted covector equation is `(u·k)²=q²(η⁻¹+u⊗u)(k,k)`;
this is not an additional time-dilation factor. The material
congruence u is fixed timelike input, not an evolved flow.

For smooth solutions bounded away from zero on a finite prefix,
the difference of two first-order solutions satisfies the same
symmetric principal estimate with bounded lower-order terms
(subtract the two q coefficients against the comparison gradient).
Integration on backward cones with boundary speed at least the
local maximum q and Gronwall give finite dependence, including
the value q itself. Also `|q²(F+P)|≤qH` by the two square
inequalities. The background cone bounds signals only while
`q≤1`. No statement extends past a failed domain test.

### 4. A signed exchange and an exact failure

Take spatially uniform nonzero d, `b=a=0`, `π(0)=0`, and
`0<q(0)=q₀<1`. Then W is constant and

    ω=√(W/(2κ)),     π=−2κω tan(ωt),     q=q₀ cos²(ωt).

Direct substitution gives `π_t=−W−π²/(2κ)`. The energies are
`qW=q₀W cos²(ωt)` and `qK=q₀W sin²(ωt)`. The total is finite
and constant while the rate variable diverges and the cone
closes at `π/(2ω)` (π here denotes the circle constant).
No extension across zero is made. Reversing the initial direction
of the d vector gives identical transfer; reversing the evolving
rate at an interior time reverses the exchange. The zero-wave,
zero-rate control stays stationary at every uniform q. Even with
W zero, a uniform positive rate at `q=1` exits above one
immediately. Such a rate is not proposed as cold admissible data.

These are homogeneous tests, also reproducible inside a sufficiently
large plateau on any fixed smooth prefix by cutting off a vector
potential before taking its curl. They are not compact solutions
through exhaustion. A taper may fail an earlier test. In particular
the pure slip ledger could hold initially by taking
`1−q₀=q₀²|d|²/α³`. With other velocities kept zero, its right
side then decreases as q falls while the left side increases.
Allowing another load to grow would require its own reconstruction
and dynamics. No assignment is silently made. At constant q with
no wave and no derivatives the model gives zero pressure deviation,
whereas [PP 250–263](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L250)
assigns nonzero pressure and energy for `q<1`.

Finally at any smooth q the skew equations are homogeneous in
the skew vectors. Zero initial skew persists under pure scale
forcing by the symmetric estimate. Reciprocal work on an existing
wave and creation of the first wave are different tests. This
comparison answers the former only. Its failures block rollout;
there is no inference of spontaneous collapse, heating or formation.
Analytic deduction after `85e518d`.
