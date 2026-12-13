# D4 · replay geometry and independent reduction

Before scoring, freeze these engineering tests for the [surface task](../../.tasks/task-shatter-detect.md).
No discovery, physical validation or new run selection.

1. Reuse every [D3](DETECT3-D3.md) construction oracle at both resolutions,
   one probe per sign interval, sharing only the sign scheduler and vertex
   partition. Independently reduce incidence with matrix products, not D3 path
   flags or event counters. Require exact endpoint pairs, counts and event
   times, no missing or extra events, and censorship on missing motion. This
   is regression against known constructions, not a new blind holdout.
2. Read both actual [RECORD3](RECORD3.md) controls through the lossless codec.
   For the prescribed octahedron require an explicit indistinguishable pair:
   same saved states, different number of closures on ticks 1–2. No certified
   link from samples alone. For selected MEET regenerate the release and every
   drift end 249–280; exact matches at all overlapping saved suffix steps.
   Never interpolate sparse outputs. Reject missing steps, unknown motion or
   changed topology within the open suffix.
3. **OURS, conditional discrete geometry convention:** connect consecutive
   binary64 drift endpoints by exact affine chords, with instantaneous
   stationary release. Require an oriented conforming tetrahedral completion
   matching the pinned exterior chain, exact positive signed-volume bounds
   throughout for every material cell and every empty filler, allowing only
   initial collapse of the fillers. Require one birth at release and one
   unbranched opening through the right censor. Report exact lower bounds
   or first unresolved step, cell and coefficient. Test a positive-endpoint
   interior singularity as a veto. No tolerance, fallback geometry or assertion
   about paths not specified by this convention.

Preserve failures; record replay identities and inputs by reference, not
duplicated frames. State what geometry and topology a general mesh reader
must reconstruct, and what need not be stored.
