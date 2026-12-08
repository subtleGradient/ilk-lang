---
id: task-nuclear-calc-m05-final-audit
level: low
status: done
blocked_by: []
---

# Audit Binyamin's "final" M05 at 03af72a before building on it

Upstream `03af72a` (local subtree pull `ea357c3`) ships a revised M05 and `trefoil_05_Output.txt`
(555.7 s on his machine). Binyamin calls it finalized. Before anything is scored or extended:

1. **Replay** the full run on cake and diff it against his printed output.
2. **Convergence:** Euler grid (now (6,6,6) and (6,5,6); does (8,8,8)/(10,10,10) move anything
   > 0.1 MeV?), Stage 1/3 box, and any other quadrature.
3. **Variational check:** are core scales free and at an energy minimum (scan ± around each)? Is
   the "architecture tournament" winner picked by lowest model energy, with no reference to
   E_exp? List any per-nucleus hand-set inputs that remain.
4. **Computed vs literal** for every Stage 3–4 number (e.g. |M_GT|² in Stage 4B, Q values,
   R_in/R_out, e_eff). Mark each as computed, measured input, or typed constant.
5. **Box consistency:** Stage 3B gates use the 22 fm Σ_crit (0.365) while Stage 1 prints the
   box-free 0.33953. Report which one the decisions use and what changes under the box-free one.
6. **Comparators** for what it prints (exposed; replay only):
   - Stage 2A masses vs liquid drop
   - α half-lives vs Viola–Seaborg / Royer
   - β half-lives vs the same |M|² with standard f-values
   - E2 vs shell-model effective charges, with citations
7. Can the tournament run **without edits** on nuclei it wasn't written for (N = Z beyond ⁵⁶Ni)?
   Don't run it on any; just report what an extension needs and whether that would be our choice.

Done when [`nuclear/theory/results/m05-final-audit.md`](../nuclear/theory/results/m05-final-audit.md) reports all seven with receipts. Post
one concise summary on [#105](https://github.com/lilalittle/asymmetric-tensor/issues/105), leading with what held up.

## Evidence

Results: [m05-final-audit.md](../nuclear/theory/results/m05-final-audit.md), raw output in
`nuclear/theory/results/m05-final-audit-work/`. Drivers: `nuclear/theory/machines/m05final_*.py`. All runs on cake
(lane `m05-final`, cleaned); wall times and peak memory are in the results file.

1. Replay: every line matches except the elapsed time (24.5 s on cake vs 555.7 s).
2. Euler grid: (6,6,6)/(6,5,6) is converged for ¹⁶O only. The other cores shift by +4 to +26 MeV by N = 28–48, and the converged winner changes for ²⁰Ne and ²⁸Si. Box-free Σ_crit(2n) = 0.0698 is converged. Σ_crit^∞(2p) moves 0.3377–0.3408 with r_match. The BW pole's 60-point scan is unconverged: 0.547 MeV / 55.8 keV on a 600-point scan, against 0.542 / 71.7 printed.
3. The Eq. (77) kernel is bounded: every architecture has an interior minimum. ¹⁶O is at its minimum. Seven of nine printed winners sit on an edge of a hand-set three-point scale grid. At the variational minimum the radii are 0.10–0.34 fm below r_exp. Selection uses model energy only. Hand-set inputs remain: architecture lists with internal ratios, scale grids, and the qualifier grid.
4. A table classifies each number as computed, measured input or typed constant. The Stage 3B gate labels, the β |M_GT|² and per-transition Σ, the ¹⁷F 1.12 factor and the "inf (Q<0)" cells are typed.
5. Stage 3B uses the 22-fm pair energies. Its labels are typed text. Box-free, the diproton is bound and the label is wrong, but ΔM changes by only 0.03 MeV.
6. Comparators (exposed). LD rms is 2.2–3.4 MeV against M05's 19.6–24.3. α: Viola–Seaborg 0.27 and Royer 0.32 dex against M05's 0.62. β with standard f gives ratios 0.71–1.01, against M05's 0.93–1.11 with typed Σ. E2 with standard charges is in the table.
7. Not run on new nuclei. `candidate_architectures` falls through to the 14-α list for N_α ∉ {4–10, 13}. An extension needs geometry lists, which would be our choice unless Binyamin freezes them first or we preregister a judgment-free generator.

Added: full M04 at 03af72a (cake, 2178.6 s, 6.18 GiB). Confirmed: Hoyle at −87.530 MeV, 2.800 MeV below the model's 3α threshold (Ex 4.758 vs 7.654). The ¹²C(n,γ₀) line is −1473.9 keV because the model's S_n(¹³C) = −1.474 MeV.

Posted the summary on [#105](https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7488724074) (one comment).
