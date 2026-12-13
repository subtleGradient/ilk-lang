# Independent audit of AT222

## Freeze

Target: [AT222](AMT-NULL-HESSIAN.md), working blob
`6d9c3c14381885e79aa677cf4838848a0a3d731b`. Analytic falsification
of an OURS action class under [relativistic admission](../../.tasks/task-shatter-relativity.md);
no simulation or physical admission.

1. Recover the symbol from free clock jets. Check simultaneous
   divisibility, dependent directions and the step from pointwise
   derivatives to a polynomial on a smooth chart.
2. Test the quadratic quotient without assuming regularity at zero
   minors. Check orientation and test sharpness with extra structure.
3. Reconstruct the full bulk source and reciprocal variation. Separate
   existence of a zero branch from persistence for initial data.
   Fail for an admissible nonboundary source; report any needed scope limits.

## Decision · pass on the stated timelike chart

The linear coupling is locally a divergence. The no-emission conclusion
requires the existence and uniqueness qualifications in AT222 §4.

### Free jets and polynomial degree

At the event `x=0`, add `(k·x)³/6` to the clock. This fixes `p,S`
there and changes `∂_μ S` by `k_μ k⊗k`. Thus the change in `dB` is
`k∧D_S B[k⊗k]`; derivatives through p cannot cancel it. For nonzero
k choose a vector v with `k(v)=1`. Contracting `k∧C=0` gives
`C=k∧ι_v C`, including for null k. No metric division is needed.

Differentiate the identity at arbitrary S in two constant Hessian
directions. Symmetry of the third differential lets any rank-one
input play the original role. In a coframe beginning with independent
k,l,m, the first two kernel conditions leave only `k∧l`; the third
kills that component. Independent triples are dense. Polarizing
`(u+v)⊗(u+v)−u⊗u−v⊗v` in each slot now gives `D_S³B=0` everywhere.
On a connected open fiber the second differential is constant;
subtract its quadratic primitive, then the constant first differential's
linear primitive. This needs neither convexity nor a Taylor series.

### Independent quotient check

Fix nonzero l and set `P(k,l)=D_S²B[k⊗k,l⊗l]`. Take l as the last
coframe element. The l condition gives `P=Σ Q_i e_i∧l` over the
other three elements. The k condition gives `k_i Q_j=k_j Q_i`.
For `i≠j` the two coordinate variables are coprime, so `Q_i=k_i q`
with the same homogeneous linear polynomial q for all i. This proves
linearity in k even though the wedge itself loses rank at `k∥l`.
Interchanging inputs gives linearity in l on independent pairs.
To see the extensions agree, for any `l₁,l₂` test additivity in l
on k independent of each nonzero member of `l₁,l₂,l₁+l₂`, setting
the quotient at zero l to zero. Equality extends to all k by linearity;
the same holds for scaling. The bilinear quotient is alternating by
input symmetry. AT222's disjoint-minor argument also works directly.

At `S=0` this unique quotient must be rotation invariant. Its two
triples of components are vectors under SO(3), so both vanish.
As a control, with extra fixed vectors u,v the form
`S(u,·)∧S(v,·)` passes the symbol test with quotient
`k(u)l(v)−l(u)k(v)`. Order alone really does allow degree two.

### Bulk variation and initial data

The constant term has the same two forbidden triples. The spatial
symmetric block of S splits into trace and spin two; only `S₀ᵢ`
can feed either vector slot. On one timelike sheet the resulting
basis is `dY∧p` and its dual, with coefficients depending on Y.
For `p=P dt`, `k=dt+dx`, the first basis element on `S=k⊗k`
is a nonzero multiple of `dx∧dt`; its dual wedges nontrivially with
k. This eliminates the dual without imposing parity.

With `H′=b`, `dp=dF=0` gives `F∧B=d(F∧H p)`. Both compactly
supported variations vanish. For the smooth remainder after removing
the pure clock and linear terms, the F derivative vanishes at zero
and the p,S derivatives vanish there identically as functions of the
clock jets. Their spacetime derivatives therefore vanish along an
identically zero field too. There is no bulk drive or reciprocal
exchange on that branch.

Persistence means uniqueness of the physical solution for **complete
compatible data** matching that branch, with no boundary injection
and while the reduced clock solution stays in the chart. A single
event with `F=0` does not suffice. The order test supplies neither
well-posedness nor a result for cancellation only after constraints.
