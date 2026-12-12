# SC-1 E1 map test: preregistration

Frozen 2026-12-12, before any E1 check was written or run. It executes the test proposed in [SC1-DOMAIN §3](SC1-DOMAIN.md#3-is-there-a-two-sided-rest-neighbourhood) for exit **E1**: keep the SC-1 mechanics, let mechanical pressure exceed P_c, and treat q = α_s² as a channel quantity. Results go in [SC1-E1.md](SC1-E1.md). Code goes in `shatter/sc1_e1.py` and `shatter/sc1_e1_check.py`. Exact arithmetic (Fractions) is used where the statement is algebraic. Floating point is used only for the jet derivative check and the speeds. No campaign and no time integration. Diagnostic only.

## Assumptions (frozen)

- **A1 — q comes from source channels only.** q = 1 − (v₀² + |L|²)/c² − (|V|² + |R|²)/(αc²) ([PP 155](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L155)), evaluated by [`amt_channels.forward`](shatter/amt_channels.py) on supplied channel fields in the metric rest triad of a supplied congruence u_g. **No material velocity, density or strain is assigned to v₀, L, V or R.**
- **A2 — mechanics.** SC-1 per [SC1-TANGENT](SC1-TANGENT-PREREG.md#model-family-e-ours-labelled), with variants 1a (m = ½) and 1b (m = 1), primary Φ_N, and units c = ρ_τ = n₀ = 1, P_c = ½. Cold energy: e = m s + P_c s² + α s² Φ.
- **A3 — the R1 subsystem** ([SC1-RELAX](SC1-RELAX.md)) is taken as given and not modified. Its heat store adds inertia only.
- **A4 — three couplings, all labelled OURS:**
  - **C0:** no q anywhere in the material law.
  - **C1:** CM 1145 read literally with q external, so both moduli are scaled by q: e = m s + q(P_c s² + α s² Φ), and K = 2qp and μ = qαs² follow.
  - **C1+X:** C1 plus an exchange term in the channel balance chosen to restore total conservation.
- **A5 — channel energy density.** E_ch = P_c(1 − q), as in [AMT-CHANNELS](AMT-CHANNELS.md#force-energy-and-moving-faces). Its own transport is not modified.

## Checks and falsifiers

| # | Check | Falsifier (E1 or the stated coupling fails if…) |
|---|---|---|
| F1 | q depends only on channel inputs and stays ≤ 1 on random rational channel data | any material quantity is needed to evaluate q, or q > 1 |
| F2 | Frame: q from the u_g-projected tensor is boost-invariant for rational boosts; the naive −U_lab,00 is a control that must differ | the projected q changes under a boost, or the naive control agrees |
| F3 | Steady flow from a rest reservoir with unloaded channels: q = 1 while p/P_c = s(γ)², exactly at v = 3/5 | E1 reproduces CM 193's streamline depletion without assigning material velocity to a channel |
| F4 | Rest-start compression with q ≡ 1: C0, C1 and C1+X reduce identically to SC-1 | any coupling changes SC-1 at q ≡ 1, or the SC1-TANGENT two-sided causal set is lost |
| F5 | Noether identity off shell: ∂_μT^μ_ν + ψ^A_ν E_A + e_q ∂_νq = 0 on a manufactured jet, so on shell ∂_μT^μ_ν = −e_q ∂_νq. Control: dropping the e_q term leaves a residual | the residual does not vanish, or the control does not fail |
| F6 | C0 hides feedback: its loaded speeds are independent of q, while the source predicts c_local = √q c₀ (CM 1151, NG 1588) | C0 reproduces the source's loaded speed |
| F7 | Energy closure of C1 against E_ch: the residual is (e_q − P_c) ∂_t q, zero only where s²(1 + 2αΦ) = 1 | closure holds anywhere else, or the momentum exchange −e_q∇q has a source counterpart |
| F8 | C1's loaded isotropic speed against NG 1588: predicted ratio c_L²(q)/(q c_L²(1)) = (m + 1)/(m + q) at s = 1 | the measured ratio differs |
| F9 | SC1-R1: C0 leaves R1's exact conservation intact; C1 adds exactly −e_q Dq to u·∇·T | any other residual |

## Decision rules

- **If F5 and F7 hold,** E1 with source channels only cannot be both loaded per CM 1145 and conservative without an added exchange. That is an exact obstruction within A1–A5.
- **The minimal local coupling** is then the exchange F_ν = e_q ∂_ν q received by the channel sector. In any action-based channel theory this is equivalent to L_int = −q[channels]·R[material] with R = e_q. It is not supplied by the source.
- **If F6 holds,** C0 is conservative only because it deletes the source's channel-to-material feedback.

No result here assigns material velocity to slip, selects a channel action, or promotes anything physically.
