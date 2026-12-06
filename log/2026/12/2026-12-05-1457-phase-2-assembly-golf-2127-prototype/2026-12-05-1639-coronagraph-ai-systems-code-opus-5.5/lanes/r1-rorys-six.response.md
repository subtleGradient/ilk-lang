Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]

# Observer r1: Rory's Six

Filter: each of the three four-surveyor stars is taken as the sensible default, then turned into its opposite, sideways, comic, premium, lazy, and status-shifting forms. Each glimpse also names the second-order human logic that makes it work. Test-bed: the Qwen3.5-0.8B MTP-head speculative verify loop. The MTP head drafts k tokens, the target runs one forward pass over k+1 positions, `n` = the first index where draft ≠ target argmax, and the loop commits `draft[0:n] + target[n]`, then rewinds the KV cache and recurrent state past `n`.

Seven glimpses sit in the thin cell S4=T × S9=T (generate many candidates, with a human's hands on every iteration): Tab-to-Mismatch, Strike-Through Review, Glance Reward, Kernel Tamagotchi, One Cycle and Done, Eval Bar, and Prefix-Merge Review.

---

## Grammar Fitted to the Drafter

**Sketch:** Instead of training the model on the assembly language, the house assembly dialect is fitted to the model. Ten thousand samples from a local 0.8B coder are mined for its recurring idioms. Each idiom gets one frozen machine meaning, so whatever the model naturally writes already assembles.

**Specimen:**
```
; written by qwen-coder-0.8b, unedited; legal because the dialect learned it
n = first_mismatch(draft[0:8], tgt[0:8])    ; frozen: vpcmpeqd / vmovmskps / not / tzcnt
commit draft[0:n], tgt[n]
rewind state to n                            ; frozen: KV len := pos+n+1; delta_state := snap[n]
```
```
# dialect.toml entry
[idiom.first_mismatch]
seen_in_samples = 4112
meaning = "tzcnt(~movemask(cmpeq_epi32(a,b)))"
frozen_since = "2026-11-02"
```

**Aimed at:** Star 1 (LLMs trained on compiler IR and assembly), opposite form. Dark side of S14 (designed notation) × S15 (a learned process authors what gets proposed); here the learned process authors the notation itself. Second-order logic: models are consistent in their habits, and legalizing a habit costs less than retraining one. Humans stop scolding the model for idioms that were fine all along, so reviews shrink to the meaning table.

## Tab-to-Mismatch

**Sketch:** The editor runs the test-bed's own algorithm on the human. An asm-trained model drafts the next k instructions as a ghost tree. With one keystroke, the human accepts the longest prefix that looks right, and the model redrafts from the first rejected line.

**Specimen:**
```
  vpcmpeqd  ymm0, ymm1, ymm2      ← typed
░ vmovmskps eax, ymm0             ─┐
░ not       eax                    │ Ctrl-] accepts through here
░ tzcnt     eax, eax              ─┘
░ cmp       eax, 8   ✗            ← redraft from here (3 sibling branches shown dimmed)
status: acceptance length today 2.7 · yesterday 2.1 · drafter retrained on your rejections at 03:00
```

**Aimed at:** Star 1, sideways form. Thin cell S4=T × S9=T. Second-order logic: humans read faster than they write, just as the verify pass is cheaper than generation. The day's mean acceptance length is a number people can feel improving, and every rejection is a free label for the drafter.

## Boredom Gradient

**Sketch:** A kernel is rewritten until an asm-trained model finds it boring. Every line gets a surprise score, and high-surprise lines are refactored away, provided the stopwatch doesn't get worse.

**Specimen:**
```
$ bore verify_k8.s --model asm-0.8b
line  9  vpcmpeqd ymm0,ymm1,ymm2     0.4 bits  ▁
line 12  tzcnt eax,eax               0.9 bits  ▁
line 14  jmp .Lodd_tail              9.1 bits  █  "the model didn't see it coming; neither will the branch predictor"
line 15  vpermd ymm3,ymm7,ymm3       6.8 bits  ▆
mean 2.3 bits → target 1.0 · cycles 11.0 (must not rise)
```

**Aimed at:** Star 1, comic form. The thin cell S7=T × S15=T: performance shapes the design from the first line because the gradient runs while the kernel is still being drafted, and a learned process authors the edits. Second-order logic: the branch predictor and the language model are both pattern predictors, so code that is dull to one tends to be dull to the other. Boring code also stays maintained, because nobody is afraid of it.

## Sourdough Model

**Sketch:** A small code model is fine-tuned continually on a single machine. It feeds only on that machine's perf counters and accepted kernels, and it passes to the next owner with the hardware, like a starter culture.

**Specimen:**
```
# /etc/starter.toml   (travels with the laptop)
[starter]
born        = "2019-03-11 · MacBookPro15,1 · i7-8850H"
feedings    = 1412          # accepted kernels + their counter traces
last_meal   = "verify_k8_avx2.s  (−11 cyc, rewind path fused)"
temperament = "loves vpermilps, distrusts gathers"
owners      = ["original", "second owner (2024)"]
```

**Aimed at:** Star 1, premium form. Dark sides of S16 (the derivation kept as an executable asset) and S5 (it keeps adapting while in use). Second-order logic: heirloom framing makes people keep feeding it instead of resetting it. Overfitting to one box is the point, and "single-origin, 1,412 feedings" sounds like quality rather than a risk.

## Strike-Through Review

**Sketch:** The model may only delete. It proposes thirty single-line deletions from the verify kernel, the harness times and tests each one, and a human swipes keep or cut on every one.

**Specimen:**
```
− vzeroupper                 −1.0 cyc  tests ✓   → swipe right (cut)
− and eax, 0xff              −1.0 cyc  tests ✓   → cut  (vmovmskps already zeroes bits 8–31)
− cmp eax, 8 ; jae .Lall     −2.0 cyc  tests ✓   → cut  (~mask has bits 8–31 set, so tzcnt caps at 8)
− vmovdqu ymm2, [rsi]        crash     tests ✗   (auto-dropped, never shown)
session: 30 proposed · 19 shown · 11 cut · 3.6 s average per swipe
```

**Aimed at:** Star 1, lazy form. Thin cell S4=T × S9=T. Second-order logic: a deletion takes seconds to review, while an addition can take minutes. Subtraction feels safe, and a model limited to deleting has no room to slip in cleverness, so the human really does stay in every iteration.

## Explain-or-Delete

**Sketch:** Every line of a model-written kernel has to be claimed by a person who explains it in one sentence within 48 hours. Unclaimed lines are deleted and the kernel is re-benchmarked. Explaining, not writing, is how people earn rank.

**Specimen:**
```
verify_k8_avx2.s  claim window closed
L07 lea rdx,[rsi+rax*4+4]   @kestrel: "address of target[n+1], the bonus token's KV slot"  ✓ +1 rank
L09 vpermd ymm3,ymm7,ymm3   unclaimed → deleted · bench 10.9 → 10.9 cyc · tests ✓
L13 sfence                  @moss: "orders snapshot write before rewind publish"           ✓ +1 rank
```

**Aimed at:** Star 1, status-shifting form. Dark sides of S9 (human hands in the loop) and S16 (the explanations are kept with the code). Second-order logic: when explaining is the prestige act, people read generated code for the credit. Unexplained code turns into an orphan nobody wants to own, so it deletes itself.

## Slowness Hunter

**Sketch:** The RL agent plays the opposite game. It is rewarded for finding the draft/target token patterns, acceptance lengths, and cache states that make the verify loop slowest, and each win becomes a ticket against the kernel.

**Specimen:**
```
episode 3301  reward +8.0
  draft  = [17, 17, 17, 9001, 4, 4, 4, 4]
  target = [17, 17, 17,   17, 4, 4, 4, 4]
  n = 3 → rewind crosses a snapshot page boundary → 2.4 µs (p50 0.3 µs)
ticket VERIFY-212 opened · kernel team has 1 week · hunter keeps playing
```

**Aimed at:** Star 2 (RL instruction-level discovery), opposite form. Dark sides of S12 (an independent rival pushes on the code) and S3 (a stated tail budget replaces "simply faster"). Second-order logic: engineers rise to a named opponent with a scoreboard. Users feel the slowest steps, not the mean, and the hunter is aimed at exactly those steps.

## Glance Reward

**Sketch:** An RL agent proposes instruction-level edits. Timing is only a hard gate; the actual reward is how fast the human approves the diff. The agent learns to find speedups that a person can approve at a glance.

**Specimen:**
```
move 41  vmovmskps→vptest+jz early-out on full accept   Δ −1.5 cyc  approved in 1.8 s   r = +1.00
move 42  9-instr LUT replacing tzcnt                    Δ −2.1 cyc  hovered 31 s, ✗    r = −0.60
move 43  hoist vpbroadcastd(k) out of step loop         Δ −1.0 cyc  approved in 0.9 s   r = +1.00
policy note: learned "one idea per diff, ≤4 lines"
```

**Aimed at:** Star 2, sideways form. Thin cell S4=T × S9=T, also touching S9=T × S15=T (a learned process authors the proposals while the human stays inside the loop). Second-order logic: the scarce resource is human attention, not cycles. A speedup nobody will approve doesn't exist, and a speedup approved in one second ships the same day.

## Kernel Tamagotchi

**Sketch:** An RL agent lives in the terminal, plays the assembly game on the verify loop overnight, and has to be fed each morning. Feeding means the human approves or rejects its moves. If it goes hungry, it explores more wildly.

**Specimen:**
```
$ vrfy-kun
  (•ᴗ•)  I played 18,000 games while you slept!
  [1] fuse row-0 argmax into the compare        −4 cyc
  [2] skip rewind entirely when n == k          −9 cyc on 61% of steps
  [3] ??? (I don't understand it either)        −6 cyc
  feed> 1y 2y 3n
  (≧▽≦) yum.  exploration temp 0.7 → 0.5
  (unfed 3 days → temp 1.4, moves get weird)
```

**Aimed at:** Star 2, comic form. Thin cell S4=T × S9=T. Second-order logic: a small daily ritual beats a quarterly review. Mild guilt works as a scheduler, and a pet's hunger is a gentle, legible way to make neglect visible in the code.

## The One-Year Kernel

**Sketch:** One 40-instruction verify loop is commissioned for one exact chip, and the RL search runs on it for eleven months. The kernel ships with a hand-numbered certificate and the sealed game tree as its provenance book.

**Specimen:**
```
CERTIFICATE 3/12
Kernel     spec-verify k=8, int32 ids, AVX2
Silicon    Xeon E5-2680 v4 (Broadwell-EP, 2016), unit S/N ending 4471
Search     11 months · 4.1 × 10^12 programs · 23 instructions · 9.25 cyc
Provenance 2.3 TB game tree, sealed, hash on file
Signed     the search operator, 2026-11-30
```

**Aimed at:** Star 2, premium form. Dark sides of S16 (the trace is the asset) and S3 (the finish line is the search deadline). Second-order logic: a visibly absurd cost settles the argument. Nobody re-litigates a kernel that took a year, so the codebase stops churning around it, and the sealed tree answers any later "did you try X?".

## One Cycle and Done

**Sketch:** Each morning the RL agent searches only until it beats the incumbent by one cycle. It opens a two-line PR and goes to sleep, so the human merges one tiny win a day with a thumb.

**Specimen:**
```
$ git log --oneline verify/
a91c2e0  −1 cyc: hoist vpbroadcastd out of step loop        (day 37)
5f0d1b3  −1 cyc: tzcnt replaces bsf+cmov guard              (day 36)
e22a9c7  −1 cyc: align .Lrewind to 32B                      (day 35)
streak: 37 days · total −29 cyc · median review 6 s
```

**Aimed at:** Star 2, lazy form. Thin cell S4=T × S9=T, with a stated finish line (S3=T) of one cycle per day. Second-order logic: tiny diffs actually get read, streaks keep people coming back, and compounding does the rest. The agent's laziness is what keeps the human in the loop.

## Eval Bar

**Sketch:** The status flips: the human writes the assembly and the RL policy's value network becomes the commentator. Like an engine eval bar on a chess broadcast, it shows how many cycles ahead or behind each typed move puts the kernel, along with the engine's best line.

**Specimen:**
```
│+2.1│  you: vpcmpeqd ymm0, ymm1, ymm2
│    │  engine best line: 1. vmovmskps  2. not  3. tzcnt   (+2.1 cyc vs incumbent)
│-6.2│  you: cmp [rdi+rcx*4], edx ; jne .Lmiss
│ ?? │  "scalar branch on the mismatch: the one position in this loop that is truly random. Mispredicts every step."
```

**Aimed at:** Star 2, status-shifting form. Thin cell S4=T × S9=T: the engine generates many lines behind the bar, and the human makes every move. Second-order logic: chess players got stronger by playing next to engines. People keep their pride of authorship when the AI comments instead of authoring, so they stay in the seat.

## Certified Sloppiness

**Sketch:** The acceptance rule is loosened on purpose: a draft token is accepted if its target logit is within δ of the max. The loosened spec carries a machine-checked bound on output drift, and the AI-written kernel is proven against that toleranced spec rather than an exact one.

**Specimen:**
```
spec  relaxed_accept(i) := logit_t[i][d[i]] ≥ max_v logit_t[i][v] − δ
thm   drift_bound : ∀ step, TV(out_relaxed, out_exact) ≤ ε(δ, T)        -- checked
kernel scans row i for any logit > logit[d[i]] + δ, exits at the first hit (rejection is early)
result δ = 0.25 · mean accepted 3.1 → 4.6 · ε = 0.004 on the label
```

**Aimed at:** Star 3 (verified low-level code and certified compilation), opposite form. The empty cell S2=T × S10=T: behavior is renegotiated and also proven. Second-order logic: people accept approximation when a certified number is attached. A machinist calls it a tolerance, not sloppiness, and the label turns "wrong" into "toleranced".

## Lemma Bounty Board

**Sketch:** Proofs are used as fuel for speed, not as safety. The kernel generator posts how many cycles each unproven invariant is costing, and any party (human, local Lean lane, rival team) that proves one lets it turn a check into an `assume` and collect.

**Specimen:**
```
BOUNTY  prove 1 ≤ k ≤ 8 at every call site           unlocks: drop lane clamp        −2 cyc × 40k calls/s
BOUNTY  prove snapshot[n] written before rewind read  unlocks: drop sfence            −3 cyc
CLAIMED prove target ids < 2^24                       unlocks: pack ids, vpcmpeqd→16 lanes
        by local-lean-lane-2 · checked Lean 4 · merged · paid 6 cyc/step
```

**Aimed at:** Star 3, sideways form. Dark sides of S12 (independent parties push on the code) and S16 (lemmas kept as executable assets). Second-order logic: proofs get written when they pay, and a posted price turns a chore into a hunt. A cycle count is a currency both humans and models understand.

## Proof Golf

**Sketch:** Many candidate kernels are generated, and the winner is the one with the shortest machine-checked correctness proof, under a posted exchange rate between cycles and proof lines.

**Specimen:**
```
rate: 1 cycle = 40 proof lines
cand  cycles  proof_lines  score
A      9.0      212        9.0 + 5.30 = 14.30
B     10.0       14       10.0 + 0.35 = 10.35   ← ships
C      9.5       61        9.5 + 1.53 = 11.03
note: A's extra cycle came from a branchy tail split nobody can hold in their head
```

**Aimed at:** Star 3, comic form. Dark sides of S4 (generate many) and S10 (the substrate is distrusted and proven), with proof length as the fitness function. Second-order logic: a short proof means code a person can carry in their head. Once the trade is a posted price instead of a debate, people happily give up a cycle for legibility.

## Underwritten Assembly

**Sketch:** An insurer underwrites the verify kernel against the peril of committing a token the exact target wouldn't have committed. Premium discounts for each independent proof checker and harness make the actuary the strictest reviewer in the building.

**Specimen:**
```
POLICY  verify_k8_avx2.s  sha256 9e1f…
Peril     committed token ≠ target-greedy token
Limit     $50,000 per incident
Premium   $0.0003 per million verified tokens
Discounts −40% dual-checked proof (Rocq + Lean) · −15% checkasm differential harness
Exclusion microcode revisions after 2020-01 unless re-certified
```

**Aimed at:** Star 3, premium form. Dark sides of S12 (an outside skeptic with money on it) and S10. Second-order logic: a price converts trust into something buyers already understand. The insurer's self-interest demands proofs more reliably than any style guide, and "insured kernel" reads as luxury.

## Speculative Kernels

**Sketch:** The test-bed's own trick is applied to the code. The fast, unproven AI-written verify kernel acts as the "draft" and commits tentatively. A slow kernel built by a certified compiler then re-checks the last eight steps in one batch on a spare core, and on any disagreement everything rewinds to the longest agreeing prefix.

**Specimen:**
```
steps 0–7   fast_verify.s (AI-written, no proof)     tentative commits
step 8      cert_verify (CompCert build) replays 0–7 in one batch on core 3
              agree 0–7        → seal
              disagree at 5    → rewind KV + DeltaNet snapshot to 5, replay 5–7 with cert_verify,
                                 quarantine fast_verify.s, page the generator
```

**Aimed at:** Star 3, lazy form. The empty cell S5=T × S10=T: the optimizer's output runs live while the substrate is distrusted and re-checked. Second-order logic: nobody has to prove the fast code. The pattern is one people already trust inside speculative decoding, so the lazy path and the safe path become the same path.

## Unproven-Instruction License

**Sketch:** The verified path is the default for everyone. Writing unproven instructions requires a personal license with a public record of how many unproven instructions the holder is responsible for and how many incidents they have had.

**Specimen:**
```
pre-commit: verify_k8_avx2.s · 31 instr · 27 proof-covered · 4 unproven
  L18–L21 require license holder
  @kestrel  license U-3 · 112 unproven instructions on record · 0 incidents · co-sign ✓
  commit accepted · L18–L21 tagged owner=@kestrel
```

**Aimed at:** Star 3, status-shifting form. Dark sides of S16 (responsibility kept in the ledger), S12, and S9. Second-order logic: a scarce license makes going without proofs a rank you earn instead of a shortcut. A personal record means people only use the license where the cycles are worth putting their name on, so everyone else stays on the verified road.

## Prefix-Merge Review

**Sketch:** The model drafts a chain of eight dependent optimization commits. The human scrolls the chain once and clicks the last commit that still looks right; everything after it is discarded and redrafted from that point. Code review becomes speculative decoding with the human as the target model.

**Specimen:**
```
chain #19 (8 commits, each benched on top of the last)
 1 ✓ fuse compare + movemask            −2 cyc
 2 ✓ skip rewind on n==k                −9 cyc (61% of steps)
 3 ✓ snapshot only layers ≥ 12          −4 cyc
 4 ✗ reuse snapshot buffer across steps  ← click: accept 1–3 + nothing else
 5–8 discarded · redrafting from 3 · mean accepted prefix this week: 3.4 commits
```

**Aimed at:** Bonus: a cross of Star 1 and Star 2 shaped by the test-bed itself. Thin cell S4=T × S9=T. Second-order logic: reviewing one coherent chain takes less effort than reviewing eight separate PRs, and the stopping rule ("accept up to the first wrong one") is simple enough to apply without thinking. Accepted-prefix length is a running score of how well the human and the drafter agree.

## The Verifier Drafts Itself

**Sketch:** The Qwen3.5-0.8B MTP head is fine-tuned to draft x86 for its own verify loop, and the 0.8B main model verifies those assembly tokens. The kernel that speeds up speculative decoding is written by speculative decoding, on the laptop it will run on.

**Specimen:**
```
$ qwen35-0.8b --mtp-draft asm --task "verify loop, k=8, AVX2, this box"
[draft k=6]  vpcmpeqd ymm0,ymm1,ymm2 / vmovmskps eax,ymm0 / not eax / tzcnt eax,eax / lea ... / ret
[verify]     accepted 4 of 6 · bonus token: "shl"
[bench]      9.8 cyc · tests ✓ · installed · next generation drafts 3% faster
```

**Aimed at:** Bonus: Star 1, sideways again, pushed further. Dark sides of S5 (the optimizer ships inside the thing it optimizes) and S15. Second-order logic: there's no extra model to download or trust. The thing being improved is the thing doing the improving, which makes a good story to tell and an easy one to repeat on any old machine, and every improvement shows up as faster drafting of the next one.
