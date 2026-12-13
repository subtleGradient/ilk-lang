# Can a reciprocal residual scale cover the rotational load causally?

## Freeze AT123

After [AT122](AMT-OPTICAL-MAGNETIC-NODE.md), use measured
`e=d`, `q=1−φ−a|d|²`, `a=α⁻³`. Test a canonical scalar φ
and curl pair with a single concave radial correction acting
on all normalized quadratic entries together. Require local
reciprocal work, constraints, recovery, and every constrained
speed at most q, not equality. For smooth transverse weak
release test `φ≥a|r|²` to first nonzero load order via the
three-dimensional retarded kernel. Derive the scalar inertia
threshold, check initial rates, give a finite-time error
regime and flag all changes of source physics. Analytic only.

## Result · a positive leading inequality with an exact speed bound

In this fixed-bath comparison the measured slip fits by
construction, and the scale response also covers the velocity
of a transverse rotational lift at quadratic order in three
dimensions. The sharp inertia bound for the stated preparations
is `κ≤1/(4a)`. Exact local signal control does not require
a perturbation expansion. The **full nonlinear** velocity
inequality is a separate test. Excess load is not automatically
an existing longitudinal velocity or a heat channel.

### 1. One change of canonical variable and one common response

Use dimensionless [AT18 coordinates](AMT-OPTICAL-SCALE.md)
with fixed inertial rest axis. **OURS:** φ is the deficit
remaining after measured slip. Let π be its conjugate and set

    e=d,       q=1−φ−a|d|²,         a=α⁻³,
    W=(|d|²+|b|²)/2,     P=π²/(2κ),      U=κ|∇φ|²/2,
    Z=W+P+U,    H=(1−φ)Z−a Z²,       g=1−φ−2aZ.

Here κ is a positive dimensionless inertia. The canonical
equations in the matrix sign convention are

    d_t=−curl(g b),         b_t=curl(g d),
    φ_t=g π/κ,              π_t=Z+κ div(g ∇φ).

The `+Z` is the reciprocal force, not an independently
postulated source. Both divergences propagate from zero.
An auxiliary gradient is advanced by differentiating φ_t;
its compatibility propagates. From measured q,d,b recover
φ algebraically and ∇φ by differentiation. From φ_t recover
π locally because `∂π(gπ/κ)=(g−2aπ²/κ)/κ>0` on the
regular range below. A missing rate is not zero. No extra
copy of the gradient, deficit or effort is needed in storage.

For a diagnostic lift take `b=curl r` initially and
`r_t=g d`. This chooses the exact-gradient part of the rate;
it is not required by the induction equation. Only the initial
choice and field history are needed for replay. The leading
test uses `div r=0` initially, not an instantaneous projection
as an evolution step.

### 2. Exact exchange and support

With `p=∇φ` the energy flux, translation momentum density and
spatial stress are

    J=−g²(d×b+π p),        M=−d×b−π p,
    T=g[(W+P−U) I−d⊗d−b⊗b+κ p⊗p]−a Z² I.

The product rule gives `H_t+div J=0`. In M_t the non-divergence
remainders of the two sectors sum to `−Z(∇g+∇φ)=∇(a Z²)`,
giving `M_t+div T=0`. Symmetry of T gives orbital angular
momentum conservation. `J=g² M` is not equality of energy
flux and momentum on the baseline; the prescribed bath is
not a closed moving material with a symmetric spacetime stress.

In normalized entries `X=(d,b,π/√κ,√κ p)` the principal
Hessian is `K=g I−2a X⊗X`. Require `1−φ>6aZ`; then
`0<K≤g I`. In a unit direction the curl and scalar
gradient-divergence blocks together have the form `J_n K`,
where `J_n` is symmetric with operator norm one: the two
cross-product maps are negative transposes of one another
before the opposite curl signs, and the scalar and longitudinal
gradient pair are exchanged. Spatial derivatives of the
undifferentiated φ in g can be replaced by p on compatible
data. The remaining φ row has zero principal speed. With
symmetrizer K on X, the symmetric similar matrix
`K^(1/2) J_n K^(1/2)` bounds all speeds, including constraint
extensions, by

    g ≤ q,       q−g=a(|b|²+π²/κ+κ|p|²).

This gives local symmetric hyperbolic evolution and the
corresponding domain of dependence on compact regular ranges.
Baseline causal admission additionally needs `q≤1`, not a
consequence of positivity of K. For example a freely chosen
negative φ with zero X violates it. Boost the supplied bath
and slices together. The result is a bound, **not** the
same isotropic speed for all modes as tested in [AT17](AMT-OPTICAL-HESSIAN.md).

### 3. A sharp three-dimensional quadratic budget

Choose fixed smooth compact solenoidal profiles R₀,D₀ and
initial data

    r=ε R₀,    b=ε curl R₀,    d=ε D₀,
    φ=a ε² |R₀|²,         π=2a κ ε² R₀·D₀.

Then `φ_t=2a r·r_t` initially **exactly**. The profiles
include pure slip with zero rotation. Write
`r=ε R+O(ε³)`, `φ=ε² Φ+O(ε⁴)`. The leading lift satisfies
the ordinary unit-speed wave equation with `R_t(0)=D₀`,
since the leading divergence remains zero. The scalar row gives

    □Φ=(|R_t|²+|curl R|²)/(2κ),        □=∂tt−Δ.

The actual difference `D=Φ−a|R|²` has zero initial data
and source

    □D=(1/(2κ)−2a)|R_t|²+|curl R|²/(2κ)+2a|∇R|².

For `κ≤1/(4a)` this is pointwise nonnegative. On all
three-space the solution is its integral over past spheres
with measure `dS ds/[4π(t−s)]`, so `D≥0`. No exception
at nodes or derivative zero sets is needed. For larger κ
take R₀ zero and D₀ constant nonzero in a ball, extending
it by the curl of a cut-off linear potential. At the center
`D_tt(0)<0`. Thus the threshold cannot be raised for this
class. It is not fitted to a wavelength or particle mass.

For any fixed finite T and these fixed profiles the errors
may be read in uniform spatial norm on `[0,T]`:

    sup |φ−a|r|²−ε² D| ≤ C(T,profiles,a,κ) ε⁴

for sufficiently small ε. To see this, take smooth profiles
in H^s with s at least ten. On a fixed regular ball about
zero the symmetric energy estimates and continuation give
an `O_T(ε)` solution on this interval by smallness and
Gronwall. Differentiating the smooth quasilinear equations
in ε up to four times costs at most one spatial derivative
per differentiation; linear symmetric estimates with bounded
lower-order products in `H^(s−j)` at derivative j give
uniform Taylor remainders by Sobolev embedding. Equivalently
use parameter differences before differentiating. The
symmetry `(d,b,r)↦−(d,b,r)` fixes φ,π, giving the stated
orders. The lift follows by time integration. This estimate
certifies a sign for small ε on compact regions with D
bounded strictly above zero from below, **not** at zeros
of D or for arbitrarily long times.

### 4. Decision

Unlike [AT22's canonical transformation](AMT-OPTICAL-TRANSFORM.md),
the joint radial correction slows the scalar as well as the
two curl sectors. The price is that induction uses `g d`,
not measured slip d, and φ is dynamical, not yet the sum
of identified remaining load channels. The [AT122 node](AMT-OPTICAL-MAGNETIC-NODE.md)
can now acquire measured deficit through the algebraic
`a|d|²` term. This does not supply a source for the first
skew field from zero, a Clebsch lift for arbitrary waves,
the printed energy and traction, or a locally reacting
mechanical axis. In particular the retarded sign argument
must not be extended to a nonlinear wave operator by analogy.
Analytic deduction after `39d0885`.
