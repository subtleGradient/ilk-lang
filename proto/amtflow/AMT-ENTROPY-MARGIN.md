# Does the AT44 optical margin survive material feedback?

## Analytic freeze

Test [AT44's countercontrol](AMT-ENTROPY-ANISOTROPY.md) in the
[AT36 material](AMT-ENTROPY-CURRENT.md), either mass, with physical
metric η and `c=1`. In the principal part advect the unimodular
natural metric and entropy per label; `n` varies with proper density.
Use the spacetime action density

    −mn − n²[1+α(tr B−3)]/2 + (E·L⁻¹E − b·L b)/2,
    C=log B,   h=n−1,   r²=h²+tr C²,   L=(1−r²)I+h C.

E and b are the electric and magnetic projections of one closed
two-form onto material u. Vary both labels and potential. This
coupling is **OURS**, not a PP identification. Require one positive
weak-field radius independent of r near zero, both null signs,
all directions, arbitrary field orientations and both polarizations.
Test the full mixed second variation, equality at reference, frozen
hyperbolicity and support. A negative physical null margin or loss
of uniform control must be distinguished from a failed estimate.
Analytic only; no nonlinear admission or relaxation claim.

## Result · yes, uniformly for sufficiently weak fields

The optical slack is quadratic in r. The mixed response costs
quadratic order too, **with an extra small factor of field strength
squared**. At r zero the mixed block vanishes exactly, even on a
finite background. The pure material block still changes there.

### 1. Which derivatives enter

Freeze in an inertial tetrad instantaneously at rest. Write v and P
for the time and space derivatives of displacement (minus the inverse
background label gradient times the label perturbation), and e,g for
the perturbations of the two-form in this **fixed** tetrad. Thus

    δu=(0,v),   δn=−n tr P,
    δC=D log_B[P B+B Pᵀ−(2/3)(tr P)B].

These are spatial components in a rotation-free boosted basis.
The comoving field variations include `v×b, −v×E` in addition to
e,g. Put `f²=|E|²+|b|²` on the background. Split off the vacuum
term `(E²−b²)/2` **before** differentiating: it is a Lorentz scalar
independent of material motion at fixed two-form. The remainder is

    (E·U E+b·V b)/2,    V=r²I−h C,    U=(I−V)⁻¹−I.

Since `|h| ‖C‖op ≤ r²/2`, both U,V dominate `r²I/2` and are
`O(r²)` on a small closed neighbourhood. For example

    δV=2(h δn+C:δC)I−δn C−h δC,    δU=L⁻¹δV L⁻¹.

In fixed field coordinates the coefficient matrix is the congruence
of `diag(U,V)` by the boost to u. Its first material derivative is
`O(r)` (boost terms alone are `O(r²)`), its second is bounded.
Indeed the proper density, normalized pushed-forward shape, matrix
log and boost are smooth functions of the label gradients near
rest in normalized label coordinates. This estimate includes second
variations of those maps, not just products of first variations.
Consequently the mixed Hessian is bounded by `const·r f`, and
the electromagnetic correction to the material Hessian by
`const·f²`. All bounds use ordinary Euclidean component norms.

### 2. Both null signs

For unit l put `x=(v,e)`, `y=(P,g)` and
`T_l x=(v⊗l,−l×e)`. A null derivative obeys `y=σ T_l x`,
`σ=±1`, by compatibility and Faraday. Keep even longitudinal e
in the inequality. Let N be the action Hessian evaluated there
(no factor 1/2). The zero-field material part is
`v·(M−Q_l)v ≥ μ|v|²` with a fixed `μ>0` by
[AT37 §1](AMT-ENTROPY-SYMBOL.md#1-full-rest-symbol) and compactness
inside its strict domain. The field part is exactly

    (l·e)² + e·U e + (l×e)·V(l×e).

Thus for fixed finite positive bounds a,k independent of r,l,σ,

    N ≥ (μ−a f²)|v|² − 2k r f |v||e| + (l·e)² + r²|e|²/2
      ≥ (μ−(a+4k²) f²)|v|² + (l·e)² + r²|e|²/4.

Choose `f² < μ/[2(a+4k²)]` and shrink the neighbourhood as
needed below. There was no division by r. Equality for nonzero
x is possible only at r zero, v zero and e transverse; these
are genuine vacuum modes since the mixed Hessian then vanishes.
The bound also gives a uniform weak radius in d,b since `E=L d`.

### 3. Why this controls signals

For the constant principal equations write the quadratic action as

    (x·A x + 2 x·D y − y·H y)/2.

Use the [AT37 §4](AMT-ENTROPY-SYMBOL.md#4-finite-support-without-a-common-first-order-symmetrizer)
positive spatial representative for the purely mechanical P block:
the difference has zero rank-one symbol and drops out on gradients.
At zero field A has blocks M and `L⁻¹`, H has that positive
representative and L. Both stay uniformly positive by continuity.
With `T_i` denoting T on coordinate normals, variation and kinematics
give (summed i)

    ∂t(Ax+Dy)=T_iᵀ ∂i(Hy−Dᵀx),    ∂t y=T_i ∂i x.

In particular the electric equation is Ampère with the varied
displacement; both magnetic and displacement divergences propagate.
The same D occurs on both sides by action reciprocity. Eliminating
`∂t y` in the first row and multiplying the second by H gives a
symmetric system with time matrix `diag(A,H)`. Twice its energy
plus either sign of twice its normal work flux is

    x·A x+y·H y+2σ(T_l x)·(Hy−Dᵀx)
      = (y+σ T_l x)·H(y+σ T_l x) + N(x,−σ).

Hence the energy bounds the absolute flux for arbitrary data,
including the constraint subspace. Integration on shrinking balls
gives η support. The time form stays positive on every future
timelike normal; transform the whole frozen state under boosts.

For independent initial shape or entropy offsets, the six reduced
strain components equal the §1 map of P plus a time-constant
offset at principal order. Initialize P at zero and put the initial
strain in this offset. Its spatial derivatives add stationary
forcing; the spatial representative replacement applies only to P.
Equivalently differentiate in time to remove this forcing, use
the same local energy on time derivatives and recover by integration.
No spatial inversion is needed for support.

For uniform diagonalizability of the reduced constrained symbol,
in each direction restrict to `P=p⊗l`, transverse g and transverse
`Ax+Dy` in its electric slot. This invariant ten-dimensional
system has no zero eigenvalue: `T_l x=0` forces v zero and e
longitudinal, while `T_lᵀ(Hy−Dᵀx)=0` makes its pairing with
`y∈range T_l` vanish. Also `x·(Ax+Dy)=0` by Gauss. Adding
the pairings forces x,y zero. The inverse is uniformly bounded
by compactness. The strain map on p is injective (positive
`Q_l`), leaving three stationary complements. In coordinates
using electric displacement, their forcing into the ten moving
variables is removed by the bounded inverse just proved (block
triangular elimination). This yields a uniformly bounded energy
in each direction, without asserting a common reduced symmetrizer.

### 4. A control with no margin

Replace the field term by `n(E²−b²)/2`. Cold speeds still equal
one. At reference take a nonzero transverse background E and zero
b. For longitudinal v and transverse e parallel to E the null
mixed term is `−2σ(v·l) E·e`, with zero transverse optical
diagonal. Gauss is satisfied since `δn E` is transverse. The
null form is indefinite for arbitrarily weak E: the longitudinal
material and parallel optical amplitudes form a closed pair,
whose speed pencil has negative determinant at speed one and
positive leading determinant at large speed (positive kinetic
blocks). Thus a physical root exceeds one. Cold speed alone
would miss this failure.

This passes a local frozen test for the specified action only.
It neither selects a relaxation law nor bounds nonlinear evolution
within the neighbourhood. The moving work current is a separate
check. Analytic deduction after `384ad2e`.
