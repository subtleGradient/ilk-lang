# Independent audit of AT190

## Freeze

Review [the packet argument](AMT-NULL-TILT-PACKET.md), working blob
`26042bff8928643ed67ab7f2af875921d757b54c` at HEAD `d0df37e`.
Analytic check of the [comparison law](AMT-NULL-PUMP.md) only;
[physical admission](../../.tasks/task-shatter-relativity.md) stays open.

Require all four checks at fixed small nonzero tilt:

1. Recover the growing residue, signed polarization, normal curvatures,
   angular integral and detector error. Test cancellation and openness.
2. Count the unrestricted symbol including constraint defects, zero and
   collisions. Rule out frequency losses and a competing leading term.
3. Close the nonlinear estimate without growing volume, derivative loss
   at top order or dependence of the bootstrap exponent on truncation.
   Check the crossing time and invariant lower bound.
4. Check both domains of dependence, lifespan, matching and constraints
   for compact data. Reject any implicit fixed-radius or uniform-work claim.

Record gaps separately from counterexamples. No numerical evidence.

## Verdict · all four checks pass

The frozen blob was committed in `a2eb158`. At fixed coupling and tilt,
an open set of fixed rate profiles gives a positive load bound independent
of **seed amplitude**. The constants can depend on the profile and tilt.
The growing preparation radius is essential to this proof. This is a
departure result for the auxiliary law, with no conclusion about saturation.

### Full symbol and uniform gap

Use `exp(st+i p·x)`, `r=|p|>0`, `u=n·p/r`, `h²=1−u²`. From
[AT181 §2](AMT-NULL-PUMP.md#2-equations-constraints-and-reaction),
six transverse gradient entries and longitudinal b are stationary.
Longitudinal D sees only the transverse difference gradient because
`p·(n×p)=0` removes the longitudinal gradient from this row. Linear
charge vanishes. These eight rows form a closed nilpotent quotient.
On their kernel, the free gauge polarization, aligned sum, χ and coupled
pair give the full determinant up to a nonzero constant:

    s⁸ (s²+r²) (s²+r²/3) Qχ
        × [(s²+r²)(s²+r²/3) − 2μ²r²h²/3],
    Qχ = (1+2g²)(s²+r²) + 2(s−igru)².

Indeed the [matched clock](AMT-NULL-EXCEPTIONAL.md) has
`2P″/P′=2/(1+2g²)` there; differentiating its current gives Qχ.
Both χ roots are imaginary (set `s=iτ`; the real quadratic has
opposite signs at zero and infinity). The last factor follows from
[AT188](AMT-NULL-TILT.md) with unit projected magnetic amplitude B:
`B″+r²B=−μr²h y`, `3y″+r²y=−2μh B`. Continuity covers `h=0`.
This counts 18 roots. At `p=0` only fixed gradients and b source
momenta and D, so the generator squares to zero.

In a fixed background energy basis write the symbol as skew plus a
bounded matrix. In unitary Schur form every strict upper entry is
bounded by twice the Hermitian-part norm. Iterating the triangular
system therefore costs at most a degree-17 polynomial times the spectral
exponential, even at a collision. Only the last factor can grow, inside
`r²<2μ²h²`; the positive rate extends continuously by zero at the edge
and origin. Compactness gives the gap outside a small open ring tube.
Inside its closure the growing pole is simple and separated; apply the
same triangular estimate on the invariant complement in an orthonormal
basis there, then use boundedness of the spectral projection. Thus the
polynomial is absorbed by the gap on every discarded part, with no
frequency weight lost.

### Ring coefficient and cancellations

For unit rate variation the Laplace transform of B is `−μr²h` divided
by the bracketed quartic above. At the maximum its residue is
`B*=−μk_*²/[2γ(λ+−λ−)]`. Since `(i p×)²=r²` on transverse vectors,
the electric residue is `iγ B* (θ×n)/k_*`. The reciprocal scalar
reaction is needed for the quartic; the exchange cancels in total work
by AT181 §2.

Put `x=r²/μ²`, `d=√(x²+6x(1−u²))`. Then `Γ²=μ²(d−2x)/3`.
At `x*=2√3−3`, `u=0`, one has `d=√3`, `d_x=2`, `d_xx=−9/d³`
and `d_uu=−6x*/d`. Hence in `(r,u)`

    Hrr=6x*/(γ d³),    Huu=k_*²/(γ d),    Hru=0.

There is no third Gaussian factor. With `r² dr du dθ` the two normal
integrations give exactly the packet's `C₀/t` after Fourier inversion
and inclusion of B*. In smooth quadratic coordinates the linear amplitude
term integrates to zero on a symmetric disk; the quadratic remainder
costs `O(t⁻²)` before restoring the exponential, uniformly for bounded
detectors by compactness in θ. For an even nonnegative nonzero bump,
opposite directions cancel E at zero and the magnetic integral has one
sign for sufficiently small tilt at fixed κ. Both integrals are continuous
in the profile's L¹ norm, so the strict margin survives small changes.
Conversely `f=(Δ+k_*²)ψ` for compact smooth ψ kills the entire ring
coefficient, without necessarily killing the surrounding unstable band.

### Error through the late crossing

The tube Gaussian also bounds the absolute Fourier integral with any
fixed polynomial weight by `C exp(γt)/(1+t)` for the first variation.
Use the actual σ momentum `v/√(3−2v²)` at `v=1+δf`; higher initial
coefficients are smooth compact functions. At order i ≥ 2, after division
by `[exp(γt)/(1+t)]^i`, the homogeneous contribution costs at most
`C_i (1+t)^i exp(−(i−1)γt)` and the forcing costs the integral of
that bound in elapsed time. The Fourier product estimate needs one
extra derivative only on earlier orders. Starting with weight `m+N`
at first order leaves at least `m+1` at order N.

For exact perturbation U, approximation V and error e, commute through
order m with the exact transport matrix. On nested unit and double balls
the L² norms of `[∂^α,A(U)]∇e` and `∂^α([A(U)−A(V)]∇V)` for
`|α|≤m` are controlled by `C‖e‖_{H^m(2B)}`
on a fixed small uniformly local `H^m × H^(m+1)` ball. This uses local
first-derivative embedding, and the equation bounds the symmetrizer's
time derivative. Weight variation on each double ball is bounded by a
fixed factor; bounded overlap therefore controls the sum of weighted
squares by the same center's energy. The flux costs one weight derivative.
Taking square roots and integrating **before** the supremum gives a
growth constant K independent of N. With `D=(N+1)γ−K>0`, dividing the
error estimate by `a(t)^(N+1)` costs at most a constant times

    (1+t)^(N+1) exp(−Dt) + ∫₀^∞ (1+s)^(N+1) exp(−Ds) ds.

Choose η after N. Local Lipschitz control and strict chart margins
continue the smooth solution: on every finite time interval the
perturbation has finite support by the unit cone, so ordinary Sobolev
continuation also applies. No uniform global volume bound enters.

At the late root, `γT=log(η/|δ|)+log(1+T)`, giving the positive
log-log correction. The factor `(1+T)/T` changes the detector result
by `O(η/T)`. Together with the `O(η²)` nonlinear error this leaves
`|b|²−|E|²≥c_f η²` for η small then T large. Thus
`1−q=R/(1+q)≥(|b|²−|E|²)²/8`, as claimed.

### Compact history

The unseeded cutoff has φ=σ=t and zero field exactly; all wedge
sources vanish. Scaling χ by `Lχ(t/L,x/L)` preserves its first-gradient
range and gives lifetime `LT₀`. Its inner uniform region ends at `L−t`;
the seeded solution is uniform beyond `R_f+t`. For `L>R_f+2T+1`
the fixed sphere of radius `(L+R_f)/2` stays strictly in the common
uniform annulus. Match there with no transition source. Initially the
two aligned spatial gradients vanish, so charge, D and b vanish; gradient
compatibility, current conservation and induction preserve the constraints.
Outside `2L+t` the bath is unperturbed. Taking also `L>T/T₀+1`
gives global spatial coverage through T with logarithmic L, not a
global-in-time result or bounded total preparation cost.
