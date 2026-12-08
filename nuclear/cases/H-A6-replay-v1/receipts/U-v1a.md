# U — public H 1S–2S replay (UNRATIFIED)

Attempt v1a, no predecessor. Contract [H-A6-replay-v1](../contract.md) at `29b8285`; source/runner/checker/flags and procedure in [attempt](../attempt-v1a.md) at `567bc39`. Raw [tosh](../results/v1a/tosh.json) and [cake](../results/v1a/cake.json) at `7c11ec6e89ad5d0cc808c6c74fd18be2579fb9de`, a direct child of the freeze. Each records compiled binary hashes, commands, compiler/OS, inputs, outputs, counts and individual trials. Shared measurement group: Parthey 2011 A6. The reference frequency was public when the 1 GHz accuracy target was selected. Target-adjusted scale K; no independent prediction. See contract for equation, assumptions, permitted inputs, normalization, lossless replay and scorer-only reference.

Implementation fidelity: **pass** against its own law. Both hosts gave identical science fields, metered/unmetered output and count vectors. Output 2467381470187500.0 Hz; signed error 1320057000465 Hz. Registered tosh spectroscopy result: **miss** against the 1 GHz use budget. Exact residual, margin and numerical error are in [tosh assessment](tosh-assessment.json). Gas: 2 setup + 2 solve = **4** per full evaluation, within 50 million. A lower gas count without passing the accuracy gate does not establish a cost-to-tolerance winner.

| Host | Cold launch to completion (ns) | Five warm times (ns) | Time gate | Raw SHA-256 |
|---|---:|---|---|---|
| tosh | 882889 | [107, 46, 25, 35, 30] | inside caps | `e95982345dcc0903201141c55fcf6c39947ba416507ad029dd1945127f83390a` |
| cake | 1779292 | [1000, 0, 0, 0, 0] | unresolved: zero tick | `c57d8a17e5ba81c4bd3edab6468220d02674a6959e09b8bb57be80bd781db665` |

Frozen whole-receipt scorer `python3 -B assess.py results/v1a/HOST.json` succeeds on tosh but aborts on cake's zero-duration scalar trials. Cake science parity is a separate raw-data comparison; no aggregate cake assessment is claimed. Do not replace zero ticks with fabricated durations or refit a tolerance. Future timing of tiny kernels should batch evaluations and freeze the batch before running.
