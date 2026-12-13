# Is separated emission generic for potential drives, and is it the PP wedge?

## Freeze AT58

Test [AT57](AMT-DIRECTION-EMISSION.md) as one nonzero fourth
variation in a space of smooth compact potential forces, without
requiring a return, special axes, prescribed motion or initial
skew. Require explicit topology and a quantitative one-parameter
randomization test. Check the [velocity sum](AMT-ENTROPY-VELOCITY.md)
at the actual separated shell for both orientations, without
assuming potential motion beyond first order. Separate coefficient
genericity from uniform nonlinear probability or particle discovery.

## Result · generic leading radiation, generic failure of the direct velocity sum

For this proposed directional law, the force profiles giving a
separated wave and a violation of the direct velocity interpretation
include an open dense set. The same drives pass the field test
**and fail the identification test**. Neither conclusion requires
the later velocity to remain a gradient.

### 1. Common observation independent of the trial force

Fix a ball and a finite time interval containing the compact
[AT57 witness](AMT-DIRECTION-EMISSION.md) strictly inside them.
Let X be the real space of smooth scalar profiles supported in
that fixed closed spacetime cylinder with the usual seminorms
of uniform derivatives of each finite order. A profile P means
spatial force `ε grad P` and power determined by the material
velocity. No return condition is imposed. Every profile has
zero integrated force and torque at each time. Initial conditions
are the same cold state, with no incoming wave.

Let R,T bound the source radius and end time. Choose a bounded
open observation region O containing the full closed shells
`t−T−R≤|x|≤t+R` of the witness over some closed time interval
of positive length after the strict separation in AT57. Require
its closure contained in `|x|>R+c_L t`, with a positive margin.
If both masses are tested, use the larger mechanical speed.
Time remains finite. Measure vector fields in spacetime L²(O).

### 2. Why the material cannot follow the leading shell

For the actual smooth solution, denote the amplitude coefficients
by subscripts. At first order mechanics is [the AT36 rest tangent](AMT-ENTROPY-CURRENT.md#4-front-and-release-controls)
and all field entries vanish. At each higher order the unknown
coefficient obeys the same constant reference linearization, with
sources formed by local products and derivatives of earlier ones.
The shape commutator first costs two orders, `h²` another two,
so the field starts no earlier than four. At order four there is
no linear field term in the material equation: the cold action
has zero mixed material-field Hessian, stress begins at least
quadratically in the deviations after the pure material part is
removed, and the relaxation source has no linear field response.

Therefore all material coefficients through order four vanish
outside `|x|≤R+c_L t`. This follows inductively by the mechanical
energy estimate with local sources, including transported reference
and natural metrics by time integration. It applies even to
mechanically generated transverse modes. On O the actual velocity
and its first derivatives are `O_P(|ε|⁵)` by the finite-time
Sobolev remainder. Moreover

    (E_lab,b_lab)=ε⁴(e₄,b₄)+O_P(|ε|⁵),
    b₄,t=curl e₄,       b₄,tt=Δb₄

there, since the leading polarization is supported in the mechanical
region. The coefficient maps are continuous homogeneous polynomials
of degree four in P: each reference solve is linear and the local
Taylor sources multilinear with the summed degree. The estimates
for derivatives follow by taking sufficiently high fixed Sobolev
orders and using the evolution for time derivatives. Constants
are bounded on a compact segment of profiles, not specified for
the entire unbounded space X.

### 3. A detector that tests both interpretations

For a fixed nonzero real conversion factor c define

    L_c(P)=curl e₄+c b₄     on O.

The signs ±1 include reversing the identification of the magnetic
slot relative to the matrix induction convention in common units.
Rescaling both slots by a fixed nonzero factor is immaterial.
At the witness `P_*` this observable is nonzero for **each** c.
Otherwise `b₄,t=−c b₄` on the full time interval everywhere,
since the wave is supported on the included shells. Differentiation
and the free wave equation would give `Δb₄=c² b₄` globally,
impossible for nonzero finite energy. If b₄ vanished identically
on the interval then curl and divergence of e₄ would both vanish
there, contradicting the positive emitted energy.

For the flat [PP sum](AMT-ENTROPY-VELOCITY.md#1-an-observable-constraint-without-potentials)
the actual residual in this normalization is
`curl E_lab+c b_lab−α curl v` for unit electric normalization.
It is `ε⁴ L_c(P)+O_P(|ε|⁵)` on O. The order-four coefficient is
unchanged by projecting the gauge components onto the material
tetrad because that frame differs from bath rest only at order
five there, including first derivatives. The flat derivative in
the velocity ledger is part of the tested reading. No assumption
about the exact part of the rotational potential enters. A joint
boost transports the whole observation region and its derivatives.

### 4. Genericity and a probabilistic bound

Fix c and let `m_c=‖L_c(P_*)‖>0`. Project onto the unit witness
response in L²(O). On any affine line `P=P₀+sP_*`, the result
is a real polynomial p(s) of degree four with leading coefficient
m_c. There are at most four real zeros, independently of P₀.
The nonvanishing set of L_c is open by continuity and dense by
taking s arbitrarily small. Intersect these sets for both signs.
The result remains open dense. Nonzero L_c also implies nonzero
field on O, so the same set gives emission. It is a spacetime
signal, not necessarily a field at a specified single point.

For s uniform on `[−a,a]`, `a>0`, factor p over the complex
numbers. If `‖L_c(P)‖≤δ`, at least one root lies within
`(δ/m_c)^(1/4)` of s. Project the four disks onto the real
axis to obtain

    Prob(‖L_c(P)‖≤δ) ≤ (4/a)(δ/m_c)^(1/4).

The bound may be vacuous for large δ. Sum over signs for failure
of either test. For the true residual with threshold `|ε|⁴δ`,
replace δ on the right by `δ+C|ε|` for a remainder bound on
that fixed segment. For any fixed profile in the open dense set,
the exact solution therefore fails the direct velocity sum and
has a separated nonzero field for all sufficiently small nonzero
ε. The required smallness can depend on the profile.

This is analytic randomization along one specified direction
in function space. It does not put a uniform measure on all
disturbances or constitute an E3 trial. The quartic argument
also works in any finite span containing that direction with an
absolutely continuous coefficient law for the exact-zero event.
No probability for generic matter formation follows. The result
rejects interpreting the independently propagating field as the
specified PP velocity sum; a model where it is internal to the
material still owes a reciprocal physical reading.
Analytic deduction after `afba31e`.
