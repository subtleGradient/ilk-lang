# Can noncharacteristic drift sustain a weak finite-band core?

## Freeze AT247

For both weak [AT246 actions](AMT-NULL-TWO-TUBE.md)
and a straight constant-speed detector away from sound
and light, test a sharper residence cost by spacetime
frequency concentration in the moving frame. Include
both signs and polarizations, constraints, high-frequency
tails, very small frequencies and a quantitative drift
gap. Distinguish the exceptional drift endpoints and
avoid treating phase velocity as signal support.
Analytic only.

## Result · drift away from sound and light costs inverse amplitude

Use [AT246](AMT-NULL-TWO-TUBE.md) notation for a
constant velocity vector v in the bath. Let
`g=min(||v|−c|,||v|−1|)`, `c=1/√3`,
and let `H_K^all` be the same limsup tail fraction
for V but measured over `|k|>K` in **all** spatial
frequencies. For either action,

    p_R ≤ C [ H_K^all + d² + d min(R K/g, R² K²) ].

At g zero omit the first option, without dividing.
Thus at fixed positive speed gap, bounded radius
and nonvanishing residence as d tends to zero, a
nonzero mean fraction must reach frequencies of
order at least `1/d`. At the propagation speeds
this argument only requires order `1/√d`.

### 1. Exact forced free system

Use the canonical W of AT246 in a constant energy
normalization. Shift coordinates to `z=x−vt`
without transforming the physical state. Multiply
by the same unit-width endpoint time cutoff on
`[0,T]`, with **no** spatial cutoff. The gradient
and divergence constraints are then exact. At each
nonzero spatial k the constant symmetric free symbol
restricts to the physical subspace: two scalar
blocks with eigenvalues `±c|k|` and two transverse
light polarizations at `±|k|`. The missing zero
branches are precisely the transverse scalar
gradients and longitudinal Maxwell slots. There
is no L² mass at k zero.

For each orthogonal projection onto one of the four
signed eigenspaces let A denote the projected
spacetime Fourier transform restricted to `|k|≤K`.
Use phase `k·z−ω t`. With `s=±c,±1`, put

    λ(k)=s|k|−v·k,        B=(ω−λ(k)) A.

By Plancherel and the exact divergence form, in
ordinary unnormalized L² norms with unitary Fourier
convention,

    ‖A‖₂ ≤ C √(T𝓔),
    ‖B‖₂ ≤ C (K d + T^(−1/2)) √(T𝓔).

The nonlinear flux is bounded by `C d |W|` before
projection; the low output frequency bounds its
one spatial derivative even for high input frequencies.
The time cutoff derivative costs `C√𝓔`. Translation
introduces only the indicated spectral shift. This
does not replace the nonlinear law by free dynamics.

### 2. A concentration inequality without a fitted bandwidth

For g positive partition k into three measurable
pieces according to a largest absolute component
of `∇λ`. On piece i, `|∂i λ|≥g/√3` by the reverse
triangle inequality. At fixed other frequencies
and ω, λ is monotone on at most two intervals in
`k_i` because its derivative is monotone on that
line (split at zero on the exceptional axial line).
Hence on this piece, for any `b>0`,

    ∫ dk_i /(b²+(ω−λ)²) ≤ 2√3 π/(b g).

Use Cauchy–Schwarz in the one-dimensional inverse
Fourier integral with this weight. The squared
supremum in z_i is bounded by
`C/g (b∫|A|²+b⁻¹∫|B|²)` over that line. Integrate
on `|z_i|≤R`, then use Plancherel in time and the
other coordinates. Sum the finitely many pieces
by the squared triangle inequality and minimize
over b to get

    ∫_{|z|≤R} |inverse(A)|² dz dt ≤ C R ‖A‖₂ ‖B‖₂/g.

The zero-norm cases follow by limits. The free b
is a proof variable eliminated by optimization;
no numerical or physical pole was regularized.

At any velocity choose one axis parallel to v
(arbitrary at zero) and use the two transverse
frequencies η together. At fixed axial ξ the radial
variable `r=√(ξ²+|η|²)` gives area `2π r dr`.
The phase is `s r−|v|ξ`; on the frequency ball
the analogous weight integral is bounded by
`2π² K/(b |s|)`. The same proof using transverse
disk area gives instead

    ∫_{|z|≤R} |inverse(A)|² dz dt ≤ C R² K ‖A‖₂ ‖B‖₂.

This handles both signs, repeated eigenvalues and
arbitrarily small nonzero frequencies. No lower
frequency cutoff or separation from a phase root
is required.

### 3. Return to work

Sum these bounds over the four physical eigenspaces.
The omitted high part of W has normalized squared
norm bounded in limsup by `C(H_K^all+d²)` from the
pointwise chart comparison with V. The time endpoints
cost at most `2𝓔` in time-integrated work. Divide
by `T𝓔`, use local quadratic comparability and send
T to infinity at fixed K,R,v. This gives the result.
For example if `p_R≥p>0` and `C d²≤p/4`, at
`K=p g/(4 C R d)` for g positive one must have
`H_K^all≥p/(2C)`.

The all-frequency tail differs from the axial tail
of AT246; neither result licenses treating unresolved
frequencies as absent. This is a bath-frame work
estimate for the jointly specified detector, not
a signal-speed inference from a moving phase. It
leaves unrestricted high-frequency or strong
localization unresolved. Analytic deduction after
`38cebd8`.
