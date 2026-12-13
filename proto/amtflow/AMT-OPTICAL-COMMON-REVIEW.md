# Does the AT24 mixing obstruction hold?

## Independent check · analytic freeze

Review [AT24 §§1–4](AMT-OPTICAL-COMMON.md) as read after its
`2448519` freeze, with the proposed conclusion already visible.
Use exact identities in the fixed inertial bath (`c=1`, constant
`α>0`, `q=Q−|d|²/α³>0`). No physical launch or numerical tolerances.

* Check both time assignments against the equations and the curl
  shift. Look for allowed mixed terms even at `P=grad Q=0`.
* Derive the constrained symbol and reciprocal identity independently.
  Reject the argument if a projected coupling survives all its
  assumptions, or if the vector Hessian need not be constant on the
  stated open sets. Check quadratic order without assuming exact
  equality away from rest.
* Verify the pure-field exception and seek a signed failure away from
  it. Separate a common cone from an upper bound, and pointwise
  background tests from attainable data. Leave the classification of
  orthogonal backgrounds to the parallel extension.

## Verdict on `2ddc985` · passes with a scope refinement

The open-set contradiction holds. Under the primary parities it
already follows from requiring the **two curl modes** to see the
target, even if the scalar travels more slowly. Under the alternate
parities the common scalar speed does work in the proof.

### What symmetry actually removes

Take Q even under both operations. Under time reversal write the
signs of `(P,a,d,B)` as `(−,+,s,−s)`, `a=grad Q`. Each time
derivative reverses the sign of its variable relative to its time
parity, matching the derivative of H on the other side of each
canonical equation. In [the shift](AMT-OPTICAL-TRANSFORM.md#1-canonical-map-and-work),
`curl(P d)` is axial with time sign `−s`, as required for B.
Both conventions are consistent, not uniquely inferred.

For `s=−1`, inversion followed by time reversal fixes every d,B
and negates P,a. Their first partials therefore vanish identically
on the slice and so do their derivatives along d,B. This does
**not** kill `H_Pa`: `P a·(d×B)` is allowed and would tilt the
scalar characteristic pair. For `s=+1`, at `a=0` a reflection in
a plane containing both vectors fixes polar d and negates axial B.
Composing with time reversal now fixes both and flips P. This
proves the zero P row against d,B even at collinearity. It leaves
room for `|d|² a·d`: its projected mixed derivative contains
`2(n·d)d_⊥`, nonzero at oblique incidence. Symmetry alone would
give the wrong conclusion in this convention.

### Squaring just one column

Insert a front with phase `n·x−λt`. Put `p=δP`, `δa=n r`,
`y=(δd,δB)` transverse in each entry. The undifferentiated Q
equation gives no nonzero-speed principal amplitude; spatial
derivatives through Q use a directly. The two scalar speed rows
are minus the variations of `n·H_a` and `H_P`, respectively;
the vector rows are `n×δH_B,−n×δH_d`. Thus for the compressed
Hessian entries `(t,z,w,L,R)` of [AT24 §2](AMT-OPTICAL-COMMON.md#2-why-one-unmixed-row-suffices)
the speed map K satisfies

    K e_p = (−z,−t,0)
    K² e_p = (z²+tw, 2tz, −t J_w Lᵀ).

The Hessian inner product makes K self-adjoint because both
exchange matrices are symmetric. With positive compression the
six speeds are real, nonzero and semisimple. The centered common
pair therefore forces `K²=v² I`; `t>0` and invertible `J_w`
give `z=L=0`, `tw=v²`. This is projected separation. For example
`a·d` integrates to a boundary term for solenoidal d. Nor does
separation imply no exchange: the exact smooth energy flux is
`−H_P H_a−H_d×H_B`, by the canonical equations and product rule.

### Independent vector check, including weak matching

Write `R=[A C; Cᵀ D]` on any transverse plane. Squaring the curl
map gives `R J_w R=v² J_w`. In an oriented eigenbasis
`A=diag(x,y)>0`, its upper left block forces both off-diagonal
entries of C to vanish and `y C₁₁=x C₂₂`. Thus `C=k A` and the
upper right block gives `D=l A`, `l=k²+v²/(xy)`. Evaluate on
the line common to two planes: both ratios agree across planes.
Hence `xy` is direction independent and on the three principal
planes of the full electric block its three eigenvalue products
agree. Positivity makes that block scalar; every pair of vectors
lies in a plane, so the full mixed and magnetic blocks are scalar
too.

At fixed Q each spatial row pair `(H_{d_i},H_{B_i})` then depends
locally only on `(d_i,B_i)` on the slice. Its Jacobian is identical
for all three indices. Varying one pair while holding another
fixed proves local constancy, hence constancy on a connected open
set. The resulting speed cannot equal `Q−|d|²/α³` there.

For weak matching at fixed Q, parity and rotations give cold
blocks `a₀ I,b₀ I` and zero mixed block. Matching requires
`a₀ b₀=Q²`; reciprocal constant rescaling of d,B makes both
blocks `Q I` while preserving the curl bracket. There is no
cubic invariant. Write `R=Q I+ε² T+o(ε²)` along each ray, with
T the compressed quartic Hessian in these coordinates. Uniform
conditioning near rest turns speed matching `±(Q+ε²σ)+o(ε²)`
into `T J_w+J_w T=2σ J_w`. For `T=[U V; Vᵀ W]` this says

    V is scalar,    W = U + (2σ−tr U) I

on each plane (use `−N U N=(tr U) I−U`). The scalar difference
is common by plane intersection, so every plane trace of U is
equal. The full U is scalar by principal planes. Applying the
row-pair argument to the quartic polynomial forces its Hessian
constant, hence zero by homogeneity. Thus `σ=0`, contradicting
the requested negative shift for any nonzero electric ray.
This checks [AT17 §4](AMT-OPTICAL-HESSIAN.md#4-first-nonzero-order-without-assuming-exact-cone-equality)
without assuming cold impedance one at arbitrary Q.

### Controls and boundary of the claim

In the [AT24 example](AMT-OPTICAL-COMMON.md#4-controls-and-exact-scope)
at `B=P=a=0`, every extra d derivative of `q²` carries a
vanishing B or a factor in the mixed blocks. Both pairs of
coefficients are `(1,q²)` as claimed. Instead set `d=P=a=0`
and `0<2Q|B|²/α³<1`. The vector coefficients become
`(1−2Q|B|²/α³,Q²)` with zero cross block. The scalar speed is
still Q but the curl speed is `Q√(1−2Q|B|²/α³)<q=Q`. This
failure occurs with positive compression and **passes** an upper
speed bound at that event. Conversely the shifted comparison
has speed Q, exceeding q for nonzero d even when `Q≤1`.

These are necessary characteristic tests in the supplied bath,
with covectors and bath transformed together as in the
[optical hypothesis](AMT-OPTICAL-HESSIAN.md#1-precise-optical-hypothesis).
They do not derive that hypothesis from a finite packet's phase,
identify d with a nonlinear measured slip, or establish signal
support. Pointwise divergence constraints do not impose algebraic
relations on constant d,B; a physical lift or ledger might.
Constancy by independent row variation needs open data at fixed
Q. Neither this proof nor the example decides which states and
polarizations can actually be prepared.

Analytic review after `b979a3a`. No campaign or admission.
