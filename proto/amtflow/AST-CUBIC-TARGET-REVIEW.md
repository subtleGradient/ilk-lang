# CP4 independent review: what reaches release?

**Freeze · 2026-12-12.** Review [CP4](AST-CUBIC-TARGET.md) at `9b6c256`
(blob `e9616b5b726efba9ac397c06dcb9c14b7205c678`). Reject if the signed
source leaves the moment range, oscillations retain wave energy, the
drive needs independent scalar data, or the heat budget forces a change
of law with accuracy. Test the post-release estimate on every smooth
prefix, not by assuming orbital stability of the coupled system.
Analytic only, for the proposed [bounded C3](AST-CUBIC.md) in the flat
bath frame, not [physical admission](../../.tasks/task-shatter-relativity.md).

**Verdict: pass at the stated conditional scope.** At fixed sufficiently
small mass and then fixed sufficiently slow positive relaxation, the
chosen phased pair is approachable at the end of motion. At smooth
release the conclusion is distance to the minimizing **set** and small
recoverable error. Heat stays positive. No common post-release lifetime,
phase tracking, or motion of a localized center follows from this review.

## Path and moment tests

Use CP4's notation. Changing variables on every competitor multiplies
the unit energy by `M⁻¹` and charge by `M⁻²`; thus the physical threshold
is `M q`, not q. The [minimizer bounds](AST-CHARGE-REVIEW.md#L117)
give `1−Ω²<3/128` and `F²<1/8`. Substitution in the wave operator
gives `K=Ω²+F²(1−r²)−8F⁴(1−r⁴)` with the minus sign on the sextic
correction. At the endpoint `a′=3/T`, `b′=0`, hence charge density
`ΩF²` in scaled units. For `s₀` in the unit interval,

    T²(b″+Ω²b)−3 = 3(1−s₀)(6s₀²−3s₀+1) ≥ 0.

Since `r²≤1+16/81`, the worst subtraction is `T²/4<3`. Neither cosine
can approach zero. Thus the prescribed fourth moment is strictly
positive after dividing out `M²F`, including in the tail. Reversing
both field signs would fail this source test.

With `A=pB`, `D₂=p²C`, the only cubic average is `3A²D₂/4`;
the fourth is `3(A⁴+D₂⁴)/8+3A²D₂²/2`. In particular one harmonic
alone misses the signed cubic. Eliminating C leaves

    3B⁴/32 + 6p²C₃²/B² + 24p⁴C₃⁴/B⁸ = C₄.

At zero p the derivative is `3B³/8`, uniformly positive on the compact
closure of the target range. A common neighborhood of the positive
roots suffices; global monotonicity would be false for nonzero `p C₃`.
No singular inversion at a zero of `C₃` is needed.

## Exact actuator and the two limits

For `R=ζP`, the spatial determinant is `1+R_θ+(M/k)R_y₁`;
`v₁=−MR_z/(kn)`. The transverse derivatives are small but belong in
the strain. The exact lab excess integrates to zero by compact support.
Strict monotonicity on each longitudinal line gives global inverse
labels. Proper density differs from the determinant by `O(k⁻²)` at
fixed cutoff. Choosing k after the cutoff preserves the weighted bounds
even where F is tiny. The resulting near-identity shape, `|δ|<1/12`,
nonnegative heat and timelike flow meet the bounded C3 cone test; no
bound on stress gradients follows.

* **Cutoff first in the averaged problem.** Multiplication of the
  primitive gives powers three and four of ζ, not a common linear
  cutoff. On the target the source discrepancy is bounded by `C F`
  on the omitted region. Spatial tails and endpoint time lengths
  control both `L¹L²` and `L¹L∞`. On a unit value tube the wave
  kernel bounds the supremum difference by the convolution of elapsed
  time with the forcing error plus a fixed multiple of the difference.
  Gronwall closes the tube, then the energy inequality closes `H¹×L²`.
* **Frequency second at fixed cutoff.** Subtract at the averaged
  solution. Only finitely many nonzero spatial harmonics remain apart
  from an `O(k⁻¹)` direct error. At radius ρ the direction-cosine
  derivative of a smooth amplitude costs at most
  `Cρ(1−u²)^(−1/2)` for cosine u. This is integrable; endpoint terms
  cost `O(1)` before division by `|j|K_f ρ`. The kernel's ρ cancels
  that apparent small-radius singularity. This gives the value tube
  for the true solution without differentiating the fast coefficient.
* **Check for hidden kinetic energy.** Put `L=√(1−Δ_y)` and let G
  be the oscillatory sum. The linear response in `U_z+iLU` is
  `∫₀ᶻ exp(i(z−s)L)G(s) ds`. Integration by parts bounds its L² norm
  by `2 sup ‖G‖_{H⁻¹} + ∫‖G_s‖_{H⁻¹}`. Both are `O(1/K_f)` by
  spatial integration by parts because the phase is stationary in
  time. Weak spatial averaging alone would not exclude resonance.
  Use `L¹L²` directly for the determinant and proper-density errors.
  The remaining nonlinear difference is uniformly Lipschitz in L²
  inside the tube, so the estimate survives Gronwall. Fixed M makes
  conversion back to physical energy space continuous.

At fixed scales smooth continuation here uses the bounded field values
and smooth prescribed coefficients (higher derivative energy estimates
with the usual composition bound). The [mechanical balance](AST-CUBIC-PREP.md#1-compatibility-and-forcing)
then reconstructs the compact force including field reaction. Its
contraction with the four-velocity vanishes by label and R1 balance;
lab power is spatial force dotted with actual velocity. Stress gradients
can cost order k at fixed envelope. Signed work equals the final excess
including heat; it does not price peak force or absolute work.

## Heat cannot be made negligible by refining this pulse

Write `η=νT/M≤1`. Along a label the forcing of the natural metric is
`O(ν√M W)` plus a Lipschitz memory term of size `O(ν|γ−I|)`.
Proper duration is at most `T/M`. The [R1 square](SC1-RELAX.md#L71)
therefore gives `|γ−I|≲η√M W`, `χ≲η M W²`. At identity the elastic
remainder is `O(η² M W²)`. Integration in initial labels costs `M⁻³`,
so the combined bill is `O(ν M⁻³)` for fixed scaled profile and T.
This estimate is not uniform as M tends to zero.

There is also a lower bound for the refining family. Fix a scaled
interior ball and time subinterval where eventually `ζ=1`. There
`pB≥c√M`, the second harmonic is `O(M)`, and on `|cos(kx₁)|≥1/2`
the longitudinal increment has magnitude at least `c′√M` for small
M and large k. This region takes a fixed positive fraction of the
cylinder. At zero velocity the normalized inverse strain for diagonal
gradient `(n,1,1)` is `diag(n^(−4/3),n^(2/3),n^(2/3))`. Its deviator
has a nonzero linear term. The slow gradient and velocity corrections
vanish with k; the memory correction is `O(η√M)` there. Choose η
sufficiently small once. In the orthonormal memory frame this leaves
`tr[(dev Y)²]≥c″ M` on that fraction. Since μ stays positive, integrating
the lab heat production over physical spacetime gives
`h_end ≥ c₀ ν M⁻³`, with a profile-dependent positive constant.
No later dwell or taper subtracts this heat.

At identity the source vanishes and the controller does zero work.
[Scalar compactness and local critical restart](AST-CHARGE-REVIEW.md#L128)
protect the set for an arbitrarily long finite wait. At each fixed k
the [held metric decay](AST-CUBIC-HOLD.md#L117) also reduces its finite
spatial derivatives; heat gradients need not decay. Continue the holding
force smoothly times a cutoff, with power set by the evolving velocity.
Local continuity at these fixed smooth data permits a sufficiently short
taper: the spatial forcing norms remain bounded as its duration shrinks,
not its time derivatives. Neither wait nor taper is uniform in k.

## Conditional bootstrap with deposited heat

Keep two separate smallness budgets. First fix a scalar energy ceiling
and a small heat budget H independent of ν, then choose ν so `h(0)<H/2`
and the pointwise heat is small with slack. On smooth isolated prefixes
require the [CT2 material bounds](AST-CUBIC-TRAVEL.md#L25), including
the heat supremum. Bootstrap `h≤H`, `√D≤e`, `|Q−q|≤q/2` with the
nonthermal material bounds at most e. For `A=∫₀ᵗ d²`, `R=h(t)−h(0)`,
[CP3 compensation](AST-CUBIC-HOLD.md#L53) gives

    A ≤ C[D(0)+D(t)+R/ν].

Indeed `‖χv_low‖₂≤‖χ‖₃‖v_low‖₆`, with
`‖χ‖₃³≤C H ‖χ‖∞²`; high velocity uses `‖χ‖∞`. These errors are
absorbed before converting shear to production. There is no `h(0)/ν`
term. The remaining kinetic heat `nχ(Γ−1)` belongs in D.

For the [torque](AST-CUBIC-LOSS.md#L167), low density costs
`C‖δ_low‖₆²‖δ_low‖₃≤Ce d²`. High density b costs
`C‖b‖₂^(5/3)‖b‖∞^(4/3)≤C e^(4/5)d^(11/5)≤Ce d²`
by the Lipschitz ball bound and `d≲√D`. Bounded cosines and the
extra density power do not worsen it. Hence `|Q(t)−Q(0)|≤Ce A`.
Charge correction costs `C|Q−q|` since `‖U‖₂²≥Q²/(2E)`. Conservation
then gives, with CP4's release error `b₀`,

    D(t)+R ≤ C b₀ + Ce A,
    D(t)+R+ν A+|Q(t)−q|+|E(t)−I(q)| ≤ C′ b₀.

The second line uses `0<ν≤1` and **e sufficiently small compared
with ν**, then `b₀` sufficiently small compared with `e²`, H and
the charge margin. These choices are compatible with the wait and
taper; H need not shrink with e. Continuity closes the three bootstrap
inequalities. Variational compactness gives uniform set proximity,
not a quantitative distance rate. The assumed spatial bounds and
smoothness remain external conditions. A total-energy localization
or tracking argument must still account for the pre-existing heat.
