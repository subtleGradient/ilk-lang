---
id: task-mayaz-aop-interview-finetune
level: low
status: pending
blocked_by: []
---

# Fine-tune MayaZ on AOP interview transcripts

Use the [AOP interview-lines dataset](https://huggingface.co/datasets/ThingsThatDoStuff/aop-dataset-2022-11-10-interview-lines-by-youtube)
as a concrete pilot for the MayaZ task-adapter work. Start from revision
`425686a02827b3de1f30c72a510baebf3f4f7453`. The card lists 137,150 transcript
lines across train, validation, and test, with speaker IDs and many labels.
Audit which labels belong to a speaker or interview versus a single line,
how missing values are encoded, and what license or reuse terms are available.

Choose one well-covered label as the first target and express it as a Mayaz
multiple-choice question over a transcript excerpt or a bounded window of
the interviewee's speech. Use only text available at inference. Remove
label disclosures and identity metadata from inputs, and audit the provided
splits for overlap. If needed, regroup so the same interview, speaker, or
near-duplicate text cannot leak across train and held-out sets.

Compare a majority-class baseline and frozen MayaZ with the same prompt
against a small adapter on one shared base model. Pick the primary metric
before looking at the test results; report macro-F1, per-class results,
and probability calibration on held-out interviews. Treat performance as
agreement with dataset labels, and report where the transcript gives too
little evidence to make the requested decision.

Done when the split, prompt, label mapping, and training run can be
reproduced, and the held-out report shows whether the adapter helps. Keep
only the adapter and its base-weight identity if the gain warrants shipping
it.
