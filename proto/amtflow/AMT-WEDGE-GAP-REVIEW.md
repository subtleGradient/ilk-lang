# Independent audit of the wedge gap (AT121)

## Freeze

Target: [AT121](AMT-WEDGE-GAP.md), working blob `8e13d1df20f1c05b1bbcb4634a1ae5c6d83944ad`.
Before calculation, require:

1. Reconstruct the finite-flow determinant independently. Check its
   nonvanishing witness, parameter domain and degenerate cases.
2. Trace every weak derivative, pullback, product and limiting step at
   `W^{1,1}` regularity. Distinguish pointwise, almost-everywhere and
   integrated statements, including exceptional sets along trajectories.
3. Check the zero-set argument and chart coverage without dividing at a
   zero or assuming a global chart from local data.
4. Recompute normalization and test whether scaling or a boundary case
   escapes the claimed conclusion.

Pass each implication only on exact justification; reject on counterexample,
mark missing steps unresolved. Mathematical audit only, no physical admission.
