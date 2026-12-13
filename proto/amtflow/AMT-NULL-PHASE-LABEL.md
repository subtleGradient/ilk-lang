# Does the observable history contain the mechanical label assignment?

## Freeze AT213

For [AT193](AMT-NULL-PHASE.md) test pairs of compact
rate-only launches with equal full-space field, optical
metric, total Hilbert stress and axis history on a
nonzero interval, including all local jets there.
Require equal integrated conserved charges and momenta.
Seek different later non-null response from their free
collision, with finite-time error control. Distinguish
the comparison readout from the original PP dictionary,
and global relabeling from an independent local choice.
Analytic only.

## Result · identical visible histories, different collision laws of response

In the periodic comparison the mechanical label is
independent information. Two smooth launches on
coincident clock slices agree on the **entire spatial
history** of the optical metric, first axis, F and
total stress over a nonzero time interval, and have
the same integrated conserved charges. One later
produces positive invariant load at a detector where
the other stays exactly unloaded. The distinction
persists for arbitrarily small disturbances.

### 1. A local label swap invisible before contact

Use the [AT193 equations](AMT-NULL-PHASE.md) with
nonzero κ and fixed `0<a≤1/4`. Choose three translates
of the same smooth radial rate bump P, supported in
the unit ball and strictly positive inside it. Center
the first two at `±L x̂`, `L>2`, and place the third
far enough away to stay outside the unit-speed causal
neighborhood of both through the fixed test time below.
All clock values start at zero, all rates at one
except for additions `δ P` in the assigned clocks;
E and b start at zero. Assign the three additions as

    preparation A:      χ, χ, σ
    preparation B:      χ, σ, χ.

These are two different partitions, not a common
permutation of labels. The initial Gauss constraints
are exact. Both unbroken charges match: the four-form
improvements vanish initially, and the integrals of
each raw temporal current match by translation of
disjoint identical bumps. Total translation energy
also matches and linear and orbital angular momenta
are zero by the vanishing initial spatial gradients
and field. These are differences from the same uniform
bath; the exact balances persist during propagation.

On a region with only one extra clock disturbed,
the other two clocks coincide with t. Repeated factors
give zero gauge current, all reciprocal scalar sources
vanish, and the single clock follows the exceptional
scalar equation. Its contribution to Hilbert stress
is independent of whether it was χ or σ. The φ axis
remains the bath axis, and the field and load vanish.
Thus by the unit outer cone the stated histories
match globally at least for `|t|<(L−1)/2`, taking
the third center sufficiently distant. Local existence
in both time directions through the stated interval
holds for small |δ| by smooth hyperbolicity. In fact
all derivatives of those histories agree on the open
slab. The lead time can be made arbitrarily long
by choosing L first and then the amplitude. There
is no assertion of equality of the improved current
**densities** or of the individual clock histories.

### 2. Nonparallel gradients must occur in the collision

Ignore the third bump temporarily, by finite propagation.
In A both additions are to χ, so zero skew remains
exact even throughout their nonlinear overlap. In B
write u₁,u₂ for the linear sound displacements from
the first two rate bumps. The second-order coefficient
of the field obeys the [AT182 forced system](AMT-NULL-RADIATION.md#1-the-freely-emitted-coefficient)

    (E₂)_t=−curl b₂ + κ ∇u₁×∇u₂,     (b₂)_t=curl E₂.

The first variation of φ vanishes. The new slope is
κ at X zero; phase corrections do not enter this
order. For `c=1/√3` and radius r from either center
the radial wave formula gives

    u(t,r)= [1/(2c r)] ∫_{|r−ct|}^{r+ct} ρ P(ρ) dρ.

Take `r₀=√(L²+1)`, `t₀=r₀/c`. At transverse distance
one in the bisector plane both radii equal r₀.
The radial derivative at fixed time is `−u/r₀≠0`
there, since the lower endpoint contributes zero
and the upper endpoint is outside support. The two
radial directions are not parallel. Thus the smooth
source is nonzero. Choose `T=t₀+1` and the third
center farther than `2T+2L+10` from the origin.
The isolated pair calculation is valid throughout
its disturbed support through T in the three-bump
experiment.

### 3. The distinction reaches the metric

The coefficient E₂ is azimuthal around x by the
axisymmetric source and the free wave propagator;
b₂ has only radial and axial components. E₂ cannot
vanish identically through T, since then induction
would give zero b₂, contradicting the nonzero source.
Use the [AT204 flux identity](AMT-NULL-PHASE-FLUX.md#1-flux-controls-the-fourier-sample)
at this coefficient order: `Ψ_t=r E₂θ`, with r now
the distance from the axis. Thus Ψ is not identically
zero. It starts at zero, is compactly supported and
vanishes on the axis. The [maximum argument](AMT-NULL-PHASE-FLUX.md#3-a-non-null-event-even-when-maximizers-switch)
gives a fixed event through T with `b₂=0` and
`|E₂|=B>0`. This event can be chosen entirely from
the linear sound and forced field coefficients.

On the fixed interval smooth dependence with three
parameter derivatives gives pointwise field errors
at most `C_T |δ|³` beyond the δ² terms, as in AT182.
The full histories stay inside the regular causal
domain for sufficiently small δ. Taking `C_T |δ|≤B/4`
gives at that event

    A: 1−q=0,       B preparation: 1−q≥B⁴ |δ|⁸/32.

Indeed the electric square exceeds the magnetic one
by at least `B² δ⁴/2` and `1−q≥(I²+J²)/2`.
The leading coefficient is `B⁴/8` with error
`O_T(|δ|⁹)`. The distinction is unchanged by carrying
the apparatus and histories together under boosts.

No deterministic prediction rule using only that
visible slab and those global charges can return both
answers. This includes a rule with arbitrarily many
visible jets. It does not exclude a rule given the
separate driven channel identities, additional local
currents, or a different tensor dictionary encoding
those labels. The optical metric and closed field here
are the comparison's readout, not an identification
with all of Binyamin's PP entries. Analytic deduction
after `c9f899e`.
