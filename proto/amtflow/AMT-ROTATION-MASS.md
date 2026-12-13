# Can dynamical rotation slow all modes inside a velocity-loaded cone?

## Freeze AT64

Extend [AT49](AMT-ROTATION-INERTIA.md) to a local massive vector
with longitudinal constraint. Seek a minimal radial Hamiltonian
whose Hessian bounds every constrained signal by the PP speed
budget for slip and rotation. Check signs, energy, support, boost
convention, reconstruction from tensor data and rates, weak
spectrum and exact departures from the source. Test a control
where the longitudinal conjugate is omitted. This is an analytic
comparison in a supplied inertial frame, not a physical launch.

## Result · a three-polarization comparison with a strict price

A restoring rotation and a nonlinear reduction of its conjugate
rates can keep all signals inside a velocity-loaded cone without a
new fitted scale. The price includes a gap in the free spectrum,
modified induction, an extra longitudinal mode and a different
energy budget. This is **OURS**. It neither derives the printed
laws nor closes the mechanical reaction.

### 1. Assumed identification and canonical signs

Work in [AT49 units](AMT-ROTATION-INERTIA.md) in an inertial bath
with spacelike slices orthogonal to its constant four-velocity.
Write `d=αV/c` for the measured electric slot, `r=αR/c` for
rotation, `b=curl r` for the measured magnetic slot. Initially test
the two-load sector `q=1−(|d|²+|r|²)/α³`. This explicitly turns
off the other load terms for the comparison, not for unknown PP
states. In particular unrestricted d need not be the transverse
slip in [the source split](AMT-CHANNELS.md#L68); that condition
will be tested below.

Take the canonical pair `(r,d)` and allow local spatial derivatives
only through `b=curl r` and `p=div d`. In normalized energy units
let H be a density in the ten entries `X=(d,b,r,p)`. Variation
of `∫(d·r_t−H)` gives, with subscripts denoting partial derivatives,

    r_t=H_d−grad H_p,        d_t=−curl H_b−H_r,
    b_t=curl H_d,            p_t=−div H_r.

The second row follows identically from the first. The two
defining constraint errors are constant in time, and `div b=0`
on compatible data. This provides a local first-order extension
without a pressure projection. Exact work balance reads

    ∂t H + div(−H_d×H_b+H_p H_r)=0.

The algebraic oscillator terms cancel each other. The scalar is
not a new adjustable charge: it is the divergence fixed by the
data. These equations are equivalent to varying a vector with
constrained temporal potential `H_p` in this bath. No assumption
of invariance under a physical change of bath is made.

### 2. Find the response from a signal inequality

Put `Z=|X|²/2` and use the lowest polynomial degree beyond
`H=Z` in the radial class, `H=Z−a Z²`. Its gradient is `gX`
with `g=1−2aZ`; its Hessian is

    M=g I−2a X⊗X.

In the ordering above write the evolution as a constant
skew oscillator acting on `H_X` plus `Σ A_j ∂j H_X`. For a
unit normal l the spatial map is

    A_l(D,B,R,P)=(−l×B,l×D,−l P,−l·R).

It is symmetric, with three eigenvectors at each of ±1
(two transverse, one longitudinal) and four zero speeds.
For positive M, multiplying the quasilinear equations by M
gives time form M and spatial forms `−M A_l M`. Thus speeds
are bounded in magnitude by `‖M‖`. For `a≥0` this is g on
`6aZ<1`. Moreover both signs attain g: in either three-dimensional
light eigenspace one can impose the single extra condition
`X·δX=0`, leaving at least two eigenvectors on which M acts
by g. These are not spurious fast constraint modes: the nonzero
speed symbol enforces `l×δr=0, l·δd=l·δb=0`. The finite
undifferentiated parts of the curl and divergence constraints
can be supplied by subleading potential amplitudes, e.g. a
transverse r of order inverse frequency for any transverse δb
and a longitudinal d of the same order for δp.

On constant pure d backgrounds b,r,p zero this gives the
necessary inequality `1−a|d|²≤1−|d|²/α³` (the same eigenvector
test excludes negative a). Hence the least allowed coefficient
is `a=α⁻³`. With this value

    g=q−(|b|²+p²)/α³ ≤ q,       |X|²<α³/3.

This is the sharp coefficient in this radial polynomial class
for the bound, not a measured constitutive constant. Loaded
equality generally fails. Additional nonnegative load terms
are covered only if their sum is bounded by the displayed slack;
they cannot be silently ignored. The Hessian loses its radial
eigenvalue at the stated boundary. Stop the positive-domain
argument there, not at a numerically adjusted value.

On compact subsets of that open domain the smooth symmetric
hyperbolic system has local Sobolev evolution for compatible
data of integer order at least three in three space dimensions.
For a difference from a smooth background, the principal flux
across a surface moving at normal speed q of the principal
state has the required sign by the same quadratic inequality.
Lower-order differences and coefficient derivatives cost a
bounded multiple of the difference energy. Integration on
shrinking domains gives finite dependence for smooth solutions
with the corresponding boundary speed bound, in particular
baseline light support. This uses the principal energy, not a
phase-speed interpretation of the conserved H. With the bath
tetrad, slices and coefficients transformed together the cone
inclusion is covariant: both signs bound the flux on every
future η-timelike normal. This does not describe arbitrary
material acceleration or identify the optical metric uniquely.

### 3. Spectrum and a missing-mode control

At the cold tangent `H_X=X`. Differentiating the r equation
gives `r_tt=−curl curl r−r+grad div r=Δr−r`. All three
polarizations have `ω²=|k|²+1`. The gap is `1/t_p` physically.
The longitudinal gradient term is essential to this conclusion.
If p is omitted from H, the cold longitudinal mode obeys only
`r_tt=−r`, with no spatial propagation. The transverse gap
survives. If the restoring r square is omitted as well the
transverse wave again has [AT49's infrared problem](AMT-ROTATION-INERTIA-REVIEW.md).
The positive g law changes neither the cold gap nor its conflict
with the printed free curl pair. Nonlinearly the actual induction
is `b_t=curl(g d)`, not `curl d`.

Even initial `div d=div r=0` does not generally retain transverse
slip. Locally take `d=0`, `r=(y,x,0)` so b vanishes; this
solenoidal r can be compactly extended by cutting off a vector
potential `(0,0,(y²−x²)/2)` and taking its curl. Scale by a
small constant δ. Then `p_t=−div(g r)=4aδ³xy` in the patch.
Thus setting p to zero at every step would change the law.
This example is a compatibility check, not a discovery start.
Likewise a single Clebsch velocity `λ grad β` must obey
`r·b=0`; general canonical data need not. Even starting with
r zero gives `r·b=t² d·curl d+o(t²)` at the cold **linear**
evolution from smooth solenoidal d, permitting a nonzero value.
The comparison does not restore the full source constraints.

### 4. Recording and work cost

Given a smooth compatible whole tensor slice in the supplied
frame, reconstruct `p=div d` and `g=q−(|b|²+p²)/α³`. Then

    r=−[d_t+curl(g b)]/g.

The denominator is strictly positive on the proved domain.
Check the magnitude against q and the curl against b. The
remaining evolution uses only these data. No need to archive
p, g, H, r or spatial derivatives in addition to the slice and
the needed rate information. The slice alone is insufficient:
choose `r=±grad χ` with compact smooth small χ and d zero.
Both b and p vanish and q agrees everywhere, while `d_t=−g r`
differs. The example does not imply a need for three additional
independent rates at every point.

Multiplying action and energy by `2P_c/α³` matches the two
quadratic velocity costs, but also charges `|b|²+p²` at that
order and adds a negative quartic correction. H stays positive
in the open domain. Neither the exact PP deviation energy nor
the [traction normalization](AMT-OPTICAL-WORK.md) is recovered.
The symmetric diagonal is algebraic here; no independent scale
wave, bath reaction, torque balance with matter or onset from
cold zero data has been supplied. This is a causal inner-sector
control, not an admission of the theory. Analytic deduction
after `4b98b1d`.
