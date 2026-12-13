# Independent audit of AT167

## Analytic freeze

Target: [AT167](AMT-REACTION-GRADIENT-SPEED.md), working blob
`cc9644ab1757110be55ae6a85e68386cb6a4d03e`. Assume the
[AT166 bath and charge](AMT-REACTION-STEEPENING.md#1-scope).
Exact launch identities only; no physical admission or runs.

1. Derive propagation from nearby solutions. Test independent signed
   value and slope, including mixed directions and reversed travel.
2. Separate amplitude from dilation. Check every possible contribution
   through fourth amplitude order, including higher jets and nonlinear
   work. Challenge the signed coefficient by reflection and unequal ramps.
3. Check the proposed control by a local flux identity and test both
   signs against the cone. Flag any reliance on extra profile freedom.

## Verdict

**The exclusion holds on the stated scalar branch.** The cone requires
`μC+νA ≥ (μ/3+ν)|r′(0)|²/a > 0`; conservation requires zero.
The latter uses the cone's elimination of quadratic terms involving p.
It is not a standalone constraint on arbitrary conservative laws.

### Signal speed

Subtract two smooth solutions. Their difference h satisfies
`h_t − ⟨F_p⟩ h_x = ⟨F_s⟩ h`, with brackets denoting the average
along the segment joining the two first jets. Along these characteristics
h is multiplied by a nonzero exponential. In the infinitesimal limit
the speed is `−F_p`, positive near the chosen cold branch. Dividing
`−F` by p would miss the factor three at a node and fails at a plateau.
For the opposite branch use `x̃=−x`, `F̃(s,p̃)=F(s,−p̃)`; the speed
reverses and the squared induction load is unchanged.

Multiply `ε(u+vx)` by a smooth compact cutoff equal to one near zero.
At launch the jet there is exactly `ε(u,v)`. The cone gives
`1+F_p ≥ (|r|²+|r′|²F²)/a`. Its left side vanishes at cold, so both
linear coefficients vanish by signed variation. Divide by `ε²` and
take the limit with `k=|r′(0)|²/a`:

    (A−k)u² + 2Buv + (3C−k)v² ≥ 0.

Thus the two axis bounds are necessary, and mixed jets also require
`B² ≤ (A−k)(3C−k)`. No choice of B relaxes either axis bound.

### Work at fixed amplitude order

Write `s=εU`, `U=S(x/L)` and `N=F+p`. For the integrated charge E,
translation gives `DE[s](−s_x)=0` exactly. Hence test `DE[s](N)`.
At fixed L the cold first variation vanishes and the next variation
is `ε KU`, paired by integration, where

    K = μ − ν ∂x² + Σ_{i≥2} (−1)^i c_i ∂x^(2i).

Taylor coefficients are taken before varying L: smooth finite jets
on fixed compact support allow differentiation under the integral.
The cubic coefficient is `d ∫ (KU)U² dx`. Dividing by L leaves
`d μ ∫ S³ dy` plus terms decaying at least as `L⁻²`. A positive bump
forces `d=0`. Now N starts at degree three, so the nonlinear part of
the work variation first enters at degree five. The fourth coefficient is

    ∫ (KU)(jU³ + AU²U_x + BU U_x² + C U_x³) dx.

Subtract the same test on `S(−y)` and halve. Only A and C remain
because K is even. The order-L⁰ term `μA ∫ S³S′ dy` vanishes.
Multiply by `L²` and let L grow: every higher-jet contribution now
decays at least as `L⁻²`. What remains is

    ∫ (μC S S′³ − νA S² S′ S″) dy = (μC+νA) ∫ S S′³ dy,

using the endpoint difference of `S² S′²/2`. For a smooth monotone
unit rise R with flat ends and a reversed return of relative width b,
the last profile integral is `(1−b⁻²) ∫ R R′³ dy`. Equal widths hide
the violation; `b=2` detects it and reflection reverses its sign.
No uniform amplitude radius in L or common evolution time is needed.

### Exact control

Set `D=s²−(ν/μ)p²`, `F=p(−1+AD)` and `H=(μs²+νp²)/2`.
Since `μ D_x/2=p(μs−νp_x)`, the local identity is

    H_t = ∂x(νpF) + (μs−νp_x)F
        = ∂x[νpF + (μ/2)(−D + AD²/2)].

This verifies exact conservation for smooth localized solutions.
The speed `1−As²+3A(ν/μ)p²` exceeds one at nonzero slopes through
zero for positive A and on nonzero plateaus for negative A. At A zero
it still exceeds the loaded bound on either axis.

Both tests require freely variable compact planar data on a closed
family. A cold mode alone supplies neither this freedom nor conservation
of a reduced charge if other channels exchange work with it.
