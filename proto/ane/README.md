# Native Neural Engine on the M1 under Omarchy Linux: proof mark

`gold` (MacBook Air M1, `t8103`, H13 ANE), Omarchy/Aurora kernel `7.3.0-7-1-ARCH`, 2026-12-06.

```sh
proto/ane/run.sh                 # fetch compiler if needed, compile, run, verify; exit 0 = PASS
proto/ane/run.sh --dry-run       # compile + reference only, no device
proto/ane/run.sh --seeds 1 2 3 --repeat 10
```

## Result

`relu(a*b + c)` on 64 fp16 lanes (`fmarelu.mil`), compiled here to three H13
programs and run on `/dev/accel/accel0`. Three seeds, 10 calls per program:

| seed | bit-exact lanes | lanes where IEEE ties-to-even would differ | ANE vs ties-even | jobs Δ (expected) | traced SUBMITs | per-program median exec |
| --- | --- | --- | --- | --- | --- | --- |
| 20261206 | 64/64 | 26 | 26 mismatches | +30 (30) | 30, all rc 0 | mul 0.071, add 0.050, relu 0.049 ms |
| 7 | 64/64 | 27 | 27 mismatches | +30 (30) | 30, all rc 0 | 0.056, 0.058, 0.055 ms |
| 1 | 64/64 | 27 | 27 mismatches | +30 (30) | 30, all rc 0 | 0.054, 0.053, 0.055 ms |

Intermediates `p = a*b` and `s = p + c` were also bit-exact on every lane;
padding bytes of all surfaces zero; `wedged 0` after each run. Full record,
including every lane's inputs and outputs: `evidence/2026-12-06-gold-proofmark.json`.

## Why this is the ANE and not a fallback

1. **Rounding fingerprint.** The ANE rounds fp16 ties away from zero; CPU
   (NEON/VFP) and GPU fp16 arithmetic round ties to even. The inputs are built
   so that 16 lanes hit a tie in `a*b` and 16 in `p+c`. The output matches the
   ties-away reference on 64/64 lanes and differs from the ties-to-even
   reference on 26–27 lanes, so no IEEE CPU/GPU path could have produced it.
   (The ties-even reference is cross-checked against CPython's own binary16
   packer: 0 disagreements.) Example lane: a=`c147` b=`b8a4` c=`4003` →
   ANE `4313` (3.5371), ties-even would give `4312`.
2. **Driver job accounting.** `/sys/class/accel/accel0/device/ane_stats`
   `jobs` rose by exactly programs × calls (3 × 10 = 30) per seed, and
   `busy_ns` by ~0.85 ms, under the `/var/tmp/ane-run.lock` flock that the
   packaged smoke also uses.
3. **Submission trace.** `ioctl_trace.c` (LD_PRELOAD; strace is not on this
   host) logged the runner opening `/dev/accel/accel0` and issuing 30
   `DRM_IOCTL_ANE_SUBMIT` (nr 0x43, `td_count 1`, rc 0, ~40–46 µs each).
4. **No host arithmetic.** The host only writes input surfaces and passes each
   program's output surface file unchanged as the next program's input. Output
   files are pre-filled with `0xff` (NaN lanes, nonzero padding) before each
   call; every lane and padding byte was overwritten with the right values.
5. **Distinct inputs.** Every a, b and c value is distinct within its tensor;
   16 lanes go negative so relu clamps them, the other 48 outputs take 47–48
   distinct values; three independent seeds.

## Pipeline and what was reused

| Piece | Where from | Version / identity |
| --- | --- | --- |
| MIL source | this repo, `fmarelu.mil` | sha256 `77a8c335…` |
| Compiler `mil-hwxc` (MIL → ANEC, and HWX for reference) | omarchy package `mil-hwx-compiler` 0.1.0-1, **extracted, not installed** (`fetch.sh`, sha256 matches the pacman sync DB). Uses `/usr/bin/mil-hwxc` or `$MILHWXC` when present. | binary sha256 `741dce32…` |
| Runner `omarchy-ane-run` (libane statically linked) | installed `omarchy-ane` 0.5.14-1 | sha256 `0589d6c8…` |
| Kernel driver | in-tree `ane.ko` (`drivers/accel/ane`), bound to `26bc04000.ane` | `omarchy-ane-check --smoke`: ready, add-fixture 20/20 bit-exact |
| Device-side counters | the driver's `ane_stats` sysfs (jobs, busy_ns) | world-readable |

The compiler splits the graph per op (`--schedule chain` refuses this
mul→add→relu fusion by name: `h13.chain-unrepresentable-edge`). Programs:
`mul` and `add` 4,736 B (`h13-source-qualified` encoder), `relu` 20,992 B
(`h13-oracle-parity`). Each binds inputs to ANE channels 5/6 and its output to
channel 4; `--expect-bind` makes the runner refuse any other binding. HWX
copies of the three programs are emitted to `build/hwx/` for format study
(hashes in the evidence JSON); the M1 runner consumes the ANEC form.

Nothing was installed, loaded or reconfigured. The only file created outside
the repo is the shared lock `/var/tmp/ane-run.lock` (made by `flock`).

## Files

- `run.sh` – the one command. `fetch.sh` – pinned source clones + compiler extract into `repos/ane/` (gitignored); `--curate` refreshes `proto/refs/ane/`.
- `proofmark.py` – compile, inputs, exact reference (stdlib `fractions`), run, device evidence, verdict. Writes `build/proofmark-<utc>.json`.
- `ioctl_trace.c` – the LD_PRELOAD accel-fd ioctl logger.
- `evidence/2026-12-06-gold-proofmark.json` – the run in the table above.
- `../refs/ane/` – curated reverse-engineering docs, formats and minimal examples; `SOURCES.md` lists source, revision and license of each.

## Limits

- One shape, `[1,64,1,1]`, three elementwise ops, three host-sequenced
  dispatches. No conv/matmul: the upstream H13 matvec receipts show K=N=256
  refused at load on M1 and only K=512 passing (on an M1 Max), so that is the
  next thing to try, not something shown here.
- The packaged compiler is 0.1.0 (October 2026); upstream `main` is newer.
- Timings are per-call runner exec times on a shared, non-idle machine; they
  are evidence of execution, not a benchmark.

## Next step toward an ILK tier

An ANE column would be a host-side tier that holds precompiled programs, not
source code compiled at run time: `mil-hwxc` output (ANEC + manifest) checked
in or built by `ilk build`, with dispatch through libane rather than spawning
`omarchy-ane-run` per call (process start dominates the 0.05 ms device time).
Concretely: (1) link libane (MIT, `repos/ane/omarchy-ane/libane`) into a small
C dispatcher that loads a manifest once and keeps the device handle open;
(2) state ANE numerics in `spec.ilk` as an fp16 ties-away contract, since the
existing tiers' laws assume IEEE rounding; (3) pick the first Mayaz op whose
shape fits a verified H13 envelope (elementwise, then the K=512 matvec) and
gate it with the same ties-fingerprint + `ane_stats` evidence used here.
