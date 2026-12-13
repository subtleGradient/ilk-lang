# Can derivative stress restore scale without restricting free packets?

## Freeze AT6

Extend [the packet stress test](AMT-PACKET-STRESS.md) to regular
finite jets of the tensor in the fixed bath frame. Test the scalar
load coefficients using affine lifts. Then test whether long
wavelength scaling of actual lifts recovers all algebraic restrictions
despite `b=curl r` costing a derivative. Include unknown higher-order
skew under exact transverse constraints, and keep impossibility of
an algebraic term distinct from impossibility of derivative energy.
No campaigns.

## Result · affine obstruction and a stronger all-lift statement

Regular derivative terms cannot restore either algebraic load
coefficient on the affine probes. If all smooth lifts of the weak
pair are allowed, the entire linear-in-load contribution must be
invisible to double divergence, and the algebraic wave terms retain
the [Maxwell classification](AMT-PACKET-STRESS.md#classification).
The second conclusion needs more lift freedom than the first.

### Class and assumptions

Use the fixed, jointly transformed inertial bath tetrad, projected
space derivatives and rest time of [the packet test](AMT-PACKET-STRESS.md).
Keep its dimensionless units, reflection symmetry, free transverse
curl pair, fixed-scale expansion and instantaneous load. At order
two take the effective symmetric stress to be the sum of:

* a constant-coefficient finite differential operator on D;
* constant-coefficient quadratic terms in e,b and their finite
  spacetime derivatives, including terms with no derivatives;
* optionally a constant-coefficient linear operator on the second
  skew coefficient with both spatial vectors solenoidal.

This is a necessary balance test, not a justification of a
higher-time-derivative evolution. The class includes regular Taylor
coefficients of smooth finite-jet functions of U in this frame
under those constraints. It does not include inverse gradients,
history kernels, a new independent rate sector, or variation of
the bath frame. All skew **stress** contributions drop out under
double divergence regardless of their origin. The optional linear
symmetric correction also drops out: its scalar double divergence
has, in Fourier space, only the spatial wavevector available to
contract a vector. For a polar vector this is divergence times a
polynomial in frequency and squared wavenumber; an axial vector
has no such parity-even scalar. No inverse wavenumber is used.

### 1. Affine lifts are already decisive for bare load

Write the scalar double divergence of the symmetric coefficient as

    L(∂t,Δ) D + Q(e,b)=0.

The polynomial L has no terms below derivative order two. Its
degree-two part is `A ∂tt+B Δ`, the density and pressure weights
of undifferentiated D. On the local lifts `r=φ ŷ`, `e=φ_t ŷ`,
`b=φ_x ẑ` with `φ=t` and `φ=x` all skew entries of first order
are constant. Thus Q vanishes, including derivative stresses.
The load is respectively `(1+t²)/α³` and `x²/α³` with no other
channels. Every higher derivative in L annihilates it. Hence
`A=B=0`. This works even with `ṙ=e`. The first affine probe is
not a slip-perpendicular-to-rotation lift; that additional
restriction must not be silently folded into this conclusion.

### 2. Why the long-wave limit requires care

Scaling just the arguments of e,b to `(λt,λx)` preserves the
free equations. But the corresponding `r_λ=λ⁻¹r(λt,λx)` is
needed to preserve the spatial curl and `ṙ=e` where imposed.
Consequently even two derivatives of D can survive in the stress
as λ tends to zero. Dropping every derivative correction by
power counting on the skew field alone would be invalid.

For the **all-lift** version, allow every smooth local spatial
Clebsch lift satisfying the leading curl equations, without fixing
the gradient part of ṙ. In particular take

    r=g(t,y) ŷ,   e=b=0,    D=g²/α³.

Here the Clebsch coordinate is y and its multiplier is g. This
tests the [instantaneous velocity ledger](AMT-CHANNELS.md#from-fields-to-a-sample-and-back),
not the orthogonal radius substitution. The wedge and its time
derivative vanish identically. A time-dependent exact spatial
form is allowed in this comparison; a separate longitudinal or
potential evolution rule could exclude it. With
`g=g₀+ε exp(ωt+ky)` locally and `g₀≠0`, the linear coefficient
in ε forces `L(ω,k²)=0` for every real ω,k. Thus L is identically
zero by polynomiality. Equivalently a smooth freely specifiable
longitudinal potential alone gives the same test with
`L_velocity/c=g ŷ` and all skew fields and r zero.

**Stronger regular control.** The same polynomial test for L
works locally even with both [orthogonality requirements](AMT-LIFT-RATE-REVIEW.md#regular-chart-reconstruct-first-then-count-rates)
and nonzero wedge, provided the spatially constant multiplier
offset is not dynamically fixed. For `k>0` use

    β=sin(kx)/k,      l=f(t)−y cos(kt),       r=l grad β,
    b=cos(kt) cos(kx) ẑ,   e=−sin(kt) sin(kx) ŷ.

Then `curl r=b`, `ḃ=curl e`, `ė=−curl b` and both divergences
vanish. Also `e·r=0`, `grad l·grad β=0`. Restrict to a box where
the sines, cosines and l are nonzero. Vary `f=f₀+ε exp(ωt/2)`
without changing e or b. The ε² coefficient of D is
`exp(ωt) cos²(kx)/α³`; thus `L(ω,−4k²)=0` by independence of
the constant and double-frequency spatial factors. Again L must
vanish. This probe assumes only the spatial representation and
induction, **not** `ṙ=e`. It proves the load result under both
orthogonalities but does not import the unrestricted wave-stress
classification into that smaller class.

Now use the scaled lifts above. For each **fixed** λ first take
the amplitude coefficient, reducing the amplitude as necessary
for the ledger. Existence of one finite-amplitude family uniform
in wavelength is not asserted. Evaluate at a common event, say
the origin. The remaining identity Q is a polynomial in λ whose
λ² coefficient is exactly the double divergence of the algebraic
wave stress. It must vanish on every original lift. The tests in
[the algebraic proof](AMT-PACKET-STRESS.md#why-no-other-coefficients-survive)
give the two Maxwell weights. If the symmetric coefficient must
conserve itself, the same pure-load argument applied to its
single divergence removes that load contribution too. Assuming
no additional linear second-skew response in this last test,
the λ¹ wave coefficient then gives equal weights. The energy row
alone suffices if the remaining skew energy flux is solenoidal.

### 3. What is still possible

Vanishing double divergence does **not** force every D-dependent
stress to vanish. For instance

    S^{μν}=(∂^μ∂^ν−η^{μν}□)D

is identically conserved and its `00` slot is `ΔD`, with zero
integral for compact data. It supplies no net bulk force and is
not a positive load energy. More generally a separately conserved
linear D operator valid for arbitrary test D has zero integrated
density for compact spacetime D by integrating conservation from
before its support. This does not exclude quadratic energy of
derivatives of e,b or an active reaction after restricting the
lifts. The latter must identify the rule selecting the rate:
[orthogonality alone](AMT-LIFT-RATE-REVIEW.md) leaves a local
freedom even in a regular chart. Analytic deduction after `a1fae26`.
