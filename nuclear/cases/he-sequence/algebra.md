# What could transfer from helium?

At pinned upstream `d2bda8d`, the [condensed sheet](../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex)
gives the two-electron binding magnitude in Hartree as
`(Z − 5/16)² + 9/160`, and the one-electron residual ion as `Z²/2`.
The numerical ionization example is helium. Subtracting those two binding
magnitudes gives the following candidate fixed-nucleus extension, without
looking up the Li or Be thresholds:

| Method | Ionization energy / Hartree |
|---|---|
| Conventional one-parameter screened orbital | `Z²/2 − 5Z/8 + 25/256` |
| Sheet extension | `Z²/2 − 5Z/8 + 197/1280` |

Both have **identical charge dependence**. Their difference is `9/160`
Hartree at *every* Z. The Li-to-Be spacing in this approximation therefore
cannot discriminate between the two. Compare absolute thresholds and include
a conventional approximation with its own second-order constant; otherwise
the test only asks whether a fixed offset is better than no offset. If a
reduced-mass factor is applied it must be declared separately for each ion.
These algebraic facts are not measurement comparisons.
