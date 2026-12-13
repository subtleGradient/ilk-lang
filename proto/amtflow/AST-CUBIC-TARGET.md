# Can material motion alone approach one chosen scalar ground state?

## Freeze CP4 · explicit inverse drive, not discovery

Use bounded C3 with `g=M²`, `λ=8M²`, one sufficiently small positive
M and one sufficiently long finite relaxation time, fixed before
accuracy is varied. Start at zero fields and rates, unstrained cold
rest. Use a known [radial scalar minimizer](AST-CHARGE-REVIEW.md)
as an **inverse control target**. Test an interpolating path to phase
`−π/2`, positive angular velocity, with nonpositive second field
source in the `∂tt−Δ` equation. Predict that a two-harmonic density
wave can realize the required moments in the rapid oscillation limit.
Require arbitrary scalar energy accuracy at fixed law, smooth compact
mechanical preparation, compatible labels and causal material domain.
Budget heat, memory, work, holding time, cutoff and force cost. Check
whether one can enter the conditional orbital estimate without taking
the previously deposited heat to zero. No prescribed scalar data,
physical launch or inference of natural formation.

## CP4 result · targeting one standing cycle is possible

For a sufficiently small fixed field mass and sufficiently slow fixed
relaxation, smooth mechanical actuators can approach a **particular
standing scalar minimizer** in `H¹×L²` before the controlled dwell.
At actual release the guarantee is proximity to the minimizing set
with arbitrarily small recoverable material error. The heat already created is
not driven to zero. The preparation explicitly uses the profile and
frequency being targeted. It is the opposite of a blind search.

### 1. A path respecting the one-sided source

Use `y=Mx`, `z=Mt`, `c=1` in the bath. Choose a positive radial
minimizer F at any strict binding charge for the unit-mass potential
of [Q1](AST-CHARGE.md). With `Ω` its angular frequency,

    −Δ_y F+(1−Ω²)F−F³+8F⁵=0,
    125/128 < Ω² < 1,             0<F<1/√8.

For the scaled potential the physical frequency is `MΩ`, charge
scales by `M⁻²`, energy by `M⁻¹`. These follow by changing variables
on **all** competing data with physical rates M times the scaled rates,
so minimization and strict binding survive. No change of M with
requested accuracy is needed.

On `0≤z≤T=3/Ω` set `s₀=z/T` (not proper density). Use the auxiliary
field path `U₀=F(a,−b)` where

    a=3s₀²(s₀−1),        b=3s₀²−2s₀³.

It starts at zero with zero rate and ends at `(0,−F)` with rate
`(ΩF,0)`. Define `r²=a²+b²` and

    K=Ω²+F²(1−r²)−8F⁴(1−r⁴).

By the profile equation the required scaled source in
`∂zz U−Δ_y U+(1−|U|²+8|U|⁴)U` is
`F(a″+Ka,−b″−Kb)`, with primes in z. In particular the second
component has the sign a fourth power can supply. Indeed `0≤b≤1`,
`|a|≤4/9`, `r⁴<2`, so `|K−Ω²|≤1/4`, and

    T² (b″+Ω²b) = 6−12s₀+27s₀²−18s₀³ ≥ 3,
    T² (b″+Kb) ≥ 3−9/(4Ω²)>0.

Both field cosines stay positive along this path. Define bounded
functions

    C₃=−(a″+Ka)/cos(Fa),          C₄=(b″+Kb)/cos(Fb).

`C₄` is uniformly bounded away from zero. The path is a way to
compute the actuator, not a constraint on the true wave solution.

### 2. Realize both moments with a single compatible density

Put `p=(M²F)^(1/4)`. At each slow point seek zero-mean lab density
increment in fast phase θ,

    d=p B cos θ + p² C cos(2θ),
    mean(d³)/3=p⁴ C₃,          mean(d⁴)/4=p⁴ C₄.

After division by `p⁴`, the left sides are exactly

    B² C/4,          3B⁴/32 + 3p² B² C²/8 + 3p⁴ C⁴/32.

At p zero take `B=(32C₄/3)^(1/4)`, `C=4C₃/B²`. The Jacobian
in B,C is nonsingular there. The compact range of `(C₃,C₄)` with
strictly positive C₄ gives a common small-p branch with smooth bounded
coefficients by implicit inversion, or strict monotonicity in B
near this root after eliminating C. Choose M small once so the
whole pulse lies on this branch with a strict material margin.
In particular `|d|≤const √M F^(1/4)`. This is not the small-charge
limit; the chosen physical state is large in extent.

Multiply the fast primitive `P=p B sin θ+p² C sin(2θ)/2` by a
smooth slow cutoff ζ in space and time, between zero and one, equal
to one on increasing interior boxes and away from shrinking endpoint
intervals, zero outside a compact spatial set and near both endpoints.
Use exact labels

    (x₁+ζ(z,y)P(z,y,kx₁)/k, x₂, x₃).

As in the [actuator audit](AST-CUBIC-ACTUATOR.md), the lab density
is the first diagonal derivative, not a separately imposed variable.
For each fixed cutoff, `n=1+ζd+O(k⁻¹)`, `v₁=O(k⁻¹)`,
`v₂=v₃=0` and `δ=n√(1−|v|²)−1=ζd+O(k⁻¹)`. The exact total
label excess is zero. Choose k **after** the cutoff so all derivative
errors in the label gradient and velocity are bounded in absolute
value by `√M F^(1/4)` on its support. This is possible on each
compact set since F is strictly positive. It does not bound second
label derivatives. The map is invertible, v timelike, and the
initial and terminal labels and velocities are exactly those of rest.

### 3. Convergence of true fields, including gradient energy

First consider the averaged equation with the two moments multiplied
by `ζ³,ζ⁴`. For ζ one its zero-data solution on the slab is precisely
U₀. The cutoff source error evaluated on U₀ tends to zero in
`L¹_z L²_y` since it is dominated by a constant times the exponentially
decaying F. It also tends to zero in `L¹_z L∞_y` by uniform spatial
decay and the shrinking time layers. The massless retarded wave kernel
in three space dimensions, treating lower terms as sources, gives
sup-norm convergence by Volterra Gronwall up to first unit deviation
from U₀. This closes the value bootstrap. Energy estimates with
bounded Lipschitz coefficients then give convergence in `H¹×L²`.

Next fix one such cutoff. In scaled variables `K_f=k/M` is the
fast wave number. At the averaged solution the true source minus
the averaged one is a finite sum `A_j(z,y)exp(ijK_f y₁)`, `j≠0`,
plus `O(k⁻¹)` in both sup and L² norms from exact proper density.
The smooth compact amplitudes and their fixed derivatives are bounded
independently of k, not necessarily independently of the cutoff.
The factor `M⁻²` in the scaled source is fixed. For the oscillatory
sum the [spherical integration by parts](AST-CUBIC-ACTUATOR.md#L126)
gives a retarded field of sup norm `O(1/K_f)`: at radius ρ integrate
in direction cosine against `exp(ijK_f ρ cos θ)`, paying `1/(K_f ρ)`
and an integrable angular derivative of the amplitude. The wave
kernel supplies ρ. Repeat the same bounded-value bootstrap. Smooth
continuation on this fixed finite slab follows by differentiating
the wave equation at fixed k.

For energy, each oscillatory forcing and its time derivative have
`H⁻¹_y` norm `O(1/K_f)` by writing the exponential as a spatial
derivative divided by `ijK_f`. Integrate the linear Duhamel expression
for the energy variable `∂z U+i√(1−Δ_y) U` once in time. Both endpoint
terms and the integrated derivative gain the inverse Klein–Gordon
operator and hence cost `O(1/K_f)` in L². The proper-density error
uses the ordinary L¹L² estimate instead. Remaining nonlinear differences
are bounded by the field difference in L² uniformly in k, since the
sources use no field derivatives. Gronwall proves convergence including
gradient energy. Taking cutoff errors small and then k large gives
arbitrary accuracy at the fixed M also in physical units. No material
homogenization or linearization of the self-interaction was used.

### 4. Fixed heat budget, actual release

The motion is realized by the [reciprocal mechanical force](AST-CUBIC-PREP.md#1-compatibility-and-forcing)
including stress gradients and field reaction. Its temporal component
is mechanical power. In particular the rapid spatial oscillations
can cost large force; there is no uniform actuator bound as accuracy
increases. The initial state is not prescribed on any interior patch.

There is an accuracy-independent bound on the heat and elastic
remainder at the end of the motion. To see it, choose k also so that
particle excursions in y are at most one. Let
`W(y)=sup_{|y′−y|≤2} F(y′)^(1/4)`, bounded and square integrable by
exponential decay. The shape input differs from I along each path
by `O(√M W)` using the label and velocity bounds. For `ν=1/τ`
with `νT/M≤1`, the smooth proper-time memory equation gives

    |γ−I| ≤ C (νT/M) √M W,         0≤χ≤C (νT/M) M W².

These are pointwise along initial labels. They follow from Gronwall
for the metric and the quadratic heat source, independent of spatial
derivatives of strain. Shape remains near I throughout, so the
[all-direction cone bound](AST-CUBIC.md#all-directions-including-anisotropic-material)
applies after choosing M small. At terminal identity the shear energy
is quadratic in `γ−I`. Integrating in label volume `M⁻³ d³y` gives
a total residual `O_M(ν)`, uniformly in the preparation accuracy.
Pick ν positive once so this and the pointwise heat are small with
slack, also relative to the fixed scalar binding gap. No heat is
removed. Net lab work is field energy plus the material remainder,
not a bound on gross work or peak forcing.

To obtain arbitrary recoverable accuracy hold identity labels as in
[CP3](AST-CUBIC-HOLD.md). During this controlled dwell the fields
evolve autonomously. A long dwell cannot be justified by assuming
the approximate wave has the exact target phase forever. Instead
use [scalar orbital stability](AST-CHARGE-REVIEW.md): data sufficiently
close to the chosen minimizer stay as close as desired to the **set**
of minimizing data, regardless of dwell duration. Smooth compact
scalar data continue through each finite dwell by [CP2](AST-CUBIC-RELEASE.md).
The required hold to reduce shear and its derivatives may grow with
k. The holding force does no work. A sufficiently short final smooth
taper at these fixed finite scales preserves the margins, scalar
accuracy to the set and small mechanical error by local continuity.
This gives arbitrary accuracy to the chosen phased data **before**
holding and to the minimizing set at actual release. Neither exact
phase nor the same minimizer after a long hold is implied.

### 5. Match to the conditional tracking test

For clarity, the [CT2](AST-CUBIC-TRAVEL.md) initial error there
included all heat. Here put `h=∫nχ` and use
`D=B_total−E_scalar−h` as in CP3. Set

    b₀=D(0)+|E_scalar(0)−I(q)|+|Q(0)−q|

at true release. Keep `h(0)` and the heat supremum small but not
vanishing as `b₀→0`. Under the CT2 material-regularity hypotheses,
the compensation estimate uses `h(t)−h(0)` for integrated production.
For fixed τ it bounds `∫d²` by
`C[D(0)+D(t)+h(t)−h(0)]`. The fixed-charge lower bound gives

    D(t)+h(t)−h(0) ≤ C b₀+C|Q(t)−Q(0)|
                    ≤ C b₀+C ε_material ∫d².

Choose the material gradient and amplitude smallness for this fixed
law. In this absorption the heat flux error `χv` needs only a small
fixed `‖χ‖₃+‖χ‖∞` in the compensation step **before** dividing by
ν, as in CP3. The small coefficient in the torque estimate depends
on density smallness, not on the heat integral. Absorption closes
the bootstrap, keeping the scalar distance to the minimizing set
uniformly small on such intervals. For the CT3 center estimate the
total energy outside a core includes predeposited heat: set the
desired fraction and speed tolerance **before** choosing ν, or
retain the corresponding residual error. No uniform propagation of
small material gradients after taper is proved.

This is a target-specific construction for a standing state. It
does not explain a selected frequency, spatial spin, natural assembly
from noise or global nonlinear persistence. Analytic result after
`5c87fda`.
