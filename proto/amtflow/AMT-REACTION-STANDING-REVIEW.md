# Independent check of standing light packets

## Analytic freeze · AT164

Review [AT164](AMT-REACTION-STANDING.md) (draft blob `d114372`)
under [AT162](AMT-REACTION-LIGHT.md) in one rest bath. Reject if
the real sign pairing loses the null direction, polynomial continuation
loses a propagated constraint, normalization spoils the infrared
estimates, or a fixed observed jet stays large. Check compact support
of the state and projected observations separately. Test the time
scale and continuity claim against exact recovery. Derivation only;
no physical run or admission.

## Verdict · passes for the stated extension energy

The compact construction works even if the measured rate is a
transverse projection and one wants that observation compact too.
The support radius of the starts grows with the dilation. This is
not a result for a fixed launch region or a specified actuator.

### Real data and constraint closure

At fixed nonzero p the two orthogonal complex sign spaces supply at
least four columns to a three-row map. Its null vector need not use
both signs: if one sign is already dark the conclusion still holds.
On a sector disjoint from its reflection choose a measurable unit
null vector (the kernel projection is measurable even at rank jumps).
Conjugating at −p exchanges signs since A is real and odd in real
state coordinates. Reality therefore costs no dimension at p.

Write `B=−iH₀`, `s=p·p`, and stack the rows in §3 using B.
Both `x` and `Ax` obey C and are killed by B because each sign
component does. Only x must be killed by R. Thus the stack has
rank below the state dimension on a real open set. Its maximal
column minors are polynomial identities over the complex numbers
(or there are too few rows). A null vector over the rational
function field clears to a nonzero polynomial P, valid even on
the exceptional set where the pivot minors vanish. It may vanish
there. For real differential constraints `C(−p)=conj C(p)`;
reflection with conjugation preserves the kernel since the rows
with one A only change sign. At least one of the two real
symmetrizations in §3 is nonzero.

An independent propagation check is to solve the componentwise
wave equation with Fourier displacement P and velocity `−iAP`,
both multiplied by the bump transform. On their span `B=0`,
`C=0`, `A²=sI`, so the wave solution also solves the first-order
system. The sine multiplier `sin(kt)/k` has value t at zero by
continuity. Wave domain of dependence gives the unit support cone.
This uses sufficiency of C at all frequencies; retaining only the
original low-frequency band would invalidate compactness.

The Helmholtz projector `Π=I−ppᵀ/s` is bounded on L² but generally
nonlocal. To guarantee compact projected e, replace P by `sP`.
The new state is `−Δ` of the old one before normalization, so
the new projected rate is `(−ΔI+grad div)` of the old unprojected
rate. This is local, as are the resulting b and D. The replacement
raises the lowest degree by two and preserves every stacked row.

### Scaling and observation topology

For lowest homogeneous part `P_j` define
`c_m=‖|q|^m P_j(q) φ̂(q)‖₂`. Each is finite and positive: the
bump transform is Schwartz and nonzero on an open set, and a
nonzero polynomial cannot vanish throughout it. In `q=Lp` the
normalized moment is

    ‖k^m X̂(0)‖₂ = L^(−m) (c_m + O(L⁻¹))/(c_0 + O(L⁻¹)).

This controls the high-frequency tail without a cutoff. For a mixed
jet of total order h, the Fourier bounds after factoring out
`‖R‖ |X̂(0)|` are `k^(h+1)` for e and b, `k^h` for r when
`h≥1`, and `kT` for undifferentiated r. Undifferentiated b also
admits `k²T`. Projection commutes with the derivatives. Hence each
fixed skew jet is `O(L^(−h−1))` in L² and every load jet is
`O((1+T²)/L²)` in L¹ by pairing the two differentiated factors
in L², for fixed positive a. All bounds are uniform in the window.

The squared skew terms are not themselves norms; convergence to
vacuum is exactly convergence in the finite product of uniform-in-time
L² and L¹ norms. Even continuity at vacuum fails for an exact
energy decoder. This does not imply identical data. In the pure
light sector of [AT163](AMT-REACTION-DOUBLET.md), start with
`l=0` and transverse d. Then `e=−curl d` at release determines d
by an unbounded inverse, while `‖l(t)‖₂²` integrates
`sin²(kt)|d̂(0)|²`. On the normalized annulus of §2 at `t=1/κ`
this is at least `sin²(1/2)‖d(0)‖₂²`, so the integrated load
need no longer be small. Neither exact recovery nor this longer
window contradicts the fixed-window obstruction.
