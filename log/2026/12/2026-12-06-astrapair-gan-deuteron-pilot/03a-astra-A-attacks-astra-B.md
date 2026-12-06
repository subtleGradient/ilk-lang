<!-- openai/gpt-6.2-astra#high · attack · ses_db2bff15bffeXCOlzSWZptN46Z · 123 s -->

**No blocking objection to freezing this as an exposed calibration comparison.** The revised fallback resolves the main concern: a verified U result stays in the record even if it disagrees with CODATA or finds no bound state. Failure to verify U on either host can trigger the mass-closure calculation, but cannot turn that calculation into an independent measurement.

1. **MINOR — put the actual bank digest in the freeze.** I independently base85-decoded and zlib-decompressed the M03 literal and the export in `nuclear/upstream/replay/cb149d3/cake/trefoil_00_build_step12_bank.out:19–61`. Both are 3,080 bytes; their SHA-256 digests differ:
   
   | Decoded bank | SHA-256 |
   |---|---|
   | M03 embedded — use this | `3badc1f24c8b44eeef5b2770a6fdb28dffbc44be23ab2913b80d5f23531d6301` |
   | Cake M00 export — archival only | `5213b165a73bc66fc60d937786a6749dd08ea81ddc2a1709b4c9bf23d652cddd` |
   
   This is not just a difference in compression or unused metadata. Using the slices in M03:118–135, the bytes differ for all five `s_pn` words and 20 of 28 words in each of `VC_pn_ev` and `VT_pn_ev`. The energy effect is **unknown**; I did not solve either matrix. This qualifies the static inventory’s “byte-identical copy” wording (`inventory-cb149d3.md:215`) without undermining the proposed replay from M03. Cake’s four-decimal M00 print has a 50 eV rounding half-bin; its 19-second receipt covers the builder, not an isolated solve.

2. **MINOR — say exactly what the numerical certificate covers.** An inertia count certifies the lowest eigenvalue of the matrix supplied to the verifier. It does not certify that two hosts assembled identical matrices, or that the radius cutoff is physically converged. M03:277–302 uses Gaussian evaluations and matrix-vector products *before* band packing. Report parity as agreement of the **energy** to the frozen tolerance; retain both matrix hashes, even if they differ. For rounded bracket endpoints use `max(E-L, H-E)` as the numerical bound. An indeterminate pivot is missing certification, not evidence against binding. None of this requires a continuum calculation.

3. **MINOR — make timeout and partial-receipt handling executable.** Have the remote supervisor write the attempt ID and start record before launching `ilk-python`, enforce the deadline on the child process group, and flush stage records independently of the worker. `tools/ilk-remote:130–138` returns the remote command status even if a requested fetch fails. Verify the attempt ID and hashes locally before accepting a receipt; recover by pulling from the retained lane, not by resyncing it (`:75–79` uses `--delete`). I did not establish the 120-second budget on either host. That is an acceptable unknown because the plan neither guarantees delivery nor treats timeout as a physics miss.

**What survives the source check.** [CODATA 2022, §II.B, Eq. 7](https://arxiv.org/html/2409.03787v1) and `refs.toml:828–842` support **2224.56640(38) keV** for positive total binding, not the photon energy or the negative fit literal. M00:396–417 shows the target entering the root solve; M03:274–305 shows the forward eigenproblem. [Dumitrescu et al., v1, Eq. 2 (11 Jan 2018)](https://arxiv.org/html/1801.03897v1) supports C’s matrix and coefficient, but that equation does not document how this particular coefficient was selected. `dependency=unknown` is defensible; target-free credit is not. The 1 keV tolerance is a coarse replay requirement, not the measurement uncertainty. Neither that tolerance nor an opaque-library timing can support a claim that one theory predicts better or costs fewer source operations. No new residual or accuracy label was computed.

VERDICT: NO-BLOCKING-OBJECTIONS
