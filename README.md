# Continuum lane

The question: where does static charge come from, if all we have is
[Binyamin’s continuum mechanics](repos/asymmetric-tensor/README.md)? We answer
it only by evolving asymmetric tensor samples and reading physics out of them
([Tom’s rules](AGENTS.md)).

This branch was cut down on 2026-12-13 from about 8,100 files to the ones that
move that question forward. The rest is still in Git history, and the
[tombstones](TOMBSTONES.md) say where each piece is and why you might want it.

## Where it stands

- **Single sample (a page, no evolution).** [Tensor Grid](proto/amtflow/TENSOR-GRID.md) lets you set one comoving tensor sample and see which of Binyamin’s algebraic rules it meets.
- **Linear waves (checked numerically).** Transverse skew waves in his defect-free weak-load limit evolve on the CPU and on the GPU with zero difference from our NumPy control ([GPU note](proto/amtflow/shatter/amt_gpu.md), recorded on tosh; the CPU check was rerun on 2026-12-13). This is a numerical check of our update, not a physical result.
- **Two waves meeting (open).** When two free pulses overlap, the slip load at one site exceeds the budget at step 4 ([free overlap test](proto/amtflow/report/cm-front3/FREE-OVERLAP.md)). Read against his documents, this is cavitation onset, not a missing law: his lock ([Preprint §3.3](repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L211-L217)) ties the diagonal entries to the slip and vorticity load, and superposition holds only in the weak-shear limit ([§9.5](repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1267)). Our update froze the diagonals, which the lock does not allow.

## Next step

Write the coupled update: recompute the diagonal entries from the skew load at every step, as the lock says, then rerun the free overlap test and put two pulses on a page you can play with. Rotational load needs `rΩ`, which comes from the Clebsch picture and can’t be read from tensor samples alone. Keep that term unresolved rather than guessing it.

## Layout

```text
repos/asymmetric-tensor/        Binyamin's sources (TeX + Lean), a git subtree; the authority
proto/amtflow/TENSOR-GRID.md    the Tensor Grid page and how to read it
proto/amtflow/public/           the page itself (tensor-grid.html); tensor-grid-check.cjs tests it with Playwright
proto/amtflow/shatter/          the tensor-sample record, linear skew update (NumPy, C, CUDA) and their checks
proto/amtflow/report/cm-front3/FREE-OVERLAP.md   the two-pulse test that sets the next step
ilk/, flake.nix                 the ILK tool (the repo's master branch is its home)
tools/                          remote runs (ilk-remote), gold-slot, markdown-links, subtree-pull
TOMBSTONES.md                   everything archived, where it is, why you'd read it
```

## Run the checks

See [Validation](AGENTS.md#validation). Run anything heavy on `tosh` or `cake`,
never on `gold` ([host SOP](tools/README.md)).
