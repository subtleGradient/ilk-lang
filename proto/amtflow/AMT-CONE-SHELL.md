# Does the entire energy concentrate in relative light shells?

## Freeze AT140

After [AT139](AMT-CONE-INTERIOR.md) test total energy
conservation at all weak traces and tightness at unbounded
radius/time ratios. Allow nonintegrable outgoing launch
momentum and no assumed finite support speed. Seek an
explicit tail bound by time interpolation, audit the launch
endpoint, and distinguish relative shell localization from
finite physical thickness or a signal cone. Analytic only.

## Result · all initial energy lies asymptotically at radius/time one

Under the [AT139 hypotheses](AMT-CONE-INTERIOR.md), the
continuous weak energy traces have constant total mass
`E₀=ρ₀(ℝ³)` and for every `0<δ<1`,

    lim_{t→∞} ρ_t({(1−δ)t<|x−O|<(1+δ)t}) = E₀.

This is concentration in a **relative** shell. No compact
support, uniform boost bound, finite first moment or bound
on the total outgoing skew momentum is used. A nonzero
limiting energy here is conditional on existence of a
nonzero global solution to the stated current equations.

### 1. Remove an unknown slope using a later slice

For a compact smooth spatial test ψ use the notation of
[AT138](AMT-CONE-PEAKS.md#1-a-peak-costs-spacetime-energy-even-when-the-skew-is-large):
`A=∫ψ ρ`, `B=∫∇ψ·m`, `C=∫∇²ψ:S_sp`.
Then `(A′−2B)′=−C`. This extends to a continuous A on
each closed interval `[0,L]`: B and C are integrable
there, and the value at zero is `∫ψ dρ₀` by the
first-index energy equation tested with ψ and a temporal
cutoff. Indeed `A′=∫∂iψ Jⁱ⁰` is locally integrable up
to zero by the launch hypothesis. We need no estimate
on that separate slot at spatial infinity.

For `0≤T≤L` integrate the scalar identity twice, subtracting
the linear interpolation between the two endpoints:

    A(T)−(1−T/L)A(0)−(T/L)A(L)
      = 2∫₀ᴸ [1_{s<T}−T/L] B(s) ds
        + ∫₀ᴸ [(T/L)(L−s)−(T−s)₊] C(s) ds.

The absolute value of the first bracket is at most one,
and the second lies between zero and T. In particular
even an unknown large launch slope has canceled exactly.

For a fixed finite L take ψ a radial cutoff equal to one
through radius N and zero beyond 2N, with first two
derivative bounds `C₁/N,C₂/N²`. The right side tends
to zero by slab integrability of `ρ+p`. Passing to the
limit at each of the three finite measure traces shows
the total mass is affine on every such interval. Since
it is nonnegative and bounded on the entire forward
half-line, it is constant. This conclusion uses a uniform
energy bound; it does not derive one from local conservation.

### 2. An exterior tail without any global momentum pairing

Choose `L≥T>0` and let ψ now vanish through radius L
and equal one from 2L outward, with the same scaled
derivative bounds on the intervening annulus. The formula
continues to hold: first insert a second cutoff at N much
larger than L and remove it at fixed L as above. Use
`|m|≤ρ+p/2`, `‖S_sp‖op≤ρ+p`. For the energy part of B
it is useful to keep the first bracket, whose integral
in absolute value is `2T(1−T/L)`. The C term costs at
most `C T E₀/L` in energy. For the pressure parts use
`L⁻¹≤2/r` on the annulus, `r=|x−O|`, and `T≤L`.
Thus for a numerical constant c,

    ρ_T({r≥2L}) ≤ ρ₀({r≥L}) + c E₀ T/L
                     + c ∫_{t≥0,r≥L} p/r dx dt.

The last term tends to zero by [AT137](AMT-CONE-LAUNCH.md#3-keep-the-pressure-term).
The estimate is uniform over T up to L. In particular
for fixed `K≥2` choose `L=KT/2` to obtain

    limsup_{T→∞} ρ_T({r≥KT}) ≤ 2c E₀/K.

This method does not bound the initially outgoing part
of `J⁰ⁱ` by the energy. It eliminates it by looking at a
later bounded energy trace, which requires a future solution.

### 3. Combine the three regions

For fixed K larger than two, the [AT139 annular estimate](AMT-CONE-INTERIOR.md#3-logarithmic-time-control-to-all-late-times)
removes `1+δ≤r/T≤K`, and the same result removes the
whole interior `r/T≤1−δ`. Send K to infinity **after**
the late-time limit. The tail bound and conservation give
the claimed relative-shell concentration. Equivalently the
measures pushed forward by `x↦r/T` converge weakly against
bounded continuous functions to `E₀` times a unit atom at
one.

This does not give a finite thickness, a rate without a
tail estimate, an angular radiation profile, or propagation
of every signal inside the light cone. It is consistent
with broadening shells and with finite-time noncompact
tails. It applies to the flat PP symmetric stress with
arbitrary conserved skew completion meeting the trace
hypotheses, in a specified inertial launch frame. The
norm used in the proof of AT139 does not alter the
physical speed one. Analytic deduction after `2bd3446`.
