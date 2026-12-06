# Exposed catalogue authorization (not a holdout)

NIST ASD v5.12 (2024), DOI `10.18434/T4W30F`. Retrieved 2026-12-06,
without scoring. An initial urllib request returned HTTP 403; curl obtained the
exact authorized bytes from this URL:

```text
https://physics.nist.gov/cgi-bin/ASD/lines1.pl?spectra=H%20I&output_type=0&low_w=400&upp_w=680&unit=1&format=3&line_out=0&en_unit=0&output=0&page_size=100&show_obs_wl=1&show_calc_wl=1&show_av=3&unc_out=1&bibrefs=1&conf_out=on&term_out=on&J_out=on&allowed_out=1&forbid_out=1
```

`../asd.tsv`: 4,897 bytes, SHA-256
`691fa418326f371cca66f577f89440de905ced6767436c39471f636d41402a0d`.
It preserves the headers and unused rows/columns. `fixtures.py` verifies the
bytes, then selects the **observed vacuum nm** and listed uncertainties for
lower configuration `2`, bare upper `3`–`6`, blank terms/J on both sides, and
the registered line references. Never fill from Ritz. No substitute if bytes,
selection or attribution are missing (`no-reference`).

| Upper | Observed nm | Listed uncertainty (nm) | Attribution and reduction |
|---|---:|---:|---|
| 3 | 656.460 | 0.003 | Mitchell 1947, L7400c29; Kramida 2010 systematic-shift correction |
| 4 | 486.271 | 0.005 | Dyson 1906, L7439c30; Kramida 2010 revised wavelength scale |
| 5 | 434.1692 | 0.0006 | Wood 1922, L7436c29; Kramida 2010 systematic-shift correction |
| 6 | 410.2892 | 0.0006 | same Wood group and correction |

`notes.html` is the [HTML query linked in FINAL](https://physics.nist.gov/cgi-bin/ASD/lines1.pl?spectra=H+I&low_w=409&upp_w=657&unit=1&format=0&show_obs_wl=1&unc_out=1&show_av=3&bibrefs=1&allowed_out=1&conf_out=on&term_out=on).
Its line notes say these principal-number positions are completely unresolved
and pertinent to observations of the solar corona. `L7400c29.html`,
`L7439c30.html`, and `L7436c29.html` archive its matching reference popups,
including the original article and reduction comments. Count Wood once; all
four share the ASD evaluation. The [ASD lines help](https://physics.nist.gov/PhysRefData/ASD/Html/lineshelp.html)
states: “All uncertainties given in ASD are meant to be on the level of one
standard deviation.” This supplies no independent calibration, covariance
certificate, or Gaussian coverage. Distances/ranks only, against the published
corrected coordinates (`b=0`, no added synthetic instrument bound).

All four numbers, assignments and groups were public before implementation;
the scorer has no reference table. The underlying CODATA-2022 adjusted
constants in the gross model are also exposed: target independence unknown.
No uncontaminated acquisition/reduction group, blind prediction, measured
accuracy or generic nuclear-task closure is available.
