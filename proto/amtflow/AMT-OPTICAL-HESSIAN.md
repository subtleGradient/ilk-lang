# Can a nonlinear skew energy produce the PP optical cone?

## Freeze AT17

Test a minimal reciprocal replacement for the free Maxwell
coefficient: smooth local O(3)-invariant parity-even Hamiltonian
of the two transverse vectors alone in a supplied inertial bath.
Allow dependence on the bath, not just Lorentz invariants.
Require both polarizations and every propagation direction to
see the same isotropic PP rest speed q through the first load
order. Test pure and crossed backgrounds, a constant-parameter
control, and the distinction between independent q and a
constitutive function of skew data. Check the printed optical
scope before interpreting. Analytic falsifier only.

## Result · the integrability of energy forbids a variable isotropic cone

For the tested canonical curl pair, a positive smooth Hamiltonian
Hessian giving the same centered isotropic rest cone to both
polarizations on an open set must be **constant there** on each
connected component. Even matching through quadratic speed order
at cold rest forces the quartic energy correction to vanish.
The result allows a preferred bath and does not use the Clebsch
ambiguity to obtain the contradiction.

### 1. Precise optical hypothesis

The [cone ledger](AST-CONES.md#source-ledger-pinned-blobs-checked-by-hash)
separates the symmetric metric speed `c q` from the weak transverse
pair's c and the distinct literal optical-metric substitution.
[PP 980–984](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L980)
calls `c q` a coordinate phase speed. [Lean's Gordon identity](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L1018)
substitutes an index; it does not compute nonlinear characteristics.
**OURS**: test whether the same local nondispersive two-vector
system can supply this isotropic speed for infinitesimal probes on
loaded backgrounds, in the metric rest tetrad. This is not derived
from a statement about the phase of a single finite packet.

Set c to one and take polar d and axial b, normalized so d is
the [Maxwell electric variable](AMT-PACKET-STRESS.md) to leading
order only. Test the canonical equations

    d_t=−curl H_b,    b_t=curl H_d,     div d=div b=0.

Here H is an energy per fixed normalization, with quadratic part
`(|d|²+|b|²)/2`. A physical electric slip identified with `H_d`
rather than d agrees at linear order. Smooth solutions conserve H
with flux `−H_d×H_b`. Symmetry of the constitutive derivatives
is essential: the two channels come from **one** energy. The
smooth positive Hessian M symmetrizes the principal system.
The background bath, directions and fields transform together
under boosts; the target dispersion in these units is
`(u·k)²=q²(η⁻¹+u⊗u)(k,k)` for unit timelike u. We test a
necessary characteristic condition, not global support or the
causality of a coupled mechanical law.

### 2. Exact pointwise test, allowing crossed backgrounds

For every unit n restrict the Hessian to perturbations transverse
in each vector, writing its four-by-four compression as

    M_n = [ A C ; Cᵀ B ],      N v=n×v,      J=[ 0 N ; −N 0 ].

Here A,B,C are two-by-two matrices in an oriented transverse
basis. The speed operator is `J M_n`. Longitudinal components
of the constitutive response drop out under N. J is symmetric
with `J²=I`, and `J M_n` is similar to a symmetric matrix by
positivity. Thus speeds `±q` with two polarizations require

    M_n J M_n = q² J.

The top left block says `A N Cᵀ−C N A=0`, so `C N A` is
antisymmetric. Every antisymmetric two-by-two matrix is a
multiple of N, and `A N A=det(A) N`. Since A is invertible
this forces `C=c_n A`. The top right block now gives

    A N B−C N C=q² N,    B=(c_n²+q²/det A) A.

Write `A_full=H_dd` in three-space, and similarly for the
other blocks. Any two planes intersect in a line; evaluating
the quadratic forms on a shared unit vector gives identical
ratios `C/A` and `B/A` since A is positive. Also C is symmetric
on every plane, hence symmetric in three-space. The ratios
are therefore common to all n. As q is independent of n,
`det A` is the same on every plane. The three products of
pairs of eigenvalues of `A_full` are equal, forcing all three
positive eigenvalues equal. Thus in full coordinates

    H_dd=a I,    H_db=h I,    H_bb=b₀ I,     q²=a b₀−h².

This includes nonparallel nonzero fields. It does not assume
that the tangent at a loaded state inherits the rotation symmetry
of an unloaded bath. The argument actually works without parity.

### 3. Why the seemingly free scalar coefficients cannot vary

For any spatial index j choose `i≠j`. Differentiating `H_{d_i d_i}`
in either `d_j` or `b_j` equals a derivative of a cross-index
entry, identically zero on the open set. The same holds for
`H_{d_i b_i}` and `H_{b_i b_i}`. Commutation of third derivatives
therefore makes a,h,b₀ constant. In the component containing
cold rest this gives `a=b₀=1`, `h=0`, speed one. A parity-even
isotropic H cannot have a constant pseudoscalar mixing term.

This step requires an open set of backgrounds. On a lower-dimensional
set it is not legitimate to differentiate an equality in a direction
leaving that set. Nor does it forbid coefficients depending on an
independent scale held fixed in this two-vector Hessian.

### 4. First nonzero order without assuming exact cone equality

For an O(3)-invariant smooth energy of these two vectors, the
quartic correction has form

    H₄=A₄|d|⁴+B₄|b|⁴+C₄|d|²|b|²+F₄(d·b)².

No cubic invariant exists. On a background scaled by ε the Hessian
is `I+ε² H₄″+o(ε²)` evaluated with unscaled arguments in H₄.
If the four speeds match `±(1+ε²σ)+o(ε²)`, the positive
similarity above is uniformly conditioned and gives

    H₄″_n J+J H₄″_n=2σ J.

Equivalently, the speed correction for each unit polar vector
v perpendicular to n on the positive branch is half the quadratic
form of `H₄″` on `(v,−Nv)`. Equal first shifts force the entire
restricted symmetric perturbation to be scalar on that branch.

For unit pure d along x the three choices
`(n,v)=(x,y),(z,x),(z,y)` give respectively

    2A₄+C₄,    6A₄+C₄,    2A₄+C₄+F₄.

Hence `A₄=F₄=0`. Interchanging the roles on a pure magnetic
background forces `B₄=0`. Finally take `d=x̂,b=ŷ,n=±ẑ,v=x̂`.
The remaining mixed term contributes `2C₄∓4C₄` because its
mixed Hessian is `4C₄ d bᵀ`. Equal forward and backward speeds
in magnitude require `C₄=0`. These probes even have `d·b=0`;
they require the indicated **probe polarizations**, not merely
the background restriction. Thus a nonzero quadratic slowing
cannot be obtained by tuning the four coefficients. The PP
instantaneous slip load alone already asks for such a slowing
on a pure slip start, `1−q=ε²|d|²/α³` with other loads zero.

### 5. Surviving possibilities

For a **fixed external** `0<q₀≤1`, `H=q₀(|d|²+|b|²)/2`
passes the cone algebra with positive energy and flux bounded
by `q₀ H`. A variable prescribed q in that formula contributes
explicit work `q_t(|d|²+|b|²)/2`; one must locate its opposite
in the scale equation. Substituting q as a function of d,b
before variation adds Hessian terms and returns to this test.
Simply evaluating q after variation would omit the reaction.

The result does not exclude a dynamically evolving frame, a
coupled scale degree of freedom, different Poisson structure,
restricted backgrounds or polarizations, or anisotropic probe
cones. It does exclude a regular algebraic skew energy alone
as the source of the specified common isotropic cone. No
extra fundamental field follows from that exclusion. Analytic
deduction after `016e511`.
