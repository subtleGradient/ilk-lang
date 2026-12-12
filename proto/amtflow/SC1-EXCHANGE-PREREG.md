# SC-1 exchange action audit: preregistration

Frozen 2026-12-12, before any check was written or run. This audits the conditional coupling **C1+X** from [SC1-E1](SC1-E1.md#minimal-local-coupling-c1x-ours-conditional) when it is read as the local action L_int = −q ℛ, with q = 1 − loads ([PP 155](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L155)) and ℛ = e_q = P_c s²(1 + 2αΦ), the SC-1 reserve. (ℛ is written as `R` in code; it is distinct from the channel rotation R = λ∇β.) Results go in [SC1-EXCHANGE.md](SC1-EXCHANGE.md). Code goes in `shatter/sc1_exchange.py` and `shatter/sc1_exchange_check.py`.

**Scope.** A local action only. Background currents and moving-face power belong to the joint-current agent. Exact Fractions are used throughout, except one floating capacity scan. No campaign. The audit stops at a discriminating verdict.

## Frozen readings

- **Free channel sector.** The plane transverse sector of [AC-W2](AMT-WAVE-CURRENT.md#proposed-ac-w2--work-consistent-wave-current), with λ(t, x), polarization β = ε·x, V = t_p ∂_tλ and B = ℓ∂_xλ, where ℓ = c t_p. Its Lagrangian is taken to be L_ch = (P_cα t_p²/2c²)(λ_t² − c²λ_x²). Control X1 must confirm that its Legendre energy is u_w.
- **Loads on this sector.** (V² + |λ∇β|²)/(αc²) = (t_p²λ_t² + λ²)/(αc²), using PP 151's rotational speed, as in AMT-CHANNELS. B does not enter q.
- **Load classes:**
  - V is the rate of a displacement (PP 191).
  - λ∇β and ∇h are potential derivatives (Clebsch velocity).
  - v₀ is an imposed background parameter.
- **Couplings, all OURS:**
  - **A−:** L = L_ch − qℛ.
  - **A+:** L = L_ch + qℛ, the "pressure as Lagrangian" sign.
  - **I:** q imposed on the material and not varied; this is SC1-E1's C1 with no channel reaction.
  - **D:** the double count, L_mat(q) − qℛ + L_ch with L_mat = −e(h; q) already containing −qℛ.
- **Units.** Test units c = 3, ρ = 2, α = 1/137, t_p = 2, so P_c = 9 (as in the AMT checks). SC-1 units are also used for the capacity scan.

## Claims to test, each with its falsifier

| # | Claim | Falsified if |
|---|---|---|
| X1 | L_ch's Legendre energy equals AC-W2's u_w = (P_cα/2c²)(V² + B²), checked against `amt_wave_current` on plane jets | any mismatch |
| X2 | With ℛ = 0, A± reduce to AC-W2: ω² = c²k² | otherwise |
| X3 | A−: inertia rises by 2ℛ t_p²/(αc²); the high-k speed² is c²/(1 + 2ℛ/(P_cα²)); a tachyonic band k < √(2ℛ/P_c)/(αℓ) has k → 0 growth rate² = ℛ/(t_p²(P_cα²/2 + ℛ)) | any formula fails exactly at the reference ℛ = P_c or at an off-reference ℛ |
| X4 | A+: the kinetic coefficient is negative iff ℛ > P_cα²/2. Then ω² < 0 for every k, with \|ω\| ∝ k (Hadamard ill-posed) | the kinetic coefficient stays positive at reference, or ω² > 0 for some k |
| X5 | No sign s ∈ {±1} of L = L_ch + s qℛ gives both a positive kinetic coefficient and a non-negative mass² on the plane sector for ℛ > P_cα²/2, because q charges λ_t² and λ² with the same sign | some sign is healthy |
| X6 | The Legendre energy of A− differs from the ledger bookkeeping qℛ + P_c(1 − q) + u_w by an exact nonzero amount on an admissible jet | they agree |
| X7 | D doubles ℛ in every result of X3–X4 | otherwise |
| X8 | Potential-class loads: Bateman's p(−∂_th − ½\|∇h\|²) gives −½n₀\|∇h\|² in L, and A− gives +ℛ\|∇h\|²/c², the opposite sign. The h sector has no supplied kinetic term, so with A− alone h is a constrained variable obeying the elliptic equation ∇·(ℛ∇h) = 0 | the signs agree |
| X9 | Off-reference closure: on s²(1 + 2αΦ) = 1, the I coupling has e_q = P_c exactly at rational points s < 1. A capacity scan gives the sub-interval of s where some isochoric state with that Φ is within the shear stress cap αP_c and \|log X̂\| ≤ 2. At those points the momentum exchange −P_c∇q still has no channel counterpart, and the A− dispersion of X3 still applies | no off-reference rational points exist, or the capacity interval is empty |

## Decision

- **L_int = −qℛ is rejected as a local action** on the AC-W2 plane sector if X3 and X5 hold. A+ is rejected if X4 holds.
- **C1+X then survives only as an unspecified exchange postulate,** coupling I with an exchange source not derived from any action. It inherits X9's partial closure.

No campaign, no channel action proposed, no physical claim.
