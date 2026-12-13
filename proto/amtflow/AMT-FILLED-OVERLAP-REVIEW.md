# AT287 · Independent analytic review

## Freeze

Target: [filled overlap](AMT-FILLED-OVERLAP.md), working blob
`f27bd7168fcbdbda2980270ace62033bd4e167ba` (draft result visible
before review). OURS, exact local mathematics on `ε<1/256`. No solver
or physical admission: [source distinctions](RELATIVITY.md) and
[relativistic gates](../../.tasks/task-shatter-relativity.md) still
require a source law, physical observers, shear, loss and rotation.

Reject each claim independently for:

1. An omitted axis derivative, uncontrolled remainder or loss of either
   Legendre sign. Reconstruct the load in fixed inertial slots.
2. A mixed speed outside the proposed metric, untested constraints or
   unwarranted support inference. Check cold equality, drift, null
   fields, both signs and arbitrary directions without sampling.
3. A sign or factor defect in current exchange, stress symmetry or cold
   work. Test a boost with the axis derivative removed.
4. Incompatible flat data, purely longitudinal response or uncontrolled
   small-amplitude inference. Recompute the signed local magnetic jet,
   test a zero control and justify the passage to exact solutions.

Use rational bounds and smooth local identities; no numerical tolerance.
Report unresolved where these checks cannot decide.

## Decision · all four pass locally

The reciprocal cone is an **envelope**, not an assertion of identical
loaded dispersion. The generated field is a local response, not evidence
of escaping radiation. The following checks use signature `−+++` and
the draft's magnetic sign.

### 1. Fixed-slot load and work

Write `a=r(u)`, `U=F·u` (contract the second index). Direct contraction gives

    Q=(s−1)²+r²+2a²+F_μν F^μν/2+2U²+2κ U·r.

At a base rest event put `R=r_sp`, `d=(r₀,R,E,b)` and
`A(d)=|d|²+2κ E·R`. For an axis with velocity V relative to these
fixed slots, `a=γ(r₀+V·R)`, `U=γ(−V·E,E−V×b)` in covariant slots.
Thus through degree two in V the load minus `(s−1)²` is

    A(d)+V·C+J(V),
    C=4(r₀ R+E×b)+2κ(r₀ E+R×b),
    J=2[(V·R)²+r₀² V²+|V×b|²+E² V²−(V·E)²]
      +κ V² E·R.

Higher powers have zero first and second jet here. In particular
`|J|≤(2+κ/2) |d|² V²`. For `C` the first two products together
cost `2|d|²`, the others `κ|d|²`; polarizing each unit projection
as a symmetric quadratic form gives `|C′|≤(4+2κ)|d||d′|`.

Use the draft's linear variation with `z=−g/s`. The exact second jet is

    Q″=2ρ²+2A(d′)−2(s−1)|g|²/s
        +2z·C′−2ρ z·C/s+2J(z).

Since `s>255/256`, the last four terms together cost at most
`[11/s+(9/4+17/4)ε/s²] ε N² <12 ε N²`.
Also `|Q′|≤(5/2+9ε/(4s)) ε N`. This independently gives the
draft's bounds `|Q″|≤3N²`, `|(2Q²)″|≤51ε²N²` with room to spare.
For time slots T, spatial slots S and conjugate Π the Hamiltonian
quadratic form is

    |L_TT^(−1/2)(δΠ−L_TS δS)|² − δSᵀ L_SS δS.

Both diagonal tests have margin at least `1−51ε²`. This is a
pointwise comoving test; it requires no claim of global convexity
in arbitrary boosted coordinates.

### 2. Joint cone and support

In canonical variables the paired scalar operators are `(div,grad)`
and the field pair is `(−curl,curl)`. Each spatial coefficient is
symmetric (the cross-product matrix is skew). Multiplication by
the positive Hamiltonian Hessian symmetrizes the evolution. Curls
of the gradients and both Gauss residuals have zero time derivative.

For nonzero signed speed v, write `k=(−v,n)`. Compatibility and
Bianchi give scalar variations proportional to k and `δF=k∧m`;
the omitted spatial closure equations follow from propagation of
the residuals. Contracting with `k·δj=0`, `k_μ δP^{μν}=0` gives
zero second form, including the longitudinal electric slot.
If `|v|≥q`, `N²≤(1+q⁻²)Z²≤2.01Z²`, with `Z²=ρ²+σ²+|e|²`
nonzero for a mode. The free deficit is at most
`4Q(1−Q)/(1−2Q)²≤4.01Q` times `Z²` since `Q≤5/(4·256²)`.
The added form is at least

    4Q(3/2−12·2.01/256) Z² > 5Q Z²    (Q>0).

Hence even equality is excluded at load. At zero load the free
waves saturate one. Neither drift nor a nonzero null field can hide
at `Q=0` by coercivity; `|w|²≤ε²/(1−2ε)²≤2Q` separately.

In the axis frame the metric is `diag(−q,1/q,1/q,1/q)`. The normal
speed estimate bounds the absolute symmetrized energy flux through
every unit normal by q times energy density (Rayleigh quotient).
Integration on a shrinking ball with inward speed bounding local q
therefore gives local uniqueness from its base by Gronwall, also for
smooth differences with lower-order terms. For varying axes use
spacelike cuts for the local envelope: a single inertial rest reduction
at a point remains positive nearby by continuity, and nonzero physical
characteristics transform covariantly; stationary constraint modes in
that reduction remain inside the envelope nearby. This gives local
domain of dependence, not a fixed subunit bound across cold exterior.

### 3. Signed stress and a failed control

`P⁰ⁱ=−D_i`, `Pⁱʲ=ε_ijk H_k`. In the divergence of the proposed
tensor, compatibility cancels the scalar terms against `∂_ν L`;
Bianchi gives `P^{μλ}∂_μ F_{νλ}=P^{μλ}∂_ν F_{μλ}/2` for the rest.
In the base frame the two raised fluxes are

    T⁰ⁱ = (−j_χ⁰ R−D×b)_i,
    Tⁱ⁰ = (s j_φ,sp+r₀ j_χ,sp−E×H)_i.

Omitting `j_φ,sp` leaves the second minus first equal to `4Q C`,
nonzero for `s=1`, `r=0`, equal nonzero perpendicular E and b.
The axis term `s j_φ,sp=−4Q C` cancels it exactly. Spatial
off-diagonal terms are `−j_χ,i R_j−D_i E_j−b_i H_j` (spatial
current components); the two mixed dyads have equal coefficient
`−8κQ`. Thus the full raised stress is symmetric.
`T⁰⁰=Π·T−L` has cold value `1/2` and cold differential `δj_φ⁰`;
relative density `T⁰⁰−j_φ⁰+1/2` has conserved flux
`Tⁱ⁰−j_φⁱ` and positive local quadratic cost.

### 4. Magnetic jet from compatible data

Initially `R=b=E=0`, so `D=H=0`. Compatibility gives `R_t=δ∇f`
and no axis turn. Differentiating D at zero time gives precisely
the draft's gradient `E_t`; thus `b_tt=0` there. At cubic order
the only polarization is `8κ W∇ψ`: the linear Maxwell field and
linear φ perturbation vanish. Taking curl of Ampère and using
`div b=0` gives the forcing `−8κ ∂t(∇W×∇ψ)` in the magnetic wave.

At the cutoff example's origin one can bypass the general expansion:
on a small backward light cone the harmonic polynomial
`f=x₁(1+x₂)` gives **exactly** `ψ=tf` by free wave uniqueness.
Then `∇W×∇ψ=t³∇|∇f|²×∇f=−2t³(1+x₂)² e₃`.
With zero initial magnetic data the local forced solution is

    b₃ = κ [4t⁴(1+x₂)² + (4/15)t⁶] e₃.

Indeed its wave operator is `48κ t²(1+x₂)² e₃`. A radial compact
f instead gives parallel gradients and zero cubic magnetic field.

For fixed smooth cutoff, work with perturbations of cold canonical
data. Smooth inversion and the quartic onset of the action give
constant linear evolution plus coefficients starting at degree two
in the perturbation. On a common short interval the symmetric energy
estimate keeps small data bounded in H⁶. Substituting linear plus
cubic solutions leaves H⁴ residual `O_f(|δ|⁴)` (one derivative
on smooth profiles), with the same initial error after expanding
the momenta. The H⁴ difference estimate closes because the coefficient
difference multiplies a bounded smooth profile derivative. Embedding
then controls pointwise error. Fixing t inside the cone before taking
δ small preserves the nonzero signed signal. This argument neither
needs uniform dominance down to `t=0` nor certifies persistence.
