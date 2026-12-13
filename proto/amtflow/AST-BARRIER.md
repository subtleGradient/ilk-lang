# AST · can increasing load pay for a causal speed limit?

**Yes as a constitutive choice; no as a consequence of the printed
compliance.** A pole in the *kinetic* response can make each additional
increment of speed cost more work and slow the characteristics. A pole
in *stiffness* at fixed inertia does the opposite. If the characteristic
domain ends before the pole, infinite work at the pole is beside the point.

Two exact tests below separate these possibilities. In §4 a positive
velocity-plus-gradient load loses hyperbolicity **inside** the load ball
despite an infinite kinetic barrier at its rim. In §§5–6 two replacement
actions have causal characteristics throughout their stated domains and
exclude first contact while solutions stay regular. Neither is the pinned
coupled theory. This is a load and work test, independent of converting
coordinate readings to rod or clock readings.

## 1. What the sources fix

Use [the source pins of AMT-SCALE](AMT-SCALE.md#which-functional),
upstream `02617fb`, PP = preprint, L6 = standalone v6.1 Lean. In the
specified medium frame write

    D = (v₀²+|dh|²)/c² + (|V|²+|λ dβ|²)/(α c²),   q=1−D=α_s²,
    P_c=ρ_τ c²/2,     T₀₀=P_c D,     Π=Tᵢᵢ=P_c D/q   (no sum).

These are [PP's loads](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149)
and [energy and stress slots](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L250).
Use the actual rotation speed, not a universal multiple of the curl.
The longitudinal single-channel limit is c; the slip limit is `√α c`,
and other loads reduce both. Neither amplitude is the speed of a small
disturbance of the loaded state. [OPENING-KINEMATIC](OPENING-KINEMATIC.md)
already tests overlap and the separate induction channel.
[SC1-DOMAIN](SC1-DOMAIN.md#1-what-the-source-caps-and-what-we-capped)
tests a different boundary, **our** identification of a pressure ceiling
with a density ceiling at rest. Here the question is the outer rim `D=1`.

* [PP 220](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L220)
  proposes attenuation by growing diagonals. Yet the
  [Almansi strain](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L744)
  is `e_A=D/2→1/2`, while `Sᵢᵢ=1/q→∞`. The same sequence has bounded
  printed energy. [L6 6073](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L6073)
  proves the strain identity from the ledger.
* [PP 2307](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2307)
  restricts the continuum to `q>0`.
  [L6 3519–3558](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L3519)
  assumes subcritical load for positivity and evaluates the diagonal at
  `α_s=1/n`. Neither is an estimate along solutions. Mapping an open
  interval to an unbounded coordinate does not make its end unreachable:
  `q(t)=1−t` has diverging `1/q` at finite time. This path is a calculus
  control, not a field solution. The stress pole is real in the printed
  variables; calling the boundary a coordinate artifact is also unwarranted.
* [PP 548–572](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L548)
  discusses **incompatible defects**, with surface acceleration divided
  by `ρ_τ+P/c²`. The displayed pressure partition does not derive the
  later matching `P=Π` from the bounded dynamic load. Gravity is outside
  this suppression. [L6 1658–1680](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1658)
  rewrites the density for a supplied P and divides an assumed balance.
  These are not evolution equations for every smooth load component.

## 2. Which work diverges?

**Speed.** For a single physical speed `v=cβ≥0`, `D=β²`, suppose as
an extra one-dimensional model that force per fixed volume is
`F=M(v) dv/dt`. Then impulse and work are `∫M dv` and `∫vM dv`.
Since `dq/dv` is finite and nonzero at the rim, `M∼q^(−p)` makes both
infinite iff `p≥1`. A diverging acceleration denominator alone does
not suffice. This is a lab rate test, not an identification of PP's
four-acceleration with `dv/dt`.

Taking the strongest simple reading `P=Π` gives

    M=ρ_τ(1+1/q)/2,
    impulse = ρ_τ c (β+atanh β)/2,
    work    = P_c (D−log q)/2.

This **would** exclude finite-impulse arrival for that isolated loading
law. But `d(work−T₀₀)/dv=vΠ/c²`, strictly positive for `v>0`.
With only the printed energy and power `Fv`, the required inertia is
instead `ρ_τ`. The missing work must have another destination. Similarly
`d(Mv)/dt` is not `M dv/dt`. In several speed directions a nonconstant
`M(|v|) I` cannot even be the velocity Hessian of a kinetic action:
`∂₁ M₂₂=∂₂ M₁₂` fails on the first axis. A radial action needs distinct
radial and tangential responses. Bounded applied force also does not
bound internal gradients: `∇Π=P_c∇D/q²`.

**Strain.** For a hypothetical positive resisting stress Π conjugate to
increasing `e_A` per fixed volume, the work per diagonal is

    ∫ Π de_A = P_c(−log q−D)/2.

This is logarithmically infinite even though the strain is bounded.
Generally if the resisting stress scales as `q^(−p)` and
`|de/dq|∼q^(b−1)`, the positive work diverges iff `p≥b`. Changing strain
coordinates requires changing the conjugate force by the inverse
Jacobian. Keeping the same Π while replacing `e_A` by `1/q` is a new
work law. Moreover a positive pressure in momentum flux corresponds
to **negative** tensile Cauchy stress. If `Sᵢᵢ` actually represents
squared isotropic stretch, `J=q^(−3/2)` increases as q falls; compressive
pressure gives internal work `−Π dJ` per reference volume, of the wrong
sign for storage on this expansion. PP does not supply that deformation
map merely by printing a diagonal. A total derivative of any proposed
storage must include *all* channels, not just the one being accelerated.

**Causal pressure obstruction.** If the two printed slots themselves
are read as a one-parameter rest energy density and isotropic pressure,
then `dΠ/dT₀₀=1/q²`, hence barotropic sound speed `c/q>c` for every
positive load. A constant background shift does not change the slope.
This is a rejection of that reading, not a characteristic calculation
for a skew current. More generally any isentropic relativistic perfect
fluid with positive enthalpy `w=ε+p`, `x=log(n/n₀)` and causal stable
sound speed obeys

    dε/dx=w,     dp/dx=(c_s²/c²)w,     1 ≤ d log w/dx ≤ 2.

Thus finite initial w remains finite on every finite compression interval,
and both ε and p remain finite there. A pressure pole at finite positive
density cannot be repaired just by choosing a larger barotropic energy
pole. Infinite compression, independent internal variables or a different
principal law fall outside this proof. This is not the SC-1 vacuum test.

## 3. A point is not a volume

Use fixed flat slice volume and a **nonnegative controlled energy**
dominating `C q^(−p)` at small q, `p>0`. Near a minimum `δ`,
assume `q(x)≤δ+K|x−x₀|^k` on a ball of fixed radius R with K uniform.
For instance `k=1` follows from a Lipschitz bound, `k=2` from bounded
spatial Hessian at an interior minimum. Then, restricting R to the pole
regime, the local cost is at least

    4π C ∫₀ᴿ r² (δ+K r^k)^(−p) dr.

It diverges as `δ↓0` iff `kp≥3`, logarithmically at equality and as
`δ^(3/k−p)` above. This is the threshold for the **lower estimate**;
matching model profiles attain it. A uniform energy bound then gives
a uniform positive margin. The Lipschitz version works about any point,
including sequences of centers escaping to infinity. For contact along
a smooth sheet or line replace 3 by the normal codimension with a
uniform patch. A logarithmic density or `1/q` is integrable at an
isolated quadratic minimum; `1/q²` is not. This extends the fixed-ray
[AMT-SCALE test](AMT-SCALE.md#a-real-minimum-on-the-wrong-slice).

Without control of the spatial scale no finite power alone suffices:
take a smooth compact bump `0≤η≤1`, maximum one, and normalized speed
`√(1−δ) η(x/δ^m)` in a fixed direction. Then `q_min=δ` and even a
`q^(−p)` excess cut off at rest costs `O(δ^(3m−p))` for `3m>p`.
These are states, not trajectories. A new singular volume weight counts
only if it belongs to the actual bounded integral. Frozen pointwise
energy, conserved total energy and finite work supplied to a material
element with flux through its faces are different hypotheses.

## 4. A rim pole cannot guard an earlier cone boundary

[PP 1153–1159](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1153)
prints a contraction and then a longitudinal reduction. Keep the full
symmetric contraction as in [AMT-SCALE](AMT-SCALE.md#which-functional):

    f(D)=(q²+3/q²−4)/4,     f′=(3/q³−q)/2,     f″=(9/q⁴+1)/2.

It is an action candidate, not `T₀₀`. The skew term in that contraction
has magnetic **plus**, electric **minus** sign, opposite a standard
positive Maxwell kinetic action. A spatial `dh` is not `∂t h`.
For a time derivative plus spatial gradient, the positive sum cannot
simply enter a monotone f with the same sign: the two Hessian blocks
then have the same sign at rest. Flipping the whole action preserves
that defect.

Here is a sharper counterexample even **after repairing the rest slope**.
In normalized units `c=1`, let `v=∂t u`, `G=∇u` for one scalar and take

    L/P_c = f(v²+|G|²) − 2|G|².

On a homogeneous `G=0` background the time coefficient divided by
`2P_c` is `f′+2v² f″>0`; the restoring spatial coefficient is `2−f′`.
At rest the speed is one. At `v=1/2`, `q=3/4`, `f′>2`: the frequency
is imaginary for nonzero wave number. At the intervening zero the
first-order gradient/velocity block is nilpotent. All work to this
interior threshold is finite. Even a spatially uniform ramp on a torus
can approach it with bounded smooth forcing `∂t(2P_c v f′)`; this last
example is driven, not an unforced instability proof. Any finite constant
gradient subtraction loses to the pole. More generally a smooth added
term with bounded spatial Hessian there cannot save this positive-sum
ansatz near the pure-speed rim.

Nor does **every** cone exit correspond to a saturated speed: in
[G1-FOCUS](LAW-G1-FOCUS.md#compact-data-and-the-exact-backward-construction)
the material can remain undeformed while a free field changes its
mechanical tangent. G1's `a` is not the PP ledger q. A repair has to
control the actual first failing eigenmode, not just a nominal speed.

## 5. Constructive escape A: a genuine kinetic barrier

**OURS, fixed reference frame.** Keep the same f but put only independent
rates into its argument. Let `u` be one or several normalized displacement
fields, `v=u_t`, `G_i=∂ᵢu`, `D=|v|²`, `q=1−D`, `c=1`. Constant speed
weights can be absorbed by rescaling components and their gradients
together. Define

    L/P_c = f(D)−Σᵢ|G_i|²,     π=2P_c f′v,     ∂tπ=2P_c Δu,
    H/P_c = 2D f′−f+Σᵢ|G_i|²,     F_i=−2P_c v·G_i.

These are reciprocal variations of one action: `H_t+div F=0`.
Spatial translation momentum `−π·G_i` has flux
`2P_c G_i·G_j+δᵢⱼL`, by direct differentiation. It is **not** generally
the energy flux, so this is not a closed relativistic symmetric
stress tensor. The preferred frame and its missing reaction are real
costs. There is no independent stress `Π` to append.

The normalized time matrix `f′ I+2 f″ vvᵀ` has transverse and radial
eigenvalues `f′` and `f′+2D f″`, both at least one. The restoring matrix
is the identity for every unit wave normal. The physical squared speeds
are the reciprocals, strictly positive and ≤1 for every interior state.
Gradient compatibility adds stationary constraint modes; the positive
time block and identity gradient block symmetrize the first-order system.
For a scalar there is just the radial mode. The map `v↦π` is a smooth
bijection from the open ball to all finite momenta by strict radial
monotonicity and divergence at the rim.

There are **two** continuation estimates:

1. `|π(t,x)|≤|π(0,x)|+2P_c∫₀ᵗ|Δu|dt` (add absolute forcing impulse
   if driven). A uniform bound on this right side keeps a uniform speed
   margin, without a total-energy assumption.
2. Convexity and `f(0)=0` give `2D f′−f≥D f′≥D/q³`. Hence `H≥|F|`
   and the true energy has a **cubic** pole, not the action's quadratic
   one. Finite initial energy on full space bounds later energy by the
   local conservation law on shrinking balls of speed one. With a
   uniform spatial Lipschitz bound on q, §3 applies even at the critical
   exponent `kp=3`.

Thus regular finite-impulse evolution cannot leave the causal domain.
This is an invariant open rate ball for finite canonical states, not
global existence or control through gradient blowup. The wave speed
slows because inertia grows faster than stiffness, not because a solver
redirects a superluminal mode. The assignments of `dh`, rotation,
transverse slip, the printed energy and the PP stresses have **not**
all been retained.

## 6. Constructive escape B: symmetric stress, different load

To check the price of restoring reciprocity in spacetime, take a scalar
on Minkowski space, `X=−∂u·∂u=v²−|G|²`, `Q=1−X>0` (not PP q). Choose
an explicit witness, not a fitted law:

    L/P_c = l(X) = [X+(Q⁻²−1)/2]/2,    p=l′=(1+Q⁻³)/2,
    T^{μν}/P_c = 2p ∂^μu ∂^νu + l η^{μν}.

The equation `∂μ(p ∂^μu)=0` conserves this symmetric stress. The
principal inverse metric is `p η^{μν}−2l″∂^μu ∂^νu`.
Here `l″=3/(2Q⁴)>0` and `2(p+2Xl″)=1+(1+5X)/(1−X)⁴>0`:
the rational term has minimum `−2/(8/5)⁴` at `X=−3/5`.
Thus the metric is Lorentzian everywhere inside (continuous from zero
gradient with nonzero determinant); lab time is timelike as a covector.
Its inverse is proportional to
`η_μν+[2l″/(p+2Xl″)]∂μu ∂νu`, so every characteristic ray is
Minkowski causal, including on null backgrounds.

Convexity gives `T⁰⁰/P_c=2pv²−l≥p(v²+|G|²)≥2p|vG|`.
This again controls the flux and has at least a cubic pole near `X=1`.
Finite initial energy and a uniform spatial Lipschitz bound on Q therefore
exclude contact by §3. But `v=|G|` may be arbitrarily large at `X=0`;
this is a bound on a timelike invariant, **not** the positive-sum speed
ledger. The sign change is essential to this example. Neither escape
establishes an invariant domain for the complete AST degrees of freedom.

**Decision for Tom.** Ask what force is conjugate to the extra strain,
which positive conserved energy pays for it, and how its second variations
change both inertia and restoring stress. The printed pole answers none
of those three by itself. The constructive option is to specify that
response before the first cone failure and recheck all coupled modes.

## Exact controls

Freeze `edd89a7`, [checker](shatter/ast_barrier_check.py) `d792213`,
[receipt](shatter/ast_barrier.jsonl), tosh exit 0. Six rational load
jets, seven invariant scalar jets including large null and spacelike
gradients, eight shell exponents and three shrinking scales. Logarithms
are tested by exact derivatives. These are algebraic controls; no Lean
build, trajectory or physical calibration.

```sh
tools/ilk-remote --lane amt-barrier --no-merge tosh -- nice -n 15 \
  ilk-python -B proto/amtflow/shatter/ast_barrier_check.py
```

## Freeze · 2026-12-12

Load-space audit, independent of clock/rod conventions. Start with pinned
PP and Lean, [AMT-SCALE](AMT-SCALE.md), [SC1-DOMAIN](SC1-DOMAIN.md)
and [OPENING-KINEMATIC](OPENING-KINEMATIC.md). Before executable tests:

* Separate amplitude, work-conjugate strain and characteristic speed.
  Test printed energy, spatial stress, defect inertia and full trace
  action as distinct readings. Derive the reciprocal work, sign and
  causal tangent requirements, including a finite-compression no-go.
* Classify point versus integrated barriers for regular and concentrating
  loads in three dimensions. Test whether a barrier only at zero reserve
  could protect an earlier characteristic boundary.
* Construct a conditional causal kinetic escape using the trace pole,
  check its actual Legendre energy, stress/flux, principal symbol and
  regularity needed for forward exclusion. Test what breaks for a spatial
  load and whether a symmetric invariant scalar alternative can do it.
  No new law attributed to PP.
* Exact rational derivatives, work and impulse identities, stress signs,
  principal inequalities and concentration exponents. Include a wrong
  sign and an interior cone failure. Preserve failed checks. No campaign.
