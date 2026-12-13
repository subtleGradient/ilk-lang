# D3 · following a moving open region through a periodic tetrahedral mesh

**Scoped manufactured pass.** A moving opening can lose all endpoint overlap
and still have a continuous path. A temporary connection to a winding channel
can preserve that path and still break enclosure. Neither case requires the
single gap per column of [D2](DETECT3-D2.md). The [D1a failures](DETECT3.md)
stand. No natural persistence or material identity follows.

## What was measured

The [freeze](DETECT3-D3-FREEZE.md) `ea905d2` supplied the seed. The
[scorer](shatter/detect3_d3_check.py) gave the [reader](shatter/detect3_d3.py)
only a mesh size, signed geometry samples, interpolation contract and detector
settings. Truth anchors, events and names stayed outside. This is input
blinding, not an independent author's holdout. The two observation edges are
censored: endpoint components are reported without inferring prior births or
later deaths.

**OURS, manufactured geometry.** In a periodic side-12 box, split each cube
into the six tetrahedra obtained by advancing axes in every order. The closed
material is `f ≤ 0`; `f` is linear on each tetrahedron with nodal samples
affine on each authenticated time segment. The sparse default −1 is specified
material, not missing data. This defines the interface exactly; no parcel
trajectory, fracture dynamics, pressure threshold or signed-distance property
is assumed. The 24³ mesh subdivides the same 12³ geometry: each new vertex
bisects an old simplex edge or copies an old vertex. This checks representation
invariance, not convergence to a smooth surface.

1. A tetrahedron has positive open volume iff some vertex is positive.
   Within it the open portion is convex. In barycentric coordinates, dropping
   the nonpositive vertices and renormalizing the rest is continuous there,
   agrees across faces and stays positive along the straight homotopy. Thus
   the positive subcomplex preserves components and winding. A zero sheet
   cannot connect openings. For the isolated tent each of 24 tetrahedra
   contributes `1/8` of its `1/6` volume. The reader integrates the linear
   cut using the third divided difference of the positive-part cube (the
   simplex integral of its third derivative, with repeated nodes by limits);
   a wholly zero cell is material. Only the isolated volume was scored.
2. A floods positive vertices along mesh edges, carrying lifted coordinates.
   B assembles tetrahedral patches, joins stars through positive corners and
   propagates integer box offsets. Conflicting images detect winding, including
   paths that would look closed in a section. The two partitions and lift
   traversals are independent. A traces descendants forward and B ancestors
   backward; they **share** the root scheduler, incidence rule and path
   reduction, so agreement cannot exclude a common lineage error.
3. Enumerate every nodal zero crossing exactly, including knots. Between roots
   the positive subcomplex is constant. A positive vertex at a root persists
   on either adjacent interval; every open path through the root can reach
   such a vertex in its simplex. Shared positive vertices therefore give
   the incidences. One can traverse connected edges within the intervening
   time intervals with no speed constraint. Neither equality nor an extra
   interior probe changes a strict sign decision.
4. Zero outgoing/incoming edges mark death/birth, multiple outgoing/incoming
   edges split/merge. A change of winding marks vent/seal. Only unbranched,
   always enclosed paths continue. No path means separate; any reachable
   branched or vented pair is ambiguous. A geometric encounter here means a
   merger followed by a split with all four endpoint pairs ambiguous, not
   evidence of impact. Event multiplicities and times are scored per history,
   not individual contact locations.

## Results · tosh, 2026-12-12

Implementation `c2d4493`, exit 0. [Raw receipts](shatter/detect3_d3.jsonl)
SHA-256 `74e905d27b9ec59c289aeb204273c2c919619b2a5dd98f524588e7f32a300717`.
Each row applies separately to **each** tracker. Counts are paired, not pooled.

| Vertices per axis | Probes | Endpoint enclosures | Timed events | Continue / separate / ambiguous | False links / missed links | Gaps censored |
|---|---:|---:|---:|---:|---:|---:|
| 12 | 1 | 260/260 | 128/128 | 42 / 58 / 88 | 0 / 0 | 107/107 |
| 12 | 2 | 260/260 | 128/128 | 42 / 58 / 88 | 0 / 0 | 107/107 |
| 24 | 1 | 260/260 | 128/128 | 42 / 58 / 88 | 0 / 0 | 107/107 |
| 24 | 2 | 260/260 | 128/128 | 42 / 58 / 88 | 0 / 0 | 107/107 |

No extra events or endpoint regions. All eight tent volumes were exactly
1/2. All eight moving tents continued. All 24 replacements (identical,
partial and beside an unaffected opening) separated. In eight bridge
exchanges both passages closed only at `t=1/2`; no integer slice alone
showed the split. All eight vent/reseal cases lost identity. The stacked
loop controls tested enclosure, not knot classification. Translations forced
seam crossing in half the blocks; the other shifts were random. Random
extrusions produced 0/8 false-hit histories (two-sided 95% Wilson 0–32.44%
under independent draws from that generator). This weak control guarantees
winding by construction. With the middle knot absent, each tracker missed
42/42 true links and asserted zero false links.

```sh
tools/ilk-remote --lane amt-detect --no-merge tosh -- nice -n 10 \
  python3 -B proto/amtflow/shatter/detect3_d3_check.py
```

**Next gate:** [the detector task](../../.tasks/task-shatter-detect.md)
still needs material-derived boundaries with certified motion or uncertainty,
independent checks of event ancestry, translation-stable strand clearance,
shattered-region and flow association and physical collision attribution.
Missing physical channels remain unknown.

**Draft for Binyamin, unsent.** We prescribed a moving surface on a periodic
mesh. An opening could move to entirely different sites without closing, or
briefly vent despite identical endpoints. We could distinguish these only
with the intervening motion supplied. Which quantity in the medium would
identify a survivor across such a change of boundary?
