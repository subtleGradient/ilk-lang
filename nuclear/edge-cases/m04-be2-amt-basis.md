# Edge case: In which basis does the AMT √(1+Σ_p) charge weight act?

**What holds up.** The bare Full-K B(E2; 3⁺→1⁺) of ⁶Li, 8.90 e² fm⁴, is unchanged to the reported precision in eight orbital bases, keeps detailed balance, and is reproduced by our C port.

**The edge case.** At `03af72a`, `Nuclear Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py:527–534,790–808` builds `w_full = 1 + ½(Σ_p,bra + Σ_p,ket)` from per-packet stresses, then applies `sqrt(w_full) - 1` elementwise to `yp_orb`, after the transformation to orthonormal orbitals. Rotating the occupied orbitals with determinant-one unitaries keeps the Slater states and their GCM matrices fixed but moves the weighted B(E2):

| B(E2), e² fm⁴ | printed basis | 8 random orbital bases |
|---|---|---|
| ⁶Li 3⁺→1⁺ bare | 8.8958 | 8.8958 |
| ⁶Li 3⁺→1⁺ √(1+Σ), printed as `AMT_sqrt` and quoted as 10.29 (monograph, ⁶Li T-bridge paragraph) | **10.2853** | **10.345 – 10.598** |
| ¹²C 2⁺→0⁺ √(1+Σ) (computed, not printed) | 10.207 | 10.241 – 10.338 |

The printed 10.29 and all eight rotated weighted values lie in the ⁶Li experimental band of 9.3–10.9 e² fm⁴ quoted in `Nuclear Geometry/Nuclear Geometry.tex:1198` (citing Tanihata et al. 2013). That band does not distinguish the basis choices. The `(1+Σ)` variant also varies under the rotations.

**Reproduce.** `ilk-python nuclear/theory/results/m04-fast-kernel-work/q2-basis.py` (uses the [M04 kernel port](../theory/results/m04-fast-kernel.md); see the [rotation script](../theory/results/m04-fast-kernel-work/q2-basis.py)).

**The question.** Should the weight act on packet-pair indices (transform it with the same `cp` matrices as the operator, i.e. weight `yp_ik` before orthonormalising), on a basis-free operator such as √(1+Σ_p(x)) in position, or on a particular canonical orbital basis that you intend?

**What we do meanwhile.** Quote the bare and Plebański values as the model's B(E2). The C port reproduces the upstream weighting as written.
