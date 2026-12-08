<!-- openai/gpt-6.2-astra#xhigh · attack · ses_db0932c4effewIM5AaQ9gc9c7g · 377 s -->

**The first calculator has already failed its stated stop rule.** I would record that result, move the form-factor data check to the front, and keep the mirror calculation as a pilot with a stronger control.

### BLOCKING — #1 fails on the carbon transition selected before lookup

The [¹²C adopted evaluation, Kelley, Purcell & Sheu, *Nucl. Phys. A* 968 (2017)](https://www.nndc.bnl.gov/nudat3/getdataset.jsp?nucleus=12C&unc=nds), lists **\(B(E3;3^-_1\to0^+_1)=12(2)\) W.u.** for the 9641-keV state under *Additional Gamma Data*. This is already the downward strength: no factor of seven. At \(A=12\), one E3 Weisskopf unit is \((3/6)^2(1.2A^{1/3})^6/(4\pi)=8.554\ e^2\mathrm{fm}^6\). Thus the evaluated strength is **\(102.7(17.1)\ e^2\mathrm{fm}^6\)**, consistent with the \(103(17)\) tabulated by [Bijker & Iachello (2002)](https://arxiv.org/html/nucl-th/0203072).

The prediction is **50.3**, a factor **2.04** low; its ×1.5 acceptance interval ends at **75.45**, below even the one-standard-deviation lower value. Removing screening gives **61.2**: still a miss, but *closer*. The oxygen arithmetic and cited oxygen measurements check out. They cannot rescue the designated carbon gate, especially since oxygen was explicitly a seen pilot. Carbon E4 also needs a state identifier: ENSDF lists a questionable 13.3-MeV \(4^+\) below the established 14.079-MeV \(4^+\). Do not switch to whichever has a recoverable strength. **Stop expansion.** This rejects the radius-conditioned rigid-strength prescription, not all cluster geometry.

### BLOCKING for a usefulness claim — #2’s mirror comparator is too weak, and its convergence test misses the tail

I checked the non-extrapolated masses in `nuclear/atlas/ground-states.csv`. In the atomic-mass convention using \(m_n-m_{\rm H}\), before the small electronic-binding correction:

| Mirror pair | AME \(D\), MeV | Proposed uniform sphere | Simple neighbor interpolation |
|---|---:|---:|---:|
| ¹³C/¹³N | 3.003 | 3.674 | 3.023 |
| ¹⁴C/¹⁴O | 6.553 | 7.767 | 6.560 |

The last column linearly interpolates **\(D/|N-Z|\)** between the nearest bracketing non-target mass numbers, 12 (¹²B/¹²N: 2.767 MeV per unit) and 15 (¹⁵N/¹⁵O: 3.537), then restores \(|N-Z|\). It uses neighboring measurements, so it is a practical comparator, **not** a mass-independent theory. It is also a post-hoc diagnostic, not a new blind score. But it establishes something decisive about these two cards: a four-hour solver could pass *both* 0.30-MeV gates and still lose badly to microsecond arithmetic. Keep the sphere for the no-data comparison; also compare to first-order Coulomb on the **same charge-symmetric packet state** to isolate what the extra AMT terms buy.

There is a separate numerical risk. `temp.py` 2227–2255 at `d2bda8d` supplies only five configurations per carbon isotope. Adding **midpoints** tests sampling *inside* those rails, not whether their outer endpoint is adequate. This matters especially for ¹³N: AME gives \(S_p=1.943\) MeV, versus \(S_n=4.946\) MeV in ¹³C. The proton tail can change the Coulomb expectation while the mirror difference appears converged on the compact basis. NG 1118 itself prescribes extended spatial rails rather than inflated packet widths. Add at least one symmetric **outward** rail extension and apply the same 50-keV stability gate to it. If it fails, report numerical nonconvergence, not a failure of charge symmetry.

Also label IE4-plus-box as **our Hamiltonian choice for these cards**: `temp.py` 2244 sets `use_ie4=False` for ¹³C, and 2269–2280 uses `hc3 + dtb` for ¹⁴C. Identical treatment of both mirrors is right; it is not a replay of the carbon calculation. NG 1228 already compares both carbon masses to experiment, so this tests transfer to their mirrors, not four unseen masses.

### MINOR — #3 is worth attempting; verify the scoring data before writing the operator

There is better evidence for feasibility than the proposed citation alone: [Beck et al., *Phys. Rev. Lett.* 59, 1537 (1987)](https://doi.org/10.1103/PhysRevLett.59.1537) report extracted charge and magnetic form factors for **both** targets over \(0.3\lesssim Q\lesssim2.9\ \mathrm{fm}^{-1}\). I verified the range and observables, **not** a point table. Secure the six or more eligible points, units, errors, and experiment IDs first. Do not count the same measurements again through Amroun’s combined world-data analysis. If the points cannot be recovered, stop for lack of validation data, before spending 2–3 days on code.

The slope test is sound as an implementation check, not evidence that the calculated shape works: M03 937–954 constructs the radii with precisely the stipulated contraction. At \(q=2.5\), the proposed same-radius Gaussian gives only **0.032** (³H) and **0.015** (³He); an absolute-error allowance of 0.05 is larger than these signals. Publish residuals by \(q\) and in experimental uncertainties alongside the engineering gate. Runtime is credible here: the [cake M03 receipt](nuclear/upstream/replay/cb149d3/cake/trefoil_03_part2_fewbody_quantum_a1_to_a5.receipt.txt) records **10 s** for the complete upstream script. Data provenance, not CPU, is the immediate bottleneck.

**What the plan gets right:** it distinguishes conditional predictions from derived sizes, spots the asymmetric A=7 solver switches (M04 3273–3278), and correctly distinguishes *never closer than Schmidt* from *always wrong sign*. Retiring chart-wide block-bond is justified: even without continuous collapse, v2’s lattice-only RMS was 270.6 MeV. The trust risk is moving a gate after seeing a miss. Preserve carbon as a negative result; do not change its length prescription now and call the same transition held out again.

VERDICT: BLOCKING
