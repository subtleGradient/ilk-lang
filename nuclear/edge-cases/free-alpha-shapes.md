# Edge case: Free α centres lower ²⁰Ne below the M05 shape list

**What holds up.** At `03af72a` the new kernel stays bounded in the exposed replays. For ¹⁶O, freeing all α centres gains just 0.157 MeV relative to the best regular tetrahedron, a difference stable to Euler-grid refinement and rigid rotation.

**The edge case.** For ²⁰Ne all eight free-centre starts give E_LOCV4 ≈ −165.762 MeV at fixed 1.43 fm packet width; the best has r_ch = 2.87657 fm. This is 3.948 MeV below −161.815 MeV, the best scale-mesh stretched-pin E_LOCV4, and farther from M05's measured reference −160.65 MeV. The −161.72 MeV in the upstream printout is E_C3 at the printed shape, a different energy column. See `Nuclear Geometry/trefoil_05_supernucleon_periodic_ladder.py:714–779,929–1063,1134–1185`. This is an exposed-core replay; eight converged starts do not establish a global minimum.

**Reproduce.** `ilk-python nuclear/theory/machines/alpha_shape_gen.py search /tmp/neon-shapes.jsonl --counts 5 --fast-receipt nuclear/theory/results/alpha-shape-gen-fast-cake.json` (requires the build matching that receipt; see the [shape replay](../theory/results/alpha-shape-gen-replay.md)).

**The question.** Is unrestricted α-centre minimization of E_LOCV4 the intended rule beyond the tabulated shapes, given the lower, more overbound ²⁰Ne configuration?

**What we do meanwhile.** Keep the free-centre search labelled as our exposed-core replay; reserve new targets for a separately frozen test.
