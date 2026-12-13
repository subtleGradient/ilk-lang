# Can initially weak fields focus past the material light cone?

## CF1 freeze · analytic falsifier only

Use [Q1](AST-CHARGE.md) unchanged, any fixed allowed potential, both
material masses, `α=1/137`, finite positive relaxation time. OURS;
apply the [source distinctions](RELATIVITY.md) and
[signal test](../../.tasks/task-shatter-relativity.md). Flat η, `c=1`,
three unbounded spatial dimensions, bath rest frame. No campaign.

Predict smooth compact doublet data on the invariant relaxed bath with
arbitrarily small excess energy and uniform initial field, spatial
gradient and time derivative, strict initial material margins, yet a
later open region with `c_L>1`. Require positive bulk modulus up to the
witness, exact nonlinear evolution, support and conservation checks,
and a uniform estimate over the entire initial slice. Try shrinking
the focal scale while increasing physical travel time. Compare a
subthreshold control. Separate the scalar energy-space stability claim
and reachability from a purely mechanical launch.

## CF1 result · freeze `53fb48f`

**Yes, even at zero charge.** The acoustic cone condition is not
forward invariant under these smallness tests. The pulse starts broad
in extent, with no uniform bound imposed on its higher derivatives.
Neither the material nor the canonical field fronts outrun light in
making the focus. It is the **local longitudinal characteristic of a
material perturbation** that then lies outside the light cone.

### The threshold and the target

Keep `s=1`, velocity, shear memory and heat zero. Both mechanical
sources and their work vanish, pressure is constant, and the
[R1 tangent](AST-CHARGE-SOUND.md) has

    K=1+φ,    c_T²=α/(m+1),    c_L²=(K+b)/(m+1),    b=4α/3.

Thus the upper threshold is `h_m=m−b` for `m=1/2,1`. Set `ψ=ψ_t=0`
identically, an exact reduction by uniqueness. At physical time zero
prescribe `φ=A f(x/ε), φ_t=0`, where `h_1<A<1` and f is the
autocorrelation of a nonzero real radial smooth compact test function
divided by its squared L² norm. Then `f(0)=1`, and its nonnegative
Fourier density has integral one with inversion factors included.
The excess energy is exactly

    E = ε A² ‖∇f‖₂²/2 + ε³ ∫V(|Af|).

It is conserved, as is zero internal charge. The plan is to use the
slice at `−T`, `T=ε^(−1/2)`, as the actual initial data. Only the
reversible scalar equation is solved backwards; no dissipating
material trajectory is reversed.

### Uniform estimates on the long slab

Put `z=−t/ε`, `y=x/ε`, `u(z,y)=φ(t,x)`,
`S=T/ε=ε^(−3/2)`, `μ=εM`, `D=√(−Δ_y+μ²)`. Then

    u_zz + D²u = ε² P(u),     P(u)=g u³−λ u⁵,
    v(z)=cos(zD) Af,          w=u−v.

All constants below are independent of small ε. Fourier positivity
gives `|v|≤A` at **all** times. We also need, uniformly in y,

    |v| + |∇v| + |v_z| ≤ C/(1+z),                 0≤z≤S.       (1)

Here is a direct check to avoid a mass-dependent decay constant.
For `z≤1` use absolute Fourier integration. For `|y|≥z/2`, angular
integration on frequency spheres of radius ρ gives the sinc function
or its derivative for a spatial derivative, both bounded by
`C/(ρ|y|)`. The remaining radial integrals converge uniformly by
Schwartz decay, including multipliers ρ or `√(ρ²+μ²)`. For `|y|<z/2`
the ball `ρ≤2μ` costs `O(μ³)=O(1/S)` or less. Outside it, at each
fixed direction n, the phase divided by z is
`ρ n·y/z ± √(ρ²+μ²)`. Its radial derivative is monotone and bounded
away from zero by `2/√5−1/2`. One integration by parts costs `O(1/z)`:
the reciprocal derivative has bounded variation, as does the amplitude
`ρ² f̂(ρ)` times any of the indicated multipliers, uniformly for `μ≤1`.
This proves (1).

Bootstrap `‖u‖_{H³}≤B`, `‖u‖∞≤B/(1+z)` for a fixed B more than
twice the corresponding free bounds. The product estimate
`‖u^k‖_{H²}≤C_k ‖u‖∞^(k−1) ‖u‖_{H²}` (use
`‖∇u‖₄²≤C‖u‖∞‖∇²u‖₂`) gives
`‖P(u)‖_{H²}≤C_B/(1+z)²`. Zero-data Duhamel therefore yields

    ‖w_z‖_{H²} + ‖∇w‖_{H²} ≤ C_B ε²,
    ‖w‖₂ ≤ C_B ε² z,     ‖w‖∞ ≤ C_B ε².

Indeed the differentiated sine propagators have bounded multipliers,
the undifferentiated one costs at most elapsed time, and
`‖w‖∞≤C‖∇w‖_{H²}` by Fourier Cauchy–Schwarz in three dimensions.
Both bootstrap errors cost at most `C_B ε²(1+S)=o(1)` in the stated
norms. Continuity closes the estimates; bounded `H³×H²` permits
semilinear restart, and differentiated energy estimates propagate
smoothness on this finite slab. No linearization of the potential or
asymptotic scattering assumption is needed.

### Read the solution forward

If f vanishes outside radius R, finite propagation bounds initial
support by `T+εR`. On the entire initial slice, (1) and `H²⊂L∞`
give

    ‖φ‖∞ ≤ C(S⁻¹+ε²),    ‖(φ_t,∇φ)‖∞ ≤ C ε⁻¹(S⁻¹+ε²).

These tend to zero along with E. Initial material speeds have strict
uniform margins; the canonical fronts are always luminal. Throughout
the slab `|φ|≤A+O(ε²)<1`, so the bulk modulus stays positive. Yet
`φ(0,0)=A>h_1`. For each mass the first contact is the earliest
`t∈(−T,0)` with `max_x φ(t,x)=h_m`, by continuity and compact support.
An open supercritical region follows somewhere before time zero.
The exact resting solution remains mathematically defined there;
physical admission fails. In contrast, repeating with `0<A<h_{1/2}`
keeps both cones inside light throughout by the same uniform bound.

### What this says about stability and launches

The [fixed-charge minimizing set](AST-CHARGE-REVIEW.md) can remain
orbitally stable in `H¹×L²` even as this cone test fails. In fact,
choose Q1 parameters with `√(g/λ)<min(1,h_{1/2})` and a binding q.
Take the reviewed radial minimizing rotation. Cut its initial profile
F off smoothly far out to `F_L`, with cutoff between zero and one,
and use velocity `i q F_L/‖F_L‖₂²` at phase zero. This preserves q
exactly. For each fixed ε take L so large that the cutoff evolution
stays uniformly close to the rotation through time T: initial errors
tend to zero in `H³×H²` by elliptic regularity and decay, and smooth
continuous dependence applies on this fixed finite interval. It thus
retains strict margins. Place the real pulse so far away that the two
support balls expanded by T stay disjoint. Their sum is then an exact
solution through focus, with charge q, initially causal and arbitrarily
close to the minimizing set in energy space. Only the added pulse has
vanishing energy; the combined state has energy tending to `I(q)`.
The violation is remote, not a demonstrated instability of the core.

Finally these are prepared incoming scalar data. Starting with zero
fields and rates on the invariant bath gives zero forever. An
[exact mechanical launch](AST-CHARGE-DRIVE.md) must instead generate
the data via the linked density sources while accounting for recoil,
memory, heat and the loaded cone. No such controllability result or
signal experiment from mechanical rest follows from CF1.
