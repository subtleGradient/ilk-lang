# Do initially undepleted light pulses leave a separate sound pulse?

## Freeze AT177

Use the full [AT175](AMT-NULL-CLOCK.md) law, uniform
clock and disjoint counterpropagating planar null packets.
Test whether the first clock forcing emits or merely
follows overlap. Require signed on-shell amplitude, a
negative control, an observable-specific remainder order,
actual separation of the light and sound signals, and
finite detector realization. Check how smaller corrections
to the electromagnetic history enter. Analytic only.

## Result · asymmetric light collisions emit sound at sixth order

Two initially disjoint, individually undepleted pulses
can leave a nonzero clock signal in a region with **exactly
zero skew**. On a fixed post-collision window the clock
rate is order ε⁶ for incident field amplitude ε. This
is a prepared planar control for [AT175](AMT-NULL-CLOCK.md),
not spontaneous skew generation or a localized survivor.

### 1. Separation in the nonlinear system

Use bath time t here, `φ=t+ψ`, `a=ψ_t`, `g=ψ_x`,
and one linear polarization

    E_y=F+G,    b_z=−F+G.

All other field entries vanish. This planar reduction
is invariant: the clock axis stays in the time–x plane,
the pseudoscalar is zero and a longitudinal boost keeps
the polarization. The effort components are therefore
in the same slots and the two Gauss constraints automatic.
At a sufficiently early negative time launch

    F=ε f(x−t),     G=ε h(x+t),     a=g=0

for fixed real smooth compact f,h with disjoint incoming
supports at launch. The launch expressions denote the
free comparison thereafter. Fix a finite observation
interval large enough to contain the entire free crossing
and separated detectors below, before choosing ε.
For sufficiently small ε the smooth hyperbolic solution
exists on this interval and is uniformly small by the
local energy estimates about constant rest, iterated on
the fixed interval. The constitutive chart is regular
through zero.

In variables `(F,G,a,g)` the first-order evolution is
smooth and quasilinear. The row for F at `F=0` contains
only `F_x`: with F absent, arbitrary G moving to the left
and arbitrary independent scalar data give exact solutions
because R and its first field derivative vanish there.
Hence all other row coefficients vanish at `F=0`, since
the other spatial derivatives are freely specifiable.
Factoring them by F gives

    F_t+λ_F F_x=F B_F,

where B_F is bounded on a smooth history. The same holds
for G. At rest `λ_F=1`, `λ_G=−1`. Along these scalar
transport paths the corresponding zeros persist. Thus
the actual two supports stay in arbitrarily small
enlargements of the respective free strips as ε tends
to zero on the fixed interval. Once separated they are
exact null waves: the superposition of their disjoint
free continuations and the independent scalar continuation
solves the equations until loss of smoothness, by uniqueness.
This argument does not replace the interacting solution
by its incident profiles during contact.

### 2. First nonzero clock rate

Write `f₊=f(x−t)`, `h₋=h(x+t)`, `c=1/√3`. The
frozen-axis efforts have first nonlinear corrections of
degree three. The clock correction to its free current
contains `C=R/(1−W)²` multiplying the derivative of W
with respect to the clock gradient, of field degree two.
At uniform clock this current correction has zero temporal
entry and spatial entry `−2C (E×b)_x` by AT175. Thus

    F=ε f₊+O(ε³),             G=ε h₋+O(ε³),
    (a,g)=ε⁶ (ψ₆,t,ψ₆,x)+O(ε⁸),
    (∂tt−c²∂xx)ψ₆=(8/3) ∂x K,
    K=f₊² h₋² (h₋²−f₊²).

The coefficient has zero incoming data. Indeed the
leading R is `4 f₊² h₋²`, and the leading x component
of `E×b` is `h₋²−f₊²`. Changing either field by its
cubic correction first affects this product at order
eight, as does the denominator correction. Nonlinear
pure-clock terms begin at order twelve on this history.

For precision these are uniform C¹ errors on each
fixed detector interval, bounded by constants depending
on that interval and the chosen profiles times the
displayed powers. One justification is to differentiate
the smooth symmetrizable equations in the launch parameter
through eight orders. Each differentiated system has the
same principal matrices and products of lower parameter
derivatives with at most one extra spatial derivative;
start with smooth data and allow a Sobolev derivative
per differentiation, leaving index above `5/2` in one
dimension. Difference quotients obey the corresponding
energy estimates on the common small-data interval.
Taylor's formula then gives the bounds; field reversal
keeps the clock even. No such remainder is used at times
diverging with inverse amplitude.

### 3. A signed detector that cannot be a contact-only term

For `σ=±1` the characteristic quantity `a−σ c g`
travels to leading order on `x=y+σ c t`. After crossing
its sixth coefficient is

    L_σ(y)=(8/3) d/dy ∫ K(t,y+σ c t) dt.

The integral extends over the real line since the free
overlap is compact in spacetime. The mean vanishes,
but the first moment is

    ∫ y L_σ(y) dy
       = −(4/3) [ (∫f²)(∫h⁴) − (∫f⁴)(∫h²) ].

This follows by integrating by parts and using the
Jacobian `dt dx=½ d(x−t) d(x+t)` in absolute value.
For `h=λ f`, nonzero f and `λ>1`, the moment is
strictly negative for **each** sound direction. For
only one incident wave the exact clock stays uniform.
Equal squared amplitudes in this proportional family
cancel the moment, not necessarily the pulse.

Choose a fixed bounded interval in y containing the
support of L_σ, and a sufficiently late fixed detector
time so its translated interval is disjoint from both
light strips and the opposite sound coefficient. The
measured first moment there is the displayed number
times ε⁶ with absolute error bounded by
`C ε⁸ ∫interval |y| dy`. Hence it has the stated sign
for all sufficiently small nonzero ε. The skew vanishes
there exactly by §1. On that interval `a=ε⁶ L_σ/2+O(ε⁸)`
because the opposite characteristic coefficient vanishes.
In particular `Y−1=ε⁶ L_σ+O(ε⁸)`: the clock compression
is observable, although the comparison's metric q is
one wherever skew is zero.

The [compact potential cutoff](AMT-NULL-OVERLAP.md#4-overlap-is-reached-not-merely-assigned)
can cover the whole finite detector past in three-space.
Initialize D,b by curls there with a smooth exterior
taper and the clock at uniform rest. The AT175 unit
outer domain isolates the result from that taper. The
plane moment is a line detector in this experiment, not
a claim of finite total energy for uncut planes. The bath,
profiles and detector world region transform together
under joint boosts. Analytic deduction after `a5dacf5`.
