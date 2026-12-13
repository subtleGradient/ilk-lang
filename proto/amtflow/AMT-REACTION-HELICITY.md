# Can a single visible helicity avoid the hidden work requirement?

## Freeze AT165

After [AT164](AMT-REACTION-STANDING.md) require only that
conserved work pay for later measured rotation, not all
extension modes. Test a real isotropic system with even
one visible transverse helicity. Use proper rotations and
reality, not reflection symmetry or time reversal. Determine
the minimal long-wave inverse cost and whether compact
states can witness it under differential constraints.
Analytic only.

## Result · one visible polarization suffices, and local constraints force both

The energy obstruction need not charge any invisible
bookkeeping variable. A later **measured** rotational load
already requires inverse-square long-wave cost relative
to initial slip energy. Moreover, within the finite
polynomial class below, an isolated single visible light
helicity cannot be the whole light sector.

### 1. Recover the opposite frequency without reversing the dynamics

Use the [AT164 light blocks](AMT-REACTION-STANDING.md#1-state-and-observation-assumptions)
but assume only one visible transverse primitive polarization
at positive frequency on an open range `0<k<k₀`. Require
a real, proper-rotation-equivariant linear system, constraints
and vector readout R, with arbitrary superpositions in
the allowed subspaces. Keep `r_t=e`, `b=curl r` and
`aD=|r|²+|e|²` there. A transverse projection in the
first identity also suffices on these transverse waves.

At `p=k ẑ`, rotations about z preserve each frequency
space. Project a visible state onto one of the circular
weights by averaging over that circle with its character.
For at least one choice, rescale to make its primitive
`v=ê_x+iσ ê_y`, `σ=±1`. This eliminates any longitudinal
component. Reality gives a state at `−p,−k` with primitive
`v̄`. Rotate by π about x. This gives a state at `p,−k`
with primitive **v** again. The construction works in
any rotated chart. No parity symmetry or reversal of
dissipation was used.

Subtract the two states to make the initial r zero.
Their rates add rather than cancel. After normalization
to initial electric amplitude f, the exact measured
Fourier history is

    r̂(t)=sin(kt) f̂/k,      ê(t)=cos(kt) f̂,
    b̂(t)=i p×r̂(t).

This is a selected light subspace, not a claim that the
whole system obeys free Maxwell. In particular the
[AT163 massive component](AMT-REACTION-DOUBLET.md) need
not participate. Restricting preparation so these two
states cannot be combined changes the question.

### 2. Price only what will become visible

Choose normalized `‖f‖₂=1` in a shell `κ/2<k<κ` with
the above polarization, pairing opposite momenta for
reality. Finite-energy preimages can be obtained by
restricting to a positive-measure subset with bounded
preimage norm: the minimal norm measurable inverse is
finite wherever the chosen polarization is visible.
No uniform bound as κ decreases is needed. At time
`π/(2κ)` the squared rotation norm is at least `1/(2κ²)`.
Thus any conserved work paying `c‖r‖₂²` with fixed c
positive must initially be at least `c/(2κ²)`. At release
`a∫D=1`; all finite skew jets are bounded in L² and
all load jets in L¹. More generally on any fixed window
use `|sin(kt)|≤k|t|` for the same boundedness. Scaling
f down by κ gives observations tending to zero there
while the necessary work stays bounded below.

This power is sharp on the light subspace. For the
physical transverse primitive and e obeying the wave
system the quadratic integral

    ‖r‖₂² + ∫ |ê|²/k² dp

is conserved by the oscillator equations, and adding
`‖e‖₂²+‖b‖₂²` pays both charges at every frequency.
This is a nonlocal readout from skew data. With a dual
primitive it is the local Maxwell energy mechanism of
AT163 up to normalization. It is not a proposed source
stress. Compared with [AT49](AMT-ROTATION-INERTIA.md)
the new step is deriving the costly starts from visibility
and symmetry in a larger system, rather than postulating
free pure-slip launches.

### 3. Compact realization and a helicity check

Assume the [AT164 polynomial constraints](AMT-REACTION-STANDING.md#3-compact-instead-of-band-limited)
are sufficient, and use its full stacked matrix including
`R`, `C(p)A(p)` and `H₀A(p)`. Add the row `pᵀ R A(p)`
to keep the rate transverse. At every p of the open cone
§1 gives a kernel vector with `R A(p)x≠0`. A polynomial
kernel vector P with `Y=−i R A(p)P` not identically zero
therefore exists: outside the zero sets of maximal minors,
a rational null basis spans the pointwise kernel by pivot
elimination. At least one basis vector has nonzero image;
clear denominators. The reflected-conjugate realification
of AT164 retains nonzero image for at least one choice.

Apply P to the broad compact bump of AT164, now normalizing
the **electric** norm, not the state norm. Write j for the
lowest degree of Y and `Y_j` for that homogeneous part.
With `u=Lp` the normalized initial electric Fourier profile
in rescaled variables converges in L² to
`Y_j(u) φ̂(u)/‖Y_j φ̂‖₂`. At `t=L` it follows that

    ‖r(L)‖₂²/L² → ∫ sinc²(|u|) |Y_j φ̂|² du / ‖Y_j φ̂‖₂² > 0.

Here sinc is the continuous sine quotient. Its zero spheres
have zero volume. Higher frequency moments obey the same
dilation bounds as AT164, so the fixed-window estimates
persist. Each preparation is compact and finite-energy;
the size of unmeasured initial data can grow with L.

Finally a nonzero transverse polynomial Y cannot be purely
one circular polarization on an open set. Otherwise
`i p×Y=±|p|Y` there. Squaring any nonzero component
identity would make `p₁²+p₂²+p₃²` a square of a rational
function over the complex numbers. This rank-three
quadratic is irreducible (a product of two linear forms
has rank at most two), contradicting unique factorization.
Even if the sign varies, the squared identities give
the same contradiction. On a generic open set Y thus
has both circular components. Each comes from a
superposition of the two light signs; projection about
p isolates it and the reality-rotation argument supplies
both signs for each. A helicity-selecting nonlocal
constraint would not satisfy the polynomial hypothesis.

All estimates concern exact cold coefficients, with the
inertial preparation and detector transformed together.
The later-work bound requires continuation of the linear
history over the specified duration, not a uniform
nonlinear amplitude range. Analytic deduction after `55066b6`.
