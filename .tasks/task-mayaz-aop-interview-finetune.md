---
id: task-mayaz-aop-interview-finetune
level: low
status: in-progress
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

## Audit (2026-12-06, gold + tosh; before any model was run)

Source: revision `425686a02827b3de1f30c72a510baebf3f4f7453`, files sha256
train `24db5c4c…5100`, valid `85c36636…37d0`, test `ac26b74c…2e92d`, README `48d0678e…cc`.

- **License: none stated.** The card is the auto-generated stub ("More Information needed"), no `license:`
  field. The text is YouTube auto-transcripts of third-party interviews; the labels are Objective Personality
  (OPS) typings of public figures. Treat as research-only: keep the data, windows and per-item outputs out of
  git (scratch on tosh: `~/aop-adapter/`), commit only code, hashes and aggregate reports, and do not ship an
  adapter trained on it without the dataset owner stating reuse terms (needs-attention item).
- **Label grain: speaker → person.** 137,150 lines, 391 videos, 748 speaker IDs, 134 named people. Every
  speaker ID maps to exactly one name and every label column is constant per name (and determined by `type`;
  the 90 other columns are derived one-hot/sub-fields of the OPS type). Labels differ inside a video because
  356/391 videos have two typed people (host and guest). Nothing is line-level.
- **Missing values:** no nulls in any column; 3,753 lines have empty text; 17,182 texts are exact duplicates
  (mostly back-channel lines like "yeah").
- **Leakage in the provided splits: total.** All 391 videos and all 748 speakers occur in train, valid and
  test (a random line-level split). Provided splits are unusable for a held-out claim; regroup by person.
- **Concentration:** hosts dominate (lewis howes 179 videos / 26.7k lines; jay shetty 41, tom bilyeu 39,
  joe rogan 38, ed mylett 32, lex fridman 21). 59 people appear in one video only.
- **Disclosures:** 608 lines contain the speaker's own surname; 82 lines mention typing vocabulary
  (introvert/extrovert/MBTI/…). Inputs must mask names and drop such lines.

## Pre-registration (written before any model output on held-out people)

- **Target:** `Di/De` (OPS decider: Di = decides from own values/logic, De = attends to others/tribe).
  Chosen because it is the best-balanced person-level binary (65 Di / 69 De people) and is plausibly
  visible in speech (self- vs other-reference). Prior expectation: near chance; that is a valid outcome.
- **Item:** Mayaz `choice`, 2 options; state = one window of a single speaker's own consecutive lines in
  one video (400–1,400 chars, speaker's turns only, names of all 134 people masked as "someone", lines with
  typing vocabulary dropped). Question and option texts are fixed in `proto/adapters/aop/data.py`.
  No IDs, names, video titles or timestamps are given to the model.
- **Split (regrouped by person, seed 20261206):** people with ≥ 10 videos are forced into train; the rest are
  shuffled per class into test (25% of people), valid (15%), train (rest). Train keeps only videos that contain
  no valid/test person. Windows capped per person: train ≤ 40, valid/test ≤ 16 (seeded sample), so hosts
  cannot dominate. Near-duplicate audit: exact line (≥ 60 chars) and 8-word-shingle overlap test↔train.
- **Primary metric:** window-level macro-F1 on test people. Secondary: person-level macro-F1 (mean window
  log-probabilities), per-class precision/recall/F1, ECE (10 bins) and Brier score, accuracy vs confidence.
  95% CIs by bootstrap over test people; "adapter helps" = paired person-bootstrap CI of
  macro-F1(adapter) − macro-F1(best baseline) excludes 0.
- **Arms:** majority class (train windows); frozen MayaZ-17M with the same prompt (shipped temperatures);
  frozen + calibration (logit bias + temperature fitted on train windows); LoRA adapter on the frozen base
  (rank 8, alpha 16, on every Wqkv/Wo/Wi/mlp.Wo, proj_q, proj_v). Epoch and any choice made on valid only;
  test is scored once per arm.
