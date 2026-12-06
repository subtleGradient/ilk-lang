# He forward coverage v1 — UNRATIFIED

[Contract](contract.md) · [audited workload and reopening conditions](../../../log/2026/12/2026-12-06-astrapair-gan-forward-coverage/FINAL.md) · [gas weights](../../working-decisions.md).

The six files in `packets/` are the full worker inputs. `schedule.json` fixes their order, keys and decimal strings. For both ions `scale` is `codata22.cRinf`, and for neutral helium it is `codata22.Eh_Hz`. Reduced ³He uses `codata22.mh_me`; other non-Bohr routes use `codata22.malpha_me`. Use only verified entries from `63bcc0c732be380046f1759f9bdc4c0fcda29f01:nuclear/data/refs.toml`. The neutral sheet coefficient is the screened coefficient plus 9/160 from upstream `d2bda8d`; neither uses a fitted threshold. `freeze.json` hashes packet bytes, schedule, code, contract, grader, sources and external runtime helper. Witness the **digest of freeze.json itself** before either launch; the manifest alone is not a timestamp or signature.

### After release only

Both `task-nuclear-pilot-nucleus` and `task-nuclear-worker-pool` must be `done`. Run from the repository root with an already provisioned remote environment (see [remote SOP](../../../tools/README.md)); do not provision a missing runtime, alter host configuration or substitute gold. Use the same witnessed `freeze` for both halves:

```sh
c=nuclear/cases/He-coverage-v1
freeze=$(python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$c/freeze.json")
id=$(python3 -c 'import uuid; print(uuid.uuid4().hex)')
for h in tosh cake; do
  evidence="$c/$id-$h.jsonl"
  tools/ilk-remote --no-merge --lane "he-$id-$h" --fetch "$evidence" "$h" -- \
    ilk-python -B "$c/batch.py" "$h" "$freeze" "$evidence"
done
python3 -B "$c/grade.py" "$freeze" "$c/$id-tosh.jsonl" "$c/$id-cake.jsonl"
```

Record the transport return codes. Preserve the exclusive-create journals even on error; never append a retry, splice batches, or use a partial as a verified pair. A retry requires new lanes and journals. Evidence authenticity rests on trusted SSH fetch, controllers, remote clocks and the externally recorded freeze digest. Grader requires Python 3.11+ (`tomllib`).

Each batch probes file-content and network denial, bad keys and forced timeout before the first forward launch. Linux uses bubblewrap, network isolation, one-CPU affinity, and the existing libseccomp filter; Mac uses `sandbox-exec` with default denial, permission to read the OS/runtime and staged files, no fork or network. Missing facilities or failed probes leave the host unqualified. Only the scalar code and one input enter the worker; repo and grader are outside. Cold means first launch for the packet, **not** cold OS caches. The other three launches are also fresh processes. Launch time includes sandbox setup, interpreter startup, packet decode, scalar evaluation, output and reap. Gas counts are a source audit of the frozen worker and exclude JSON, hashing, conversion and verification. Neutral setup charges one divide even if folded by CPython.

Batch timing includes probes and oracle verification; transport, Nix startup and the later joint grader are outside it. One scalar thread; Mac has no claimed core affinity. Peak is a conservative simultaneous bound: supervisor high-water plus up to three Linux launcher/worker AS ceilings, or supervisor plus Darwin's child RSS high-water (single exec, fork denied). The latter is an acceptance check after reap, not a Darwin hard RSS quota. A slow or unavailable sandbox leaves evidence, not a physical miss.

### Interpretation and scaling

* ³He⁺ and ⁴He⁺: separate centroid/field-free intervals as defined in the contract. Grade against 2019 theory only, including its excluded Rydberg uncertainty and both published components. Empirical accuracy not applicable.
* Neutral ⁴He: both fixed routes share one exposed inferred threshold; formal accuracy invalid for both. Never count the two lines, ASD repetition, or two methods as independent observations.
* ³He and ⁴He charge radii stay individually open. Only [the pilot's](../D-Bd-cal-v1/contract.md) enclosure-backed M03 1 keV pass **with both hosts** unlocks qualification. AV18, unresolved binding, or evaluated fallback do not unlock it. The [sealed fallback predicate](../D-Bd-cal-v1/evidence.py) is not a radius certificate. Compare a qualified M03 implementation with an invariant `mud.rd` null only after auditing both ancestries. Width ≤0.001 fm per host, overlapping intervals, descriptive scale 0.01 fm. Preserve inconclusive intervals. No unconditional radius worker.
* Literal M03 already exceeds 10⁸ gas on the S–S block. A cheaper implementation must preserve blob `8b1e24477d65410d187899463fd581ae05f34f0a`'s operator, embedded bank, charge terms and basis procedure; audit calibration, empirical moments, assembly, overlap and kinetic cutoffs, isolation and normalization of the ground state, both expectations and square root. Certify or enclose ambiguous selections (including alpha's 22 of 44); no comparator reads or LOCV substitution. Separate threshold/sign and electron-correction contract needed for total binding.
* ⁶He ground-state natural half-life: no registered rate on either route. Reserve 10 ms; no forward packet, prediction or miss. Reopen for target-excluded normalization and matrix element with bounded error.
* ⁶Li checks source interpretation only. Stable, directed limit and unknown carry null scalar inputs; a synthetic confidence is preserved as supplied. No half-life is replaced by infinity, and the level energy is distinct from the width.

For `n` serial atomic receipts, time is fixed setup plus `n × (launch + packet + evaluation + receipt)` plus verification. The fixed schedule uses four launches per packet; worker space is constant with streamed packets, and retained evidence grows linearly. Radius assembly scales with candidate counts and pair-block counts (quadratic for all pairs); dense solves with ΣK³, storage with the number of concurrent `8K²`-byte matrices plus temporaries. The reported cake 10 s covered the whole unverified M03 suite, not a certificate. No hardware extrapolation is a delivery receipt.
