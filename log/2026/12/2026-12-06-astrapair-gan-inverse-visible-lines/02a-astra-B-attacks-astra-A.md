<!-- openai/gpt-6.2-astra#high · attack · ses_db2b951f8ffe5wmwRgmLHVwaS6 · 70 s -->

**The previous blockers are resolved.** The revised benchmark can be frozen for synthetic conformance and a descriptive catalogue check. It cannot close the measured-inference task.

I checked two points that could have reversed that judgment:

- **Calibration and ambiguity:** Using `python3 -c` on the synthetic definitions, I get \(2u=0.0141421356\) nm. For the nonzero-correction β fixture, the worst stress gives \(d=-0.085\) nm and leaves **0.0008578644 nm** inside the pass boundary. Ignoring the correction instead gives a nominal miss. For the 420 nm reading, the center distances are 9.7065, 14.1730, 66.2738 and 236.4696 nm in δ, γ, β, α order. Both δ and γ round to 420 nm. The test therefore distinguishes *ranking the printed center* from *identifying which line produced the reading*. The separate arithmetic oracle now checks both.
- **Reference admissibility:** The [NIST ASD v5.12 H I query (2024)](https://physics.nist.gov/cgi-bin/ASD/lines1.pl?spectra=H+I&low_w=409&upp_w=657&unit=1&format=0&show_obs_wl=1&unc_out=1&show_av=3&bibrefs=1&allowed_out=1&conf_out=on&term_out=on) returns the four stated positions, uncertainties and reference codes in the **observed vacuum wavelength** column. Its note explicitly distinguishes the unresolved features from laboratory component groups. The [Rydberg constant](https://physics.nist.gov/cgi-bin/cuu/Value?ryd) and [proton/electron mass ratio](https://physics.nist.gov/cgi-bin/cuu/Value?mpsme) match CODATA 2022. Reporting distances to the published features without issuing an at-rest physical verdict respects what those records establish. I did not score a reference row or verify the deeper calibration ancestry.

**Remaining objections, all MINOR:**

1. **Do not make external blindness a prerequisite for ordinary held-out credit.** `.tasks/task-nuclear-measurement-inference.md:17–19` asks for held-out measurements; `nuclear/solutions/v1/template.md:83–86` requires external evidence of output before disclosure specifically for **blind** credit. A genuinely unused acquisition group, with its selection and exposure documented, could test held-out performance without proving external blindness. The distinction does not rescue the present four rows: they were inspected during design. Keep the measured cell open, but do not impose the stronger requirement on every future attempt.

2. **The fixtures do not test the equality branches.** Replacing `≤` by `<` at the pass boundary, or `>` by `≥` at the miss boundary, would survive the listed end-to-end fixtures. Add two predicate-level tests using exactly representable binary64 operands: test \((|d|,U,\epsilon)=(0.0625,0.0625,0.125)\) for `pass`, and \((0.1875,0.0625,0.125)\) for `unresolved`. Those are unit tests of the comparator, not a change to the 0.100 nm science tolerance. Also reject missing, negative or nonfinite uncertainty before comparison; missing information should not be reported as spectroscopic ambiguity.

3. **Practical risk is launcher availability, not spectroscopy cost.** `tools/README.md:9–15,28–32` supports the choice of Linux `tosh` but not the availability of the requested namespace controls; the normal sync includes untracked files. Preflight the actual frozen launcher there with a harmless dummy batch. Verify that the scorer cannot read a controller-only sentinel and that a timed-out child is reaped and its trial retained. I have not verified those controls or caps on `tosh`. The plan’s fail-closed rule is enough: a launcher failure is an execution failure, not evidence against the line model.

The principal trust risk is presenting “eight held-out rows passed” without saying **synthetic, seven distinct inputs, no held-out acquisition**. Keep those facts together in the result headline, as well as in the receipt. With that scope, I find no reason to delay freezing the benchmark or to broaden the roster.

VERDICT: NO-BLOCKING-OBJECTIONS
