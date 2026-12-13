# Does the PP velocity test survive independent reconstruction?

## Freeze · AT48 review

Review [AT48](AMT-ENTROPY-VELOCITY.md) (working blob
`9460927ccd05c20c4505ebfe92ae44efd139275f`). Check the pinned
primary definitions, units and signs before attributing any velocity
bridge to the source. Reconstruct the [AT47](AMT-ENTROPY-COMMUTATOR.md)
central coefficient and differentiate the exact boosted slots and
projected gradients. Reject the witness if regular frame or potential
terms can cancel the first nonzero mismatch. Independently intersect
the two rest symbols on a free interval; seek a nonzero common
finite-energy transverse mode, testing both orientations, zero
frequency, longitudinal data and a coincident-speed control.
Exact identities and Taylor coefficients only; any missing premise
limits the verdict. Mathematical falsifiers under [admission](../../.tasks/task-shatter-relativity.md),
no physical run or admission decision.

## Verdict · both exclusions hold for the proposed identification

The central contradiction needs neither a mechanical field equation
nor a global Clebsch chart. The free-wave contradiction needs the
specified mechanical tangent, but no particular drive. Neither rules
out a separate internal velocity. These are necessary curl tests;
passing one would not construct a lift.

### What the primary texts supply

At [upstream 02617fb](AMT-CHANNELS.md#source-and-assumption-ledger),
[PP 101–112](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L101)
calls the sum macroscopic and explicitly takes the flat spatial
derivative. [PP 164–192](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164)
separately names the metric rest velocity and orthogonal slip. Equating
the sum in a fixed bath with transport of AT47 labels is a substantive
extra assumption. In physical units write `v_phys=grad h+V+R`.
With `x'=x/(c t_p)`, `t'=t/t_p`, `e=αV/c`, `r=αR/c`,

    curl' r = α t_p curl R = b,
    α curl' (v_phys/c) = curl' e + b.

These are minus the corresponding lower mixed and spatial skew
entries for e and b. Dropping primes, closure of the displayed
matrix gives `−b_z,t+∂x e_y−∂y e_x=0`, whereas
[PP 1848–1872](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1848)
prints the opposite induction sign in weak defect-free vacuum.
[L6 4708–4712](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4708)
takes the wave equation as a hypothesis. For either matched curl pair
`b_t=σ curl e`, `e_t=−σ curl b`, the bridge demands
`α curl v=b+σ b_t`. With zero mechanical curl, the flat solution is
`b(t)=exp(−σ(t−t₀)) b(t₀)`, including the growing sign. No choice
of regular exact part or its rate changes zero initial data.

### Central check without a moving-frame induction assumption

For [AT47's jets](AMT-ENTROPY-COMMUTATOR.md#3-exact-early-time-shape-jets),
the `t² S,t³ T` shape terms paired with the integrated relaxation
give `[S,−T/4]+[T,−S/3]=[S,T]/12` in units of `1/τ`;
the iterated S term commutes. To quadratic spatial order,
`[S,T]₁₂=(2ε)(2δ x²)` and the leading squared density increment
is `ε² t⁴` at the origin. Thus `J₁₀=C x² ẑ+O(|x_vec|⁴)`,
`C=κ ε³ δ/(3τ)`. The displacement rate `−curl H` gives
`d₁₁,y=2Cx/11+O(|x_vec|³)`. The electric correction `J₁₀×a`
is cubic, so `curl E(t,0)=(2C/11)t¹¹ ẑ+O(t¹²)`.
Integrating lab closure gives `b(t,0)=(C/66)t¹² ẑ+O(t¹³)`.
Either profile reversal changes both signs; κ zero removes the source.

In the [AT45 convention](AMT-ENTROPY-EXCHANGE.md) `K_i0=E_i`,
`K_ij=−ε_ijk b_k`. Contract K with the rotation-free spatial legs
`X_i=(γv_i, e_i+γ²v_i v/(γ+1))` (here `e_i` are Cartesian
unit vectors) and `u=γ(1,v)`:

    E* = γ(E−v×b) − γ² v(v·E)/(γ+1),
    b* = γ(b+v×E) − γ² v(v·b)/(γ+1).

At the center `v=0`, `∂j v_i=diag(2εt,0,0)` during the drive.
There `b*=b` and **exactly**

    curl E* − curl E = b div v − (b·∇)v = 2εt (0,b_y,b_z).

Thus even the first derivative of the boost cannot affect order
eleven. The rotation-free spatial connection vanishes there
(derivatives of the legs are purely temporal). Rotating the triad
requires the corresponding connection; differentiating rotated
components alone would introduce a spurious curl.

For any smooth f, `X_i f=∂i f+v_i ∂t f+O(|v|²)` near the event.
Antisymmetrizing its projected derivative there adds only
`(∂i v_j−∂j v_i)∂t f=0`. The product rule for `λ Dβ` leaves
precisely the spatial wedge. This handles arbitrary finite potential
rates, even with nonzero individual gradients. The bath velocity's
curl is zero too. No term balances the nonzero order-eleven curl
against the order-twelve wedge. This argument uses smooth right jets,
not existence of an AT47 evolution or flat induction in a varying frame.

### Common spectrum on an open free interval

At cold rest `L−I` starts quadratically and `h²[A,B]` at least
quartically in perturbations. Field stress has no linear part.
From [AT36](AMT-ENTROPY-CURRENT.md#4-front-and-release-controls),
apply `∂t+ν` to momentum, `ν=1/τ`. Twice the divergence of the
deviatoric symmetric velocity gradient is
`Δv+grad div v/3`; curl kills both gradient terms. For
`ω=curl v`, `c_T²=α/(m+1)`, the mechanical symbol at `k=|ξ|` is
`P(D)=D²+νD+c_T² k²`, `D=∂t`. Maxwell gives `Q(D)=D²+k²`
on b, hence also on `αω=(1+σD)b`.

On any compact annulus away from zero, multiply `P−Q` by
`−νD−(1−c_T²)k²` and use Q. The result on ω is

    [ν² k² + (1−c_T²)² k⁴] ω̂ = 0.

The multiplier is strictly positive for finite positive τ, even
at equal speeds. Applying `1−σD` to the remaining bridge likewise
gives `(1+k²)b̂=0`. Zero curl and zero divergence then kill e
and the transverse part of v there. The argument is distributional
in time; no temporal Fourier transform or infinite free history is
needed. L² excludes support only at ξ zero. Uniform modes outside
that class and independent stress or reference-shape data are not
excluded by this calculation.

As a control, setting `ν=0` **and** `c_T=1` makes the symbols
identical: a transverse Maxwell packet supported in an annulus
admits `v̂=iξ×(1+σD)b̂/(α k²)` satisfying both wave equations
and the curl bridge. Changing only one parameter does not suffice.
Longitudinal mechanical data with zero skew fields pass the curl
test at the original parameters. Neither control asserts the full
PP load or potential constraints. The exclusion concerns signed
first variations of transverse velocity and skew fields, not a
nonlinear classification of all material motion.
