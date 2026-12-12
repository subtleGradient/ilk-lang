# SC-1 exchange audit: L_int = ∓qℛ is not a healthy local action

**Verdict (discriminating, diagnostic only).** I audited [SC1-E1](SC1-E1.md)'s C1+X as the local action L_int = −qℛ on [AC-W2](AMT-WAVE-CURRENT.md)'s plane transverse sector, with q = 1 − loads and ℛ = e_q the SC-1 reserve. The [preregistration](SC1-EXCHANGE-PREREG.md) was frozen at `68b955f`.

**The action fails for every ℛ > 0, with either sign:**
- **A− (L_ch − qℛ)** is tachyonic, growing at roughly the Planck rate. It also slows slip waves to c/√(1 + 2ℛ/(P_cα²)), which is **0.00516 c** at the reference material.
- **A+ (L_ch + qℛ)** is superluminal for ℛ < P_cα²/2, and a ghost (Hadamard ill-posed) above that.
- **The cause:** PP's q charges λ_t² (through slip V) and λ² (through the rotation λ∇β) with the **same** sign. A Lagrangian needs the kinetic and mass terms to have opposite signs.

**What survives.** C1+X survives only as an unspecified exchange postulate: coupling I (q imposed on the material, no channel reaction) plus an exchange source. Its energy closes on the whole curve s²(1 + 2αΦ) = 1, which includes off-reference points inside capacity, but **momentum never closes**. No campaign follows.

- Instrument: [shatter/sc1_exchange.py](shatter/sc1_exchange.py), with planted controls in [shatter/sc1_exchange_check.py](shatter/sc1_exchange_check.py).
- Receipt: [shatter/sc1_exchange.json](shatter/sc1_exchange.json).
- Run: tosh, `python -O`, one thread, 33 s (almost all of it the capacity scan).
- Arithmetic: exact Fractions in the AMT test units (c = 3, ρ = 2, α = 1/137, t_p = 2, P_c = 9, ℓ = 6). Only the capacity scan uses floating point, in SC-1 units.
- Scope: a local action only. Background currents and moving-face power belong to the joint-current lane.

## What each load is

The plane sector has λ(t, x), polarization β = ε·x, V = t_p λ_t and B = ℓλ_x. On this sector the loads are (V² + λ²)/(αc²). B does not enter q.

| Load | Class | Under −qℛ | Under +qℛ |
|---|---|---|---|
| V = t_p λ_t (rate of a displacement, PP 191) | velocity | +ℛV²/(αc²): **adds inertia** 2ℛt_p²/(αc²) | removes inertia → ghost |
| λ∇β (Clebsch rotation, a potential derivative) | here the field value λ itself | +ℛλ²/(αc²): **tachyonic** mass | healthy mass |
| ∇h (longitudinal, a potential derivative) | gradient of h | +ℛ\|∇h\|²/c², the opposite of Bateman's −½n₀\|∇h\|² (X8). With no supplied h kinetic term, h is an elliptic **constraint** ∇·(ℛ∇h) = 0 | Bateman's sign |
| v₀ | imposed background | material reserve only | same |

**Legendre energy versus imposed parameter (X6).** As an action, A− has energy H = u_w + ℛ(1 + ℓ_V − ℓ_R): the velocity load **raises** the energy. Under the ledger bookkeeping qℛ + P_c(1 − q) + u_w, loading lowers the reserve instead. The exact difference is 2ℛℓ_V − P_c(ℓ_V + ℓ_R). For example, it is 137/900 at ℛ = P_c on a λ = 0 jet.

**Double counting (X7).** C1's material energy e = ms + qℛ already contains −qℛ. Adding L_int on top doubles ℛ everywhere; at reference, for example, the high-k speed drops from 0.00516c to 0.00365c. The correct total is L = −ms − qℛ + L_ch. SC1-E1's wording, "L_int = −qℛ", describes that same term, not an addition to it.

## Dispersion

The free channel Lagrangian L_ch = (P_cα t_p²/2c²)(λ_t² − c²λ_x²) has Legendre energy exactly equal to AC-W2's u_w = (P_cα/2c²)(V² + B²) on three plane jets checked against `amt_wave_current` (X1). Each jet's q also equals 1 − (V² + λ²)/(αc²) exactly. With ℛ = 0, both signs reduce to ω² = c²k² (X2).

With the coupling (A∓), ω² = (g k² − μ)/a. Speeds are in units of c, wavenumbers in units of 1/ℓ, rates in units of 1/t_p.

| ℛ/P_c | Coupling | Inertia ÷ AC-W2 | High-k speed | Tachyonic for k ℓ < | k → 0 growth × t_p |
|---:|---|---:|---:|---:|---:|
| 1 (reference, and every point on the closure curve) | A− | 37 539 | **0.00516** | 193.7 | **0.99999** |
| 2 | A− | 75 077 | 0.00365 | 274 | 0.99999 |
| 1/9 | A− | 4 172 | 0.0155 | 64.6 | 0.99988 |
| α²/2 (threshold) | A− | 2 | 0.707 | 1.0 | 0.707 |

All A− formulas hold exactly (X3):
- high-k speed² = c²/(1 + 2ℛ/(P_cα²));
- tachyonic band k < √(2ℛ/P_c)/(αℓ);
- growth² = ℛ/(t_p²(P_cα²/2 + ℛ)).

At reference the inertia ratio 37 539 is 1 + 2/α². It is the ledger's slip coefficient ρ/α against AC-W2's αρ/2. Every wavelength above about 0.03ℓ grows at close to the Planck rate.

Under **A+**, the kinetic coefficient is A₀ − ℛt_p²/(αc²):
- **Above threshold (ℛ > P_cα²/2), exactly (X4):** the coefficient is negative, ω² < 0 at every k, and |ω| ∝ k. The initial-value problem is ill-posed. At reference ω²/(c²k²) = −2.66×10⁻⁵.
- **At threshold:** the coefficient is degenerate.
- **Below threshold** (beyond the preregistration, but exact): the field is hyperbolic with mass² ≥ 0, but high-k speed² = c²/(1 − 2ℛ/(P_cα²)) > c². For example ω²/(c²k²) = 2 at ℛ = P_cα²/4.

**X5, strengthened.** For every ℛ > 0, neither sign is healthy and causal. In SC-1 units the A+ threshold is s²(1 + 2αΦ) = α²/2, so it is reached only in near-vacuum material, s ≈ α/√2.

## Off-reference closure (X9)

On s²(1 + 2αΦ) = 1, e_q = P_c exactly, and not only at the reference state. Rational points s = 1/2, 9/10, 99/100, 999/1000, 9999/10000 have Φ = 205.5, 16.07, 1.391, 0.1372, 0.01370, and each gives e_q = 9 = P_c exactly. SC1-E1's "(1, 0) only" was a property of its grid, not of the curve.

**Inside capacity.** I scanned 48 Lode angles under the shear stress cap αP_c and |log X̂| ≤ 2. The curve stays within capacity for **s ∈ [0.999098, 1]**, where the curve's Φ equals the largest reachable Φ = 0.1238. So there is a short in-capacity arc of exact energy closure, not a unique point.

On that arc:
- the imposed-q energy residual is zero;
- the momentum exchange −P_c∇q still has no channel counterpart (`amt_wave_current.wave` takes no material input);
- the action readings are unchanged: since e_q = P_c, A− shows exactly the reference tachyon and slowdown above, and A+ the reference ghost.

## Controls

Every planted error was caught:
- using the CM photon normalization (κ = 2P_c/α) for L_ch breaks X1;
- flipping the coupling sign inside the A− formulas breaks X3;
- treating the ledger as the action's energy fails X6.

`need()` raises under `-O`.

## Verdict

- **Rejected as local actions on the AC-W2 plane sector:**
  - L_int = −qℛ: tachyonic, and slows light to about αc/√2 at reference;
  - L_int = +qℛ: superluminal below threshold, ill-posed above it;
  - the double count: worse still.
- **Remaining option.** C1+X is admissible only as a non-action exchange postulate: coupling I plus a source with no derivation. Its energy closes on the curve, including the in-capacity arc s ≥ 0.999098, but momentum never closes.
- **What a healthy coupling would need.** A different q, one that charges kinetic and displacement terms with opposite signs, or different channel variables. Neither is in the sources.

This verdict rests on AC-W2's plane-sector variables. A channel theory whose variables make λ∇β a velocity rather than a field value would need its own audit.

## Replay

```sh
tools/ilk-remote --lane amt-sc1-exchange --no-merge --fetch proto/amtflow/shatter/sc1_exchange.json tosh -- \
  nice -n 15 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  bash -c 'cd proto/amtflow/shatter && ilk-python -O sc1_exchange_check.py && ilk-python -O sc1_exchange.py'
```
