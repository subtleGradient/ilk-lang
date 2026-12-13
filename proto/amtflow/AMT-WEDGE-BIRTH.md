# Can a smooth magnetic-dominated pair start from zero area?

## Freeze AT112

Test the sector escape of [AT111](AMT-WEDGE-PENCIL.md)
kinematically. For a smooth single spacetime pair with cold
initial wedge, allow arbitrary forcing of the potentials,
degenerate zero sets, null fields and no derivative bound
on field-line velocity. Check regular values, spacetime
fibres, finite support and dependence on global charts.
Distinguish a finite electric-to-magnetic ratio from an
energy, speed or hyperbolicity proof. Analytic only.

## Result · a localized birth must pass through a purely electric event

Let `F=dλ∧dβ` on a smooth spacetime slab `[0,T]×ℝ³` and
write `E_i=F_0i`, `B=∇λ×∇β` in a fixed inertial frame.
Suppose `B(0)=0`, and the support of F throughout the finite
slab is spatially bounded. If F ever becomes nonzero, then
at some positive time **B is exactly zero and E is not**.
Thus `|E|≤C|B|` with *any* finite C throughout cannot hold.
Even an unbounded ratio away from B zero cannot help if
E must vanish wherever B does. A stronger version without
compact support applies when the ratio is bounded.

### 1. Track values, not a field-line velocity at vacuum

Let `P=(λ,β)` be a smooth map into a two-dimensional target.
A global real pair suffices; a fixed smooth target with
nonvanishing area form in local coordinates works too. If
F is nonzero somewhere, the spacetime differential of P
has rank two on an open interior patch, whose image contains
an open set. By Sard choose a value y there outside both
the critical values of P on the interior slab and the entire
image of the initial map. The latter has measure zero because
its rank is at most one everywhere. Noncompact domains cause
no problem for Sard by countable exhaustion. No assumption
is made about how many lower-dimensional values the initial
data already encode.

Choose one interior preimage at time `t₁`. Every preimage
of y with `0<t≤t₁` has rank two, hence nonzero F. The
preimages in `[0,t₁]` are therefore a nonempty closed set
inside a compact cylinder, disjoint from time zero. There
is a first time `t_*>0`. If the spatial differential there
had rank two, two spatial coordinates could be solved for
by the implicit function theorem while decreasing time.
Thus B is zero, yet F is nonzero by regularity. Necessarily
E is nonzero. In particular the invariant `|B|²−|E|²`
is strictly **negative** on a neighbourhood, not merely
zero at a singular crossing. The neighborhood size is not
bounded uniformly by this argument.

### 2. Remove the compact cylinder for a bounded ratio

If `|E|≤C|B|` in the chosen inertial frame throughout the
slab, the same regular preimage has B nonzero everywhere.
On its open rank patch `i_(∂t+v) F` has spatial components
`E−v×B` in the convention `F_ij=ε_ijk B_k`. Thus the
velocity actually tangent to the common fibre is

    v= B×E/|B|²,       v×B=E,

using `E·B=0`. Follow it backwards in t. The lift stays
in the fibre since contraction with F zero kills both
differentials at rank two. Its spatial speed is bounded
by C; at any finite backward endpoint it has a limit in
the fibre. At positive time this is another regular point
with B nonzero so the trajectory continues. At time zero
it contradicts the choice of y. This proof never defines
a velocity at vacuum or needs a derivative bound there.

For magnetic dominance `|E|≤|B|`, including equality,
the invariant sign ensures the same inequality in every
inertial frame even when the material accelerates. The
fixed finite C generalization uses the specified slice;
it is not a signal-speed allowance. For compact launches
the negative invariant in §1 excludes magnetic dominance
even if imposed only in the local proper frame.

### 3. Controls and limits

For a compact kinematic control put `λ=t x`, `β=t y`
inside a ball, cutting off each smoothly outside a larger
ball. Both potentials are initially zero; the spatial area
inside grows as t². In the interior the ratio grows without
bound towards initial time but there is no purely electric
event there at positive time. The theorem forces one elsewhere.
An explicit check at the cutoff uses a common radial multiplier
χ with `ρ χ(ρ)` positive and maximal at an interior radius
ρ in the equatorial plane. At `(ρ,0,0)` the spatial gradient
of λ vanishes but λ̇ and `∂y β` are nonzero for positive t.
Dropping the cutoff gives a nonlocalized example with no such
event. Neither construction is presented as a solution.

Thus on a localized birth the electric sector of the pure
area theory cannot just be declared inaccessible. It does
not follow that every electric event violates every massive
symbol: the rotation contribution in [AT110](AMT-WEDGE-ACTION.md)
can change that threshold. The theorem also does not apply
to merely spatial pairs varying by unrelated time-dependent
charts, to an independently defined electric slot, to maps
with undefined singular fibres, or to arbitrary sums of pairs.
Analytic deduction after `5b47425`.
