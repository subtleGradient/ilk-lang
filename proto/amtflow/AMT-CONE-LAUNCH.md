# Can a single launch trace pay for the whole future tube?

## Freeze AT137

Use [AT136](AMT-CONE-RESIDENCE.md) with first-index
conservation through the initial slice and no backward
extension. Keep the two mixed slots distinct. Test a
finite initial momentum measure, then a one-sided radial
pairing condition without global future skew bounds.
Require a quantitative total future estimate and clarify
which physical preparations imply the trace assumption.
Analytic only.

## Result · only incoming radial momentum at launch needs a budget

For the flat PP current the logarithmic future estimate of
[AT136](AMT-CONE-RESIDENCE.md) improves to a finite total
under a one-sided initial trace condition. There is no
global bound on either mixed slot at later times. The launch
term uses **momentum density**, not energy flux.

### 1. Boundary condition and estimate

Use the same `E,ρ,p,m,S` as AT136, with the energy bound
and slab pressure integrability extending to time zero.
On the forward half-space assume local integrability of
the whole J up to the launch and weak first-index conservation
with initial normal trace `(ρ₀,j₀)`:

    ∫_{t>0} J^μν ∂μ ψ_ν dx dt
        = −∫ ψ₀(0) dρ₀ − ∫ ψ_sp(0)·dj₀

for smooth compact tests. Here ρ₀ is a finite positive
measure of mass at most E and j₀ is a locally finite
vector measure representing `J⁰ⁱ`. This is the
[first-index convention](AMT-CHANNELS.md#force-energy-and-moving-faces).
For the path c write `n₀=(x−c(0))/|x−c(0)|` off its
initial center, zero at that point. Require

    B_in = (n₀·j₀)⁻(ℝ³) < ∞,

the total negative variation of the signed radial measure.
Any finite total variation of j₀ suffices. For `|c′|≤v<1`,
`V=∫₀^∞ |c″| dt<∞`, the result is

    ∫₀^∞ ∫_{|x−c(t)|≤R} (ρ+p) dx dt
        ≤ C R [E(1+V)+B_in]/(1−v)²,
    ∫₀^∞ ∫ p/|x−c(t)| dx dt ≤ C [E(1+V)+B_in].

The second bound needs no inverse sublight margin. These
are integrated detector bounds, not pointwise decay rates.

### 2. A cutoff that does not charge outward momentum

For `L≥R` use the [AT136 radial derivative](AMT-CONE-RESIDENCE.md#2-a-bounded-test-with-positive-pressure-weight)
but shift the primitive:

    F(s)=−∫_s^∞ f′(r) dr,      −3L≤F≤0.

Let χ be a nonnegative squared time bump, one from zero
to L and zero from 2L on, with the same scaled derivative
bounds. First test with the full spacetime gradient of

    Φ_n=χ(t) F(|x−c(t)|) ζ(|x−c(0)|/n),

where ζ is smooth nonincreasing, one through radius one
and zero past two. At fixed n the weak identity extends
to this C¹,¹ test by smoothing, since the Hessians are
locally bounded and the boundary first derivatives converge
uniformly. The bulk contraction is symmetric, independent
of skew. At launch its boundary contribution is

    −∫ ∂t Φ_n dρ₀ − ∫ ∇Φ_n·dj₀.

The first term is at most vE because the spatial cutoff
is fixed and `χ′(0)=0`. In the second the gradient is
radial with coefficient

    f′ ζ + F ζ′/n ∈ [0,1+3L‖ζ′‖∞/n].

At the center the gradient is zero. Both signs in the
product derivative matter. A cutoff applied to the
unshifted positive f would also charge outgoing momentum
on its outer annulus. Here the boundary expression is
bounded above by `vE+(1+3L‖ζ′‖∞/n)B_in`.

Pass n to infinity at fixed L in the bulk by integrability
of `ρ+p`. This uses only an upper bound on the boundary
expression; no unweighted integral of j₀ is taken. With
`s=|x−c(t)|`, the resulting bulk expression is exactly the
[AT136 moving identity](AMT-CONE-RESIDENCE.md#3-control-the-mixed-slots-without-a-dominant-energy-assumption)
with F replacing f, now **at most** `vE+B_in` rather than
zero. In particular it is the initial `J⁰ⁱ` that enters,
even though `J⁰ⁱ+Jⁱ⁰=2m_i` in the bulk.

### 3. Keep the pressure term

With `h=Δf`, `b₀=(1−v)²/8`, the AT136 bounds leave

    b₀/R ∫₀^L ∫_{s≤R} (ρ+p) + (1/12) ∫₀^L ∫ p h
        ≤ C E(1+V)+B_in.

The outer Hessian error costs `15ρ/L` for at most 2L
units of time. The cutoff-derivative terms remain bounded
since `|F|≤3L`, independently of L. On `s≤L`,
`h≥1/max(s,R)`. Send L to infinity using this lower
bound on the expanding domains, then send R down to zero
in the pressure integral by monotone convergence. This
proves both claims.

### 4. Source interpretation

Compact locally integrable launch currents or absolutely
integrable momentum tails meet the extra trace condition.
So do tails with only integrable incoming radial part.
It is not implied by a finite energy integral alone. For
example on a supplied rest slice an electric skew slot of
size proportional to a slip decaying like `|x|⁻²` has
integrable squared load but need not be integrable itself.
For a solenoidal example take a curl of `e_z×x/|x|²`
cut off smoothly near zero; outside the cutoff its radial
component is `2 cos θ/|x|²` with both signs. Scale down
to stay subcritical, take other velocities zero and use
the [PP slip load](AMT-CHANNELS.md#L77). This is a slice
example about integrability, not an asserted solution.

The estimates apply in a frame with the specified launch
and trace; the incoming radial condition must be checked
for the chosen observer and detector. They do not preclude
instantaneous peaks of summable duration, establish a
regular solution, or extend to a different symmetric
stress without rederivation. Analytic deduction after
`3294484`.
