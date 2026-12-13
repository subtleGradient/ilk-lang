# Does the cubic signal survive as light at infinite time?

## Freeze AT231

Apply [AT180](AMT-NULL-DECAY.md) to [AT229](AMT-NULL-TWO-CONE.md)
in transformed variables. Test global weak compact
scattering, the Maxwell projection with an integrable
cubic tail, the [AT230](AMT-NULL-TWO-EMISSION.md)
drive's leading asymptotic energy and its stability.
Distinguish the actual F on both acoustic and light
shells, stationary energy and canonical work. Require
an error estimate for exchange of limits. Analytic only.

## Result · a nonzero part of the work escapes permanently at light speed

For sufficiently small smooth compact data in the
two-clock comparison, the field outside every fixed
intermediate cone separates from the acoustic readout.
For the [AT230 single-rate drive](AMT-NULL-TWO-EMISSION.md)
the asymptotic energy out there is

    δ⁶ ‖M₃,∞‖₂²/2 + O_L(|δ|⁷),      ‖M₃,∞‖₂>0.

The coefficient is nonzero on an open dense set of
smooth profiles in a fixed sufficiently large support
ball. Meanwhile the perturbation energy in every
fixed-radius moving detector tends to zero. This is
emission, not a selected survivor.

### 1. Canonical chart and nonlinear estimates

Use the closed G as variable, not F, so the exact
density is `P_φ+P_χ+I(G)+N(G−h p∧r,p)`. This is
an invertible change of potential on smooth histories.
At fixed G the scalar currents become

    ĵ_φ^μ=j_φ^μ−h P_gauge^μν r_ν,
    ĵ_χ^μ=j_χ^μ+h P_gauge^μν p_ν.

The differences are conserved improvements on the
gauge equation, with zero integrated density by Gauss
for compact data. The gauge displacement D is unchanged.
The total Hilbert stress is unchanged since the
substitution does not use the metric. The two tangent
work densities (subtract both unit shift currents)
differ by `−h D·∇(χ−φ)` in the transformed minus
original order. This is a spatial divergence; the
local difference must not be silently dropped.

Use `U=(ĵ_i⁰−1,∇φ_i,D,b_G)` in constant energy
normalization, writing `M=(D,b_G)` in ordinary units.
The quadratic energy at rest is the direct sum of
two ordinary acoustic and Maxwell energies; positivity
on a small chart follows by continuity. In the original
variables positivity also follows from [AT229](AMT-NULL-TWO-CONE.md#2-regular-first-order-variables).
The wave correction N starts at **fourth total degree**
in cold perturbations because `p∧r` vanishes at
coincident rest. Consequently the only quadratic
terms in the first-order evolution are the separate
pure-clock terms of [AT180](AMT-NULL-DECAY.md#2-first-order-structure-and-the-null-coefficient).
The rest is a smooth flux with at least cubic order.
Gauss and the two gradient constraints are linear
in U and propagate exactly.

For fixed initial radius L and sufficiently small
`ε=‖U(0)‖_H²⁰`, the [AT180 estimates](AMT-NULL-DECAY.md)
give on the full forward interval

    ‖U‖∞+‖∇U‖∞ ≤ C_L ε/(1+t),      ‖U‖_H¹⁵ ≤ C_L ε,
    ‖U(t)−S(t)U_∞‖₂ ≤ C_L ε² (1+t)^(−3/8).

Here S is the free direct sum. To specify the extension:
the top symmetric estimate and interior div-curl
estimate apply blockwise with no source or charge
defect. Simultaneous rotations, translations and
scaling commute with the constraints as there.
Both acoustic blocks have the same rank-one null
cancellation **in their own block**. Use the normal
correction separately in each as in [AT183 §3](AMT-NULL-PUMP-DECAY.md#3-integrability-and-closure);
there is no repeated-speed inversion or quadratic
cross term. The new differentiated cubic terms through
order 15 cost `C M_low² E₂₀` in the AT180 notation
by putting two lower factors in the commuted pointwise
bound, with at most one extra derivative on the high
factor. Thus the same corrected forcing bound and
bootstrap with top exponent at most `1/16` apply.
Support propagates within the unit cone by AT229;
smallness keeps the entire history inside that chart.
Both tangent work integrals over any radius R ball
are at most `C_L R³ ε²/(1+t)²` by quadratic vanishing.

### 2. An integrable Maxwell error, uniform to infinity

Use the rate drive `χ_t=1+δ f` with all other entries
at rest initially, including F and G. Let U₁ be the
free first variation. Uniformly for bounded smooth
profiles in H²⁰ at fixed L, `ε≤C_L |δ|`. Duhamel
on the uncorrected full system in H¹ gives

    ‖U−δ U₁‖_H¹ ≤ C_L δ² log(2+t).

Indeed the initial chart error is quadratic and
`O(U)∂U` in H¹ costs at most `C_L δ²/(1+t)`
by §1 and H² control. This is not a claim of a
uniform quadratic H¹ remainder at infinity.

The Maxwell equation in these variables is

    M_t=L_M M + ∂·[C₃(U,U,U)+O(|U|⁴)]

where `L_M` is free Maxwell, ∂· includes the constant
curl matrices and C₃ is a fixed trilinear flux.
In particular its entire nonlinear forcing in L²
is bounded by `C_L |δ|³/(1+t)²`, giving a scattering
tail `C_L |δ|³/(1+t)` for this block. Subtracting
the cubic term evaluated on `δ U₁` costs at most

    C_L |δ|⁴ log(2+t)/(1+t)²

in L². In each product put the difference or its
first derivative in L², the other two linear or
nonlinear entries in the pointwise bounds, also for
one differentiated low factor. The quartic remainder
costs `C_L |δ|⁴/(1+t)³`. These estimates justify
integration to infinity before taking δ small.

At cubic order `M₃=(E₃+P,b₃)` in [AT230 notation](AMT-NULL-TWO-EMISSION.md#1-first-independent-field-coefficient),
not `(E₃,b₃)` throughout the acoustic source. Its
data are zero and its source is the stated free
cubic flux. Since `‖P‖₂≤C_L/(1+t)²` it has the
same limit as the field coefficients after inverse
free evolution. By unitarity,

    ‖M_∞−δ³ M₃,∞‖₂ ≤ C_L |δ|⁴.

### 3. Nonzero escape and work on the two shells

The [AT230 moment](AMT-NULL-TWO-EMISSION.md#2-a-transverse-null-plane-moment)
has nonzero transverse second derivative on an open
patch O of directions and bounded retarded interval I.
The compact retarded integral bounds are uniform on
its closure after shrinking. P vanishes on that light
patch at large T. With `Ω_T={x=r n:n∈O,T−r∈I}`,

    lim ∫_{Ω_T} |M₃(T)|² dx
       = 2/(4π)² ∫_{O×I} |Π_T A″|² dω dτ > 0.

Here Π_T means transverse projection, not time.
The radial Jacobian cancels both inverse-radius
factors. Thus `‖M₃,∞‖₂` is strictly positive. Its
cubic dependence on f is continuous by §2 and
polarization. Along a line in any direction with
known nonzero coefficient the vector polynomial
has nonzero top coefficient, hence at most three
zeros. This proves openness and density for the
coefficient test, not a common amplitude cutoff
near its zero set.

For `1/√3<ν<1`, free constrained acoustic energy
outside `|x|≤νT` and free Maxwell energy inside go
to zero by [AT184's shell argument](AMT-NULL-ESCAPE.md#3-energy-allocation-perturbations-and-scope).
Scattering transfers the result to quadratic energies.
Higher energy terms vanish in L¹ by pointwise decay
and the uniform L² bound. The improvement difference
also vanishes in L¹ by Cauchy–Schwarz on the two
regions since D and the clock gradients separate.
Hence the limiting exterior relative energy is
`‖M_∞‖₂²/2`, giving the expansion in the result.

For the actual unshifted readout one has in L²

    (E_F,b_F)=(D,b_G)+(h ∇(χ−φ),0)+o(1).

Indeed the electric inverse correction is cubic and
the remaining wedge terms quadratic. Thus on the
light shell F captures the independent wave; on the
sound shell it can remain visible at **first order**
without adding a second copy of that work. The
conclusion uses the same exterior rest apparatus
under joint boosts. It leaves strong, broad and
post-breakdown histories outside the result. Analytic
deduction after `656a1ee`.
