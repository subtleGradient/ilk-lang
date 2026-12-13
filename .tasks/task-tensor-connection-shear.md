---
id: task-tensor-connection-shear
level: low
status: done
blocked_by: ["task-tensor-axial-history"]
---

# Which connection measures the spatial velocity gradient?

[Batch rules](task-shatter-accelerator.md#active-tensor-diagnostics) · [Condensed §38](../proto/amtflow/sources/wiki/CS.md#L44)

[Condensed](../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4103-L4129) contracts the derivative along the flow, maps spatial connection to velocity shear, then derives a connection from displacement strain. [PP §12](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1788) takes an inverse metric and derivatives, with an explicit condition for the Levi-Civita branch. Do not silently contract an unmatched index.

Given the symmetric tensor and its derivatives on the [drift fixture](../proto/amtflow/sources/TENSOR-AXIAL-RATE.md), derive the connection and compare with the frame-gradient contrast. No independent velocity field, physical launch or observation.

- `connection-reading`: compare the May and Condensed dictionaries and record what fixes the upper slot, velocity, clock and sign.
- `connection-jet`: compare the intrinsic slice and spacetime Levi-Civita results. Keep all time derivatives free.
- `cm-connection-shear` (tosh): predict `Γ^λ_xx−Γ^λ_yy = (q⁻²−1)p(1,0,0,g)/q` on the tied spatial fixture. Use the existing affine reader with both lifts and both completions. Check both signs of g and p, all four independent time directions and the static derivative. Require absolute error below `1e−14`. Close with the readings and measured differences, including failures.

**Reviewed.** [Edition trace](../proto/amtflow/sources/TENSOR-CONNECTION-READING.md) `53e18d6`: the material derivative contracts the input, not the unmatched output `k`. Keep the pressure-sign change on the same printed line visible. [Drift calculation](../proto/amtflow/sources/TENSOR-CONNECTION-JET.md) `983ba1a`: for both the spatial slice and spacetime metric the spatial contrast divided by `p` starts at `2g³`. A bounded output projection cannot recover `p` near rest.

On tosh run [amt_affine_check.py](../proto/amtflow/shatter/amt_affine_check.py) with `nice -n 10 timeout 40s prlimit --as=536870912 --cpu=25 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -B amt_affine_check.py -v` in the NumPy environment. All four tests passed. Across 160 drift checks (`g=±1/8,±1/32`, `p=±1/16`, five time derivatives, four affine choices) the largest absolute error was `1.358e−16` or less. With zero skew and zero skew derivatives the choices should coincide. The test checks the spacetime formula, not the slice calculation.
