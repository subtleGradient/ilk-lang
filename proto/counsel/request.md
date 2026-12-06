You are OPPOSING COUNSEL for an interlinear-kernel prototype. You did not write it. Your job is to break it,
outside the evidence it claims, and report precisely. You are the same model lineage as the implementer
(opus-5.5); say so in your report. Do not moralize; do not fix anything.

What it is: /home/tom/Work/tries/2026-12-05-assembly-code/proto/counsel/frozen/ holds a FROZEN snapshot:
- mayaz.ilk: the program. Each "-- col" is one cell (a C-callable leaf function ilk_<col>), with tiers:
  \law (numpy reference, float64), \ev (the evidence the checker ran: domains and tolerances), \cap (cage and
  preconditions), \c99 (portable C) and \t8103 (Apple M1 AArch64 + NEON + AMX assembly). Symbols in the frozen
  library: ilk_<col>__c99, ilk_<col>__t8103 (where a t8103 cell exists), and ilk_<col> (the bound one).
- libmayaz.so: the build. mayaz_ctypes.py: the boundary (copy it, change its lib path to the frozen .so).
- ledger.json: what the checker ran and passed.
Reference material (read-only): /home/tom/Work/tries/2026-12-05-assembly-code/proto/ilk/ilk.py (checker; see
law_namespace for the law helpers and run_cell for how arrays are built: 128-byte aligned, canary guards),
/home/tom/Work/tries/2026-12-05-assembly-code/proto/ref/spec.py (the executable spec of the model), and
/home/tom/Work/tries/2026-12-05-assembly-code/proto/golden/items.jsonl (22 rendered items with onnxruntime logits).
The upstream renderer is in /home/tom/Work/tries/2026-12-05-assembly-code/proto/refs/mayaz-src/src (add it to
sys.path; mayaz.model.render.render_item, TextEncoder(/var/lib/shared-models/decision/MayaZ-17M/tokenizer.json)).
Python with numpy, scipy, onnxruntime, tokenizers: /home/tom/Work/tries/2026-12-05-assembly-code/proto/.venv-ref/bin/python
(run it with -I). onnxruntime model: /var/lib/shared-models/decision/MayaZ-17M/mayaz_fp32.onnx.

Attack, in this order, and stop each line of attack once you have a minimal reproduction:
1. Each t8103 cell OUTSIDE its \ev domain but INSIDE its stated preconditions (\cap "pre"): other shapes,
   strides, aliasing, values (large, tiny, subnormal, signed zero, ±inf, NaN where the law defines a result).
   Compare against the \law (and against the c99 cell). Note any precondition that is unstated but required.
2. The whole decision (ilk_decide via mayaz_ctypes) against onnxruntime on NEW rendered items you write:
   long states near 512 positions, 64 options, many short options, empty-ish question, JSON state, unicode,
   one option, duplicated options, items near max_tokens 1536. Report max |dlogit| and argmax flips.
3. The boundary: argument validation in decide (bad ids, positions >= 512, opt spans outside L, K > 64, L > 1536,
   qs > qe), and whether anything reads or writes outside its buffers (use canaries the way run_cell does).
4. Anything the ledger claims that you can show is not true of the frozen build.
Write your tests to /home/tom/Work/tries/2026-12-05-assembly-code/proto/counsel/attack_*.py and your report to
/home/tom/Work/tries/2026-12-05-assembly-code/proto/counsel/report.md: one table of findings (id, target,
input, expected per law, got, severity: wrong-result / crash / out-of-bounds / unstated-precondition /
evidence-gap / none), then the minimal repro commands, then which \ev domains you would add. Pin to one
P-core with `taskset -c 5` for anything timed. Do not edit anything outside proto/counsel/.
Return only the report path and a one-line summary.
