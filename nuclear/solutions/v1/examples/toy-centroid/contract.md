# toy-centroid/1 — frozen synthetic contract (UNRATIFIED)

One cell `ab`, one fixed realization. Demonstrate receipt comparison only.
System: two authored components `a,b` in that order, in toy ticks, from
`in.txt` (edition 1). Report positive `(a+3b)/4` (weights 1/4 and 3/4);
output one ASCII decimal number and LF, in ticks. No unit conversion.
Only `in.txt` is a solver input. No fit, holdout or search. Authorized
reference: **`ref.txt`, edition 1**, group `toy-1`, identity reduction
(read its one decimal in ticks). `same-bytes.txt` is a different record,
provided solely to test rejection. No physical observations.

Use `d=p−r`, ε=0.5 ticks. Synthetic standard uncertainties are `u_p=0`
and `u_r=0.125` ticks, sensitivities +1 and −1 respectively, covariance
stipulated zero, no other bounds. Thus U=0.25 ticks; inclusive upper-edge
pass, strict lower-edge miss, otherwise unresolved, as in `../../template.md`.
Replay requires exact stdout bytes.

One answer per invocation, binary64 arithmetic. Charge source kernel and
problem-specific setup/table work at the working gas schedule
(`nuclear/working-decisions.md` at `4e8ec395e1b279d1f151e2f30bb03ecdaf3da3d6`);
gas ≤12. No setup/tables here. I/O, conversion, memory, control, runtime
and metering excluded; no opaque charged kernel. Wall protocol: tosh CPU,
one thread, inputs loaded, monotonic elapsed milliseconds around kernel
only, unmetered. First call in fresh process cold, then five ordered warm
calls in that process. Check outputs outside timer. No per-call timeout;
failed/timed-out/missing trials retained, no substitutions. Require all
six successes and warm median ≤1000 ms; incomplete evidence is unknown.

## Locating and checking this fixture

All relative evidence paths in both receipts and resource files denote
`this-repository@E:nuclear/solutions/v1/examples/toy-centroid/<path>`
(including the contract itself). `E` means the **commit introducing these
examples together**, not HEAD or a hash embedded in its own contents.
From repository root on the publishing history:

```sh
dir=nuclear/solutions/v1/examples/toy-centroid
git log --diff-filter=A --format=%H -- "$dir/contract.md"
```

Use the full introducing commit from that output (inspect the addition if
there are multiple histories); retain it in any external citation. Recover
any pinned blob with `git show "$E:$dir/$path"` after assigning `E` and
`path`. `SHA256SUMS` at E pins raw files, including the unauthorized
negative control. From the example directory run `python3 verify.py` for
the baseline and substitutions; it checks pins, re-executes both recipes
and checks exact stdout. The recipes also work directly with `cmp` below.
This co-publication supplies no registration chain K/F/O/R or blind evidence.
