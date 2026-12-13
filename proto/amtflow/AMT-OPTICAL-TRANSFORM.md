# Does shifting the canonical scale repair the optical law?

## Freeze · AT22 transform

**OURS · analytic only.** In the [AT19 separated family](AMT-OPTICAL-WORK.md#3-give-up-the-work-coefficient-instead)
pull back the entire Hamiltonian under `Q=q+|d|²/α³`, fixing d and
π. Derive the companion curl shift and verify its sign by Hamilton's
equations. Check the [center coefficient](AMT-OPTICAL-CENTER.md),
reciprocal energy balance, constrained speeds and compact support
on the smooth domain. Compare q versus Q as the measured optical
scale, and both possible induction pairs. Test a homogeneous slip
and the [traveling control](AMT-OPTICAL-TRAVEL.md) against the
instantaneous ledger. Distinguish exact equivalence from keeping
only a shifted gradient square. No physical admission or runs.

## Result · the cancellation works, but the cone follows Q

The transformed law passes the center test. It propagates at Q,
which **exceeds q by the entire d load**. Thus it can retain
baseline causality on a restricted domain, but cannot retain the
[AT17 optical identification](AMT-OPTICAL-HESSIAN.md#1-precise-optical-hypothesis)
with q on nonzero d. The instantaneous velocity ledger also fails
independently of that optical comparison.

### 1. Canonical map and work

Use the inertial bath of AT19, `c=1`, α positive and constant,
smooth localized perturbations or periodic data. Write C for curl
(formally self-adjoint), and use `q_t=δH/δπ`, `π_t=−δH/δq`,
`d_t=−C δH/δb`, `b_t=C δH/δd`. Set

    F=|d|²/α³,     g=∂d F=2d/α³,
    Q=q+F,         P=π,        D=d,        B=b+C(πg).

This is the unit auxiliary-time flow of `∫πF`: π and d are
constant along that flow. Consequently it preserves the bracket,
including both divergence constraints. Negate both increments for
the inverse. No inversion of curl or nonlocal projection is needed.

Take the energy density in the capital variables to be

    h = [a(Q)|D|² + m(Q)|B|² + A(Q)P² + L(Q)|grad Q|²]/2 + V(Q),
    m=Q²/a,    L=Q²/A,    E=aD,    M=mB,
    R=∂Q h − div(L grad Q).

Here a,A are smooth positive, `a(1)=1`, `V′(1)=0`. For the
pullback `H=∫h`, variational derivatives in lower-case variables give

    π_t=−R,                d_t=−C M,
    q_t=Aπ+g·C M,          b_t=C e,
    e=δH/δd=E+gR+(2π/α³) C M = E−∂t(πg).

Indeed the shifted B contributes `C M` paired with `δ(πg)`.
Hence `Q_t=AP`, `B_t=C E`, checking both signs. The local work
balance is exactly

    ∂t h + div(−E×M − Q_t L grad Q)=0.

The skew energy gains `Q_t(a′|D|²+m′|B|²)/2` besides flux;
the scalar loses it. This is the old reciprocal exchange. The
new derivative terms in q require no added energy reservoir.
Changing only the gradient square or retaining q in a,m,A,L,V
does not inherit this equivalence proof.

### 2. Center and propagation

Exactly,

    q_tt = Q_tt − 2(|d_t|²+d·d_tt)/α³.

At the AT22 release with `d=ε Sx` locally, `π=b=0` throughout,
`q(0)=1`, `grad q(0)=0` at the spatial origin, one has
`d=d_t=B=P=grad Q=0` there. Thus at that event

    q_tt = A(1)L(1) ΔQ
         = c_s² Δq + (2 c_s²/α³) ε² tr(SᵀS),    c_s²=1.

The second term is precisely the required positive correction.
For `q=1−F` it cancels the first exactly. Even with e as the
slip, `R=0` there on these data, so `grad e=grad d` at the
center. This is a local cancellation, not an invariant ledger.

Use `(Q,P,grad Q,D,B)` for the constrained first-order reduction.
The scalar and curl blocks have positive symmetrizing weights
`(A,L)` and `(a,m)` respectively; derivatives of coefficients
use `grad Q` as state. Nonzero speeds in every direction are
`±√(AL)=±√(am)=±Q` for positive Q. In the [bath convention](AST-CONES.md)
the propagating covectors satisfy
`(u·k)²=Q²(η⁻¹+u⊗u)(k,k)` with the bath u transformed too.
On smooth intervals bounded away from degeneracy with `Q≤1`,
the symmetric hyperbolic domain of dependence lies inside the
baseline light cone. Agreement on an open initial patch implies
agreement there after the forward map, hence in its interior
domain of dependence after the local inverse. This handles compact
original data despite the derivatives in the map. It does not
give derivative-free norm equivalence, continuation at Q zero,
or invariance of `Q≤1`; a homogeneous positive P at cold rest
immediately exits. Bounding q alone does not even bound Q by one.

For example take `a≡1`, constant nonzero d with `0<F<1`,
`π=b=0`, `q=1−F`. This is stationary with `Q=1`, `e=E=d`.
The probe speed is one instead of `1−F`. Calling Q the metric
scale restores the cone match but assigns **no** scale depression
to this slip. If Q itself obeys the original velocity ledger,
the original center obstruction applies directly to Q.

### 3. Which skew pair is physical?

With the original pair `(E,B)` the wedge is shifted; if `b=C r`
then `B=C(r+πg)`. This also shifts a candidate rotational velocity
and does not automatically preserve its norm or Clebsch condition.
With `(e,b)` induction has the old form but e is a variational
field involving derivatives, generally neither d nor `a(q)d`.
Even `div d=0` does not imply `div e=0`. Mixing E with b misses
`−C ∂t(πg)` in induction. These differences matter beyond the
leading weak-field comparison.

**Compact negative control.** Still take `a≡1`, `Q=1`, `π=b=r=0`
on the initial slice, now with small smooth compact solenoidal d
of nonzero curl. Then `R=0`, `Q_t=Q_tt=d_t=0` everywhere at
release. For either paired identification the initial slip is d
and its first derivative equals that of d. For E the second
derivative also agrees, so twice differentiating the ledger
forces `|r_t|²=0` everywhere while induction requires
`C r_t=C d≠0` somewhere. For e, [independent review](AMT-OPTICAL-TRANSFORM-REVIEW.md#compact-release-the-third-derivative-of-π-matters)
corrects the earlier equality at `707341b`: `π_t=π_tt=0` but
`π_ttt=−2|C d|²` from the magnetic source. Hence
`e_tt=d_tt+4d |C d|²/α³`. Now the ledger would require
`|r_t|²=−4|d|² |C d|²/α³`, impossible wherever both are nonzero.
Such a point exists since d cannot vanish throughout an open
set of nonzero curl. This test needs
only the spatial lift and no prescribed exact part of its rate.

**All AT19 impedances, AT20 lift.** On the traveling control
`r₁=f(x−σt) ŷ`, `d₁=−σ f′ ŷ`, `B₁=f′ ẑ`, both pairs agree
to first order. With only slip and rotation loaded and q the
ledger scale, `Q=1−ε²U+o(ε²)` now requires `α³U=f²`.
The [AT20 reaction](AMT-OPTICAL-TRAVEL.md#1-the-reaction-is-fixed-on-a-null-wave)
in the capital variables requires

    (∂tt−Δ)U + A(1)V″(1)U = A(1) f′².

The wave operator annihilates U. On any open affine segment
with nonzero slope, a constant times f² cannot equal a positive
constant. This failure is independent of the choice of potential
and of propagation sign. Neither control rules out a different
physical ledger or a genuinely new Hamiltonian. They exclude
using this canonical relabeling alone as the repair.
