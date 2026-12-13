# Can mixed scale and skew response restore the physical cone after a shift?

## Freeze AT24

Test a general smooth local Hamiltonian of `(Q,P,grad Q,d,B)`
in canonical scale and curl variables on the fixed bath. Allow
all mixed terms consistent with isotropy, parity and time reversal.
On homogeneous states with `P=grad Q=0`, require a positive Hessian
on propagating amplitudes and a centered common isotropic cone for
all three polarizations. Test whether mixing can invalidate the
[two-vector rigidity](AMT-OPTICAL-HESSIAN.md) and realize
`q=Q−|d|²/α³` as the wave speed after [the canonical shift](AMT-OPTICAL-TRANSFORM.md).
Separate an open-set test from constrained physical backgrounds.
Analytic only.

## Result · reciprocal mixing must vanish at the tested backgrounds

For this class the common cone itself forces the principal scalar
and transverse blocks to separate at `P=grad Q=0`. One cannot keep
the shift that repairs the center and make all three modes see
`Q−|d|²/α³` by changing the local energy coefficients. This uses
a probe requirement stronger than just imposing an upper speed.

### 1. Hamiltonian and discrete symmetries

In [the optical bath convention](AMT-OPTICAL-HESSIAN.md#1-precise-optical-hypothesis)
write `a=grad Q`, with positive Q, scalar conjugate P, polar d,
axial B. Use the canonical equations

    Q_t=H_P,   P_t=div H_a−H_Q,    a_t=grad H_P,
    d_t=−curl H_B,                 B_t=curl H_d.

The constraints are `div d=div B=0`, `a=grad Q`. Test a smooth
energy H depending on these arguments but no other derivatives.
Parity acts by `(P,a,d,B)→(P,−a,−d,B)` under spatial inversion.
Use time reversal `(P,a,d,B)→(−P,a,−d,B)` as for a velocity-like
slip and its induction partner. This is **OURS**, not a claim that
PP independently specifies every time parity. It is consistent
with the curl pair and the [canonical change](AMT-OPTICAL-TRANSFORM.md#1-canonical-map-and-work).
The combined transformation flips P and a together while fixing
d,B. Thus at `P=a=0`,

    H_Pd=H_PB=H_ad=H_aB=0.

In fact for these parities the entire decoupling follows already
from symmetry. A useful stronger version below needs only
`H_Pd=H_PB=0`, not the second pair. If the alternative time
parities assign d even and B odd, rotational invariance and
parity still imply `H_P(Q,0,0,d,B)=0`: any scalar invariant
of the two vectors depends on their squared lengths and the
square of their dot product. Then the stronger argument applies.

### 2. Why one unmixed row suffices

Freeze the principal symbol at a homogeneous event; the background
need not be stationary. Terms differentiated through Q are lower
order since its gradient is a state variable. For a unit direction n,
the constrained amplitudes are `(δP,n·δa,δd_⊥,δB_⊥)`; a nonzero
characteristic has zero principal δQ in this reduction. The speed
operator is `J M` for the restricted Hessian M of H, with

    J=diag(J_s,J_w),   J_s=[ 0 −1 ; −1 0 ],
    J_w=[ 0 N ; −N 0 ],     N v=n×v   on n⊥.

As in AT17, positive M and common speeds `±v` imply
`M J M=v² J`. Assume only the mixed P row vanishes, so that

    M=[ t  z  0 ; z  w  L ; 0  Lᵀ  R ],    t>0.

Its `P,P` identity gives `−2tz=0`, and the P-to-wave row gives
`−tL=0`. Thus the entire projected mixing vanishes. The scalar
condition is `tw=v²`; the transverse condition is `R J_w R=v² J_w`.
No claim about unprojected longitudinal entries is required.
For instance a coupling proportional to `a·d` with constant
coefficient has zero transverse projection and is a spatial
divergence on the constrained space.

### 3. Applying the all-direction test

For each fixed Q restrict H to `h(d,B)=H(Q,0,0,d,B)`.
Its transverse Hessian is precisely R. [AT17 §§2–3](AMT-OPTICAL-HESSIAN.md#2-exact-pointwise-test-allowing-crossed-backgrounds)
applies on any connected open set of `(d,B)` at that Q. It
forces a constant Hessian there and hence a speed independent
of both vectors. The shifted reading requires instead

    v=q=Q−|d|²/α³.

It fails on every such open set with varying d. This conclusion
also holds through the first quadratic speed correction on a
full weak neighbourhood for the primary parities: the mixed
blocks already vanish there, and the quartic test applies to h.
The characteristic requirement is imposed in the common bath
rest frame; a joint boost changes its covectors, not the failing
equality. A principal contradiction suffices before any claim
about support or survival.

### 4. Controls and exact scope

* The canonical transformed comparison has `v=Q`, common and
  independent of d,B at fixed Q. It satisfies the algebra and
  misses the physical target. The unshifted energy with Q=q
  can match the cone but [fails the center test](AMT-OPTICAL-CENTER.md).
* A lower-dimensional exception is real. On `B=0`, take
  `h=(|d|²+q(d)² |B|²)/2` and add
  `(P²+q(d)²|a|²)/2` to the full energy, with Q fixed in the
  d derivatives and `q(d)=Q−|d|²/α³>0`. The restricted Hessian
  there has electric block I and magnetic block `q(d)² I`,
  giving exactly the target for every direction. Extending
  this check to an open set of crossed fields is impossible.
  Pure electric loaded tests alone would falsely pass this law.
* The hypothesis is that the point values at fixed Q cover an
  open set and all probe polarizations are allowed. A velocity
  ledger or maintained lift constraint could remove that freedom.
  In particular this is not a proof of reachability from cold rest.
  A slower scalar branch, changed brackets, additional spatial
  derivatives in capital variables or a moving bath require a
  new test. No universal tensor-only no-go follows.

Analytic deduction after `2448519`.
