# Independent audit of AT219

## Freeze

Target: [AT219](AMT-NULL-DERIVATIVE-VECTOR.md), working blob
`3b6a78af7cf5b3575a42c54be90326f5e3c4f2a7`. Exact analytic
falsification of an OURS extension under [relativistic admission](../../.tasks/task-shatter-relativity.md).
No physical run or source-law admission.

* Derive the observable coefficient and second variation without an
  invariant basis. Try orientation dependence, collinear efforts and
  clock-frame tilt on arbitrary weak mixed loads.
* Recover both constraints and eliminate the nondynamical row **first**.
  Check the real shell, including purely longitudinal and transverse
  couplings, against smooth compact physical data. Require an obstruction
  to regular evolution, not just a kinetic sign change.
* Independently test finite support in a physical observable for the
  remaining oblique coupling. A fast phase alone does not count.
* Check integrability on the stated chart and the exact shift as a
  negative control. Reject any step with a counterexample; mark missing
  hypotheses unresolved. No cutoff, numerical tolerances or pole repair.

## Decision · pass within the stated affine parent

I recover the necessity of `V=h(Y)D` on the weak product neighborhood.
The two exclusions are different: a magnetic derivative obstructs even
the initial acceleration for some data; a nonscalar electric Jacobian
can conserve positive linear energy yet transmit a clock signal outside
every finite cone. Neither test establishes sufficiency of the underlying
medium. I use the [AT218 parent](AMT-NULL-DERIVATIVE-DUAL.md#1-parent-law-and-physical-variables)
with a regular six-entry Legendre map, timelike future clock, and no
additional derivative terms or restrictions on plane data.

### Coefficient and constraints

In the clock tetrad `p=s dt`, `K=d(Yp)` has a factor p. Pairing with
it samples just the electric projection V of C. This is pointwise:
the discarded tensor may vary with the tetrad but its contraction
vanishes identically. Proper rotations suffice. For independent D,H,
even the third direction `D×H` is allowed; the argument takes derivatives
of V itself, so no division by a Gram determinant at parallel or zero
efforts is required.

With `φ=st+U`, `δY=2s U_t` and `δK=2s² U_tx dx∧dt` along n.
Constant C paired with the exact K integrates away. At fixed lab effort
the entire remaining clock variation multiplies `U_tx` by a constant
linear combination of `U_t,U_x`, giving derivatives of their squares.
This includes the boost of both effort slots. Constant loads solve the
background equations: K vanishes, ordinary currents are constant and
the linear K term is a divergence.

Variation of A gives `div D=0`, `D_t=−curl H`. For localized plane
changes take `δD_n=0`, `δD_T=Q_x`, `δH=n×Q_t+n z`, `Q⊥n`.
The parent P equation reconstructs F by subtracting the P derivative
of the new coupling from the ordinary constitutive derivative. Thus
variation of z imposes zero longitudinal magnetic flux perturbation
(the spatial constraint and its conserved constant); variation of Q
gives transverse closure by integration by parts. No transverse flux
condition remains on initial data. The extra density is

    U_tx (a·Q_x + c·Q_t + d z),
    a=2s² Π_T V_Dᵀ n,    b=2s² V_Hᵀ n,
    c=b×n,               d=b·n.

### Eliminate z before testing inertia

Write `w=(U,Q)`, `y=w_t`, `e=(1,0,0)ᵀ`. Use A for the ordinary
velocity block, r for its cross column with z, λ for the z diagonal,
and L for the z row against `w_x`. The ordinary full velocity/algebraic
block and spatial stiffness `S₀` are positive by the rest signs of
the clock and `−L*`, persisting on small loads uniformly in n.
Stationarity sets

    z=−(rᵀy+L w_x+d U_tx)/λ.

Substitution adds minus the squared numerator divided by `2λ`.
Hence `S=S₀+LᵀL/λ>0`. Let

    A−rrᵀ/λ = [ α  fᵀ ] > 0,      l=c−d r_Q/λ.
               [ f  T  ]

The `U_t U_tx` cross term integrates away. With `∂x→ik` the reduced
mass and its final scalar pivot are

    [ α−k²d²/λ    fᵀ−ik lᵀ ]
    [ f+ik l      T         ],

    α−fᵀT⁻¹f − k²(d²/λ+lᵀT⁻¹l).

The constant is positive. The slope in `k²` is strictly negative for
`d≠0` even if l cancels, and for `d=0,c≠0`. Thus every nonzero b
gives a simple positive root with one null direction. The remaining
mixed terms, including `−d U_tx L w_x/λ`, contain just one time
derivative and cannot contribute at zero initial velocity.

At the positive root the null column is `N=(1,−T⁻¹(f+ik₀l))`.
Choose a nonzero even nonnegative smooth compact bump ψ narrow enough
that `cos(k₀x)>0` on its support. Set `w(0)=S⁻¹e ψ`, `y(0)=0`.
This gives compact clock and effort changes, `z=−L w_x/λ` and compact
reconstructed flux changes since `δK=0`. The acceleration forcing
`−k² e ψ̂` pairs with `N†` to give `−k₀² ψ̂(k₀)≠0`. The clock component
of acceleration is that forcing's first entry divided by the pivot:
a simple pole, neither square integrable nor the transform of a compact
distribution. A homogeneous shell addition cannot remove it off the
root. This directly tests the time derivative of the proper rate, not
a dual gauge mode. Regular causal evolution for every direction therefore
requires `V_H=0` at each load.

### Independent support check

Now `c=d=0`. Denote the reduced velocity matrix by M and the ordinary
velocity-gradient cross block by B. Integration in x gives the new
term `−U_t a·Q_xx`. Its velocity multiplier in the equation is `k²J`
with `J=eA₁ᵀ−A₁eᵀ`, `A₁=(0,a)`. In energy coordinates
`(S^{1/2}w_x,M^{1/2}y)` the generator is

    k² diag(0,−W) + ik C,        W=M^(−1/2) J M^(−1/2),

where C is real symmetric: its upper right is `S^{1/2}M^(−1/2)`,
lower right `−M^(−1/2)(B+Bᵀ)M^(−1/2)` and upper left zero.
Thus real frequencies give a unitary evolution. For `a≠0`, W rotates
the plane spanned by `M^(−1/2)e,M^(−1/2)A₁` with rate `γ>0`.
On `k=ρ exp(iπ/4)` the leading generator divided by `ρ²` is Hermitian
with simple extremes `±γ`. Its spectral projections change by `O(1/ρ)`
by the resolvent expansion on fixed separating circles. The zero cluster
contributes at most `O(exp(C₀ρt))` since the generator times that
projection is `O(ρ)`.

Launch arbitrary compact `U_t` alone with `w=0`; z and reconstructed
F are local in this rate and its spatial derivative. The observed
`δ√Y=U_t` reads out with row `eᵀM^(−1/2)` on the velocity block;
the input column is `M^{1/2}e`. The readout lies in the rotating
plane, so the sum of the two limiting fast coefficients is one.
They are conjugates, hence neither vanishes. At fixed `t>0` the entire
rate multiplier consequently grows as `exp(γρ²t+O_t(ρ))` in modulus.
Its real-axis boundedness gives a distribution kernel. A finite radius
for all these inputs would confine that kernel to the same radius by
compact approximate identities, bounding the continuation by a polynomial
times `exp(R|Im k|)`. Contradiction. Slabs are compact in x; the test
uses precisely the allowed plane class. A joint boost of the slab,
load and apparatus cannot restore cone containment.

### Integrability and control

With H independence, vanishing a for every n makes `V_Dᵀ` preserve
every line. Testing coordinate axes and sums makes it `h Id`.
For every j choose `i≠j`; mixed partials give
`∂_j h=∂_i∂_j V_i=0` in D. Connected effort fibers therefore give
`V=h(s)D+v(s)`; at zero effort rotation equivariance kills v.
On the chosen time branch write the coefficient as a function of Y.
Covariance extends this equality of contractions to every clock frame.
For `G′=h`, `hK=d(G(Y)p)` exactly: a boundary against divergence-free
P, or the [AT215 shift](AMT-NULL-DERIVATIVE.md) of the parent potential.
Both tests vanish for this control. The result does not classify
quadratic K terms in the dual density, other Hessian couplings or
disconnected load domains.
