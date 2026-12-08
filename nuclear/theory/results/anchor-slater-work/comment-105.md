We implemented your heavy-nucleus sketch and checked it on M05's own cores only. It uses a spherical HO Slater determinant per species, exact direct and exchange traces in all four parity/spin channels, `poly[ch](Σ)`, Σ from `(2*J_dir - J_exc) @ s_qq + 2*J_dir @ s_pn`, (1+Σ_pp)V_Coul and V_LS from `fits["l_*"]`, and it minimises over (b_p, b_n). It reproduces your α (−28.2420 vs −28.2432 MeV at b = 1.43). In the Brink limit (same determinant) its traces agree with the Stage 2 kernel: ¹⁶O to 1 keV with compliance switched off, and Σ̄ to within 0.01.

Variational results:

| core | E (MeV) | r_E (fm) | Σ̄ |
|---|---|---|---|
| ¹⁶O | −132.6 | 2.56 | 0.37 |
| ⁴⁰Ca | −414.3 | 3.16 | 0.55 |
| ⁵⁶Ni | −580.3 | 3.40 | 0.63 |

¹⁶O is within 5–8 MeV of converged Stage 2. ⁴⁰Ca and ⁵⁶Ni come out denser and 45–125 MeV more bound.

Three points decide the numbers, and the sketch doesn't fix them:

1. **Σ_ab.** `poly[ch]` needs one Σ per pair. A Σ defined per orbital pair changes when the occupied orbitals are rotated among themselves. We used the species-pair spectator mean, ½(Σ̄_q + Σ̄_q′) minus the pair's own mutual wake, which reproduces `alpha_immersion_eos` at A = 4 (M05 L282–288, L328–338). Is that your intent? And should Σ enter `poly` to all orders, or truncated like Stage 2's C3/IE4 terms (L777–779)? On the same ⁴⁰Ca determinant at Σ̄ ≈ 0.96, the three readings give −272 (all orders), −122 (C3) and −327 MeV (IE4), with Stage 2's df/dt terms off.
2. **V_LS in a total energy.** M05 uses the λ fold only as a potential for one valence nucleon (L973–978, L1017–1018). For a core's own energy, is it ½Σ⟨V_LS⟩ (the field comes from the same nucleons) or Σ⟨V_LS⟩? For ⁵⁶Ni the difference is 52 MeV.
3. **On the R_scale question above.** Stage 2 as published has no minimum in the scale. At a 24-point Euler grid, ⁴⁰Ca goes from −288 MeV at the assigned 2.42 fm to −339 at 2.0, −481 at 1.6 and −1227 at 1.0. ⁵⁶Ni behaves the same way, and every core except ¹⁶O does on the 4-point scan. The descent comes from the cluster-only kinetic terms df and dt (L582–587, L686, L693–705). With both zeroed, the energies at the assigned scales move by 0–17 MeV, and in E_C3 the small-scale descent is gone. At 1.0 fm, ⁴⁰Ca is −222 MeV against −311 at its assigned scale. So a variational R_scale rule needs those terms fixed first.

Also, for the record: of the quoted energies, ¹⁶O −128.20 is the E_IE4 column, while ²⁴Mg/²⁸Si/³⁶Ar −203.06/−239.94/−304.91 are E_C3. All four are 4-point-grid values.
