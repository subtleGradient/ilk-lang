# Can the mechanically generated field radiate away from its source?

## Freeze AT57

Replace [AT56](AMT-DIRECTION-FORCE.md)'s short observation window
by a fixed compact force with small amplitude. Try two potential
profiles whose **linear** mechanical displacement and memory return
exactly to zero. Require a nonzero transverse on-shell source,
finite emitted energy at its first nontrivial order, a separated
outgoing observation and a controlled error for the actual coupled
law. Distinguish perturbative radiation from a claim of nonlinear
scattering, free matter or the PP velocity identification.

## Result · a nonzero outgoing wave at fourth amplitude order

The directional comparison can send energy beyond the region
reached by the linear mechanical fronts, with no initial field,
torque or direct gauge forcing. The leading outgoing field is
fourth order in the force amplitude and its energy is eighth
order. It survives a return of the entire **linear** mechanical
state. At a fixed separated observation the nonlinear remainder
is smaller by at least one amplitude power. The example emits
radiation; it does not bind the energy into an object.

### 1. Exact linear control and the real drive

In the [AT54 rest bath](AMT-DIRECTION-LOCAL.md) use η light speed
one. Let u(t) be a nonzero smooth bump inside `(0,T)` and
`v(t)=t u(t)` in fixed dimensionless units. These letters are
scalar profiles here. Take smooth compact spatial potentials φ,ψ,
and a signed relative amplitude β. Define

    P=u φ+β v ψ,       X=P+τ P_t=f φ+β g ψ,
    f=u+τu′,           g=v+τv′.

Prescribe the spatial force per lab volume

    ε grad[(m+1) X_tt−ΔX−(4ατ/3) ΔP_t],

with power determined by the actual velocity. The spatial integral
and total torque vanish at each instant by integration by parts.
Both ε and β are drive parameters, not constitutive coefficients.
No mechanical motion is enforced in the nonlinear problem.

Write `Dφ=dev Hess φ`. At order ε the displacement is `grad X`,
velocity `grad X_t`, `h₁=δn=−ΔX`, and the original and elastic
shape increments are

    A₁=2D X,     B₁=2τ D P_t.

Indeed `B₁,t+B₁/τ=2D X_t`, and `div D P_t=(2/3) grad ΔP_t`;
inserting this stress in [the AT36 tangent](AMT-ENTROPY-CURRENT.md#4-front-and-release-controls)
gives precisely the force above. The entropy per label has zero
first variation. All these coefficients and the linearized material
map deviation vanish identically after T. Heat at second order is
not erased. Zero initial field and the derivative orders of the
couplings give zero field through order three.

### 2. A transverse source with a nonzero spacetime moment

By [the directional derivative](AMT-REFERENCE-DIRECTION.md#3-same-test-drive-different-signed-coefficient),
`J_dir=ε⁴ J₄+O(ε⁵)` with

    J₄=(4κτβ/5) u² (f Δφ+β g Δψ)² ax[Dφ,Dψ].

Here `ax[Dφ,Dψ]` denotes the axial vector of the commutator.
Indeed `f v′−g u′=u v′−v u′=u²`. The two shape histories do
not commute even though both end at zero to linear order. All
Lorentz factors multiplying the polarization differ from their
rest values by at least one amplitude power; no finite-speed
approximation is used in computing this exact coefficient.

Choose φ equal to `(x³+y³)/6` on a ball within `x>y`, cut off
smoothly on a larger region. Let ψ be a nonnegative nonzero
smooth bump supported strictly inside the first ball. Throughout
the support of its derivatives, `Δφ=x+y` and the axial z entry
of the commutator is `(x−y)∂xy ψ`. Thus

    ∫ (Δφ)² ax[Dφ,Dψ]_z d³x
      =∫ ψ ∂xy[(x+y)²(x−y)] d³x
      =2∫(x−y)ψ d³x > 0.

The derivative at β zero of the spacetime integral of `J₄,z`
is therefore nonzero for κ nonzero, since `∫ u² f² dt>0`
(e.g. near a nonzero extremum). Fix any sufficiently small
nonzero β. The vector `M=∫ J₄ dt d³x` is nonzero. This test
does not infer radiation merely from a local curl.

### 3. On-shell and separated energy tests

In the inertial lab, to fourth order the two divergence-free
coefficients obey

    d₄,t=−curl(b₄+J₄),       b₄,t=curl d₄.

The constitutive correction `L−I` is second order and boost of
the linear polarization into electric displacement starts at
fifth order. Hence `b₄,tt−Δb₄=−curl curl J₄`. In spatial Fourier
variables k, put `ω=|k|`, `Π_k=I−k⊗k/ω²` for k nonzero.
For `t≥T`, zero initial data give

    exp(−iωt)(∂t+iω) b̂₄(t,k)
        =−ω² Π_k ∫₀ᵀ exp(−iωs) Ĵ₄(s,k) ds.

Take the transform with kernel `exp(−ik·x)` and no prefactor.
As k approaches zero along any direction perpendicular to M,
the projected integral tends to M. Continuity gives an open
cone of nonzero modes at positive frequencies, without assigning
a projector at k zero. The conserved post-drive coefficient
energy `ℰ₄=∫(|d₄|²+|b₄|²)/2` is strictly positive and finite
by this test and smooth compact forcing.

Let the force and polarization supports be contained in a fixed
ball of radius R. At `t>T+R` the free coefficient pair is
supported on

    t−T−R ≤ |x| ≤ t+R

by the three-dimensional spherical wave formula with retarded
compact sources. For d₄ use the wave equation with source
`−curl ∂t J₄`. Moreover the integral of the outward energy
flux `−d₄×b₄` over a sphere of radius greater than `T+R`
and all post-drive times equals ℰ₄ by conservation and this
support. Fix a finite observation time t_* so large that

    t_*−T−R > R+c_L t_*,     c_L²=(1+4α/3)/(m+1)<1.

This separates the wave even from the full linear mechanical
domain of influence. No separation from every higher-order
mechanical disturbance is assumed.

### 4. What holds for the coupled solution

First fix the profiles, β and t_*, then take ε small. The smooth
symmetric extension in AT54 gives existence on this fixed interval:
at zero forcing rest is exact, and an `H^k` energy estimate about
it bounds the deviation by `C(t_*) |ε|` on a bootstrap compact
state range, for `k≥4` and likewise at higher fixed orders.
Construct the polynomial through fourth order by solving the
successive constant rest linearizations with the earlier smooth
coefficients as sources. Substitution leaves residual `O(|ε|⁵)`
in spatial Sobolev norm on this interval. The symmetric difference
estimate, using one more derivative of the polynomial for the
coefficient differences, gives the same order for the error.
Thus the true lab field differs in L² from `ε⁴(d₄,b₄)` by
at most `C(t_*) |ε|⁵`. This implies a nonzero signal for small
ε on the separated shell without a uniform-in-time series.

At t_* all first-order material coefficients vanish, so
`h,B−I,A−I=O(ε²)` and `J_dir=O(ε⁸)`. Rest versus bath field
mixing is then relative order ε². The integrated rest field
contribution W on the lab shell (using lab spatial measure)
is `ε⁸ ℰ₄+O(|ε|⁹)`. The mechanical energy change and heat
are not included in that observable. The total current accounts
for both and for the drive work; no energy was assigned to a
source by hand. Reversing β reverses the leading small-β moment,
while reversing the whole force leaves the fourth-order coefficient
unchanged. With κ zero the homogeneous sector stays zero.

This is a fixed-time result in the specified η theory. Transform
the shell and all observables with the experiment under boosts.
It proves neither asymptotic nonlinear escape nor the identification
of the emitted two-form with [PP velocities](AMT-ENTROPY-VELOCITY.md).
Analytic deduction after `e9fafcb`.
