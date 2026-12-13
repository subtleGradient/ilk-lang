# Does all the energy leave a strictly sublight expanding cone?

## Freeze AT139

Use the [AT137](AMT-CONE-LAUNCH.md) initial boundary and
[AT138](AMT-CONE-PEAKS.md) weak traces. Test a bounded
truncation of the spacetime radial distance from a point
before launch. Control pressure at large radii and mixed
time-cutoff errors without uniform rapidity, compact support
or a spatial moment. Seek an integrable logarithmic-time
budget and actual decay of the whole interior energy.
Separate the multiplier geometry from physical light.
Analytic only.

## Result · evacuation of the entire sublight interior without compact support

Under the [one-sided launch assumptions](AMT-CONE-LAUNCH.md)
at O, including the [solenoidal subtraction](AMT-CONE-PEAKS.md#3-which-initial-current-matters),
the flat PP whole current satisfies, for each `0≤v<1`,

    lim_{t→∞} ρ_t({|x−O|≤v t}) = 0.

This strengthens the fixed-radius conclusion: even energy
distributed among ever more cells in that expanding volume
cannot retain a positive share. Unlike the [AT2 support
estimate](AMT-CONE-TRACE.md), it gives no inverse-time rate
and assumes no outer light cone. A weighted budget also
penalizes departure from the light shell on its outer side.
There is no assertion that solutions with these properties
exist or that their total energy must be conserved from
local hypotheses alone.

### 1. A symmetric contraction measuring departure from the shell

Use the [AT136 stress notation](AMT-CONE-RESIDENCE.md#1-statement-and-scope).
Choose any positive length b and put

    r=|x−O|,     s=t+b,     l=√(s²+r²),
    n=(s,x−O)/l,      τ=s/l,     z=r/l.

The Euclidean norm in l is a **test function** on the
chosen bath chart. The physical metric remains Minkowski
and the baseline signal speed one. Use ordinary component
contraction with the Hessian of l:

    S:∂²l = (tr_E S−nᵀ S n)/l.

Here `tr_E S=2ρ+3p−e`. Since `K≥0`, `tr K=ρ−e`,
and `|m|≤ρ+p/2`, one has

    nᵀ S n ≤ ρ+2τz(ρ+p/2)+p z²,
    tr_E S−nᵀ S n ≥ (τ−z)² ρ+(2−τz−z²)p
                     ≥ (τ−z)² ρ+p/2.

The last inequality uses `τz≤1/2` and `z²≤1`.
In particular the sign is uniform as q tends to zero
or the metric frame rapidity diverges.

### 2. Remove the outer boundary using the launch pressure budget

By [AT137](AMT-CONE-LAUNCH.md#3-keep-the-pressure-term)
on the stationary path O,

    ∫_{t≥0} p/r dx dt ≤ C (E+B_in) =: P_*.

For `L>b` take a primitive F of the following derivative
with `F(∞)=0`:

    F′(l)=1 for l≤L,       F′(l)=(L/l)² for l>L.

Then `−2L≤F≤0`, and off the join

    ∂²F=F′ ∂²l + F″ n⊗n.

On the tail the negative term costs at most
`C(ρ/L+p/r)` by the mixed bound of §1. The pressure
budget is what permits this simple truncation without
requiring a global first moment of the energy.

Use `χ(t) F(l)` with χ one through time L and zero from
2L on, smooth and nonnegative with derivatives bounded by
`C/L,C/L²`. Test the first-index law by its spacetime
gradient as in AT137, initially multiplying by a stationary
spatial cutoff decreasing from one to zero at large radii.
At launch `∂t F=F′ τ≥0`, so its negative energy pairing
is nonpositive. The radial derivative of the cut-off
primitive is nonnegative and at most `1+O(L/N)` for
cutoff radius N by `F≤0`. Thus the upper bound on the
initial term after sending N to infinity is `B_in`.
The spatial cutoff limit is justified at fixed L by
slab integrability, with any solenoidal trace removed
before taking the limit. The continuous first derivative
at l=L suffices by the same smoothing argument.

The time cutoff adds `χ″ F ρ` and
`2χ′ F′(τ ρ + m·n_sp)`. Both are bounded in absolute
value by `C(ρ/L+p/r)`, since `F′/L≤1/l` everywhere.
Their integrals and the negative tail through 2L are
therefore bounded by `C(E+P_*)`. Inside `l≤L` the cutoff
is one. Retaining only that part of the nonnegative term
and increasing L proves

    ∫_{t≥0} [ (s−r)² ρ/l³ + p/(2l) ] dx dt
       ≤ C (E+B_in).

In particular for any `v′<1` this bounds

    ∫₀^∞ (1/s) ∫_{r≤v′ s} (ρ+p) dx dt
       ≤ C (E+B_in)/(1−v′)².

No interchange of infinite signed flux integrals was used.

### 3. Logarithmic-time control to all late times

Fix `v<v′<1`. In the [AT138 time averaging argument](AMT-CONE-PEAKS.md#1-a-peak-costs-spacetime-energy-even-when-the-skew-is-large)
choose at each large observation time T a spatial test
equal to one through radius `vT` and supported through
radius `wT`, `w=(v+v′)/2`. Its first two derivatives
cost `C(v,v′)/T` and `C(v,v′)/T²`. Keep this spatial
test fixed on the averaging interval `[(1−h)T,(1+h)T]`
with `0<h<1−w/v′`. The entire support then lies within
`r≤v′(t+b)` there. Averaging the affine part as in AT138
gives, for `T≥b`,

    ρ_T({r≤vT}) ≤ C(v,v′,h)
        ∫_{(1−h)T}^{(1+h)T} (1/s) ∫_{r≤v′ s} (ρ+p) dx dt.

The right side tends to zero as the tail of a finite
positive integral. This is an estimate for the canonical
weak traces, not just almost every T. The same reasoning
works in a bounded range of ratios `1<v₁≤r/t≤v₂<∞`
using a slightly enlarged annulus still separated from
one, since the §2 weight is comparable to `1/s` there.
The proof does not bound energy at unbounded `r/t` by
that argument.

The result excludes a sustained or intermittent positive
energy share anywhere strictly inside the light cone for
this source current. It does not prove decay of every
tensor component, identify what travels near the cone,
or address a different conserved current. It is formulated
for one inertial detector and launch slice with all data
transformed jointly under a boost. Analytic deduction
after `eeb9d3f`.
