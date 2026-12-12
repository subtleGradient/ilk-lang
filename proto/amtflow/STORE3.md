# STORE3 — disposable pressure tests for material replay

[Store](shatter/store3.py) · [checks](shatter/store3_check.py) ·
[mesh reader check](shatter/store3_mesh.mjs) · [RECORD3](RECORD3.md) ·
[amtstream](../amtstream/README.md)

## Results — 2026-12-12

Each machine runs both budget profiles. All sizes below are bytes; the
preview profile uses three measured previews plus 2% headroom, so time
metadata can change the exact scale by a few bytes. Test keys denote
labelled copies of the two controls, not independent physical evidence.

| Machine | Scaled profile / pressured tier | Cap | Before | After | Moves in order |
|---|---|---:|---:|---:|---|
| cake | tosh / T2 | 31,000,000 | 30,905,998 | 23,181,826 | `000002`, `000000` → T1 |
| cake | cake / T1 | 32,875 | 32,294 | 21,528 | `000004` → T0 |
| tosh | tosh / T2 | 31,000,000 | 30,907,193 | 23,182,721 | `000002`, `000000` → T1 |
| tosh | cake / T1 | 32,720 | 32,142 | 21,427 | `000004` → T0 |

The first two demotions were MEET copies with prior probabilities .999
then .95. A smaller .9999 octahedron cost more surprise **per GB** and
stayed. The .99 preview went first among .1, .99, .2. T0 then regenerated
all 18 MEET samples including the restart. Altering just its heat failed
verification. Receipt hashes and all non-victim payloads were unchanged.
Pressure with only a last example left, an over-cap import, exhausted T0
and attempts to adopt an existing store all stopped without deletion.

The regenerated full-state hashes exactly matched the [RECORD3 receipts](RECORD3.md#evidence--2026-12-12)
on their own builds: `f069adb692a9…` (cake) and `b6559980bb2b…` (tosh).
Both ran the 21 Python container tests, including invalid faces, changed
topology and crash/reopen rollback across an epoch. On tosh, JS decoded
the four manufactured frames and nine MEET frames (five distinct material
vertices, six triangles) byte-for-byte against Python. On cake, Node was
outside the lane PATH; a separate Node 24.3.0 check passed the four
manufactured frames. No browser, live archiving or cross-build exactness
claim.

## What survives

Apply the [collider policy](COLLIDER-PLAN.md#6-what-we-keep) with the
independent-state rule from [the recording task](../../.tasks/task-shatter-record.md).
A run has permanent T0 and at most one larger payload. Nothing depends on
a stored movie, scalar history, stress, tensor matrix, inferred channel,
event stream or extracted void surface.

* **T0:** the original hashed recipe, including generator, seed and build;
  a separate receipt with the scheduler's prior probability, outcome label,
  seed-block role, citations, failure/protection provenance and whole-state
  digest. The labels are policy inputs, not sample fields. The digest commits
  to reconstructed states in time order, including the MEET restart heat.
  Every demotion logs key, recipe hash, old/new tiers, original bytes and
  surprise per GB. No T0 deletion.
* **T1:** an [amtstream mesh](../amtstream/README.md#on-disk) of the actual
  released material traces at sampled steps. Raw binary64 positions and
  velocities, losslessly compressed. Two indexed triangles per released
  facet, sharing vertices by mechanical constraint group, **never** by
  equal position. Connectivity occurs only at the start of each topology
  epoch. A new epoch is required if the indexing changes. No rest or
  interior samples in this preview; regenerate from T0 to see them.
* **T2:** `epoch.npz` from RECORD3. Combine with the T0 `run.json` to
  restart. T1 is materialized on demotion and verified before T2 removal.
  Unknown PP channels are absent. The two fixed generators are engineering
  controls, so their stream previews are marked synthetic.

## Policy

The caller supplies the **pre-run** outcome probability and the evidence
classification; STORE3 does not infer either. T2 admission uses the first
three examples per outcome, the kill and nearest survivor slots per rule,
gate evidence and holdouts, qualifying collisions up to five per unordered
pair and up to twenty unexplained book failures. Reasons are alternatives:
a cap on one reason cannot cancel a different flag. Counts use current T2.
Pins include gate/razor citations, fresh blocks used for judgement, all
holdouts, current controls, explicit failure records and irreplaceable state.
The last example of each outcome is also protected **at each tier**.

`Store(new_root, host, unit)` creates a fresh batch. `add(record_directory,
evidence)` imports an already generated control. `settle()` at a batch
boundary first drains T2, then T1, while usage exceeds 85% of the respective
cap. Recompute the eligible set after each move; evict lowest
`-log2(prior) * 10^9 / payload_bytes` first, breaking ties by admission key.
Account actual file lengths including metadata and audit logs. Hard limits
refuse admission before publication. If only protected entries remain above
the watermark, or the next tier cannot accept a demotion, stop with
`BufferError`. Never silently discard protected state to meet the target.

The unscaled budgets are decimal GB: tosh `(20,130,250)` and cake
`(0,5,5)`. For cake the archive and its hash check are modeled separately
in `shipped-to-tosh` under a scaled tosh T0 allowance. The test uses
private temporary directories and a reduced byte count per GB. No transfer
to the real archive, no remote pruning, no existing store adoption.
This is a single-writer batch implementation; concurrent intake, crash
recovery, filesystem allocation overhead, scratch space, network delivery
and large-campaign throughput are untested.

## Mesh identity counterexample

The first check expected 14 rows for the [octahedron](MATERIAL-FACES.md):
six outer vertices and eight center traces. This undercounts independent
corners. Releasing **all** internal faces removes even the outer-corner
ties. The correct preview has 32 rows and 24 triangles throughout the
released epoch, although only seven positions are distinct at recontact
and fourteen after re-opening. The test now checks both counts. No
coordinate-based weld, codec change or new physical assumption was needed.

## Reproduce

Use a fresh lane on each compute host (`HOST=cake` or `HOST=tosh`).
The pressure checks take no path argument and discard all fixtures on exit.

```sh
tools/ilk-remote --lane amt-store --no-merge "$HOST" -- nice -n 15 env \
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 \
  UV_THREADPOOL_SIZE=1 ilk-python -B proto/amtflow/shatter/store3_check.py
```

Run [the container suite](../amtstream/test_amtstream.py) with the same
prefix. With Node or Bun in PATH the pressure test also decodes the mesh
through the JS reader and verifies the SHA-256 of all decoded arrays against
Python. No server is needed.

## Note for Binyamin (draft)

The measured opening could be regenerated from its inputs on both
computers. The prescribed contact illustrated why coordinates alone lose
information: 32 independent material corners occupied seven positions.
This comes from the ties we chose to remove, not a prediction of your
tensor. Does your material description retain separate histories at
coincident points, and what would allow them to merge?
