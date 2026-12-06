# Ranker handoff

The coronagraph orders by darkness. A ranker orders by worth on its own
criteria. Run the ranker only after the finder chart exists, in an independent
lane. Never let the ranking criteria reach observers in the same round. If
they do, the sky brightens around the ranker's taste.

## General recipe

1. **Frame.** Put every candidate under one intent, the one the user named
   ("an assembly syntax for <targets>", "a board-game mechanic for a 30-minute
   two-player game"…).
2. **Control.** Add the brightest star (found by the most surveyors) as a
   control alternative. A candidate that ranks below the control is still
   interesting if it's dark. A candidate that ranks above the control and is
   also dark is the headline.
3. **Unknowns stand.** A glimpse is a sketch plus a specimen, so many scores
   will be unknown. Leave them as `?`, and name the smallest prototype that
   would settle each one.
4. **Native scoring.** Use the ranker's own output contract. Don't convert
   darkness into its scores, or its scores into darkness.
5. **Two orders.** Report the darkness order and the ranker's order side by
   side. Read the disagreements by quadrant:

   |  | Ranker high | Ranker low |
   |---|---|---|
   | **Dark** | the headline: new and good | new but not (yet) good; keep the residue |
   | **Lit** | good but known; the control lives here | known and weak |

## assembly-golf-2127 recipe

- **Frame:** "an assembly syntax for {ISA/targets}", with `2026-landing`
  unless the user says otherwise, a late-2026 cutoff, and the targets from the
  user or the project. Syntaxes are a representation question, so expect:
  - most of the signal on R2 (Faithful Lenses), R1, J2, M1, and B2
  - many `?` on runtime axes such as M2 and B1, unless the specimen implies a
    toolchain
- **Envelope:** a syntax is out of bounds only if it *needs* something
  nonexistent to be used: an input device or format that doesn't exist by the
  cutoff, or a 2127 model to parse it. Odd media (sound, textile) are in
  bounds if a 2026 machine can read them, and B2 scores the adapters.
- **Firewall:** "nobody would want to read this" is comfort, not a stroke.
  Wackiness neither adds nor removes strokes.
- **Control:** the brightest syntax star, usually GAS AT&T or NASM Intel.
- **Pairing:**
  - six or fewer candidates: round-robin with the control, through
    `assembly-golf-2127/scripts/orient.py`, putting everything in one JSON
  - more than six: score every candidate against the control first, then
    round-robin the top five
- **Report:** the finder chart's darkness order next to the orient.py
  ranking, plus the quadrant table above.

## Other rankers

| Ranker | Use for | Note |
|---|---|---|
| `golfing` (Thing Golf / Decision Golf) | technical changes or strategic moves | score each candidate as a Thing or a Decision |
| `story-golf`, `marketing-golf`, `sales-golf`, `work-golf`, `energy-golf` | business ideas | follow each skill's own frame |
| `sysop-alignment-golf` | ideas involving power, dependency, or consent | a useful second ranker beside any first one |
| `spirit-vector` | values orientation of the final set | run after the primary ranker, as in consult-advisers |

## Steered rounds (only when the user asks)

Sometimes the user asks for ideas that could beat the ranker's best. Then:

1. Rank first, in its own lane.
2. Run a **steered** round. Its observers see the top-ranked candidates, the
   axes they won on, and the ranker's remaining gaps. Every glimpse is still
   masked against the whole sky.
3. Put the steered glimpses through spectroscopy and the same ranker again,
   with the previous winner as the control.
4. Label everything from that round "steered" on the finder chart. Its
   darkness is shaped by the ranker's taste, by design.
