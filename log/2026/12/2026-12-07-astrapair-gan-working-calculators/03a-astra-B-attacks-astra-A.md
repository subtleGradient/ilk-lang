<!-- openai/gpt-6.2-astra#xhigh · attack · ses_db07f6691ffeXEZRCJsZOujAdr · 291 s -->

**Run the deuteron test. Add a published-density control before promoting the trinucleon test. Keep the mirror work at timing-only: the proposed kernel implements a prescription the pinned monograph explicitly rejects.**

### BLOCKING — The mirror pilot times a different operator from the one whose physics it proposes to test

At `d2bda8d`, **NG:1037–1053** makes two choices that matter for a core plus valence nucleons: subtract the intrinsic α stress from only the highest \(n_c=2k\) modes per species, and evaluate \(w_{\rm co}=\exp[-|\mathbf r_a-\mathbf r_b|^2/(2b_{\rm core}^2)]\) as a two-body **coordinate operator before antisymmetrization**. Line 1053 specifically warns that weighting by generator-packet labels breaks the cancellation of Pauli-forbidden modes.

The proposed `delta_t_box_cm` instead subtracts `sig_a0` from **every** stress eigenvalue (M04:2143–2147), and `co_mask` takes distances between **packet centers** (2187–2192, 2206–2216). These are not equivalent even on a diagonal element. For two independent opposite-spin Gaussian packets of width \(b_{\rm core}\) with coincident centers, the code’s proximity factor is **1**; the expectation of NG’s coordinate factor is **\(2^{-3/2}=0.354\)**. This is a check on the factor, not an estimate of the total energy error. A charge-symmetry null cannot detect a mistake shared by both mirror partners.

There is a second pin mismatch: NG:1118 requires individual widths in **[1.43, 1.56] fm**, whereas the proposed A=14 basis contains 1.65 and 1.75 fm (M04:1299–1316), and the A=11 trimer modes include 1.72 fm (3252–3255). The monograph says to represent the tail by moving packet centers, not by widening the packets. `temp.py`:2223–2255 already provides a bounded-width alternative for A=13,14.

**Disposition:** either call this a test of the *legacy M04 approximation*, with no V3.4 verdict, or implement the core-only increments and coordinate matrix element, validate the Gaussian case, and freeze bounded-width bases before looking at displacements. For an “unchanged” A=10 transfer, freeze its basis generator too; rules for three named nuclei do not determine a fourth.

### BLOCKING for trinucleon promotion — A conventional comparator already clears the 15% accuracy threshold without a new solve

Argonne publishes the actual point-proton and point-neutron densities, not just plotted charge curves: [³H](https://www.phy.anl.gov/theory/research/density/h3.density) and [³He](https://www.phy.anl.gov/theory/research/density/he3.density), AV18+UX VMC tables dated **17 December 2012** ([Wiringa et al., 2014; archive updated 20 February 2025](https://www.phy.anl.gov/theory/research/density/)). I summed \(4\pi r^2\rho_{p,n}(r)j_0(qr)\,\Delta r\) over the 0.1-fm bins, normalized the species integrals to \(Z,N\), and folded with the conventional Kelly nucleon factors already coded at M01:2069–2080. No Collard observable set a coefficient.

| At \(q^2=4\ {\rm fm}^{-2}\) | VMC table + Kelly | [Collard et al., Table II (1964)](https://www.osti.gov/servlets/purl/4621238) |
|---|---:|---:|
| ³H | 0.18044 | 0.175(4) |
| ³He | 0.13935 | 0.1326(15) |

Across the ten proposed rows my provisional median absolute relative errors are **2.9% and 4.5%**, respectively, using the report’s text extraction; verify transcription against the scan before locking the scorer. This is a practical control, not a parameter-count victory: VMC generation was expensive, the densities have sampling error, and Kelly is empirical. But the cost *to this project* is two table quadratures. A 12% result beating a Gaussian and a dipole would not justify replacing that calculation.

Keep the plan’s primary and secondary operators separate. Cross **M03 versus tabulated VMC density** with **M01 versus Kelly nucleon factors** on the same rows. That distinguishes a gain from the nuclear wavefunction from one due to nucleon folding. Replication on another experiment would test reproducibility for these two nuclei; transfer to another nucleus requires freezing one operator and applying it unchanged.

### MINOR for running the deuteron test — Separate its early stop from agreement with measurement

The revised CD-Bonn control and the explicit failed radius prediction resolve my earlier objections to running it. But at Abbott’s first two points, **10% means 5.7 and 5.9 quoted standard uncertainties**, respectively ([Abbott et al., v2, 25 February 2000, Table 1](https://arxiv.org/html/nucl-ex/0002003v2)). Passing that stop is not a measurement hit. Publish the signed pulls; reserve “agreement at the first two points” for, say, both within two quoted uncertainties. Also, M03:311–312 and 937–954 use the **same** nucleon-radius constants at A=2 and A=3. Dressed at A=2 but bare at A=3 is defensible as two named tests, not as one transferred charge prescription.

### Practical audit

There is already a useful timing warning in the [cake M04 replay, lines 71–75](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_04_part2_quantum_gcm_z3_to_z7.out). From the start of packet pair 1 to the start of pair 36, the A=12 loop took **87.8 s for 35 pairs × 60 angle/parity evaluations** (M04:2689–2701, 2708–2732): **41.8 ms/evaluation**, versus **3.83 ms/evaluation** needed for the proposed A=13 refinement alone. At the replay rate that is **21.9 hours**, not two. The replay includes a tangential kernel the proposal omits and uses a smaller nucleus; this is not an A=13 timing. It does justify withholding the multi-day implementation until an actual tile benchmark clears the cap.

**What holds up:** the deuteron is a feasible one-day falsifier, not a claimed speed win. Retiring both chart-wide block models is justified: even before continuous collapse, v2’s [lattice-only RMS was 270.6 MeV](../../../../nuclear/theory/results/block-bond-v2.md). Asking #106 for the executable bulk response is more informative than fitting another cap. The trust risk is calling a cheap, informative failure a failed *theory* when the operator differed from the text—or calling a coarse pass a useful *calculator* when a downloadable table does better.

VERDICT: BLOCKING
