# Independent audit of the matched pure-slip test

## Freeze · AT129

Review [AT129](AMT-OPTICAL-RESIDUAL-TUNED.md) (Git blob
`7c38e9039e0ffcfafa51c01d4bccfc4b58e4e3ad`) from the
[canonical equations](AMT-OPTICAL-RESIDUAL-SPLIT.md#1-separate-responses).
Exact smooth identities on filled rest slices only; no numerical tolerance,
physical run or [relativistic admission](../../.tasks/task-shatter-relativity.md).

1. Recover the acceleration and fourth coefficient directly from the
   momenta, retaining the variable kinetic factor and signed curl term.
   Check the matching derivative, exchange and explicit control.
2. Test both momentum eigenvalues, oblique normals, the loaded bound and
   the cold exterior separately. Check what happens for negative scale.
3. Try to break strictness at a bump maximum, flat edge and exterior.
   Distinguish coefficient support from evolved support. Test the global
   gradient argument without imposing symmetry on the carrier.
4. Reject any inference to other rotational lifts from the first rate
   alone, or from a rest-slice obstruction to physical preparation.

## Verdict · passes in the stated canonical scope

The obstruction is to one smooth longitudinal velocity on the full
slice. It needs neither a uniform time of strict surplus throughout the
bump nor a proof that the loaded cone stays inside the baseline cone.

### Momentum check

Use `a,κ>0` and write `J=π/κ−2a r·d`. Then `W_t=A J` and directly
from the two momentum rates,

    J_t = T+4a A P−M′(B+U)/κ + div(M∇φ) + 2a r·curl(M b).

The last sign comes from `d_t=−curl(M b)`. Independently, the curl
pair contributes `div(A d × M b)` to `H_t`, the scalar gradient pair
contributes `div(M A π ∇φ)`, and the two `H_φ` terms cancel. The flux
is minus the sum inside these divergences. For solenoidal r, expanding
the last curl in `J_t` gives `−M Δr+∇M × curl r`; contraction of the
second term with r gives `∇M·[(r·∇)r−∇|r|²/2]`. This reproduces both
spatial signs in AT129. The azimuthal and meridional curl classes
[remain closed](AMT-OPTICAL-RESIDUAL-RING.md#1-preserve-the-polarization)
because A and M are axisymmetric scalars.

Initially `J=0`, `J_t=T(0,D₀)`, hence `W_tt=A₀ T(0,D₀)`.
Matching implies `A_φ(0,Y)=−4aκ(A+Y A_Y)(0,Y)` by differentiation.
Without matching the quadratic coefficient is **half** the acceleration:
a negative value excludes coverage there; a positive value throughout
the punctured interval gives the [first-rate contradiction](AMT-OPTICAL-RESIDUAL-CARRIER.md#2-a-global-requirement-on-the-longitudinal-rate).

With matching, `π_t(0)=4aκ A₀D₀=2aκ R·d₀` and `b_t(0)=curl R`.
Reversing time and negating r, b and π preserves the equations and
initial data, so `J=O(t³)`, `A=A₀+O(t²)` and `φ=a|R|²t²+O(t⁴)`.
Denote the coefficient of `t²` by brackets. In `J_t` the spatial pair gives

    a Δ|R|² + 2a R·curl curl R = 2a |∇R|²,

since `div R=0`. Thus even large second derivatives cancel. Also
`[U]=0`, `[B]=|curl R|²/2`, `[P]=2a²κ(R·d₀)²`, and `T_Y(0,D₀)=0`
including at zero by smoothness. Integrating twice gives

    W₄ = A₀ [J_t]/12
       = A₀/12 (a T_φ(0,D₀)|R|² + 8a³κ A₀(R·d₀)²
                − M′(0)|curl R|²/(2κ) + 2a|∇R|²).

No unknown kinetic acceleration enters: the correction `A−A₀`
multiplies a cubic J in `W_t`.

### Control and support

For the exponential control `F_φ=−YA`, so `κ=1/(4a)` kills T
everywhere, and `M′(0)=−1`. The momentum Hessian in normalized
variables v is `A I−2c exp(−2φ) v⊗v`, `|v|²=2Y`. Its largest
eigenvalue is A, its smallest `exp(−φ)(1−6cy)>0` for `6cy<1`.
The spatial block is `M I`. With ∇φ an independent first-order
variable, derivatives of undifferentiated φ in the fluxes can be
replaced by this variable; the defining constraint propagates by
the differentiated scalar equation. The φ row has zero principal speed.
For any unit normal n the remaining coupling uses `n×` and the
scalar-to-vector map `s↦sn` on separate blocks, jointly of norm one.
After symmetrization the off-diagonal block therefore has norm at most
`√(AM)` even for mixed scalar and transverse perturbations.

Near zero, `φ<1` and `c(1−φ)exp(−φ)≥2a` by the strict margin.
Concavity gives `√(AM)≤(1−φ)(1−cy)≤1−φ−2aD=q`.
This local support estimate does not enforce `q≤1`: at negative φ
and zero momenta the transverse speed itself is `1−φ>1`.
For the general matched family only a finite auxiliary speed is needed.
Both normalized Hessian blocks start at identity and remain positive on
a sufficiently small closed neighbourhood. Local smooth evolution there
has finite propagation, so a distant exterior stays exactly cold for
short times (also for r by its local rate). This kills the spatially
uniform background at each such time, without fixing the moving front.

### Edge and carrier

Writing `R=f e_θ` gives `|∇R|²=f_ρ²+f_z²+f²/ρ²`. Even at a profile
maximum the angular cost remains. With `M′(0)≤0` and the chosen
`2/ρ_max²>K`, dropping the curl and π costs leaves strictly positive
`12W₄/A₀≥a(2/ρ_max²−K)f²` throughout the open torus. Shrinking the
torus is compatible with weak data: fix its geometry first, then scale
the bump. Flatness gives `R=∇R=0` on the boundary and outside. This
determines the coefficient there, not W at a later time.

Equality forces the longitudinal field and then its first time rate
to vanish at release by the constant and quadratic coefficients.
Half its second rate is curl-free and hence a global gradient on
filled three-space. Its squared norm must equal W₄ pointwise.
The potential is constant on the connected exterior, including the
boundary by continuity. Any departure from that constant attains a
nonzero extremum after subtraction inside the compact closure, necessarily
in the interior, contradicting the sign. No carrier symmetry is needed.

Fixing the first rotational rate alone would allow a change `t³ g`
in r, shifting W₄ by `−2a R·g` even for curl-free g. This observation
does not construct an admissible alternative. The audit concerns the
canonical primitive on the apparatus slice transported under joint
boosts, not drift, a dynamical bath, or a mechanical launch.
