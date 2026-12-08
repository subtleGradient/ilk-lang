# balmer-inverse-v1/v1a — unratified, first implementation

K `f6fdf0b9908a1629a9731f6bb07ec1059956ca9f`, path
`nuclear/cases/balmer-inverse-v1/contract.md`; `FINAL.md` linked there fixes
the entire contract. F must include the sealed stdin/truth pairs, this recipe,
`SHA256SUMS` and a **separately frozen** `runtime.pin.json` from tosh.
Policy: `nuclear/working-decisions.md`; receipt and ancestry:
`nuclear/solutions/v1/template.md`. Use those files at F. No predecessor.

## Inputs, implementation, comparison

`fixtures.py seal-once` was run once, **without inference**. Do not repeat.
70-digit Decimal positions with a single round to float before serialization;
assessor-selected signs and independent permutations from `SystemRandom`;
the realization is the bytes at F, not a replayed RNG seed. The controller
checks the full reserved recipe, signs, dev/reserved disjointness of numeric
fields at scorer precision (±0 normalized) and metadata including regime, and
the single authorized pair of duplicate readings. `synthetic.truth.json`
retains both different generating labels at 420 nm. Eight specified cells,
seven distinct scorer inputs, zero independent acquisitions. Four exposed
ASD rows in **a different batch**; see `reference/README.md` for selection,
notes, shared reductions and exposure. The assessor and developer had access
to the recipes, cases and labels before F. No measured holdout or blind credit.

`score.py` accepts only the documented anonymous row schema: rest, vacuum, nm,
single-family or unassigned feature; `b` is reading minus corrected position.
The default residual calibration bound or the separate rounding bound is
explicit per synthetic row. `s` is a reading standard deviation; nominal
error is zero mean, no distributional coverage claimed. Assumed family weights
equal conditional on membership. No fitted corrections, intensity prior,
Ritz substitute, or adjustment for fine structure. No candidate-membership
odds. Four binary64 templates, `3,4,5,6 → 2`, in alpha through delta roster
order. `u_R_nm` and `u_M_nm` are the two sensitivity-weighted contributions
to `u_d`; `U=2*u_d+B`, with common unknown correlations bounded by addition.
Zero physical contributions under shared constants. Rank 1 plus the number of
strictly nearer families, stable roster order for ties. Positive residual
means template lies above corrected reading. Exact pass and exclusion
predicates; no tolerance on dispositions or equality. At every common offset
boundary output `at`; `open: [a,b]` excludes both endpoints. No interval
ranks. Discrepancy and post-bound discrepancy are not probabilities.
Unsupported observables/uncertainties return no physical verdict, malformed
batches or absent regime fail the command. Diagnostic overflow has a tag.

`oracle.py` uses an independent 70-digit reduced-mass/reciprocal transition
factor, decoded **binary64 serialized inputs**, an event map, midpoint open
cells and tagged equality events. It checks all reported numeric fields
within 1e-9 nm or 1e-8 reading standard deviations; exact shape, order, ranks,
decisions, sets, interval/point ownership and robustness. `controller.py`
also checks all reserved states against separate truth. Catalogue has only
nominal positions/distances and ranks; do not infer a physical accuracy pass.
`test_dev.py` exercises only development data, including the calibration
boundaries, exact dyadic comparator equalities, regimes and invalid inputs.

## Freeze and run (repository root)

The **host operator** must first fingerprint the actual installed tosh runtime;
without this file there is no registered F or host run. This is acquisition of
runtime identity only; it reads neither sealed payload. Use the existing
remote environment: `tools/ilk-remote` itself bootstraps a venv if tosh lacks
`~/ilk-lanes/.venv-ref/bin/python`; do not invoke it on an unprovisioned host.
`runtime.py` covers the system Python, stdlib source/bytecode/extensions
(package trees masked from the worker), bubblewrap, libseccomp, and `ldd`
dependencies of the listed binaries/modules. Kernel, firmware, controller
shell and toolchain are environmental, not a hermetic OS image.

```sh
D=nuclear/cases/balmer-inverse-v1
python3 -B "$D/test_dev.py"
python3 -B "$D/fixtures.py" validate
(cd "$D" && sha256sum -c SHA256SUMS)
test ! -e "$D/runtime.pin.json" &&
  tools/ilk-remote --lane balmer-inverse-v1a --no-merge --fetch "$D/runtime.pin.json" \
    tosh -- bash "$D/stage.sh" pin-runtime
python3 -m json.tool "$D/runtime.pin.json" >/dev/null
```

Review and commit only attempt sources, sealed inputs, manifests and runtime
pin at F; leave results absent. Do not silently reuse a partial runtime pin
or skip a mismatch. Failures after F are evidence, not permission to refreeze.
Execute on Linux x86-64 tosh. Two separate complete invocations, including a
fresh independently staged replay; leave returned artifacts in empty paths:

```sh
set -e
D=nuclear/cases/balmer-inverse-v1
F=$(git rev-parse HEAD)   # the reviewed attempt freeze
K=f6fdf0b9908a1629a9731f6bb07ec1059956ca9f
git merge-base --is-ancestor "$K" "$F"
pin=$(git show "$F:$D/SHA256SUMS" | sha256sum | cut -d' ' -f1)
runtime=$(git show "$F:$D/runtime.pin.json" | sha256sum | cut -d' ' -f1)
stage=$(git show "$F:$D/stage.sh" | sha256sum | cut -d' ' -f1)
mkdir -p "$D/results/v1a"
for run in tosh replay; do
  output=$D/results/v1a/$run.json
  test ! -e "$output"
  tools/ilk-remote --lane balmer-inverse-v1a --no-merge --fetch "$output" tosh -- \
    bash -c 'echo "$1  $2" | sha256sum -c --status - && exec bash "$2" "$3" "$4" "$5" "$6"' \
    _ "$stage" "$D/stage.sh" "$F" "$pin" "$runtime" "$run"
  test -s "$output"
done
python3 -B "$D/verify.py" "$F"
```

External `stage.sh` pin precedes interpretation. The fresh staging directory
is outside the synced worktree. All staged files and runtime pin are verified.
Worker sees only `score.py` in `/worker`, system runtime, private temporary
storage and anonymous stdin. `python3 -I score.py --regime REGIME`, fresh
process per slot, one pinned logical CPU, cap-drop, separate namespaces,
no home/controller/truth/`/proc`, seccomp denial of sockets, process creation
and threads. Inherited hard limits: 128 MiB AS, 2 s CPU, no core. Preflight
must prove controller-file, fork and socket denial, affinity and hard limits;
also exercise a nonzero exit with retained stderr and a marked timeout with
kill/reap. Fail closed if facilities unavailable; no install, host config
change, substitute platform or fallback isolation.

## Timing, gas, evidence

Six unmetered slots per batch: first fresh interpreter plus five fresh
repeats; filesystem cache uncontrolled, not a cold-disk claim. Each measured
from immediately before `Popen` of the sandbox through drained output, exit
and wait; includes bwrap overhead. Inclusive 3 s monotonic limit and 2 s CPU
(aggregate reaped-child user+system delta as well as per-process hard limit).
Timeout kills the launch process group; private PID namespace and
die-with-parent limit lifetime. Reap and retain partial output. Separate
metered slot, no metered timing substituted for a failed unmetered slot.
Ordered raw stdout/stderr are base64 to preserve bytes. No retry/retuning of
a scored failure. Keep all dispositions, including an unavailable runtime or
a namespace/preflight failure. If bootstrap itself fails before producing JSON,
keep the wrapper error/exit; missing outputs mean incomplete delivery.

Gas **uncapped**. Executed source-level binary64 adds, subtracts, products and
comparisons cost 1; divides cost 4. Integer rank data additions/comparisons
cost 1. Stored separately by precision, primitive and phase (`setup`,
`uncertainty`, `scoring`, `ordering`, `sweep`; absent bins mean zero).
No FMA, transcendental or binary32 operations. Abs, sign, conversions,
bookkeeping, indexing/loop control and memory omitted per policy. String
and container operations, bound-name sorting, validation/`isfinite`, schema,
JSON parsing/formatting, I/O, interpreter, loader, sandbox and system work
opaque/excluded. No exact machine-wide cost; generator, oracle, meter and
controller are outside the charged kernel. Verify answer bytes match across
metered/unmetered and independent execution; never estimate gas from time.

O must be a single child of F introducing **only**
`nuclear/cases/balmer-inverse-v1/results/v1a/tosh.json` and
`nuclear/cases/balmer-inverse-v1/results/v1a/replay.json` for a successful
attempt. Verify actual Git blobs with `python3 -B "$D/verify.py" "$F" "$O"`.
At a proper descendant R introduce a new receipt naming `balmer-inverse-v1/v1a`,
K/F/O (full), both output paths and hashes; run
`python3 -B "$D/verify.py" "$F" "$O" "$R" "$receipt_path"`. Keep failed or
partial attempts even when this success verifier rejects them. Follow the
template's non-run procedure if blocked before execution. Report synthetic
coverage/conformance, exposed catalogue distances, missing measured evidence,
replay, gas and resource compliance separately.
