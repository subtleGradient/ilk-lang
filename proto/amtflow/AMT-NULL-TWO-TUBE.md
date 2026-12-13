# What transverse resolution does a weak moving core require?

## Freeze AT246

Extend the [sonic cost](AMT-NULL-TWO-SONIC-ORBIT.md)
to straight tubes with no speed assumption along
their axis. Test transverse dilation, the exact
exceptional pressure remainder, electromagnetic
longitudinal components and frequency localization.
Seek a quantitative necessary scale for positive
time-average residence, without assuming all energy
stays tight, small derivatives or an axial period.
Check both weak actions. Analytic only.

## Result · a speed-independent frequency cost for partial residence

For any Lipschitz path `y(t)=q(t)n` along a fixed
line, take a ball of radius R on each bath slice.
Use [AT236 variables](AMT-NULL-TWO-VIRIAL.md), with
`d=sup |X|` in the weak chart and
`V=(a_i,g_i,D,b)`. For nonzero finite total work put

    p_R=limsup (T𝓔)⁻¹ ∫₀ᵀ ∫_{|x−y|≤R} e dx dt,
    H_K=limsup (T𝓔)⁻¹ ∫₀ᵀ ‖1_{|ξ|>K} V̂(t)‖₂² dt,

where ξ is the axial frequency. In both actions
for all positive K,

    p_R ≤ C [d + R K √d + H_K].

The constant does not depend on the path speed,
support, total work or frequency. The world tube
has a ball section, not an infinite cylinder.

### 1. Transverse trace with escaping work present

In coordinates with `n=e₁` set `z=x−y(t)` and
`Z_T=T₂₂+T₃₃−Σ(π_i a_i+j_i·g_i)`. Then

    Z_T=Σ |g_iT|² + E₁²+b₁² + O(d |X|²).

Indeed each pressure's contribution is exactly
`2ℓ_i−a_i π_i−g_i1 j_i1−2g_iT·j_iT` using its own
currents, where the subtracted pressure is
`ℓ_i=(1−√(1−4a_i−2a_i²+2|g_i|²))/2−a_i`.
Taylor gives the displayed quadratic term. The
overlap and optional subtraction cost fourth order.
One may use D₁ instead of E₁ by the cubic effort
bound. Thus `U=(g_iT,D₁,b₁)` satisfies
`|U|²≤Z_T+C₀ d e` by the chart derivative bounds.

Use the moment `∫χ_A(z)(z_T·m_T−B)` with the
AT236 cutoff at radius A. Its interior derivative
is the cutoff integral of Z_T since y′ is axial.
Denote time average by an overbar on `[0,T]` and
the mean work fraction in `A<|z|<2A` by `b_A`.
The local laws and [AT236 potential estimate](AMT-NULL-TWO-VIRIAL.md#3-a-moving-aperture)
give, with `v=‖q′‖∞`,

    overline(‖χ_A U‖₂²)/𝓔 ≤ C [d+A/T+(1+v) √b_A].

Only cutoff derivatives incur annular errors; no
replacement by a whole-space trace is made. For
fixed `A₀>R` choose among N consecutive disjoint
dyadic annuli starting at A₀ one with `b_A≤1/N`.
A may depend on T but is at most `2^N A₀`.

### 2. Include all time equations

Replace a_i in V by `π_i/3` to get W, so
`|W−V|≤C d |V|`. In these canonical variables the
linear equations are

    (π_i/3)_t=div g_i/3,    g_it=∇(π_i/3),
    D_t=−curl b,            b_t=curl D.

The exact corrections are spatial derivatives of
quadratic or higher fluxes by smooth Legendre inversion.
Spatial gradients remain curl-free and D,b solenoidal.
Multiply W by χ_A and a smooth time cutoff supported
on `[0,T]`, one on `[1,T−1]`, with uniformly bounded
derivative. Normalize spacetime L² norms by `√(T𝓔)`.
The localized linear residuals are spatial derivatives
of fluxes of normalized norm `≤C d` plus terms of
norm `≤C[(1+v)/A₀+T^(−1/2)]` from the cutoffs.
Constraint errors have only the latter type. This
uses divergence form before localization, not bounds
on solution derivatives.

For spacetime frequency `(ω,k)`, `k=(ξ,η)` with
η transverse, denote the localized amplitudes by
W,U again and the linear residuals including constraints
by L. For η nonzero,

    |W| ≤ C (|k| |U|+|L|)/|η|.

Indeed for `|ω|>3|k|` invert the time equations
with bound `C/|ω|` in constant energy units.
Otherwise the gradient curl controls `|η| |g_i1|`
by `|ξ| |g_iT|` plus residuals. The transverse
gradient time rows control `|η| |π_i/3|` by
`|ω| |g_iT|` plus residuals. For each transverse
Maxwell vector use its divergence for the component
along η and the **other field's axial time equation**
for the component along `n×η`. Divergence alone
would miss this polarization.

### 3. Frequency allocation

On `|ξ|≤2K, |η|≥μ>0` the squared normalized norm
is therefore at most

    C (1+K²/μ²)[d+d²+2^N A₀/T+(1+v)/√N]
       + C μ⁻² [(1+v)²/A₀²+1/T].

The differentiated flux errors carry at most one
spatial frequency. On `|ξ|>2K` use the unlocalized
V tail above K plus the `O(d)` chart change and a
cutoff convolution error vanishing as `K A₀→∞`.
Indeed the spatial Fourier transform of χ_A has
uniformly bounded L¹ norm and its mass at axial
shifts above K is bounded by the unit cutoff tail
above `K A₀`, unaffected by translation. This step
uses spatial Plancherel at each time. On `|η|<μ`,
transverse Fourier inversion as in [AT245](AMT-NULL-TWO-LIGHT-ORBIT.md#3-divergence-constraints-recover-the-missing-amplitude-locally)
bounds the squared norm in the detector by `C R² μ²`.
The omitted time endpoints cost `O(1/T)`.

Combine by the squared triangle inequality and work
equivalence. Take limsup in T first, then send N
and A₀ to infinity at fixed K,μ. This gives

    p_R ≤ C [(1+K²/μ²)d + R² μ² + H_K].

Choose `μ²=K√d/R`. Thus a fixed positive fraction
at vanishing amplitude requires a nonvanishing
mean high-frequency tail unless `R K` grows at least
on the inverse square-root amplitude scale. This
is a necessary test, not exclusion of arbitrarily
fine patterns. Spatial frequency refers to the bath,
not internal spin; the apparatus and tube transform
jointly under boosts. No singular history or PP
identification is inferred. Analytic deduction after
`6a3d2fe`.
