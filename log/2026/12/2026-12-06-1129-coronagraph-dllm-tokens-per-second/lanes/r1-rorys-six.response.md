Source: [[2026-12-06-1129-coronagraph-dllm-tokens-per-second|coronagraph dllm tokens per second]]

# Rory's Six on confidence-threshold parallel decoding, aimed at S1 (house throughput) and S10 (many models / hosts)

Seed: "The sensible default is: each step, commit every masked position whose confidence clears a threshold. Give its opposite, sideways, comic, premium, lazy, and status-shifting forms."

## The Confidence Exchange

**Sketch.** One shared step budget for every request on cake. Each forward pass runs all live rows together, and a single house-wide threshold picks the most confident positions across *all* requests. Rows with sure tokens advance; rows that are dithering pay nothing and wait.

**Specimen.**
```
step 41  pass over 12 rows   house threshold 0.93
  commits: r3[17] r3[18] r3[19] r7[2] r9[40..44] r11[5]   (10 tokens / 1 pass)
  r1 r2 r4 r5 r6 r8 r10 r12: nothing cleared, no commit, rows stay in pass
cake exchange board: tokens/pass 10.0  ·  house tok/s 61.7  ·  slowest row 0.4 tok/s
```

**Aimed at.** S1 dark side (throughput summed over requests). This is the *sideways* form: the threshold belongs to the house, not to the row. Unlike plain batching, which rows advance is set by confidence ranked across rows.

## Surge-Priced Threshold

**Sketch.** The threshold follows queue depth. With an empty queue cake decodes at 0.99. When agent lanes pile up it drops to 0.8, then 0.7. Every answer is stamped with the threshold it was made at, like a fare class.

**Specimen.**
```
queue  0 → θ 0.99   "golden-ish"     4.1 tok/s/req
queue  6 → θ 0.90   "standard"      19 tok/s/req
queue 20 → θ 0.72   "rush hour"     38 tok/s/req, header: X-Dllm-Theta: 0.72
```
The lane log shows `answered at rush-hour fare`, and the agent that got it decides whether to re-ask after hours.

**Aimed at.** S1 × S15. The *lazy* form: nobody tunes θ, the queue does.

## Straggler Siding

**Sketch.** A batch running threshold decoding is held back by its two or three stubborn rows that commit one token a step. Those rows get shunted off cake's Metal batch onto a slow siding (the ANE, or gold over the LAN) to finish one-per-step, and the GPU batch fills up with fresh requests.

**Specimen.** Floor plan of cake:
```
[ Metal main line ]  rows with ≥3 commits/step  ── refill from queue ──►
        │ shunt when commits/step < 1.5 for 4 steps
        ▼
[ ANE siding ]       fp16, 1 commit/step, no hurry
        │ or, if ANE busy
        ▼
[ gold over LAN ]    AMX, golden fp32 slow lane
```

**Aimed at.** S1 × S10. The *opposite* form: rows with *low* confidence get their own lane.

## The Three-Host Jury

**Sketch.** cake (Metal fp16), gold (AMX fp32) and tosh (GTX 1080 fp32) each run the same step on the same row. A position commits when at least two of the three argmaxes agree, whatever their softmax values say. Agreement between differently rounded machines stands in for confidence.

**Specimen.**
```
pos 23   cake "return"  gold "return"  tosh "yield"    → commit "return" (2/3)
pos 24   cake "x"       gold "self"    tosh "None"     → hung jury, stays masked
pos 25..31  unanimous                                  → commit 7
```
A small three-light panel on the shelf: green-green-green clicks like a turnstile.

**Aimed at.** S10 × S13 (an empty cell: several hosts and off-label hardware use). The *comic* form: three machines that round differently act as an ensemble.

## Sommelier Sibling

**Sketch.** The *premium* form. The MDLM pours and the Coder sibling tastes. A position commits only when the product of the two models' confidences clears 0.85, so two half-sure models can still commit a token together. Each model runs on a different engine of cake at the same time (MDLM on Metal, Coder on the ANE).

**Specimen.**
```
pos 9  mdlm p=0.91 "def"   coder p=0.97 "def"  → 0.88 commit
pos 10 mdlm p=0.62 "foo"   coder p=0.95 "foo"  → 0.59 wait
pos 11 mdlm p=0.94 "("     coder p=0.99 "("    → 0.93 commit
```
The answer footer reads `cellared by mdlm, tasted by coder`.

**Aimed at.** S10 (several models). The cross-model product is a commit rule, not draft-verify: neither model drafts.

## Credit-Score Threshold

**Sketch.** Each request source (an agent lane, a user, a script) has a credit history. Lanes whose past aggressive commits never needed re-asking get θ=0.6. Lanes whose answers got re-asked or rejected get θ=0.97. The threshold becomes a property of the requester instead of the position.

**Specimen.**
```
lane-coronagraph   credit 812  θ 0.62   (0 re-asks in 140 answers)
lane-dllm-cpu      credit 540  θ 0.88
lane-flaky-script  credit 301  θ 0.97   "earn trust to decode faster"
```

**Aimed at.** S1 × S10 (agent lanes as many clients). The *status-shifting* form: the asker's status sets the speed.

## Remasking Auditor on tosh

**Sketch.** cake commits recklessly at θ=0.5 and ships each finished block to tosh. Working a few blocks behind, tosh replays them at full one-per-step strictness and sends back `REMASK pos 37,38` orders whenever it disagrees. cake reopens those positions in whatever request is still live and corrects them afterwards.

**Specimen.**
```
14:02:07.112 cake  req#88 block 2 committed (64 tok in 9 steps)
14:02:07.900 tosh  audit req#88 block 0: ok
14:02:08.341 tosh  audit req#88 block 1: REMASK 81 82
14:02:08.344 cake  req#88 reopen 81 82 → "is" "not" → "isn't" fixed, 2 steps
```

**Aimed at.** S10 × S6 × S7. The *opposite* form: the slow host undoes commits after the fact instead of approving them in advance.

## Blindfolded Relay

**Sketch.** The three hosts each start a different 64-token block of the same answer at the same moment. cake takes block 0, gold block 1, tosh block 2, and each sees the earlier blocks only as masks. When they finish, a single threshold-decoding repair pass on cake re-scores the seams and re-decodes only the positions that fall below θ in the full context.

**Specimen.**
```
t=0   cake:[■■■■ block0]   gold:[■■■■ block1 | b0=MASK]   tosh:[■■■■ block2 | b0,b1=MASK]
t=9s  stitch on cake: 192 positions, 171 ≥ θ 0.9 kept, 21 remasked
t=11s done — 192 tok in 11 s on three machines
```

**Aimed at.** S10 × S7. The split is by block and time, not by layer the way a #73 pipeline splits it.

## Racing Thresholds

**Sketch.** One request, four copies of it running at once on cake's engines and the LAN: θ=0.6 on Metal, θ=0.8 on the ANE, θ=0.9 on gold, θ=0.99 on tosh. The first copy to finish whose answer passes a cheap check (it parses, the tests run, EOS is in place) wins, and the rest are cancelled.

**Specimen.**
```
$ dllm ask --race "write fizzbuzz in rust"
  θ0.60 metal  1.8s  ✗ does not compile
  θ0.80 ane    2.6s  ✓ compiles  ← winner
  θ0.90 gold   (cancelled at 61%)
  θ0.99 tosh   (cancelled at 12%)
```

**Aimed at.** S10 (replicas) × S15. The *premium* form: pay for four runs and keep the fastest one that is good enough.

## Tariff Book

**Sketch.** Each vocabulary item carries its own threshold, learned from a week of house traffic. Commas, `)`, `the` and `\n` commit at 0.4. Identifiers commit at 0.95. Numbers never commit early. cake loads the 151936-entry tariff at boot.

**Specimen.**
```
token        θ      seen    early-commit regret
","          0.38   2.1M    0.00%
"    "       0.41   1.7M    0.01%
"return"     0.71   88k     0.20%
"42"         1.01   9k      (never early)
```

**Aimed at.** S1 (fleet-wide statistics feeding one request's speed) × S9. The *lazy* form: the house's history does the thinking.

## Pay-on-Read

**Sketch.** An agent lane gets its answer as a stream of positions with their confidences, not as finished text. A position is only committed, which here means refined until it clears θ, when the downstream agent actually reads it. Everything the agent skims past stays at whatever confidence it had.

**Specimen.**
```
agent> read lines 1-4 of answer#12      → cake spends 3 steps firming pos 0..41
agent> grep "fn main" answer#12          → pos 120..131 firmed, 2 steps
agent> done (never read 42..119)         → 78 positions never firmed, 0 steps
```

**Aimed at.** S10 (agents as consumers) × S15 × S14. The *status-shifting* form: the reader decides what counts as finished, not the writer.

## Gossip Commits

**Sketch.** On cake, many agent lanes ask near-identical questions. When one row commits a run of tokens above θ, it announces `(prompt-hash-prefix, position, token, confidence)` on a house bulletin. Sibling rows whose own confidence for that same token is already ≥ 0.5 lower their bar and commit it immediately. One row's confidence lifts every row it agrees with.

**Specimen.**
```
bulletin: r4 pos 12..18 = "    for i in range(" conf 0.97
r6: own p("for")=0.63 at pos 12 → seconded, commit 7
r9: own p("for")=0.21           → ignores gossip
```

**Aimed at.** S1 × S10. The *comic* form: a corridor rumour that only lands with rows already inclined to believe it. It differs from a result cache because nothing is replayed and every row checks the rumour against itself.

## Night Shift Threshold Tuning

**Sketch.** While cake serves by day, gold and tosh spend the night replaying the day's prompts at θ from 0.5 to 0.99. They record, per prompt class, the lowest θ whose answer matched the one-per-step answer token for token. By morning cake has a lookup table: SQL prompts at 0.66, prose at 0.81, arithmetic at 0.98.

**Specimen.**
```
night of 2026-12-06   gold+tosh  1,402 replays
class          safest θ   day tok/s gain
sql            0.66       ×5.1
rust-snippet   0.74       ×4.0
prose          0.81       ×3.3
arithmetic     0.98       ×1.2
```

**Aimed at.** S10 (idle hosts as offline workers) × S9 × S4 (bit-exact per class, by construction).

## Mask Timeshare

**Sketch.** On cake, a row's still-masked tail is a vacancy. A second, shorter request rents those masked positions: its prompt and answer are packed into the trailing slots under an attention mask that keeps the two tenants apart. When the threshold empties the landlord's block early, the tenant gets more room.

**Specimen.** One 291-token row:
```
[ prompt A 160 ][ A block0 committed 64 ][ A block1 tenancy: prompt B 30 | B answer 37 ]
attention: A↔A, B↔B, A↛B
step 9: A block0 done by threshold → B's lease expands by 64 slots
```

**Aimed at.** S1 × S2. The *opposite* of "masks are free padding": an empty mask slot is wasted space that can be rented out.

## Confidence Phone Tree

**Sketch.** Gold runs the cheap first pass, at fp16 on the ANE through libane, and phones in its confidence map. cake runs its full Metal pass only on the positions in gold's uncertain band (0.3–0.9). Gold's own sure positions (≥0.9) commit with no cake pass at all, and positions below 0.3 wait for the next round.

**Specimen.**
```
gold→cake  UDP  {"req":31,"sure":[4,5,6,9],"unsure":[7,8,10],"skip":[11..63]}
cake        head on 3 positions, encoder full, commits 7 (4 sure + 3 checked)
```

**Aimed at.** S10 × S13 (gold's reverse-engineered ANE as a triage nurse for cake). The *sideways* form: the threshold divides positions *between machines*, not between this step and the next one.

## Golden Hour

**Sketch.** The *premium/status* form taken literally. One machine (gold) is reserved for answers that must match the golden tokens bit for bit, decoding one position per step at θ=∞. cake serves everyone else at θ=0.85. Any request can be "certified" later by sending it to gold, which re-runs it and stamps it if it matches.

**Specimen.**
```
$ dllm cert answer#204
  gold: replaying at one-per-step … 47 s
  match 312/312 tokens ✓  — certified golden (sha 9f3c…)
$ dllm cert answer#205
  diverges at pos 88 ("may" vs "might") — not certified, still served
```

**Aimed at.** S10 × S4. The fast hosts and the slow golden host hold different status, and speed and certification become separate products.
