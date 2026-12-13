# AT112 · Independent check of birth by a single spacetime pair

## Analytic freeze

Review [AT112](AMT-WEDGE-BIRTH.md), draft blob
`b08979f6fc16f633d0bf425d34566f1b52ae73fe`. Try to lose the selected
value at a critical point, a slab boundary or spatial infinity. Check
the transport sign directly on translating labels, including a null
field. Identify what must glue globally and test the support hypothesis
by moving a compact profile in from infinity. Reject either conclusion
if the corresponding lift can terminate under its stated assumptions.
Kinematics only; no massive symbol or [physical admission](../../.tasks/task-shatter-relativity.md).

## Verdict · both implications hold

With one spatial bound for the slab, nonzero F forces a positive-time
event with `B=0` and `E≠0`. Without that bound, `|E|≤C|B|` throughout
for one finite C still forces `F≡0`. The first event in the proof is
the first occurrence **of a selected value**, not necessarily the
onset of the field.

### Two Sard applications and a minimum

Write `F=P*ω` for the pullback of a nowhere-zero area form. Then
`F≠0` tests rank two of `dP`, and `B≠0` tests rank two of its spatial
restriction. Even nonvanishing at a time boundary gives nonvanishing
at interior points by continuity. A submersion there hits an open
target patch. Delete two null sets from it:

1. Critical values of the interior map (dimension 4 to 2).
2. The image of the initial restriction (3 to 2), **all** of whose
   points in the domain are critical since `B(0)=0`.

Smoothness suffices for both applications of Sard on countable
atlases. Even a dense initial image would not exhaust the patch.
For a remaining value q choose a hit at `0<t₁<T`. No final-slice
regularity is needed. The full inverse image of q in `[0,t₁]×ℝ³`
is closed by continuity, misses time zero and lies where `F≠0`
by interior regularity. Thus a uniform support bound makes this
fibre compact even when the potentials themselves have tails.

At its time minimum every vector in `ker dP` has `dt=0`: the
untruncated regular fibre is a surface, and any descending tangent
would also give earlier hits inside the truncation. Its two-dimensional
kernel therefore lies in the spatial three-plane. Spatial rank is
exactly one, so only the electric components can carry the nonzero
two-form. In units `c=1`, `F_μν F^μν/2=|B|²−|E|²<0` persists on an
open set in every inertial description; `B=0` itself is frame-specific.

### Transport and continuation

For `F_0i=E_i`, `F_ij=ε_ijk B_k`, contraction in the first slot by
`X=(1,v)` gives `(-v·E, E−v×B)`. Simplicity gives `E·B=0`, so
`v=B×E/|B|²` kills both components wherever `B≠0`. As a sign check,
`P=(x−ut,y)` gives `B=e_z`, `E=−u e_y`, hence `v=u e_x` as required,
including `|u|=1`. Backward integration decreases t with this same v.

On that open set `ker F=ker dP` by surjectivity and nondegeneracy of
ω. Thus the lift preserves q. The ratio bound guarantees `B≠0` at
every interior hit of q and gives `|x(t)−x(s)|≤C|t−s|`. Completeness
of ℝ³ gives a unique finite limit at the lower endpoint. Continuity
keeps q there. A positive endpoint permits local smooth ODE extension;
zero contradicts the initial exclusion. No uniform lower bound on
`|B|` or smooth extension of v across vacuum enters.

### What must be global?

The argument needs comparable labels and closed fibres across the
slab, including the initial slice. A smooth map to one Hausdorff,
second-countable surface with area form suffices; a single real
coordinate chart is unnecessary. In coordinates with
`ω=h dλ∧dβ`, multiply **both** field expressions by h. Ordinary
target chart changes preserve the pullback. Agreement of spatial
wedges alone does not: `λ→λ+a(t)` preserves B but adds
`a′(t) dt∧dβ` to the real-pair F. Even gluing local two-forms does
not by itself supply the global value q used here.

### Countercheck · compact on each slice

Take a smooth compactly supported pair Q on ℝ³ equal to `(x,y)` in
the unit ball. For `t>0` set `P(t,r)=Q(r−a(t)e_x)`, `a(t)=1/t`,
and set P to zero at `t=0`. Near each finite initial point P is
identically zero for sufficiently small t, so this is smooth on the
slab. Each slice has compact support. Translation gives
`E=a′ e_x×B` everywhere at positive time, hence no purely electric
event. In the moving core `|E|/|B|=1/t²`. The fibre escapes to
infinity, violating precisely the uniform support and bounded-speed
protections. This is a kinematic control, not a causal launch.
