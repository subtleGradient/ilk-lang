# Correlated M04 states: frozen one-change variants

These are **our state extensions** of upstream `03af72a`. The [trace of the radial solve](corr-states-audit.md) distinguishes the signed amplitudes from the effective energy bank. Keep the original projected packet mixtures, one-body currents, and free nucleon charge factors. No re-diagonalization or fitted physical numbers.

For each ket apply the arithmetic mean of **all orderings** of its pair factors and normalize the resulting coherent state. For a transition, do this independently on each side. The mean of ordered *probabilities* is a different state. At A=1 the product is empty. Pair parity acts on the relative coordinate about the geometric midpoint, leaving all other coordinates fixed. Apply the tabulated scalar amplitudes in pp/nn singlet-even, triplet-odd and pn singlet-even, singlet-odd, triplet-odd channels; identity in unsolved like-pair channels. For the even pn triplet choose one of the actions below.

On the 76 (even) or 70 (odd) radial midpoints use linear interpolation, holding the innermost scalar value constant down to zero and taking the D amplitude to zero quadratically at the origin. At and beyond the last midpoint use the healed identity. At non-grid load interpolate the **amplitudes at fixed physical radius** linearly between adjacent upstream load rows; saturate at the last row (3.6). Odd amplitudes are load-independent. There is no energy-density splice on a ket.

| Label | Only change from primary |
|---|---|
| **V-local** (primary) | Vacuum load; even pn triplet uses `g_s I + g_d T`, `T = S₁₂/√8`. This is the unique multiplication operator made of the central and local tensor operators that reproduces the supplied column, and vacuum requires no ket-side spectator inference. Choose it on these grounds before dev or validation. |
| **state-load** | Same local action, use the source lab-radius scalar `max(0,2〈I_λ〉/A)` for every pair in the ket. This is a state-average sensitivity, not M04's pair load. |
| **packet-load** | Same local action. On each unprojected configuration use the mean endpoint spectator load for a pair of the given species. For each distinct occupied canonical pair `(a,b)` of that species take `(s_a+s_b)/2 − s_ab` from `prep_config` lines 527–534; average over those pairs, floor at zero. The species trace avoids assigning a particle coordinate to one occupied orbital. Apply before coherent configuration summation. |
| **coordinate-load** | Same local action. At the pair midpoint `m` sum `½[f_ik(|m−r_k|)+f_jk(|m−r_k|)]` over spectators, `f_ab(r)=Σ_l fits[s_ab]_l exp(−al5_l r²)`; floor the total at zero. Uses the midpoint geometry of M04's `d3` integration (lines 1052–57). Vacuum for an isolated pair, saturation rather than polynomial extrapolation at high load. |
| **J1-local** | Vacuum. Apply the V-local matrix only in the ³S₁–³D₁ space and identity in all other even triplet waves. Its two columns there are `(g_s,g_d)` and `(g_d,g_s−g_d/√2)`. |
| **D-identity** | Vacuum. Keep the incoming S column and reciprocal S–D mixing, but change the J=1 D diagonal of V-local to 1. All other partial waves still follow V-local. |
| **S-column** | Vacuum. Apply only the supplied incoming S column: `I+[(g_s−1)I+g_d T]P_S`, with `P_S` the angular average at fixed pair radius in the triplet. Leaves incoming D and other even waves untouched. This ket correlator need not be Hermitian; norms still use its adjoint. |

These are representatives of the choices, not a claim that a finite list exhausts the arbitrary functions `h(r)P_D` allowed by the radial data. Here `P_D=T P_S T` is the coupled J=1 triplet D projector, not the projector on every L=2 state. No combined load/action changes; alternatives cannot replace the primary after inspection. An explicit later author prescription gets a new label.

Dev uses the original [A=3 moments](a3-moments.md), [A=3 charge](trinucleon-ff-locv.md), [⁴He diffraction](he4-ff.md) and [¹⁴C transition](c14-gt.md). An unresolved crossing or a statistically unresolved difference is to be reported as such. Validation remains unopened.
