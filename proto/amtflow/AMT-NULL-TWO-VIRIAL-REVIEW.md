# Independent audit of AT236: moving work tails

## Freeze

Target: [AT236](AMT-NULL-TWO-VIRIAL.md), working blob
`83f073a892023050012cc68c3faf1e4635108661`. Analytic check of both
OURS actions under [relativistic admission](../../.tasks/task-shatter-relativity.md).
No physical run or admission.

1. Reconstruct the chart and background subtraction. Require exact local
   energy and all three momentum balances on constrained states, including
   mixed terms. Test the flux sign with a traveling field.
2. Check finite-work charges and zero launch momentum without assuming
   integrable gradients. Distinguish chart work, original work and boosts.
3. Recompute the corrected trace and constants. Test a one-way acoustic
   wave at the drift threshold and a pure field.
4. Differentiate the moving cutoff including its time derivative. Close
   the endpoint and annulus estimates without a first moment, compact
   potentials or small total work. Check time averaging, growing radii,
   tightness and recurrence quantifiers. Flag any extra hypothesis or
   stronger conclusion separately.

## Verdict · pass at `6dd5d3c`

The frozen blob matches the committed result. The estimate excludes uniform
tightness of **all** the work under the stated drift condition. It needs
neither a scattering theorem nor existence beyond the smooth weak interval.

### Chart and charges

Write `s_i=1+a_i`. With [lower field entries](AMT-NULL-PUMP.md), the
[AT229](AMT-NULL-TWO-CONE.md) change of variables gives

    E_G−E_F = h(s₂g₁−s₁g₂),       b_G−b_F = −h g₁×g₂.

At fixed G the changes of the two full clock charge densities are therefore
`h D·g₂, −h D·g₁` by the chain rule. The [AT235 term](AMT-NULL-TWO-SUBTRACTION.md)
has no field derivative and cancels out of this comparison. Weighting the
changes by `s_i` cancels the electric work change. Weighting by `−g_i`
cancels `−D×(b_G−b_F)` by the triple product. Hence the full momentum
is chart independent, and subtracting the unit background charges gives

    m = m_full + g₁ + g₂,    e_G−e_F = −h D·(g₂−g₁).

The latter integrates to zero: in Fourier space D is transverse and each
gradient longitudinal almost everywhere, with both in L². This does not
cancel a finite-aperture boundary term. Instead, the positive quadratic
forms in the two charts and invertible linearized change give `c e_G ≤ e_F
≤ C e_G` on a sufficiently small ball. Thus the fractional lower bound
transfers with a factor c, not necessarily unchanged. There is no need
to integrate `g₁+g₂`. At launch `g₁=g₂=0` forces the entire wedge to
vanish, so F zero gives G zero and `m=0` pointwise for arbitrary allowed
rates. A later nonzero local momentum is consistent with this charge.

### Signed local checks

Suppress G subscripts. In the Legendre derivative of e only
`Σ(a_i π_it−j_i·∇a_i)+E·D_t+H·b_t` remains. The last pair is
`div(E×H)` since `D_t=−curl H, b_t=curl E`. For momentum, separate
the two product rules (sum repeated spatial indices):

    ∂t(−π_i g_il) = ∂k(j_ik g_il) − j_ik ∂l g_ik − π_i ∂l a_i,
    ∂t(−D×b)_l = ∂k(b_k H_l+D_k E_l) − b_k ∂l H_k − D_k ∂l E_k.

These use gradient compatibility and both Gauss constraints. The
nondivergence terms sum over clocks and field to `−∂l(ℓ+b·H)`,
including all nonlinear reactions. This reproduces both currents.
For a free transverse profile of `n·x−t`, `b=−n×E`, giving flux and
momentum `+n|E|²` and stress `nnᵀ|E|²`, fixing the curl signs.

All fluxes are quadratic or higher. Even local boundedness of total work
follows here: if `|flux_e|≤q e`, integration on balls shrinking at speed
q bounds final ball work by initial enlarged-ball work. Let the final
radius increase to infinity. Fixed cutoffs now cost `O(T 𝓔(0)/R)` for
either charge on each finite interval, establishing exact conservation.

### Trace and drift controls

The [pressure match](AMT-NULL-EXCEPTIONAL.md) at `Y=1` gives
`P(s²−|g|²)−P(1)−a=(3a²−|g|²)/2+O(|X|³)`. Both N and the even
subtraction begin at degree four. Contracting the stress gives
`3ℓ+2b·H−D·E−Σ j_i·g_i`. Subtracting the divergence of `(B,J)`
removes `3a²−|g|²` per clock at second order, leaving `(3a²+|g|²)/2`;
the field contributes its energy unchanged. Thus
`|Z−e|≤K|X|³/6≤(2Kd/3)e` since `e≥|X|²/4`. The quadratic momentum
ratio is at most `√3` by weighted AM–GM, with uniform `O(d)` corrections.
For `ψ=f(n·x−t/√3)` the linearized ratio is exactly `m₂/e₂=√3 n`.
Motion at sound speed along n cancels the leading corrected trace.
These plane tests are local controls, not finite-work counterexamples.

### Moving boundary and quantifiers

The initial homogeneous Sobolev choice persists: its time increment is
in L² on finite intervals, and a constant in `L⁶+L²` must vanish (all
positive superlevel sets have finite measure). Thus for any subset A
of the doubled ball, Hölder with exponents 2, 6, 3 yields

    ∫_A (|B|+|J|) ≤ C |A|^(1/3) (∫_A e)^(1/2) 𝓔^(1/2).

This gives the `O(R 𝓔)` endpoint with `|z|≤2R`. Locally the time
derivative of `z·m−B` is `Z−y′·m−∂k(T_kl z_l−J_k)`. Differentiating
χ adds `−y′·∇χ (z·m−B)` almost everywhere. On the annulus the displayed
Hölder estimate cancels `1/R`; all other cutoff and omitted exterior
terms cost `C(1+v)L_R`, bounded by `C(1+v)√(𝓔 L_R)`. Consequently

    α − Δy·𝓟/(T𝓔) − 2C₀R/T
        ≤ C₁(1+v) mean_T √(L_R/𝓔)
        ≤ C₁(1+v) √(mean_T L_R/𝓔).

Taking the positive part before squaring is necessary. For `R=κT`
the radius is fixed throughout each integration, not moving with t.
Any sequence `T→∞` with a uniform positive drift gap suffices to
contradict uniform tightness: first choose a fixed radius with arbitrarily
small tails, then let `R/T→0`. Zero momentum supplies that gap at every
finite speed bound, though the inferred fraction deteriorates with v.
A continuous periodic orbit modulo a fixed translation has compact
one-period image in the work topology; subtracting the linear drift
leaves uniformly tight tails. Isolated returns need not have this property.

The aperture speed is a detector parameter, not a signal speed. The
comparison uses bath slices and their joint transforms, not a boost of
`(𝓔,𝓟)` as a free four-vector. No permanent escape fraction, decay of
a residual core, strong-state continuation or PP admission follows.
