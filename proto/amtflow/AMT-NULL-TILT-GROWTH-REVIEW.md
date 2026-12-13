# Independent audit of logarithmic tilt growth

## Freeze · AT189

Check [AT189](AMT-NULL-TILT-GROWTH.md) (working blob
`788a77690804a913c4d76b2f148a9536620f1760`) against
[AT181](AMT-NULL-PUMP.md) and [AT188](AMT-NULL-TILT.md) at `abcfbfb`.
Analytic test of an auxiliary law under the [source distinctions](RELATIVITY.md);
no run or [physical admission](../../.tasks/task-shatter-relativity.md).

Require the full reduced linear spectrum including constraint defects and
mean, the rate-to-state map, and an all-harmonic remainder uniform through
the stated logarithmic time. Reject derivative loss, circular order selection,
or exit from the causal chart. Independently compute the signed residue,
electric contribution and both invariant bounds. Test exactly what the
cutoff transfers, including support scaling and exterior lifespan. No
numerical tolerance or inference of saturation.

## Verdict · pass for departure at a matched event

For fixed admissible tilt and nonzero coupling the threshold is independent
of seed size. The proof needs neither a uniform high-frequency spectral
estimate nor smooth evolution of the compact exterior. Neither the threshold
nor the error constants are asserted uniform as `μ=κg` tends to zero.

### Count the modes before estimating the error

For `p=|n|k>0` the six transverse clock gradients and longitudinal b
are stationary. Longitudinal D can be driven by a transverse difference
gradient but cannot feed back into these seven rows. Setting these eight
entries to zero leaves the homogeneous compatible system: the linear
charge vanishes and the clock gradients along z integrate on this mode.
For temporal exponent s the full characteristic polynomial is therefore

    s⁸ (s²+p²) (s²+p²/3) (s²+cχz² p²)
       [(s²+p²)(s²+p²/3) − 2μ²p²/3].

The free pairs are the second gauge polarization, aligned sum and tilted
clock. For χ the mixed time-z coefficient vanishes and
`cχz²=P′/(P′+2P″)=(1+2g²)/(3+2g²)` at `Y=1−g²` by
[AT179](AMT-NULL-EXCEPTIONAL.md). The last factor follows by eliminating
the electric entry from `b_x″=−p²(b_x+μy)` and using
`3y″=−p²y−2μb_x`. This counts all 18 entries. At zero frequency gradients
and b are constant; only those entries source the linear D and clock
momenta, so the generator squares to zero.

The positive growth rate squared divided by `μ²` is
`(√(u²+6u)−2u)/3`, `u=p²/μ²`, when positive. Its unique maximum has
`u²+6u=3`. On this circle only `|n|=1,2` are unstable, with the second
strictly slower. The fundamental growing pole is simple per signed mode;
zero-row Jordan growth does not multiply its exponential.

### Close the approximation without a derivative deficit

Initially `r=1+h`, `h=δ cos(kz)`, gives σ momentum
`r/√(3−2r²)=1+3h+9h²+O(h³)`. Thus even the second order needs a mean
and second harmonic. The affine χ gradient is constant; the scalar values
themselves never enter the sources. Initial charge and both gauge fields
vanish. Compatibility, induction and current conservation propagate the
constraints. The reciprocal sources cancel in total work by AT181 §2;
the growth estimate concerns perturbations about the tilted state.

At order j the finite Fourier space through j is sufficient because
products add indices and differentiation preserves support. For `j≥2`
the convolution bound after dividing by `exp(jγt)` costs at most

    C_j ∫₀^∞ (1+τ)^d exp(−(j−1)γτ) dτ < ∞

for some finite Jordan degree d. This also bounds homogeneous initial
terms after rescaling. Any extra derivative here costs at most jk on
the nonconstant modes. Smooth composition at fixed N then bounds the
residual in `H^m` by `C_N a^(N+1)`, `a=|δ|exp(γt)`.

For `V=U_app`, `e=U−V` the error source apart from the residual is
`S(U)−S(V)−[A(U)−A(V)]V_z`. Its `H^m` bound is a fixed multiple of
`‖e‖_m` on a fixed small `H^m × H^(m+1)` ball for `(U,V)`. In particular
the spare derivative falls on V. Commuting derivatives with `A(U)∂z`
costs `‖U_z‖∞ ‖e‖_m + ‖U‖_m ‖e_z‖∞` up to chart constants.
The smooth symmetrizer and its first derivatives are bounded there by
the equation and circle embedding. Hence K in the square-root energy
estimate can be fixed before N. With `d_N=(N+1)γ−K>0`, integration gives

    Y(t) ≤ C_N a(t)^(N+1) [exp(−d_N t)+(1−exp(−d_N t))/d_N].

Choosing η last keeps both norms strictly inside the ball, including the
strict AT181 chart margins. The bounded first derivatives allow smooth
continuation to the event. This error includes all omitted frequencies;
subtracting only the first variation costs `O(a²)` also for the smooth
electric inverse.

### Read the event and delimit the detector

For unit initial difference rate the Laplace transform of the magnetic
cosine coefficient is `−μk²/[(s²+ω²)(s²−γ²)]`. Its residue at γ is
`B*=−μk²/[2γ(ω²+γ²)]`. The other poles contribute `O(|δ|)` after
restoring the seed. Induction gives `E_y=−b_x′(t) sin(kz)/k` for that
linear cosine amplitude; no free gauge data are excited. At the origin
and `Tδ` this leaves `sign(δ)ηB*+O(η²+|δ|)` along x and `E=O(η²)`.
For `|δ|≤η²` and η small, `|b|²−|E|²≥3|B*|²η²/16`. The
[invariant](AMT-NULL-OVERLAP.md) is at least a quarter of this squared,
giving `9|B*|⁴η⁴/1024`; division by `1+q≤2` gives the stated q deficit.
These are event bounds, not a first-crossing time.

Take a plateau radius `L>Tδ` with a positive buffer. Cutting off the
scalar tilt potential and σ rate as in AT188 preserves exact gradients
and zero initial charge. For small enough fixed g the periodic history
restricted to the buffered cone solves the local problem, and uniqueness
identifies any smooth admissible extension there. The fixed-time AT188
constant need not stay bounded along this family. The required plateau
grows at least logarithmically in inverse seed; this proves neither a
global compact-data lifespan through the event nor fixed-support growth,
saturation or persistence. All measurements use the same launch bath
and jointly transformed apparatus.
