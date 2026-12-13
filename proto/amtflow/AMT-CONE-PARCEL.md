# Can a charged material current survive sublight energy evacuation?

## Freeze AT279

Contract the exact [flat PP current](AMT-CONE-TRACE.md)
with the material axis, retaining skew, acceleration
and rotation. Test whether a nonnegative parcel
current follows under projected solenoidal slip.
Compare its transport under [charged drift](AMT-CONE-DRIFT.md)
with the [AT139 interior bound](AMT-CONE-INTERIOR.md).
Quantify any necessary source, vacuum defect and
domain assumptions. Do not assume finite total
parcel number without checking it. Analytic only.

## Result · no global charged-drift history without a parcel sink

Under the [AT137 future bounds](AMT-CONE-LAUNCH.md)
and `|w|²≤C(1−q)` with fixed finite C, any
nonzero flat PP history must destroy a positive
amount of the scalar current derived below. If
its divergence is a locally finite signed measure,
the total negative part after almost every initial
cut is at least the entire parcel content on that
cut, **including when that content is infinite**.
This is not an extra conservation postulate.
Projected solenoidal slip with zero wedge–vorticity
contraction gives precisely the forbidden conserved
case on regular load. The argument needs neither
a compact exterior nor an inverse-time decay rate.

### 1. Contract before imposing the slip condition

Set `P_c=c=1` and use dimensionless lengths so
the spatial wedge Ω incorporates the source time
unit. The [raised current](AMT-CHANNELS.md#force-energy-and-moving-faces)
is `J=S+α(u∧V−Ω)` with `V·u=0`, `Ω^{μν}u_ν=0`.
On a differentiable loaded region use `D_u=u·∂`,
`a=D_u u`, `Θ=∂·u`. Then

    u_ν ∂_μ S^{μν} = −D_u e−(e+p)Θ,
    u_ν ∂_μ (u∧V)^{μν} = ∂·V−a·V = div_rest V,
    −u_ν ∂_μ Ω^{μν} = Ω^{μν} ∂_μ u_ν = Ω^{μν} ω_{μν}.

Here `div_rest` projects the derivative with
`Id+u⊗u♭`, and ω is the doubly projected
antisymmetric derivative `∂_[μ u_ν]` with the
one-half convention. The last contraction sums
both index orders. No identification of Ω with
ω is used. In particular setting the spacetime
divergence of V to zero would miss acceleration.

For `e=1−q`, `p=e/q`, the positive integrating
factor is fixed up to normalization:

    n=√(1−q²),       dn/de=q/n=n/(e+p).

Thus with `j=n u` on load and zero on vacuum,

    ∂·j = α (q/n) [div_rest V + Ω^{μν} ω_{μν}].           (1)

The name parcel refers to this specific derived
quantity, **not** a count of underlying medium
particles or a claim of zero material occupancy
at q one. In particular no new history field
is required. The [AT278 example](AMT-CONE-NULL-BIRTH.md)
has zero Ω and fails the first condition locally.

### 2. What crosses the vacuum boundary?

Use `m=S⁰ⁱ` and `μ=ρ+p`. Then exactly

    (j⁰)²=q μ,      jⁱ=q m_i/j⁰     on load,
    (j⁰)²≤2ρ,       |j_sp|≤√(2C ρ p).

Indeed `qμ=qρ+e≤2ρ` and `|w|²≤C e≤C p`.
The first estimate ensures local integrability
without any global L¹ requirement for j. For
rough data (1) on open load need not describe
the full distribution at vacuum. Count any such
defect in the divergence, rather than deleting it.

One sufficient no-defect class is locally C¹,¹
symmetric tensor and C¹ skew with classical
conservation on load. In fact q is then locally
C¹,¹ as well: the symmetric metric determinant
in inertial coordinates is `−1/q²` and it is
reconstructed by adding the background and lowering
S. This uses the physical algebra on `0<q≤1`
with the ordinary unloaded value at vacuum.
The nonnegative C¹,¹ scalar `qμ` has locally
Lipschitz square root: Taylor in the negative
gradient direction on a slightly larger compact
box gives `|∂(qμ)|≤C₀√(qμ)` near its zeros,
and away from zero the conclusion is immediate.
For each component of `q m`, its absolute value
is at most `qμ`; apply the same derivative bound
to `qμ±q m_i` to get `|∂(q m_i)|≤C₁ j⁰`.
The quotient rule therefore bounds derivatives
of j on load uniformly on compact boxes. The
zero extension is continuous and locally Lipschitz
by restricting to segments and their open loaded
intervals. Its weak derivative vanishes almost
everywhere on the zero set. Hence (1) extended
by zero there supplies the whole divergence in
this class. The global test below also works
directly for weak currents with a specified
distributional divergence, without this smoothness.

### 3. The flux cannot carry parcels to infinity

The [AT139 evacuation](AMT-CONE-INTERIOR.md) alone
does not estimate a growing-volume integral of
`√ρ`. Instead use its [AT137 inputs](AMT-CONE-LAUNCH.md#3-keep-the-pressure-term)
on a fixed bath line, writing r for distance to it:

    ∫_{t>0,r≤R} ρ dx dt ≤ K R,        ∫_{t>0} p/r dx dt < ∞.

These hold with the stated finite energy, pressure
and one-sided launch hypotheses there. For smooth
radial `χ_R` equal to one through R, zero outside
2R, decreasing with radius and `|∇χ_R|≤c₀/R`,
the total absolute transport error satisfies

    ∫_{t>0} |j_sp·∇χ_R| dx dt
       ≤ (c₀√(2C)/R) (2KR)^(1/2)
                       (2R ∫_{t>0,r>R} p/r dx dt)^(1/2)
       → 0.

This is where the charged identification matters:
it supplies the extra square root of pressure.
No estimate on total outgoing skew momentum enters.

For fixed R, `N_R(t)=∫χ_R j⁰ dx` is nonnegative
and square integrable on the future time axis by
Cauchy–Schwarz, `(j⁰)²≤2ρ` and the first residence
bound. It therefore tends to zero along some late
ordinary slices. If `σ=∂·j` is a locally finite
signed measure, the tested balance gives a locally
BV representative with

    N_R′ = ∫χ_R dσ + ∫j_sp·∇χ_R dx

as time measures. Integrate from an ordinary
slice t₀ to those late slices. Discard positive
production to obtain

    N_R(t₀) ≤ ∫_{t>t₀} χ_R dσ⁻ + transport error.

Use an increasing sequence of dyadic radii and
a common full-measure set of t₀, so no endpoint
atom ambiguity occurs. Monotone convergence gives

    ∫ j⁰(t₀,x) dx ≤ σ⁻({t>t₀}).

In particular nonnegative divergence forces zero
load almost everywhere. With zero projected slip
divergence and no vacuum defect this gives a
quantitative required negative integral of
`α(q/n) Ω:ω` (negative part, not net sign).
It excludes an everywhere nonnegative contraction,
including a nonnegative multiple of the material
vorticity as wedge. The comparison is specific to
the signed convention of (1).

All directions and detector lines belong to the
joint launch apparatus. The result does not cover
an independently drifting axis, uncontrolled weak
defects, or different exchange terms from a
connection. A necessary negative contraction is
not a derivation of a viable torque mechanism.
Analytic deduction after `b55a1ed`.
