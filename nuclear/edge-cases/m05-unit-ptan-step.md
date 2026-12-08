# Edge case: The unit P_tan makes centred-α energies jump by 5 MeV under a 10⁻⁶ fm move

*Draft, not posted. Found 2026-12-08 while checking upstream `22b2b43` ([impact](../theory/results/upstream-22b2b43-impact.md) §1).*

**What holds up.** With our m05core kernel, the M05 `main()` at `22b2b43` reproduces your new `trefoil_05_Output.txt` exactly. That includes the unit shell projector P_tan = I₃ − n̂n̂ (Tr P_tan = 2) and Eq. (77)'s requirement that P_tan ≡ 0 at true stagnation centres.

**The edge case.** `trefoil_05_supernucleon_periodic_ladder.py:638` (`isobaric_surface_projector`) at `22b2b43` sets
`zeta_i = 1 if |∇_iΣ| > 1e-8 else 0`. At `03af72a` it was the continuous ratio |Σ_j ∇Σ_ij| / Σ_j |∇Σ_ij||r_ij|, which goes
to zero smoothly as an α approaches a symmetric centre. With the step, the energy is discontinuous there. Take the
printed ⁵²Fe winner (I_h 1α+12α, sc = 2.55 fm, your final (6,6,6) grid) and move the central α by δ along a fixed generic
direction:

| δ (fm) | E_LOCV4 at `22b2b43` (MeV) | ζ_centre | E_LOCV4 at `03af72a` (MeV) |
|---|---|---|---|
| 0 | −486.337 (printed) | 0 | −504.806 (printed) |
| 10⁻⁷ | −486.337 | 0 | −504.806 |
| 10⁻⁶ | **−481.215** | 1 | −504.806 |
| 10⁻² | −481.180 | 1 | −504.806 |
| 10⁻¹ | −481.185 | 1 | −504.813 |

So the printed I_h energy is an isolated point **5.12 MeV below every neighbouring configuration**. The same switch
applies to `prep_pn_cfg`'s `surf_ptan` (L1186–1205), so Stage 2C's centred ⁵⁶Fe D_3d candidates are affected too. Eq. (77) names
those, along with the central α of ²⁸Si. The jump also depends on floating-point luck: whether a symmetric centre's
|∇Σ| comes out below 10⁻⁸.

**Reproduce.** `ilk-python nuclear/theory/results/upstream-22b2b43-work/ptan_step.py OUT.json M05_03af72a.py`
([data](../theory/results/upstream-22b2b43-work/ptan_step-cake.json)). It runs in under a minute on one core.

**The question.** Should ζ go to zero continuously as |∇Σ| → 0 (for example |∇Σ|² / (|∇Σ|² + ε²) with ε fixed by
the theory, or the old coherence ratio)? Or is the step intended, so that an exactly symmetric centre is a separate
configuration class? If the step stays, a variational search over free α positions can never land on these winners.

**What we do meanwhile.** Quote the printed centred-α energies as the step rule gives them, labelled. Our
free-shape search ([v3](../theory/results/alpha-shape-gen-search-rule-v3.md)) stays on `03af72a`, where the projector
is continuous.
