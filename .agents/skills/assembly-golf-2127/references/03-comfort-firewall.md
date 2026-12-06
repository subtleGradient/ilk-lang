# Comfort firewall

The firewall is neutral in both directions:

- **Discomfort never adds strokes.** If an objection can't be restated as an
  axis anchor or an envelope check, it's comfort. Discard it, and list it in
  the firewall line.
- **Weirdness never removes strokes.** Strangeness earns nothing unless it
  carries 2127 value that some axis already scores.

Why the firewall exists: in every note that imagined 2127 work landing in
2026, most of the predicted backlash was identity and taste, and results
answer it. The objections results *don't* answer are real, and each one
already has an axis. The firewall keeps the two kinds apart. sol-6.2 found the
same split independently: interesting 2127 work "need not look futuristic in
the disassembler", and the forum's complaints are mostly about rituals.

## Routing table

| Objection | Kind | Routed to | Note |
|---|---|---|---|
| "Where's the source? It isn't in a mainstream language." | comfort, plus a rational residue | R1 for what's authored; R3 for regenerability | The language doesn't matter. Whether intent exists and whether the thing can be regenerated does. |
| "Identifiers are hashes." | comfort | — (R2 if no lens exists at all) | Names are a lens. |
| "There's no `tests/` directory." | comfort | — (J2 if evidence is missing for a claim) | Score evidence, not folders. |
| "There are no comments." | comfort | — (R2 if there are no lenses or explanations) | Comments rot; checked lenses don't. |
| "One commit, no history." | comfort, plus a trust residue | R3 | A law changelog plus pins scores 2. A bare dump scores 5. |
| "It's in Bend or Lean. Those are academic toys." | comfort | — | If the proofs check with period tools, the language is fine (J3). |
| "Zero dependencies is NIH." | comfort (envy) | — | Zero dependencies is par on B1. |
| "The README is six lines. Arrogant." | comfort | — | If every line is true, it's fine. A false line is J2. |
| "Obviously AI slop." | category error | J2 or J3 if evidence is missing | Slop means *unverified* output, which is an evidence question. Who wrote it isn't. |
| "Bit-identical across x86 and ARM is impossible with floats." | misconception | M3 | Floats are deterministic. Fix the reduction order. |
| "Apple will break the undocumented path." | misconception on frozen silicon | M1 (characterized?) | There are no updates for 2020 silicon. |
| "Only five architectures. A toy." | comfort | — | Narrow declared scope is par on M1. |
| "No Windows. Dead on arrival." | scope preference | — (J2 if an untested Windows build is *claimed*) | Skipping a platform is never drift. Claiming one without evidence is. |
| "I won't run a binary from a stranger." | rational, already answered | B1, J3 | A sandbox profile, strace, and a VM answer it. |
| "Cherry-picked numbers." | rational | J3 | The skeptic runs it. |
| "You proved a model, not the binary." | rational | J2 (trusted base), J3 | Publish `TRUSTED.md` first. Seam tests on real hardware cover the gap. |
| "It can't be regenerated, so it isn't open source." | rational | R3 (and R1) | In `2026-landing` this is the honest wound. Score it; don't hide it. |
| "Who maintains it?" | rational | R1, R3 | It's maintained by whoever holds the assertion ledger and the generator pin. |
| "It's faster because it's worse." | rational | M3, J3 | Match bit-identical greedy tokens against a pinned reference, or label the profile. |
| "This would make HN or X furious." | out of scope | — | Release and drama decisions belong to the user. Never scored. |
| "It's too weird for people to adopt." | comfort | — (B2 only if adapters are needed at the edge) | Adoption friction at the edges is B2. Weirdness in the middle isn't. |
| "I just don't like it." | identity | — | It lasts forever and is never scored. |

## Comfort creep

Comfort creep is a mutation proposed to make an alternative easier for 2026
readers to accept, without adding any 2127 value. Score what the mutation
actually changes:

- **It adds familiarity and removes nothing** (a long README, hand-added
  comments, readable aliases next to the lens). The score doesn't change.
  It's neutral.
- **It swaps 2127 structure for familiarity:**
  - deleting lenses to "simplify" is R2 drift
  - replacing laws with example tests to "look normal" is J2 drift
  - hand-maintaining the generated output so people can "read the real code"
    is R1 drift
- **It trims the middle to pre-empt a reaction.** Score the structural loss
  (as above). The motive itself is out of scope.

## Weirdness credit (also blocked)

These never earn strokes back on their own:

- hash names
- terse or missing prose
- obscure formats with no 2127 job
- futuristic-looking syntax
- a "from the future" origin story (that's J3 drift: an unfalsifiable claim)
- novelty for its own sake

Weirdness counts only when it is the visible face of something an axis
already scores, such as per-SKU binaries (M1) or proofs that check with
period tools (J2, J3).
