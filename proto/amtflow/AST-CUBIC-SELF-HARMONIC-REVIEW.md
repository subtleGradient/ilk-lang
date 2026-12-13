# Independent review of single-mode charging

## CR2-R freeze

Target [CR2](AST-CUBIC-SELF-HARMONIC.md), draft blob
`a47a76db955b54139816035aed0badccc0980780`, laws at `9edd0d9`.
Analytic only under [relativistic admission](../../.tasks/task-shatter-relativity.md):
OURS, [bounded C3](AST-CUBIC.md) with [proper R1](SC1-RELAX.md),
flat bath frame, both masses, cold identity launch, CR2 orientation
and tuning. No solver, physical admission or campaign.

Before calculation: reconstruct the quadratic sound source independently
from lab momentum flux, including the boost and slice constraint. Check
all cubic coefficients, both quadratures and all order-eight paths,
detuning, impulse work, edge parity and nonlinear error. Reject the
affected sign claim for a wrong leading coefficient, competing term of
uncontrolled size or invalid order of limits. Separately test whether
the periodic coefficient has a signed limit after ringdown at small
positive rate: require control of the slow pole, heat, secular beats
and integrated errors; fixed-time continuity alone fails that test.

## Verdict

**Pass** for the frozen text (committed in `e2fa4d8`). The positive
bulk sign survives acoustic decay at the level of periodic perturbation
coefficients. At exact tuning, writing `a=βν`, `β=2/415`, I get

    Q₈(∞) = −H D/(3072 M a³) + O(ν⁻²),     D=−3/256.

Here H is CR2's acoustic coefficient, not interaction energy. The
compact conclusion is at finite time and concerns the even part or
an interior observation. Neither limit proves nonlinear survival.

### Independent mechanical check

Use `p=ξ_x`, `r=ξ_t`, `p_t=r_x`. At zero rate the longitudinal
rest stress is `P=s e′−e` by varying the axial stretch. The frozen
shear energy has powers `2/3,8/3,2` with weights `1,2,−3` times
`α/2`; their weighted second and third falling factorials sum to
`8/3,56/9`. Thus `w=m+1`, `K=1+4α/3`, `C=28α/9`. Since
`s−1=p−r²/2+pr²/2+O(4)`, the cubic part of the action is indeed
`(K−w)pr²/2−Cp³/6`. For an independent check boost the stress,
using `v=−r/(1+p)`:

    T⁰ˣ = −e′(s)(1+p)r/s = −wr−Kpr+O(3),
    Tˣˣ = P+e′(s)r²/s
         = P(1)+Kp+(K+C)p²/2+(w−K/2)r²+O(3).

Momentum conservation gives the quadratic source for `wr_t−Kp_x`
as `(K+C)pp_x−Kpr_t+2(w−K)rr_x`. On the tangent `r_t=c²p_x`,
`c²=K/w`, so the first two terms combine to `(C−B₁c²)pp_x`,
`B₁=K−w`. This also explains why using the canonical label momentum
as lab momentum would be dangerous. With `X=kx`, `θ=ωt`, the tangent
is `p₁=cos X sin θ`, `r₁=c sin X cos θ`. Solving with zero second
label data gives the *whole* proper-density coefficient:

    d₂ = cos(2X)[H t sin(2θ) − (C+B₁c²)(1−cos(2θ))/(8K)]
         − c² sin² X cos² θ/2,
    H = k²(C−3B₁c²)/(8ωw).

In particular the mean starts negative. The inertial addition
`3K(1−K/w)` exceeds C already at `w=3/2` and increases through `w=2`.

### Phase and competing terms

The [reciprocal law](AST-CUBIC.md#reciprocity-clocks-and-the-cost-of-the-change)
starts pressure at degree five and opposite force at six. Field
self-force begins no earlier than nine, and the source cosines first
change the cubic source at nine or later. Thus the two charge pairs
at degree eight are exactly `(u₄,z₄)` and `(u₃,z₅)` with sources
`(−d₁²d₂,−d₁⁴/4)` and `(−d₁³/3,−d₁³d₂)`. Odd spatial indices in
the latter pair exclude the mean; cross parity kills degree seven.
For nonzero indices through five a match would require `16+n²w/K`
to be an integer square, impossible since 83 divides the reduced
denominator of `w/K` for either mass but does not divide n.

The mean secular source in u₄ is
`Ht[sin(4θ)−2sin(2θ)]/16`; z₄ has `−3 sin⁴ θ/32`.
At `4ω=M` their leading retarded fields are
`−Ht² cos(Mt)/(64M)` and `Dt sin(Mt)/(2M)`, respectively.
The rates have the corresponding leading fast derivatives. Integration
by parts bounds the field and rate errors by `O(1+t),O(1)` respectively,
including the bounded resonant forcing in u₄. Thus `u z_t−z u_t`
gives `−HDt³/(128M)` with error `O(t²)` at large t, independently
of the readout phase. Nonzero-mode products cost at most `O(1+t)`
since only one member per pair has secular forcing. This bound applies
also to the mean away from all matches at fixed detuning.

### Small positive rate through decay

Work only with Taylor coefficients of the periodic impulse preparation.
Hold M fixed; allow `Δ=4ω−M=O(ν)` with bounded `Δ/ν`. Write
`E=exp(−at)`. The required replacement for `t` in the second harmonic
is **not** `t E²`. Sound generated at time s damps as one mode for
the remaining time:

    d₁ = E cos X sin θ + O(ν),
    d₂ = H cos(2X) sin(2θ) F(t) + O(1),
    F(t) = ∫₀ᵗ E(t−s) E(s)² ds = (E−E²)/a.

Here are uniform error details. In each nonzero planar mode use lab
label gradient p, rate r and `g=log γ₁₁` (transverse log entries
`−g/2`). The [R1 rate and stress](SC1-RELAX.md#L69) give the tangent

    p_t=r_x,   wr_t=Kp_x+αg_x,   g_t=ν(−4p/3−g).

Heat has zero linear pressure and enters momentum multiplied by
velocity, hence does not feed this second variation. The quadratic
forcing is smooth in ν and bilinear in first variations and their
derivatives after solving for time derivatives. At ν zero the first
g vanishes and the quadratic g source vanishes too: advection contains
g and the local rate carries ν. Thus there is no order-one forcing
into the stationary eigenspace at ν zero (its left eigenvector picks
out g). This exclusion matters even though the slow pole decays.

For n=1,2 the three simple roots at zero rate move to
`±inω−a+O(ν²), −ν/K+O(ν²)` by the [CR1 polynomial](AST-CUBIC-RINGDOWN.md#1-preparation-and-first-nonzero-derivatives).
Their projectors differ from their zero-rate values by `O(ν)` by
simple-root separation. Thus the propagator equals the frozen sound
parts times E plus the frozen stationary projector times `exp(−νt/K)`,
with error `O(ν exp(−bνt))` for `0<b<β` (absorb `ν²t` by reducing b).
This proves the first replacement with exponential decay of its error.
The second-mode source is the frozen quadratic source times E² with
error `O(ν exp(−2bνt))`. Its convolution error and that of the
propagator are bounded by `O(νt exp(−bνt))`. The remaining sound
convolution has precisely the frozen resonant projection calculated
above times F; the other beats are bounded by integration by parts
at gaps at least `2ω`. Spatial mean p is identically zero by label
compatibility, and the proper-density subtraction is bounded. This
proves the second replacement without assuming decay of stored heat
or discarding a potentially resonant memory source.

It follows that the source errors for u₄ and z₅ after replacement
are `O(ν⁻¹)` in time L¹ (`F≤1/a` and at least two d₁ factors);
those for u₃ and z₄ are `O(1)`. All sources are integrable at each
small positive ν. For the mean use `J=∫₀^∞ S exp(−iMt)dt` and
`Q=Im(J_u conjugate(J_z))/M` for the final free pair. Keeping the
positive-frequency terms gives

    J_u₄ = H/[32i(3a−iΔ)(4a−iΔ)] + O(ν⁻¹),
    J_z₄ = D/[2(4a−iΔ)] + O(1).

Indeed the first envelope is `E²F=(E³−E⁴)/a`. All fixed-gap
transforms of this envelope are bounded by the same difference of
fractions, and the other envelopes are powers of E. Nonzero modes
therefore contribute at most `O(ν⁻¹)` in total, including errors.
The resulting line shape is

    Q₈(∞) = −HD · 3a/[64M (9a²+Δ²)(16a²+Δ²)] + O(ν⁻²).

It retains the sign for every bounded scaled detuning. The error
estimate is not a relative estimate far outside that window.

### Transfer and scope

For this extension fix ν first, then a late finite T with a strict
margin by convergence of the integrals. CR2's original reverse order
also works for its finite-time claim. Use the [corrected potential
cutoff](AST-CUBIC-RINGDOWN.md#3-transfer-to-a-compact-neutral-launch)
and `f⁰=v·f_sp`. In pulse time the spatial momentum receives the
prescribed impulse, with flux gradients costing `O(h)` at each needed
order. Label gradients, memory, heat and wave state change by `O(h)`
or less because their equations have no direct impulse. At fixed
identity gradient momentum is odd with tangent w; in particular
the quadratic velocity correction vanishes in the limit. Integrating
the bump against its cumulative impulse gives mean work coefficient
`wc²/4+O(h)`. Continuity to T preserves the margin for small fixed h.

At fixed T,h the tangent and second variation have uniform local
bounds by finite propagation and linear energy estimates on enlarged
balls with bounded cutoff derivatives; the same argument applies
to the four forced wave coefficients. The edge thus costs area at
degree eight. It can cost area at degree seven too: fix the cube
only after pairing opposite starts or restricting to an integer-period
interior. A half-period translation is a symmetry of the periodic
comparison, not of a compact taper.

For fixed cube, smooth forcing and small ε the [compatible estimate](AST-CUBIC-REGULARITY.md#L105)
gives `O(ε)` state on the fixed slab. Subtract the first and then
second mechanical approximations: Taylor residuals are `O(ε²)` and
`O(ε³)` in successively lower Sobolev orders since each principal
product uses one gradient. Start high enough to stay in the algebra
range. Wave energy estimates first give `O(ε³),O(ε⁴)` from bounded
cosines and smooth radial mass correction, then errors `O(ε⁵),O(ε⁶)`
after inserting the second density approximation. Hence the integrated
charge error is `O(ε⁹)` by Cauchy–Schwarz. Opposite-start averaging
cancels degree seven exactly. The positive volume term wins for a
large fixed cube and then small amplitude. This argument gives no
uniform amplitude as the observation time increases, no sign for
each entire compact start, and no binding or physical admission.
