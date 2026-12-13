# What can we advance from tensor samples?

[Phone replay](https://tosh.tailb4944b.ts.net/amtflow/amt-transverse.html) · [Offline](amt-transverse.html) · [Tensor coordinates](TENSOR.md) · [Frozen checks](../../../../.tasks/task-tensor-step.md)

[PP §§4–5](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435) applies spacetime conservation to stress. With weak loading on a flat background the divergence reduces to partial derivatives. [§13.1](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873) treats defect-free transverse waves separately: the spatial momentum equations of the skew sector and cyclic closure together propagate the skew entries. Separate skew conservation is a stronger premise than conservation of the sum.

## Which derivatives are fixed?

Given the same past and spatial neighbors, the [stencil probe](../../shatter/amt_step_check.py) varies the ten coordinates of one future sample. Around `q=1−2⁻¹⁰, S^0i=0`, the weak temporal stress row divided by `Pc` responds to `−δq` and `δS^0i−δA₀ᵢ`. Both hosts gave rank 4. Counting the three temporal cycles adds three spatial skew rates (rank 7). Counting separate skew divergence would give rank 10. The last two counts stack algebraic coefficient rows, not proof that the equations jointly apply to a mixed front. At `q=1` there is no unrestricted frame variation. The [Lean v6.1 structure](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1194-L1207) takes conservation as input.

For `q=1−2⁻ⁿ`, n=10,20,30, the probe constructs unequal future tensors with matching temporal stress rows: their divergence residuals differ by at most `3.18e−17`. Equal residuals do not imply vanishing residuals or two physical solutions. [§12](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1770-L1786) also couples the connection to derivatives outside the flat approximation. No boundary law follows from the local test.

[Weak incompatibility](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380) is second order. The [exact coefficient check](../../shatter/amt_inc_check.py) on cake recovered all nine spatial second-time derivatives of an unrestricted lower matrix from their pure temporal contribution `Y=(I tr B−Bᵀ)/4`, `B=∂₀²Uᵢⱼ`. The seven slots with a time index are invisible to this coefficient. Do not add that rank to the first-order count. [Next test](../../../../.tasks/task-tensor-mixed.md): include mixed and spatial terms and the compatibility domain.

## What ran

For `e=A₀ᵢ`, `b=(A₂₃,A₃₁,A₁₂)` and time coordinate `ct`, the [indexed implementation](../../shatter/amt_transverse.py) uses `e′=−curl b`, `b′=curl e`. We used the explicit index equations because they specify which index is raised and differentiated. The [printed field-pair reading](../../sources/TENSOR-INDUCTION.md) reverses both signs; the intended orientation remains open. [Lean v6.1](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4694-L4712) assumes the second-order equality. The ordered `012` test with `∂₁A₀₂=1` gave cyclic residual 0 for the indexed update, −2 with both signs reversed.

Our [manufactured wave](../../shatter/amt_transverse_check.py) supplies normalized tensor data, not an intact-medium launch. Periodic unit cube, centered differences, symmetric split, `Δct=Δx/2`, end `ct=1/8`. On tosh and cake maximum component errors were 0.03889, 0.009880 and 0.002471 at 16³, 32³ and 64³. Orders 1.977 and 1.999. Exact rest; divergence drift below `9.60e−14`, reversal error below `1.78e−15`. The 65-frame display runs the 32³ control farther, to `ct=1`, and quantizes only the image. The first export failed on noncontiguous slices; explicit byte ordering fixed it. Served SHA-256 `0557eaf903fe159869db8782e1b384b538727847fa555d8638eb26eff75edf58`, initial frame verified in Chromium.

Reproduce on a remote host, preprint blob `03763aebdefad695680bbf4619936bdbfe4d0572`:

```sh
nice -n 10 ilk-python proto/amtflow/shatter/amt_step_check.py
nice -n 10 ilk-python proto/amtflow/shatter/amt_inc_check.py
nice -n 10 ilk-python proto/amtflow/shatter/amt_transverse_check.py
nice -n 10 ilk-python proto/amtflow/shatter/amt_transverse_view.py new-transverse.html
```

## Compatibility and grid parity

[PP 371–380](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380) acts on the entire lower tensor before macroscopic averaging. [PP 516–518](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L516-L518) distinguishes compatible strain from yield. We apply the weak operator to mathematical samples only. A failed stencil check is not cavitation.

The [full stencil](../../shatter/amt_inc.py) passed [160 quadratic cases](../../shatter/amt_inc_full_check.py) on cake and tosh. Holding past and neighbors fixed, the two futures above give different spatial residuals; all time-index residuals are unchanged. Neither gives zero incompatibility. Equal divergence residuals did not select either candidate. The [independent pressure budget](../../sources/TENSOR-CANDIDATES.md) excludes the second sample for n=10 even locally. Passing that necessary condition at n=20 and 30 does not establish admissibility.

| Deficit exponent n | Max divergence difference | Max incompatibility difference |
|---:|---:|---:|
| 10 | 1.58e−17 | 6.22e−5 |
| 20 | 3.17e−17 | 6.06e−8 |
| 30 | 1.75e−18 | 5.91e−11 |

**Additional numerical probe.** Start with a constant sample of the second kind at n=20. Reversing `pᵢ=A₀ᵢ` together changes only `Uᵢ₀`. At the future center, both tests miss that change. Moving it to a mixed-derivative neighbor gives a nonzero response. The [volume test](../../shatter/amt_mixed_check.py) fixes the faces and checks this restricted change across every interior site. On 5³ nodes the centered matrix had numerical nullity 3 of 81; on 6³ it had nullity 0 of 192. For each axis, flipping the signs at all odd/odd/odd nodes on 5³ gave exactly zero centered divergence and incompatibility throughout. A neighboring-node mixed derivative measured `9.6881e−7` on each axis. That checks one derivative, not the entire operator at an edge. This is a grid artifact, not evidence of multiple physical futures.

Run on either remote in `cm-front3` with the same preprint pin:

```sh
nice -n 10 ilk-python proto/amtflow/shatter/amt_inc_full_check.py
nice -n 10 ilk-python proto/amtflow/shatter/amt_candidate_check.py
nice -n 10 env OPENBLAS_NUM_THREADS=1 ilk-python proto/amtflow/shatter/amt_mixed_check.py
```

## Edge check

[The indexed contraction](../../sources/TENSOR-EDGE.md) predicts that, for differences only in the future lower `i0` column, the measured spatial block `Z` gives `M = 4 Z − 2 I tr Z` at each edge midpoint. The row along that edge must equal the adjacent difference of the changed column divided by `2 h₀ hᵢ`. Every free node must connect by checked edges to a fixed face for a zero result to imply a zero difference. This argument does not apply when the other tensor entries can change too.

The [edge implementation](../../shatter/amt_inc_edge.py) evaluates all second derivatives at the same point. It uses the two endpoint time slopes directly. For the first and last interval, extrapolate the two interior axial curvatures to the half step; no outside samples or extra physical fields. Transverse coordinates need a neighbor on either side, so lines lying entirely on a fixed face are excluded. The outermost intervals of every interior line are included.

[Polynomial checks](../../shatter/amt_inc_edge_check.py) on both hosts passed 480 quadratic cases and 144 axial cubic cases including face intervals. Smooth compatible and nonzero cosine errors fell by factors 3.974–3.998 per halving. The [volume check](../../shatter/amt_edge_volume_check.py) used all three column components and constant, alternating and seeded random sign patterns. Edges per pattern per component: 108 on 5³, 240 on 6³, 227 on 5×6×7. The recovered row matched exactly everywhere. Constant tensors gave zero. The alternating pattern that escaped the centered 5³ check gave peak absolute edge incompatibility `2.422031164834542e−7`. This is an instrument control, not a cavity.

```sh
nice -n 10 ilk-python proto/amtflow/shatter/amt_inc_edge_check.py
nice -n 10 ilk-python proto/amtflow/shatter/amt_edge_volume_check.py
```

## Wave load

In [PP §2](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149-L156) slip spends shear reserve through a squared speed. [CM Lecture 1](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L141-L167) gives zero static pressure change for uncompacted EM motion. Around unloaded rest with first-order speeds these agree at first order. The [source comparison](../../sources/TENSOR-WAVE-LOAD.md) separates that statement from exact zero at finite amplitude. The [Lean v6.1 determinant result](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L3212-L3218) supplies unit compliance in its input.

On both hosts [the check](../../shatter/amt_wave_residual_check.py) measured the linear skew contributions to raised divergence, lower cyclic closure and all three edge incompatibilities on 16³, 32³ and 64³. At fixed amplitude, halving the spacing reduced residuals by factors 3.80–3.98 for analytic histories, 3.69–3.94 for stepped ones. At fixed spacing halving the amplitude from 2⁻⁸ down to 2⁻¹⁰ halved every residual exactly. Those normalized inputs test linearity only.

Separately, **if the given frame is comoving**, the [lower entries](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L190-L203) of the manufactured wave require `1−q ≥ |A₀ᵢ|²/α³` (sum over i). Using `1/α=137.036` and amplitudes `1e−7, 5e−8, 2.5e−8` gave peak costs `5.14676e−8, 1.28669e−8, 3.21673e−9` at all three resolutions. The signed margin at q=1 is negative by those amounts. A vanishing first variation does not supply q, rotational speed, or frame motion. Run `nice -n 10 ilk-python proto/amtflow/shatter/amt_wave_residual_check.py` on either remote.
