# Independent audit of the AT147 compact-slab test

## Freeze

Audit the [slab argument](AMT-RECOIL-SLAB.md) against the
[AT4 coefficient derivation](AMT-RECOIL-PULSE.md). Check the load,
orders and support hypotheses, both Maxwell divergence rows, the
mixed Hessian term for either sign, the frequency threshold and
both temporal joins. Try to retain a pure magnetic field. Reject
the deduction if any step needs an unstated physical closure,
an endpoint bound on the field ratios or a positive pressure in
every magnetic direction. Analytic review only.

## Verdict · pass for the AT4 coefficients

Reviewed slab blob `0419c79` after freeze `0fa152e`. On any open
interval with locally uniform compact spatial support, the stated
equations force `D=e=b=0`. No minimum duration enters. The conclusion
concerns these coefficients only, not the entire second skew or a
finite-amplitude lifetime.

### Inputs and signs

In the cold bath (`c=1`), AT4 takes fixed scales, velocity `O(δ)`,
`1−q=δ²D+o(δ²)` and skew `δA₁+δ²A₂+o(δ²)` with derivative control.
The raised symmetric deviation starts at `δ² D I₄`; frame corrections
start one order later. For the [four connection choices](AMT-SCALE.md#keeping-the-first-connection-recoil),
first divergence kills the trace term and skew contraction selects
half the torsion, giving `∂^ν(A₁:A₁)/4`. Raising time reverses its
sign. A second ordinary divergence kills `A₂` by commuting derivatives,
leaving `∂tt(D−Z)+Δ(D+Z)=0`, with no positivity assumed for `D−Z`.

The [instantaneous ledger](AMT-CHANNELS.md#from-fields-to-a-sample-and-back)
charges at least `|V|²/α` for slip; the mixed entry has magnitude
`α|V|` at leading order. Thus `|e|²≤α³D` **if applied to packets**.
Without this input even `b=0`, `e` parallel to n and `|e|²>D`
would make the directional pressure negative algebraically.

With [matched slots](AMT-CONNECTION.md#orientation-time-slots-and-the-lean-hypothesis)
`A₁₀ᵢ=−eᵢ` (first skew, indices `0,i`) and `A₁ᵢⱼ=−εᵢⱼₖ bₖ`,
raised divergence gives `e_t=−curl b`, `div e=0`; ordinary closure
gives `b_t=curl e`, `div b=0`. For either paired sign σ,

    W_t = σ div(e×b),
    (−σ e×b)_t = −b×curl b − e×curl e,
    div(W I−e⊗e−b⊗b) = e×curl e + b×curl b.

The last equality uses both divergence constraints. Thus both rows
cancel. Adding the double divergence uses `W−Z=|e|²`, `W+Z=|b|²`;
it introduces no physical energy or reaction term.

### Test and endpoint controls

Put `a=α³`, `r=(1−a)/(1+a)`. Direct projection gives
`P_n=D−(e·n)²+|b_⊥|²≥(1−a)D+|b_⊥|²≥rH`.
Only transverse b enters `m_n`, so `m_n²≤a D |b_⊥|²≤a H P_n`.
For positive f, apply `2XY≤X²/2+2Y²` with
`X=|k|√(P_n f)` and `Y=√(aH)|f′|/√f`. This bounds the absolute
mixed term, including the factor two from the symmetric Hessian,
without dividing by either field. The remaining contraction after
removing the exponential is bounded below by

    (k²/2) P_n f − 4ω² H f + (12−32a)ω² H sin²θ cos²θ.

The last term is nonnegative at `a=137⁻³`. Since `H≤P_n/r`,
`k²>16ω²/r` leaves at least `k² P_n f/4`. For distance s to
either end, `f=O(s⁴)`, `f′=O(s³)`, `f″=O(s²)` and
`f′²/f=16ω² sin²θ cos²θ→0`. The zero extension is C².
A smooth spatial cutoff equal to one near the common ball contributes
no derivatives on support. Mollification inside the open slab gives
C² convergence of compact tests, sufficient against the locally
integrable tensor. Separate compactness on individual slices alone
would not justify that cutoff.

The zero integral therefore forces `P_n=0` in the interior, hence
`D=e=0` and `b_⊥=0`. A pure magnetic field parallel to n escapes
this projection but not a second fixed nonparallel direction.
Arbitrary interior subintervals cover the slab. AT4's support cone
supplies the required common balls; neither the cone speed nor late
equipartition enters the test.
