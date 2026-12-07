# Ground configuration and term (NIST ASD)

`electron_configuration` and `ground_term` name the ground level of an atom or ion as NIST ASD gives it. The name is the configuration and LS term of the **largest eigenvector component** of the calculated level. It is a label, not a direct observable, so the cards mark it `conventional` with the flag `asd_largest_eigenvector_component`.

ASD's own notation is kept:

- `5D<4>` means ⁵D₄: `<…>` holds J.
- `*` marks odd parity.
- Shell shorthands such as `[Ar]` in configurations stand for closed shells. They are not semi-empirical markers.

Source: NIST Atomic Spectra Database (ver. 5.12), doi:10.18434/T4W30F. See [data/atomic/README.md](../data/atomic/README.md).
