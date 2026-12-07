---
id: task-nuclear-calc-m05-final-audit
level: low
status: pending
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

Done when `nuclear/theory/results/m05-final-audit.md` reports all seven with receipts. Post
one concise summary on [#105](https://github.com/lilalittle/asymmetric-tensor/issues/105), leading with what held up.
