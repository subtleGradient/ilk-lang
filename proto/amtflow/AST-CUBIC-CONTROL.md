# Can a one-sided rest preparation reach a moving minimum in the lab?

## Analytic freeze · transverse carrier and tilted release

OURS, after `5c87fda`. Test a transfer principle independent of the
[CP4 interpolation](AST-CUBIC-TARGET.md). Use [bounded C3](AST-CUBIC.md),
flat η, both material masses, fixed proper R1 time, `g=M², λ=8M²`.
Start cold at full rest with zero fields and rates. Fix any pattern
speed `|v|<1`. Aim for **global scalar energy-space approximation**
on one horizontal lab slice, at fixed law, by compact mechanical
loading. Reject if the sign cone fails under tilt, the bath must move
with the pattern, the late lab slice misses radiation, or truncation
error can grow faster than tail decay. Also test a short terminal
kick independently in the small-M limit. No run, [physical
admission](../../.tasks/task-shatter-relativity.md) or survival claim.

## Result · yes, including the phase gradient

The useful surface for ending the drive is **spacelike but tilted**.
End each local drive at the same pattern time. Keep holding the bath
until the last one ends. The free scalar cone then protects a growing
central ball. Conserved four-momentum pays for *everything outside*
that ball; a long-time Grönwall estimate against an exponential tail
would not suffice. This works even for a specified minimizing profile,
without uniqueness or rates of orbital convergence.

### 1. Input to the transfer

Use slow lab coordinates `(T,X)=M(t,x)` and pattern coordinates

    S=Γ(T−vX₁),   Y₁=Γ(X₁−vT),   Y⊥=X⊥,   Γ=(1−v²)^(-1/2).

The slow potential is `V₁(r)=r²/2−r⁴/4+8r⁶/6`. Choose a positive
radial [actual minimizer](AST-CHARGE-REVIEW.md#stronger-result-on-the-invariant-branch) F
at a strictly binding slow charge
magnitude q, frequency `ω=q/∫F²`. Then `F²<1/8` and F and derivatives
decay exponentially. Physical energy and charge scale as `M⁻¹` and
`M⁻²` respectively; the change of variables is bijective on competitors.

Suppose a finite rest slab `−D<S<0` takes zero to the rotating data
of F using

    U_SS−Δ_Y U+∇V₁(U) = −(A cos φ, B cos ψ),
    A=⟨d³⟩/(3M²),    B=⟨d⁴⟩/(4M²).

Here d is a small mean-zero trigonometric density with exponentially
localized smooth envelopes, allowed jumps at the slab ends. Assume
smooth bounded fields on the closed slab with exponential spatial decay
through any fixed finite derivative order. The control coefficients are
prescribed functions, not functions of the actual evolving field.
Both pull back as scalars. In particular `B≥0` is unchanged even where
the final lab phase winds many times.

For a self-contained sufficient example, put `s=S+π` on `[0,π]`,
`a=(1−cos s)/2`, `b=σ ω a sin s`, `U=(b,−a)F`, `σ=±1`.
Writing `z=(a²+b²)F²`, the common multiplier after using the elliptic
equation is `c=ω²+F²−8F⁴−z+8z² ≥125/128−1/32`.
Thus `B=F(a″+ca)/cos(aF)` is comparable to F since `a″=1/2−a`;
`A=−F(b″+cb)/cos(bF)=O(F)`. Neither cosine approaches zero.
At the end `U=(0,−F)`, `U_S=(−σ ω F,0)`; for `σ=+1` the charge is
negative. Free evolution for **three quarters** of a period then gives
`(F,0),(0,−ωF)`. The opposite orientation is obtained by flipping b.
This example uses the same turning-point idea as CP4; the transfer
below needs only the slab hypotheses.

Indeed for `d=p(cos θ+r cos 2θ)` the moments are `3p³r/4` and
`p⁴ L(r)` with `L=3(1+4r²+r⁴)/8`. Eliminate `p=(4M²B/L)^(1/4)`.
The equation for `r/L(r)^(3/4)` has right side
`4M²A/(4M²B)^(3/4)=O(M^(1/2) F^(1/4))`. Invert near zero once M
is small. This gives `p=O(M^(1/2) F^(1/4))`, with smooth envelopes
and exponential derivative decay (local elliptic Harnack and interior
estimates bound each fixed derivative of F by a constant times F).
Fix M **before** improving accuracy.

### 2. Cut in pattern space, measure in lab space

First multiply d by a smooth radial cutoff equal to one through radius
R in Y and zero beyond `R+1`, with uniformly bounded derivatives.
Leave the time jumps for now. The moments acquire the third and fourth
powers of this cutoff. On the fixed driven slab the change in the
solution is exponentially small in `H^m×H^(m−1)` for fixed integer
`m≥4` by ordinary semilinear energy estimates about the smooth path.
At `S=0` data are supported in radius `R+1+D` and agree **exactly**
with the target through `R−D` by finite propagation. Afterward use
[global scalar continuation near the minimum](AST-CHARGE-REVIEW.md#stronger-result-on-the-invariant-branch)
(conjugate for negative charge); smoothness persists on finite slabs
by differentiating the local critical iteration. No stability estimate
for the forced material is being used.

Take `T_R=Γ(|v|(R+1)+h_R)` with positive bounded `h_R` allowing a
full period of phase adjustment. This lies after all sources. On
that lab slice `S=T_R/Γ−vY₁`. Choose `0<ρ<(1−|v|)/(1+|v|)`,
also `ρ<1` for v zero. For `|Y|≤ρR`, `S>0` and `|Y|+S<R−D`
for large R. Hence the full lab Cauchy data there coincide with
the exact boosted solution. Adjust `h_R` to prescribe the center
phase; the spatial phase is necessarily tilted, and the lab time
derivative includes translation. See the [moving square completion](AST-CUBIC-TRAVEL.md#3-the-right-moving-variational-problem-on-a-lab-slice).

The lab scalar four-momentum on this slice is exactly the boost of
the cut solution's four-momentum at `S=0`. To see this, integrate
the stress divergence between the planes. Where the lab slice runs
into `S<0`, both planes are after the source at that Y, and the
intervening wedge has zero divergence. Equivalently extend the free
data at zero backwards: in that wedge the future cone up to zero
encounters no source, since lab time increases
on future causal curves. Finite propagation and `|v|<1` close the
integral at finite radius. The same argument applies to charge.
Thus lab energy tends to `Γ I(q)` in slow units. Inside the growing
ball the exact target already accounts for this limit, by exponential
decay and `dX=dY/Γ`. Outside, positivity `2V₁≥(125/128)|U|²` gives
vanishing `H¹×L²` cost for both data sets, hence for their difference.
This proves strong convergence, not just convergence of a local image.

At each **fixed** R smooth the time edges of d from inside the slab.
The pulled-back source coefficient error tends to zero in lab
`L¹_T L²_X` by bounded convergence on a compact region. On the fixed
lab interval the comparison path has bounded values and finite
`L⁵_T L¹⁰_X` (piecewise smooth with matching first derivatives).
Critical wave perturbation as below preserves arbitrary accuracy.
This order avoids any uniform-in-R stability assumption for the
phase. The force schedules are prearranged; the tilted cutoff does
not transmit information between actuators.

### 3. Implement the pulled-back moments in an unboosted bath

Use physical lab labels `(x₁,x₂+P(S,Y,kx₂)/k,x₃)` with periodic
zero-mean primitive `P_θ=d`, now cut and smoothed. The carrier is
transverse; only the envelope is tilted. The determinant is
`n=1+d+O(k⁻¹)` with exactly zero integrated excess, the velocity
is only in direction two, `−∂t P/(kn)`, and `s_material=n√(1−|v_m|²)`.
For fixed envelopes, large finite k gives a diffeomorphism, timelike
flow and proper deviation `d+O(k⁻¹)`. No joint boost of the bath
has taken place.

For clarity, homogenization here needs no small sup bound on the
**unknown** wave. Evaluate the source discrepancy at the smooth
averaged lab solution. Apart from an `O(k⁻¹)` error in `L¹_t L²_x`
it is a finite sum `e^(ijkx₂) a_j(t,x)`, `j≠0`, with smooth compact
coefficients. Its zero-data linear massive response tends to zero
in energy: subtract the approximate particular solution obtained
by dividing each term by `(jk)²`. That solution has energy norm
`O(k⁻¹)` and the residual is `O(k⁻¹)` in `L¹_t L²_x`. It also tends
to zero in `L⁵_t L¹⁰_x`, directly for the particular solution and by
wave Strichartz for the residual on this finite interval.

Subtract this linear response in the difference equation. The cosine
terms are uniformly Lipschitz from L² to L², the cubic difference
costs interval length times bounded squared H¹ norms times the H¹
difference, and the quintic costs the fourth power of the two
`L⁵L¹⁰` norms times their difference norm in that space. Subdivide
for short length and small comparison `L⁵L¹⁰`, absorb on a small
difference bootstrap and iterate finitely often. This gives convergence
in both norms and continuation, with smooth persistence at fixed k.
The same argument with a small direct source proves the smoothing
step above. Constants may depend on M, v, R and edge widths.

Along each parcel the [R1 equation](SC1-RELAX.md#2-state-and-algebraic-rates)
keeps memory near identity independently of total lab waiting time:
in log-metric coordinates the linearization at identity is
`τ D log γ=−log γ+O(|C−I|+|log γ|²)` locally. Thus the small shape
input stays within [C3 margins](AST-CUBIC.md#all-directions-including-anisotropic-material)
and heat is nonnegative. In fact each fixed `x₁` sees drive for at
most `D/(MΓ)` lab time, followed by exponential relaxation. Take the
[CP1 mechanical force and smooth taper](AST-CUBIC-PREP-REVIEW.md#mechanical-audit):
`f=div T_m+H_U·∂^νU` componentwise, orthogonal to material velocity,
with total stress divergence f. Hold identity after each local drive;
the remaining holding stress need not vanish. At fixed finite scales
a sufficiently short smooth final taper preserves the lab accuracy
and strict margins. The work pays for heat and residual strain too.
Neither force derivatives nor integrated material smallness are
controlled by scalar convergence. If an additional arbitrarily long
identity dwell is needed for memory decay, the specific-phase argument
need not apply at its end. Instead scalar E, P and Q remain constant
throughout that dwell (`δ=0`); [moving compactness](AST-CUBIC-TRAVEL.md#3-the-right-moving-variational-problem-on-a-lab-slice)
still gives distance to the set, with the taper chosen last.
Exact equality from compact loading
at a finite time is excluded by the strictly positive target tail.

### 4. Independent check: a terminal kick and its limitation

There is a simpler route if M may depend on tolerance. On a fixed
compact approximation to F, first prescribe a smooth real ramp from
zero to that profile at zero rate, keeping ψ zero in the ideal path.
Its bounded signed A is approximable by a smooth cubic moment:
take a fixed skew mean-zero waveform and approximate the continuous
real cube root of the required coefficient by smooth compact functions.
Density size `O(M^(2/3))` then deposits unwanted B of order `M^(2/3)`
in slow units. For a final slow interval of width ℓ use only a first
harmonic of size `O(M^(1/2) ℓ^(−1/4))` to give zero A and a nonnegative
B of integral `ωF` (approximate the fourth root as above). In the
ideal kick the field changes by `O(ℓ)` while the second rate changes
by `−ωF+O(ℓ)`: rescale time to `[0,1]` in the first-order equations
for field and rate, where only the kick in the rate equation lacks
an ℓ factor. Smooth fixed spatial profiles give uniform high spatial
energy bounds by integrating the source norm in time, then the
estimate follows two derivatives lower. The cosine tends to one.
Choose truncation, kick width and smooth profile accuracy before
taking M small; use finite-slab continuity and the carrier argument.
This is a slow-coordinate approximation, **not** arbitrary physical
energy precision at fixed M.

Indeed Hölder forces `4M²B≥|3M²A|^(4/3)`, and a fixed density budget
`|d|≤d₀` forces `B≤d₀⁴/(4M²)`. Neither the pure real ramp nor an
arbitrarily narrow finite-area kick lies in the fixed-law cone.
The turning-point preparation avoids both restrictions. None of these
inverse schedules explains selection by an untargeted disturbance.
