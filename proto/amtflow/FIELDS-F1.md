# Occupied-field controls · F1

**Planted instrument only.** [Freeze](FIELDS-F1-FREEZE.md)
`06cbbc588bd5aa6626562153b92d486bb8e46f4c` includes the
[reader](shatter/fields_f1.py) and [challenge](shatter/fields_f1_check.py).
The commit determines the random draws, not the hypotheses. This is
self-authored input blinding, not an external holdout.

## What a decision means

* **A: concentration.** On a fully occupied side-16 torus the independent
  scalar is nonnegative excess over a known zero background. Integrate cell
  averages to get masses. Participation volume `(∫e)²/∫e²` equals volume for
  a uniform patch. Its equal-volume sphere radius is a descriptive scale,
  not an inferred boundary. Detection uses the separately measured volume
  and six-neighbour connectivity of exact positive support. An arbitrarily
  small positive tail can invalidate this criterion. In particular `spread`
  is extended from tick 1 even while the central peak is conspicuous.
* **Energy flow.** With no source, net outward transfer since tick zero is
  initial minus current enclosed energy. The ball stays fixed even when
  the pattern moves. This measures passage as well as dispersal. For the
  estimated centre, count only cells fully inside versus all cells possibly
  touching the ball (half-diagonal bounds). Subtract opposite bounds to
  bracket net transfer. These bounds do not include centre error. The
  nominal ball uses cell centres. Local currents, radiation and self-binding
  cannot be recovered. Unit normalization is by construction.
* **B: pattern continuity.** Between complete knots each positive cell
  persists up to an endpoint or appears immediately after one, since the
  interval is affine and nonnegative. Thus the open-interval support is
  exactly the union. A connected compact union and connected compact ends
  witness unbranched pattern continuity, with no speed or material identity
  implication. A wide middle observation breaks this criterion; two
  disconnected lobes censor it. The reader targets one isolated pattern,
  not multiple-object association. Centre lifts require compact support
  of diameter below half the period; winding sums shortest successive hops.
  Overlap and centre proposals share the same certification step.
* **Material.** The extra velocity is uniform and constant. Translate the
  initial support by its integrated material displacement and count the
  fraction still in final support. This measures overlap of equal-volume
  parcels, not identity of the energy they carry.
* **Order.** A static nonzero complex order wave has integer winding along
  each fundamental cycle. Sum principal phase steps around one line per
  axis, assuming increments strictly below π in magnitude and no defects.
  This is distinct from transport around the box. Neither spin nor any
  physical conserved charge is measured. No relation between order,
  material and energy was imposed.

For slow translation, replacement and split, removing tick 3 makes all
observed fields identical. No snapshot classifier can decide the true
intervening event on all three. As in [D2](DETECT3-D2.md), even full
observations would not suffice if the interpolation law were unknown.
F1 assumes trusted timestamps and the frozen law; do not apply its
certificates to ordinary sampled trajectories.

## Replay

From the freeze checkout, regenerate all observations in memory:

```sh
tools/ilk-remote --lane amt-fields --no-merge --fetch proto/amtflow/shatter/fields_f1.jsonl cake -- \
  nice -n 15 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/fields_f1_check.py 06cbbc588bd5aa6626562153b92d486bb8e46f4c
```

## Failure · 2026-12-12

Cake, NumPy 2.5.4, exit 1. Plain `python3` first failed at import
(no NumPy); `ilk-python` produced [all receipts](shatter/fields_f1.jsonl),
SHA-256 `764df0c2bf13f254063fee809b9ac925d7a64113b5854349e17fa2a982edb31d`.
On 16³, split blocks 0, 2, 8 and 13 had connected positive samples at
tick 3. On 32³, block 4 did. The constructed ellipsoids have radii
≤2.85 at separation 6: a positive gap need not contain a sample.
All five fooled overlap; blocks 0 and 4 fooled centre tracking too.
The headline link counts in the raw summary **include those errors**.
Each found the 64 true links and 16 interruptions per grid. Each raw
proposal falsely linked all 32 ambiguous or interrupted tracks per sparse
schedule per grid; certification refused all 160 sparse decisions.
No other check failed. F1's interpolation proof concerns sampled support;
it cannot recover unsampled spatial gaps. Next: veto competing maxima
even when tails touch and challenge on new blocks.
