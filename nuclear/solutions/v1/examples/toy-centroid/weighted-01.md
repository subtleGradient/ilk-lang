# weighted-01 — authored fixture — not a host run

V1 UNRATIFIED; working policy and resource protocol as pinned in
[contract.md](contract.md) at E (locator convention there). Assessment:

```json
{"contract":"contract.md","cell":"ab","realization":"fixed","reference":"ref.txt","edition":1,"reduction":"identity"}
```

First attempt, no predecessor. Disposition: completed synthetic illustration.
Under the stipulated model, weighting the two input components 1:3 and
dividing by total weight gives the contract observable exactly. Same-model
independent check: none. Target adjustment: none; weights are a definition.
Case, model, parameters, reference, thresholds, stopping after one attempt
and reporting were all selected with both authored leaves visible. Input
`in.txt` ed. 1 is split in order, converted directly to binary64; reference
is the single synthetic tick value in the selected record above. No other
editions, adjustments, observations, fit or holdout. Group `toy-1` is shared
with midpoint, counted once across the pair.

Method source/build identity: exact inline weighted recipe below at E;
interpreted, no build. Cwd: example directory. Deterministic, one thread,
no seed, Python 3 binary64 float, standard library only, no extra flags.
Execute and check separately (both expected exit 0):

```sh
python3 -c 'a,b=map(float,input().split());print((a+3*b)/4)' < in.txt > /tmp/weighted-01.stdout
cmp /tmp/weighted-01.stdout weighted.stdout
```

Reduce/check: `python3 verify.py`. Raw expected stdout: `weighted.stdout`;
replay: independently executable exact-byte check, result printed by verifier.
Fixture exit 0 is authored; no original executable binary, host OS/runtime
build or device measured. No registration or blind credit.

`p=5.0, r=5.25, d=−0.25` ticks. Sensitivities `(1,−1)`, standard
uncertainties `(0,0.125)`, covariance 0 stipulated, no extra bounds;
`U=0.25`, `|d|+U=0.50 ≤ 0.5`: arithmetic pass, no registered or empirical
accuracy credit. `weighted.counts` binds the counted kernel to this recipe,
input and answer: gas 6 ≤12. Setup/tables zero, exclusions per contract.
`weighted.trials` binds each synthetic trial to this same interpreted
recipe/workload and names its output to check outside the timer. One cell,
binary64; six successes, warm median 1000 ms ≤1000, fixture wall pass.
No measured-performance or independent-check credit.
