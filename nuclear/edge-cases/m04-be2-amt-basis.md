# Edge case: In which basis does the AMT √(1+Σ_p) charge weight act?

**What holds up.** The bare Full-K B(E2; 3⁺→1⁺) of ⁶Li, 8.90 e² fm⁴, is exactly independent of the orbital basis, keeps detailed balance, and our independent C port reproduces it.

**The edge case.** The weighted value does depend on the basis. At `03af72a`, `trefoil_04_part2_quantum_gcm_z3_to_z7.py:790–808`, `w_full[a,c] = 1 + ½(Σ_p[a] + Σ_p[c])` is built from the per-packet `sig_p` of `prep_config`, but `einsum("eac,ac,eac->e", c1_p, w_half - 1, yp_orb)` applies it to the indices of the *orthonormal orbitals* (the eigenvectors of the packet overlap). Those orbitals are an arbitrary choice: rotating them (determinant-1 unitaries, so every Slater determinant and GCM matrix is unchanged) leaves the bare B(E2) fixed and moves the weighted one:

| B(E2), e² fm⁴ | printed basis | 8 random orbital bases |
|---|---|---|
| ⁶Li 3⁺→1⁺ bare | 8.8958 | 8.8958 |
| ⁶Li 3⁺→1⁺ √(1+Σ), printed as `AMT_sqrt` and quoted as 10.29 (monograph, ⁶Li T-bridge paragraph) | **10.2853** | **10.345 – 10.598** |
| ¹²C 2⁺→0⁺ √(1+Σ) (computed, not printed) | 10.207 | 10.241 – 10.338 |

The printed 10.29 lies outside the sampled range. Both are inside the quoted ⁶Li experimental band 9.3–10.9, so the comparison with experiment does not decide it. The `(1+Σ)` variant behaves the same way.

**Reproduce.** `ilk-python nuclear/theory/results/m04-fast-kernel-work/q2-basis.py` ([script](../theory/results/m04-fast-kernel-work/q2-basis.py)).

**The question.** Should the weight act on packet-pair indices (transform it with the same `cp` matrices as the operator, i.e. weight `yp_ik` before orthonormalising), on a basis-free operator such as √(1+Σ_p(x)) in position, or on a particular canonical orbital basis that you intend?

**What we do meanwhile.** Quote the bare and Plebański values as the model's B(E2). The C port reproduces the upstream weighting as written.
