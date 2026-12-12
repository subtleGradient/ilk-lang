# SC-1 exit E1: decoupling q from pressure conserves only by deleting the feedback

**Result (diagnostic, no physical promotion).** I ran the [preregistered](SC1-E1-PREREG.md) E1 map test (freeze `91951f2`) with q computed from source channels only and no material velocity assigned to slip.

- **E1 does open a two-sided rest neighbourhood.** With unloaded channels, SC-1 is recovered exactly and compression is allowed up to SC1-TANGENT's causal limit.
- **Energy closure and loaded moduli conflict over an open set.** Within A1–A5, conservation against the proposed channel energy P_c(1 − q) cannot hold for all states while the moduli soften with q as CM 1145 states. The [exchange audit](SC1-EXCHANGE.md) found off-reference matches missed by the original grid.
- **Decoupled E1 (C0) is conservative, compatible with R1 and causal,** precisely because it deletes the channel-to-material feedback the source asserts.
- **The minimal local coupling that restores both** is an exchange 4-force e_q ∂_νq received by the channel sector. In any action-based channel theory, that is L_int = −q R with R = e_q. No source supplies it.

- Instrument: [shatter/sc1_e1.py](shatter/sc1_e1.py), with planted controls in [shatter/sc1_e1_check.py](shatter/sc1_e1_check.py).
- Receipt: [shatter/sc1_e1.json](shatter/sc1_e1.json).
- Run: tosh, `python -O`, one thread, 0.15 s.
- Method: Fractions where the statement is algebraic; floats only for the jet derivative and the speeds. No campaign and no time integration.
- Units: c = ρ_τ = n₀ = 1, P_c = ½. Variants 1a (m = ½) and 1b (m = 1), primary Φ_N.

## Falsifiers

| # | Check | Outcome |
|---|---|---|
| F1 | q from channels only | `amt_channels.forward(m, f)` has no material argument. 200 random rational channel states gave q ∈ [0.509, 0.939]; states outside (0, 1] are refused. **Pass.** |
| F2 | Frame | The q from the tensor projected on u_g is exactly 3/4 under rational boosts β = 3/5, 5/13, 12/13, and the rest channels are recovered exactly. The naive −U_lab,00 = γ²(q − β²/q) gives 27/64, 1121/1728 and **−261/100**. Any coupling must use the u_g projection. **Pass.** |
| F3 | Steady flow, unloaded channels | (m + s)γ = m + 1 gives, at v = 3/5: s = 7/10 and p/P_c = 49/100 for 1a; s = 3/5 and p/P_c = 9/25 for 1b. Meanwhile **q = 1**, so the mismatch is 51/100 and 16/25. The leading term is (w₀/ρ_τ)v², with coefficient 1.49999925 or 1.999998 at v ≈ 2×10⁻³. **CM 193's streamline depletion cannot be represented** without assigning velocity (refused). |
| F4 | Rest-start compression, q ≡ 1 | C0, C1 and C1+X equal SC-1 exactly (energy difference 0), with no exchange since ∂q = 0. The SC1-TANGENT causal set is unchanged (1a still turns superluminal between s = 32 and 64; s = 64 gives ω² = 1.0019). **Two-sided rest neighbourhood: yes.** |
| F5 | Noether, off shell | ∂_μT^μ_ν + ψ^A_ν E_A + e_q ∂_νq = 0 on a manufactured jet with moving body, nonuniform q and e_q = 0.490: residual 8.6×10⁻¹³ (1a) and 9.0×10⁻¹³ (1b). Dropping the e_q term leaves 0.064; flipping its sign is caught. **On shell: ∂_μT^μ_ν = −e_q ∂_νq.** |
| F6 | C0 under load | c_L² stays 0.6732 for all q, while the source c_local² = q c₀² gives 0.0673 at q = 0.1. **C0 deletes the loaded-speed feedback.** |
| F7 | Energy closure | Exact residual (e_q − P_c)∂_tq, with e_q = s²(P_c + αΦ). On the test grid it vanishes only at (s, Φ) = (1, 0); in general on s²(1 + 2αΦ) = 1. See also the theorem below. |
| F8 | C1 loaded speed | c_L²(q)/(q c_L²(1)) = (m + 1)/(m + q) to 10⁻⁸: 1.2, 1.5, 2.0, 2.5 for 1a at q = 0.75, 0.5, 0.25, 0.1. C1 softens less than the source, because the reserve pressure in the inertia scales with q too. Ignoring that, i.e. CM's fixed-ρ_τ reading, misses by 0.168 (1a) and 0.084 (1b). |
| F9 | SC1-R1 | C0 leaves [R1](SC1-RELAX.md)'s exact conservation untouched, since the mechanics are unchanged. C1 adds exactly −e_q Dq to u·∇·T, by the F5 identity contracted with u. R1's memory and heat dependencies enter the same Noether identity as separate explicit terms; R1's own check was not rerun. |

## Exact obstruction

Assume a material energy e(s, Φ, q) with no channel-side exchange (A5: channel energy E_ch = P_c(1 − q), transported by its own current).

1. **Energy.** With E_ch's own transport, local closure of e + E_ch for every state requires **e_q ≡ P_c**.
2. **Consequence.** Then e = e₁(s, Φ) + P_c(q − 1). So p = s e_s − e = p₁ + P_c(1 − q), and **K = s ∂_s p and μ do not depend on q**. Checked exactly: at s = 1, q = 1, 3/4, 1/2 give p = 1/2, 5/8, 3/4 with K = 1 every time.
3. **Contradiction.** CM 1145 requires K and μ to scale with q; C1 does (K = 1, 3/4, 1/2). ∎
4. **Momentum fails as well.** The material receives −e_q∇q, and `amt_channels.current` and `balance` take no material input. Reading the channel's own force P_c∇q/q² as the reaction needs e_q = P_c/q²: that is 8/9 and 2 at q = 3/4 and 1/2, against SC-1's ½.

For varying q, C1 matches the exchange coefficient of the [PP 131 ledger](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L131) on the curve s²(1 + 2αΦ) = 1, including but not limited to rest. This does not supply the missing momentum exchange.

## Does decoupling hide missing feedback?

**Yes, exactly.** C0 is conservative (F5 with e_q = 0) and compatible with R1. It is two-sided and causal (F4), and frame-safe if q is projected (F2). It achieves all that because the material never sees the channel (F6) and the channel never sees the material. Evidence from a C0 run says nothing about AMT channel–material coupling.

C1 exposes what is missing as an exact non-conservation, −e_q ∂_νq.

## Minimal local coupling (C1+X, OURS, conditional)

**Subsequent verdict:** the [local action test](SC1-EXCHANGE.md) rejects both signs on AC-W2's transverse sector. The balance below is a requirement, not a working dynamics. The proposed action term represents the material coupling once, not a second addition.

The smallest addition that keeps CM 1145 loading (C1) and restores total conservation is a channel balance carrying the exchange:

∂_μ J_ch^μ_ν = +e_q ∂_ν q,  e_q = s²(P_c + αΦ)  (cold Φ_N; add R1's explicit terms as R1 does).

In an action-based channel theory this follows from L_int = −q[u_g, L, V, λ, β] · R[material] with R = e_q. Variation then adds R ∂q/∂(channel field) to each channel equation; for slip, that is −2R V/(αc²). It is covariant if q is the u_g-projected scalar (F2). It requires a channel action or a dynamical exchange law. [AMT-CHANNELS](AMT-CHANNELS.md) records that the source has neither, and its flat channel current already fails conservation (C2 there).

**Falsifiable predictions of C1+X:**
- **Exchange power.** At reference material it equals the PP 131 ledger exactly (e_q = P_c). Elsewhere it differs by (e_q − P_c)∂_tq.
- **Loaded speed.** It follows F8's (m + 1)/(m + q) law, not CM 1151's √q.
- **Steady flow.** With unloaded channels it keeps the F3 mismatch (q = 1, while p depletes by (w₀/ρ_τ)v²).

## Scope

- **Assumptions and couplings:** A1–A5 and C0/C1/C1+X are as frozen. Cold Φ_N only. R1 is taken as given (its checks are another agent's).
- **Steady flow:** F3 uses relaxed, irrotational relativistic Bernoulli flow, so Maxwell stresses enter at O(μτ∇v) beyond the leading coefficient.
- **Numerical precision:** the jet check is a finite-difference identity at ~10⁻¹² precision, not symbolic.
- **Not decided:** whether AMT should adopt C0, C1+X or E4. No channel action, assignment of material velocity, campaign or physical claim.

## Replay

```sh
tools/ilk-remote --lane amt-sc1-e1 --no-merge --fetch proto/amtflow/shatter/sc1_e1.json tosh -- \
  nice -n 15 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  bash -c 'cd proto/amtflow/shatter && ilk-python -O sc1_e1_check.py && ilk-python -O sc1_e1.py'
```
