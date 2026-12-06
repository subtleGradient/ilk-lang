# midpoint-01 — authored fixture — not a host run

V1 UNRATIFIED; working policy and resource protocol as pinned in
[contract.md](contract.md) at E (locator convention there). Assessment:

```json
{"contract":"contract.md","cell":"ab","realization":"fixed","reference":"ref.txt","edition":1,"reduction":"identity"}
```

First attempt, no predecessor. Disposition: completed synthetic answer,
incomplete timing. Under equal weights the centroid is the midpoint; using
it for the 1:3 observable is an approximation, not an exact derivation.
Same-model independent check: none. Target adjustment: none. Case, model,
parameters, reference, thresholds, stopping after one attempt and reporting
were all selected with both authored leaves visible. Input `in.txt` ed. 1
is split in order, converted directly to binary64; reference is the single
synthetic tick value in the selected record above. No other editions,
adjustments, observations, fit or holdout. Shared group `toy-1` counts once.

Method source/build identity: exact inline midpoint recipe below at E;
interpreted, no build. Cwd: example directory. Deterministic, one thread,
no seed, Python 3 binary64 float, standard library only, no extra flags.
Execute and check separately (both expected exit 0):

```sh
python3 -c 'a,b=map(float,input().split());print((a+b)/2)' < in.txt > /tmp/midpoint-01.stdout
cmp /tmp/midpoint-01.stdout midpoint.stdout
```

Reduce/check: `python3 verify.py`. Raw expected stdout: `midpoint.stdout`;
replay: independently executable exact-byte check, result printed by verifier.
Fixture exit 0 is authored; no original executable binary, host OS/runtime
build or device measured. No registration or blind credit.

`p=4.0, r=5.25, d=−1.25` ticks. Sensitivities `(1,−1)`, standard
uncertainties `(0,0.125)`, covariance 0 stipulated, no extra bounds;
`U=0.25`, `|d|−U=1.00 > 0.50`: arithmetic miss, no registered or empirical
accuracy credit. `midpoint.counts` binds the counted kernel to this recipe,
input and answer: gas 5 ≤12. Setup/tables zero, exclusions per contract.
`midpoint.trials` binds each synthetic trial to this same interpreted
recipe/workload and names its output to check outside the timer. One cell,
binary64; sixth slot missing, wall decision unknown against 1000 ms cap.
No measured-performance or independent-check credit.
