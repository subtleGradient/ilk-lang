# Independent audit of AT139 · expanding cone energy

## Freeze

Audit [AT139](AMT-CONE-INTERIOR.md), draft blob `a43e616b98c1`,
against [AT136](AMT-CONE-RESIDENCE.md), [AT137](AMT-CONE-LAUNCH.md)
and [AT138](AMT-CONE-PEAKS.md). Recompute the spacetime contraction,
both cutoff limits, launch signs and pressure costs. Require a bound
uniform in truncation radius and an all-time trace argument including
zero speed and bounded exterior annuli. Reject any hidden moment,
global skew bound or assumption of slice energy conservation.
Analytic only.

## Verdict · pass at `2bd3446` (same blob)

The energy of the **whole closed ball** tends to zero for every
fixed `0≤v<1` on the canonical traces. The key step is to average
over a time interval proportional to the observation time, keeping
the spatial test fixed during that average.

### Contraction

Write `n=(τ,z d)` with d a spatial unit radial vector (arbitrary at
the center). The coordinate Hessian is `(I−nnᵀ)/l`. Using
`dᵀKd≤ρ−e` and `2|m|≤2ρ+p` gives directly

    tr_E S−nᵀSn ≥ (1−2τz)ρ + (3−z²−τz)p − τ²e
                 ≥ (τ−z)²ρ + (2−z²−τz)p.

Here `e≤p` and `τ²+z²=1`; the last pressure coefficient is at least
`1/2`. This is ordinary Hessian testing in the chosen coordinates,
not a change of physical metric. Symmetry kills the bulk skew exactly.

### Launch and cutoff order

The primitive is `l−2L` inside and `−L²/l` outside. Its first
derivative matches, so no shell measure appears. Since `b>0`, smooth
approximation at fixed L and spatial radius N gives bounded Hessians
converging almost everywhere and uniform convergence of boundary
gradients on compact sets.

With `ζ=ζ(r/N)` stationary, the initial time derivative is `ζF′τ≥0`.
The negative launch pairing therefore discards the energy term for
an upper bound. The spatial coefficient is `ζF′z+Fζ′/N`, zero at O
and between zero and `1+2L‖ζ′‖∞/N`. It multiplies the radial part of
`J⁰ⁱ`, not m. Subtract any solenoidal measure while the gradient is
compact. Only incoming variation of the remainder is charged. At
fixed L the bulk is dominated by `C(b,L)(ρ+p)` on the slab, so N
can go to infinity without integrating the outgoing trace globally.

### Uniform cost

On `l>L`, `|F″|=2F′/l` and `|nᵀSn|≤C(ρ+p)`. Thus the tail loss
costs `C(ρ/L+p/r)`. The two time errors are bounded by

    |χ″Fρ| ≤ Cρ/L,
    2|χ′F′(τρ+m·n_sp)| ≤ C(ρ/L+p/r),

since `F′≤1` and `lF′≤L`. The first weight integrates to at most
`2E` through time `2L`; the second has the stationary AT137 budget
obtained by retaining `p/max(r,R)` before sending R down to zero.
Slab integrability alone would not give this uniform estimate.
On `l≤L` both χ and F′ equal one. Monotone convergence on these
sets gives the stated positive integral. With `a=r/s`, the energy
weight times s is `(1−a)²/(1+a²)^(3/2)` and the pressure weight
times s is `1/(2√(1+a²))`.

### From finite integral to every late time

Use the [AT138 notation](AMT-CONE-PEAKS.md#1-a-peak-costs-spacetime-energy-even-when-the-skew-is-large)
for a smooth plateau `ψ((x−O)/T)` supported through `wT`. For `v=0`
take it one on a small neighborhood of zero. On `I=T±hT`,
`(A′−2B)′=−C` gives

    A(T) ≤ avg_I A + 2∫_I |B| + hT∫_I |C|
         ≤ C(v,v′,h)/T ∫_I ∫_{r≤wT} (ρ+p).

The unknown affine slope averages to zero. The derivative costs are
`1/T` and `1/T²`, and `wT<v′s`, `s≤(2+h)T` there for `T≥b`.
Thus the estimate uses a vanishing tail of the weighted integral,
including at singular trace times. For an exterior annulus choose
support `αT≤r≤βT` with `1<α<v₁≤v₂<β`. Take `0<h<min(1,α−1)`;
then `α/(1+h+b/T)≤a≤β/(1−h)` stays uniformly separated from one
for large T. Both weights again suffice. Neither argument gives a
rate, decay on the light shell, or control at unbounded speed ratios.
