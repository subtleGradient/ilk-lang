# Independent audit of AT134

## Analytic freeze

Check [AT134](AMT-ROTATION-MODULATION.md), worktree blob
`8872454b2ace08f308e2d48294f6ba76a9ef7dc2`, against the
[full-gradient law](AMT-ROTATION-GAPLESS.md) with the
[quartic potential](AMT-ROTATION-RESTORING.md). Reconstruct the
transverse Hessian and clock scaling; test the mixed Rayleigh bound
including its measure and turning endpoint. Check transfer signs,
period factors, zero mode and the finite-amplitude wavelength range.
Require compatible compact data and distinguish finite observation
from global growth. Exact algebra only; no [physical admission](../../.tasks/task-shatter-relativity.md).

## Verdict: the open band passes

**Scaling.** For a unit polarization normal to the orbit axis, the
quadratic Hamiltonian per normalized real Fourier mode is

    2H₂ = g z² + (g|k|² + κR² − a u²)y².

The negative term comes from varying m to second order against
`Z=u²/2`; neither m nor Z varies to first order. Put `B=√κ R_*`.
Dividing Hamilton's equations by `Bg` gives `y′=z/B` and
`y″=−[|k|²/B²+(κR²−a u²)/(B²g)]y`. The same change gives
`w′=u/(BR_*)`; the energy identity `u²(m+g)=κR_*⁴(1−w⁴)`
then reproduces both the profile speed and the stated Q. In bath
coordinates the sufficient wavelengths are `2π/|k|>4π/B`.
The threshold diverges like `E^(−1/4)` at fixed κ; a fixed nonzero
wave number need not stay in the certified band as E decreases.

**Mixed forms.** The ratio of the decreasing profile speeds gives
`J²=(m+g)/2` away from the turn, with limit `1−η` there. Since
`4/5≤g≤m≤1`, the change is regular in both directions. In particular
`JQ≤JW²/g≤W²+1/4` even where Q changes sign. For
`h=√(1−W²)` one has `h_θ=W√((1+W²)/2)` on the decreasing arc,
so the initial right derivative is one and the final derivative zero.
Differentiating gives `h_θθ=−(1/2+W²)h`. Interior positivity selects
the first Dirichlet–Neumann eigenvalue. Thus for any trial v vanishing
at the turn, the transformed kinetic term dominates `∫v_θ² dθ`,
and the form is at least `∫v² dθ/4 ≥ ∫Jv² dθ/4`, with the correct
mass on the right.

**Signs and time.** Write `c,s` for the fundamental columns' values
at L. At λ zero the first column is w. Differentiating its equation
and integrating the Wronskian gives `c′ ∂λc=∫₀ᴸ w² dx` there.
Since `c′<0`, c crosses downward. Every two-dimensional trial space
vanishing at L contains a nonzero function also vanishing at zero,
whose quotient is at least `1/4` by the preceding bound. This excludes
a second crossing below `1/4`. Meanwhile `s′` is positive for large
negative λ by convex growth and cannot vanish below `1/4`.
Reflection and unit determinant give the half-orbit matrix

    [ 2cs′−1    2ss′   ]
    [ 2cc′      2cs′−1 ].

Its eigenvalues are `−exp(±arcosh(1−2cs′))` inside the band.
The constant rescaling `z=B y′` preserves them. Sign reversal of
both background coordinates leaves g unchanged, so this takes bath
time `T/2`, confirming the exponent and full-period squaring.
At λ zero `−sc′=1` and `s′>0`: the matrix has a nontrivial Jordan
block. The axis variation is neutral, but a second solution grows
linearly in period count. There is no exponential growth at that edge.

**Domain.** Along the orbit `m−6aZ=3g−2m≥2/5`, so the symmetric
front estimate applies. For `f·k=0`, a potential for `f cos(k·X)`
at spatial position X is `−(k×f) sin(k·X)/|k|²`. Cut it off before
taking the curl and scale separately for the two initial amplitudes.
Reconstructing the gradient then gives compatible compact variations.
The unit backward cone protects any prescribed finite observation
with sufficient padding. This neither localizes the uniform background
nor proves indefinite growth for one cutoff. The result concerns
the linearized canonical control in its rest bath, with no inference
of nonlinear saturation, particle formation or general PP closure.
