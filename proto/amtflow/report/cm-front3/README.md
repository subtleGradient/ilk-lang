# First 3D run · two offset compression drives

**[Open the offline replay](offset.html)** in a browser. Select the x velocity to see the two inputs, then the two derivatives and their difference. The view is the central x–z slice; the command-line peak searches the entire interior, so it need not be in the slice.

[Binyamin’s displacement equation](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L141-L167) describes the response of an isotropic medium to volumetric and shape changes. With baseline inertia it contains both `grad div U` and `∇²U`. We retain both, set `ρτ = c = 1` by choice of units and take `Kbulk = 1`, `μs = 1/137.036` from that passage. The source hash is checked at launch. This is the baseline material equation, not the reduced inertia of an electromagnetic wave.

**Our experiment:** 33³ nodes, spacing 1, step 0.25, 80 intervals, samples every two steps. From rest we impose opposite normal displacements on compact patches of the two x faces, separated by eight grid spacings along z. The imposed displacement follows a squared sine in time and returns to zero at step 16. The faces are fixed afterward, not absorbing. This is a finite box; reflected signals are possible. The numerical scheme uses centered spatial differences and velocity Verlet. No post-yield law, particle template or nonlinear interaction enters the calculation.

## What the control caught

- At step 2 the peak interior y-curl is already `5.62765e-5` at node `(1,16,16)`, next to the driven face. The two signed derivatives there are `5.61218e-5` and `−1.54750e-7`. The shaped drive produces a transverse gradient before the two fronts meet. [Lecture 1’s sliding couple](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L169-L188) cannot be inferred from a later nonzero curl alone.
- On tosh the largest absolute difference between the paired velocity field and the sum of the left and right controls was `4.34e-18` across all 41 frames. This is the expected linear control. It gives no evidence of particle production.
- The [signed comparison](../../shatter/front3_compare.py) checked matching provenance and sampling. The corresponding maximum interior residuals were `2.45e-18` for `∂z vₓ`, `1.27e-18` for `∂x vz` and `2.43e-18` for their difference. The comparison uses the full interior, not only the displayed slice.
- The same recipe on tosh and cake gave a peak absolute velocity component of `0.00785398` on tosh and a maximum inter-host component difference of `4.77e-18`. Files are not byte-identical. The hosts used NumPy 2.5.5 and 2.5.4 respectively; the precise source of the last-bit differences was not isolated.
- The first full CLI export failed on a NumPy boolean after writing the archive. After conversion to a Python step index, all six [checks](../../shatter/front3_check.py) passed on both hosts. Chromium on tosh rendered the initial frame. CPU reference only.

## Spatial accuracy is a separate check

The [independent manufactured-field check](../../shatter/front3_convergence.py) compares the interior operator to analytic second derivatives on a fixed unit cube. It requires observed order at least 1.9 and finest relative maximum error below 0.002. The original 17 → 33 → 65 run **failed** on tosh. Adding one doubling with unchanged thresholds passed on both machines:

| Field | 65 nodes per axis | 129 nodes per axis | Last order |
|---|---:|---:|---:|
| Transverse | 0.000803 | 0.000201 | 2.000 |
| Oblique x | **0.002007** | 0.000502 | 1.999 |
| Oblique y | **0.002508** | 0.000627 | 1.999 |
| Oblique z | 0.001856 | 0.000464 | 1.999 |

Run without `--refine` to reproduce the failure. The refined check covers neither boundary forcing nor time stepping. Its error bounds do not transfer to the 33³ visualization.

## Reproduce

Run on a qualified remote host from the repository root, using its `ilk-python` environment. Choose new file names for a repeat. The archive contains sampled velocities, step indices and recipe metadata. The [viewer](../../shatter/front3_view.py) computes derivatives on read. Only the displayed colors are quantized.

```sh
ilk-python proto/amtflow/shatter/front3_check.py
ilk-python proto/amtflow/shatter/front3_convergence.py --refine
ilk-python proto/amtflow/shatter/front3.py offset.npz --offset 8 --stride 2 > offset.jsonl
ilk-python proto/amtflow/shatter/front3.py left.npz --sides left --offset 8 --stride 2 > left.jsonl
ilk-python proto/amtflow/shatter/front3.py right.npz --sides right --offset 8 --stride 2 > right.jsonl
ilk-python proto/amtflow/shatter/front3_compare.py offset.npz left.npz right.npz
ilk-python proto/amtflow/shatter/front3_view.py offset.npz offset.html
```

[Driver](../../shatter/front3.py) SHA-256 `b9e0d94a5f8828b55bb8e52592d88034c17087096c29bf585609d99f5006f591`. [Replay](offset.html) SHA-256 `04d80940c5eae4afcc9217b69189d871c8ef48850baecf316e3ed36e24d7a32e`.

Next: [first-update fields](../../sources/FIRST-UPDATE.md) · [accelerator milestones](../../ACCELERATOR.md).
