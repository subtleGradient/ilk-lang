# CODATA 2022: theory of hydrogen and deuterium energy levels (transcription)

Transcribed 2026-12-06 from the arXiv LaTeX source. This is a transcription, not a paraphrase: formulas and
numbers are copied from the sources listed below, with LaTeX macros expanded. Anything that is the
transcriber's own remark, arithmetic or reading aid is marked **[note]**, and doubtful readings are marked
**CHECK:**.

## 0. Provenance

| Tag | Source | Retrieved from | Version | sha256 of the downloaded file |
|---|---|---|---|---|
| **C22** | P. J. Mohr, D. B. Newell, B. N. Taylor, E. Tiesinga, "CODATA Recommended Values of the Fundamental Physical Constants: 2022", arXiv:2409.03787; Rev. Mod. Phys. 97, 025002 (2025) | `https://arxiv.org/e-print/2409.03787` (gzipped tar: `submission.tex`, `submission.bbl`, `submission.toc`, `Figs/`) | **v1** (the only version; file name `arXiv-2409.03787v1.tar.gz`; PDF stamp "arXiv:2409.03787v1 [hep-ph] 30 Aug 2024") | `3d4127c4539cc813ded46ffa9df1504d9bb728f0740b0c3ca99f556e0356ea1e` |
| C22-pdf | same paper, PDF, used only to confirm equation and table numbers | `https://arxiv.org/pdf/2409.03787` | v1 | `e28b75e78eb78978772f8bd7fb61735e62c9f7532e25d77afaf8183321c8d1a5` |
| **YPP** | V. A. Yerokhin, K. Pachucki, V. Patkóš, "Theory of the Lamb shift in hydrogen and light hydrogen-like ions", arXiv:1809.00462; Ann. Phys. (Berlin) 531, 1800324 (2019) | `https://arxiv.org/e-print/1809.00462` (gzipped single file `Hreview7c.tex`) | **v3** | `7622b99acca1623e90d1c81f4298dbb550cc5c19c82bb4184fb88d53c882e30f` |
| **C18** | E. Tiesinga, P. J. Mohr, D. B. Newell, B. N. Taylor, "CODATA recommended values of the fundamental physical constants: 2018", Rev. Mod. Phys. 93, 025010 (2021) | `https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=931443` (publisher PDF, 63 pages; read through `pdftotext`, so used only for comparison, never as the source of a formula below) | published | `2c5b2821b314efa4f496cda275a675bb60fc74794c3b64fd98ea3a390b314347` |
| C10 | Mohr, Taylor, Newell, CODATA 2010, arXiv:1203.5425v1 | `https://arxiv.org/e-print/1203.5425` | v1 | `0196d65d85829e03f63b268c2825a432bdea1cec31abe9f7dbb2116ccf101a2c` |
| NIST-web | NIST "CODATA Values of the Fundamental Constants" correlation-coefficient pages, "Source: 2022 CODATA" | `https://physics.nist.gov/cgi-bin/cuu/CCValue?B\|ShowSecond=Browse&First=A` with A, B from `ryd`, `rp`, `rd`, `alph`, `mpsme`, `ral` | as served on 2026-12-06 | not recorded (dynamic HTML; values in §10.6) |

Retrieval date for everything: **2026-12-06**.

Equation and table numbers quoted as "C22 Eq. (N)" / "C22 Table N" are those of **arXiv v1**. They were obtained
by counting numbered equations in `submission.tex` and confirmed against the v1 PDF for Eqs. (26)–(69) and
Tables V–XVII. **CHECK:** the published RMP version may number differently; it was not available.
Many coefficient definitions in C22 are in unnumbered displays; they are cited as "unnumbered, after Eq. (N)".
YPP equation numbers were obtained the same way and agree with the two cross-references C22 makes into YPP
(YPP Eqs. (24), (25) and (64)).

### What the requested list asked for and C22 does not contain

1. **No table of numerical contributions to any level or transition** (no 1S Lamb-shift budget, no 1S–2S
   budget). Checked: C22, C18, C10 — none has one. Substitute: YPP Table "Individual contributions to the
   Lamb shift" (§11 below), which uses a *different* split of the recoil terms; see the mapping there.
   The arXiv number given for CODATA 2014, 1507.07956, is only the short summary (no theory section).
   Not retrieved: Jentschura, Kotochigova, Le Bigot, Mohr, Taylor, PRL 95, 163003 (2005) and the NIST
   "Energy levels of hydrogen and deuterium" database.
2. **No stated total theoretical uncertainty for the 1S–2S transition.** C22 gives per-level additive
   corrections δ_X(nℓ_j) with uncertainties and their correlation coefficients (Tables XII, XIII; §9). A
   transition uncertainty has to be formed from those.
3. **No correlation coefficients among the adjusted constants R∞, r_p, r_d in the paper.** C22 Sec. XV.B
   points to the NIST web site ("enables users to obtain the correlation coefficient of any two constants").
   Values retrieved from there are in §10.6.
4. **No weak-interaction term and no hyperfine structure.** C22 Sec. III.A: "Theoretical contributions
   from hyperfine structure due to nuclear moments are not included here." Levels are hyperfine centroids.
5. **No definition of `E_R^{(1)}`**, which C22 uses once (uncertainty of the recoil term for ℓ>0 states). C18
   has plain `E_R` at that place; see §2.
6. C22 does **not** refer back to C18 for any formula in this section; Sec. III.A is self-contained. C18 was
   read only to report differences (§12).

### Conventions used below

- `Zα`, `κ`, `ℓ`, `j`, `n` as in the paper. `δ_ab` is the Kronecker delta. `ln` is the natural logarithm.
- `ψ` is the psi (digamma) function, `γ` Euler's constant, `ζ` the Riemann zeta function (C22 does not
  define these symbols in the 2022 text; C18 does, in the same formulas).
- `ƛ_C = ħ/(m_e c)` is the reduced Compton wavelength of the electron.
- `m_N` nucleus mass, `M = m_e + m_N`, `m_r = m_e m_N/(m_e + m_N)`.
- `ℒ` (C22: script L) `= ln[(m_e/m_r)(Zα)^-2]`.
- `1.234(56)` means value 1.234 with standard uncertainty 0.056 in the last digits, as in the paper.

---

## General form (C22 Sec. III)

source: arXiv:2409.03787v1, Eqs. (26), (27), Sec. III

```
E = −(E_h / (2n²)) (1 + 𝓕) = −(R∞ h c / n²) (1 + 𝓕)                         (26)
ΔE_{ii′} = E_{i′} − E_i                                                     (27)
```

"where E_h = α² m_e c² = 2 R∞ h c is the Hartree energy … The dimensionless function 𝓕 is small compared to
one and is determined by QED, recoil corrections, etc." Also written `ΔE_{ii′} = ΔE(i−i′)`.

States are labelled nℓ_j; "κ = (−1)^{j−ℓ+1/2} (j + 1/2) is the Dirac angular-momentum-parity quantum number,
j = |κ| − 1/2, ℓ = |κ + 1/2| − 1/2, and ℓ_j = S1/2, P1/2, P3/2, D3/2, and D5/2 states correspond to
κ = −1, 1, −2, 2, −3, respectively".

Uncertainty types (C22 Sec. III.A, intro): "An important correlated uncertainty is where a contribution to the
energy has the form C/n³ with a coefficient C that is the same for states with the same ℓ and j. The
uncertainty in C leads to correlations among energies of states with the same ℓ and j. Such uncertainties are
denoted as uncertainty type u_0 in the text. Uncorrelated uncertainties, i.e., those that depend on n, are
denoted as type u_n. Other correlations are those between corrections for the same state in different
isotopes, where the difference in the correction is only due to the difference in the masses of the isotopes."

---

## 1. Dirac eigenvalue and mass corrections (C22 Sec. III.A.1)

source: arXiv:2409.03787v1, Eqs. (28)–(31), Sec. III.A.1

```
E_D = f(n,κ) m_e c²                                                         (28)

f(n,κ) = [ 1 + (Zα)² / (n − δ)² ]^(−1/2)                                    (29)

δ = |κ| − sqrt(κ² − (Zα)²)                                                  (text after Eq. 29)
```

"States with the same n and j have degenerate eigenvalues". E_D includes the electron rest mass.

For a nucleus of finite mass m_N:

```
E_M(H) = M c² + [f(n,κ) − 1] m_r c² − [f(n,κ) − 1]² m_r² c² / (2M)
         + [(1 − δ_ℓ0) / (κ(2ℓ+1))] (Zα)⁴ m_r³ c² / (2 n³ m_N²) + ···       (30)   hydrogen

E_M(D) = M c² + [f(n,κ) − 1] m_r c² − [f(n,κ) − 1]² m_r² c² / (2M)
         + [1 / (κ(2ℓ+1))] (Zα)⁴ m_r³ c² / (2 n³ m_N²) + ···                (31)   deuterium
```

"where δ_ℓℓ′ is the Kronecker delta, M = m_e + m_N, and m_r = m_e m_N/(m_e + m_N) is the reduced mass. In these
equations the energy of nS1/2 states differs from that of nP1/2 states."

**[note]** The last term of (30)/(31) is the Barker–Glover term. The only difference between H and D is the
factor `(1 − δ_ℓ0)` (spin-1/2 nucleus) versus `1` (deuteron): for deuterium the term is also present for S
states, where κ = −1, ℓ = 0 gives `1/(κ(2ℓ+1)) = −1`. E_M replaces E_D (it contains `M c²` and the full
`[f−1] m_r c²`); do not add (28) and (30).

C22 remark on classification: "Equations (30) and (31) follow a slightly different classification of terms
than that used by Yerokhin and Shabaev (2015a) and Yerokhin, Pachucki, and Patkóš (2019). The difference
between the sum of either Eqs. (30) and (31) and the relativistic recoil corrections given in the following
section and the corresponding sum of terms given by [those authors] is negligible at the current level of
accuracy."

---

## 2. Relativistic recoil (C22 Sec. III.A.2)

source: arXiv:2409.03787v1, Eqs. (32)–(34), Tables V and VI, Sec. III.A.2

"The leading relativistic-recoil correction, to lowest order in Zα and all orders in m_e/m_N, is" (Salpeter
term):

```
E_S = [m_r³ / (m_e² m_N)] [(Zα)⁵ / (π n³)] m_e c²
      × { (1/3) δ_ℓ0 ln(Zα)^-2 − (8/3) ln k_0(n,ℓ) − (1/9) δ_ℓ0 − (7/3) a_n
          − [2 / (m_N² − m_e²)] δ_ℓ0 [ m_N² ln(m_e/m_r) − m_e² ln(m_N/m_r) ] }     (32)

a_n = ( −2 ln(2/n) − 2 + 1/n − 2 Σ_{i=1}^{n} 1/i ) δ_ℓ0
      + (1 − δ_ℓ0) / (ℓ(ℓ+1)(2ℓ+1))                                               (33)
```

"Equation (32) has been derived only for a spin 1/2 nucleus. We assume the uncertainty in using it for
deuterium is negligible."

"Contributions to first order in the mass ratio but of higher order in Zα are"

```
E_R = [(Zα)⁶ / n³] (m_e / m_N) m_e c²
      × { (4 ln 2 − 7/2) δ_ℓ0
          + [3 − ℓ(ℓ+1)/n²] · 2(1 − δ_ℓ0) / ((2ℓ−1)(2ℓ+1)(2ℓ+3))
          + Zα G_REC(Zα) }                                                        (34)
```

**[note]** The first two terms in the braces are what C18 and YPP call D60 (C18: "D60 = 4 ln 2 − 7/2 for ℓ = 0
and D60 = 2[3 − ℓ(ℓ+1)/n²]/[(2ℓ−1)(2ℓ+1)(2ℓ+3)] otherwise"); C22 does not use the symbol D60.

Text after Eq. (34): "Only the leading term G_REC(Zα) = −11/(60π) δ_ℓ0 ln²(Zα)^-2 + … is known analytically.
We use the numerically computed G_REC(Zα) of Yerokhin and Shabaev (2015b, 2016) for nS states with n = 1, …, 5
and for the 2P1/2 and 2P3/2 states. For Z = 1, these values and uncertainties are reproduced in Table VI. For
nS states with n = 6, 8, we extrapolate G_REC(α) using g_0 + g_1/n, where coefficients g_0 and g_1 are found
from fitting to the n = 4 and 5 values of G_REC(α). The values are 14.8(1) and 14.7(2) for n = 6 and 8, with
uncertainties based on comparison to values obtained by fitting g_0 + g_1/n + g_2/n² to the n = 3, 4, and 5
values. For the other states with ℓ > 0, we use G_REC(α) = 0 and an uncertainty in the relativistic-recoil
correction of 0.01 E_R^{(1)}."

"The covariances for E_S + E_R between pairs of states with the same ℓ and j follow the dominant 1/n³ scaling
of the uncertainty, i.e., are type u_0."

**CHECK:** `E_R^{(1)}` is not defined anywhere in C22. C18 reads at the same place "an uncertainty in the
relativistic-recoil correction E_S + E_R equal to 0.01 E_R". Use 0.01 E_R.

**CHECK:** the quoted 6S and 8S values "14.8(1) and 14.7(2)" are evidently values of **π × G_REC(α)**, the
quantity tabulated in Table VI, not of G_REC itself. [note: g_0 + g_1/n through 15.115 (n = 4) and
14.941 (n = 5) gives 14.825 at n = 6 and 14.680 at n = 8.] Divide by π before use in Eq. (34).

### C22 Table V — Bethe logarithms ln k_0(n,ℓ)

Caption: "Relevant values of the Bethe logarithms ln k_0(n,ℓ). Missing entries are for states for which no
experimental measurement is included."

| n | S | P | D |
|---:|---|---|---|
| 1 | 2.984 128 556 | | |
| 2 | 2.811 769 893 | −0.030 016 709 | |
| 3 | 2.767 663 612 | | |
| 4 | 2.749 811 840 | −0.041 954 895 | −0.006 740 939 |
| 6 | 2.735 664 207 | | −0.008 147 204 |
| 8 | 2.730 267 261 | | −0.008 785 043 |
| 12 | | | −0.009 342 954 |

Bethe logarithms are treated as exact in the adjustment (C22 Sec. XV.A).

### C22 Table VI — π × G_REC(x = α)

Caption: "Values of the function π × G_REC(x = α) from Yerokhin and Shabaev (2015b, 2016). Numbers in
parentheses are the one-standard-deviation uncertainty in the last digit of the value. [The definitions of
G_REC(x) in this adjustment and that of Yerokhin and Shabaev (2015b, 2016) differ by a factor π.] Missing
entries are states for which data are not available from these references."

| n | S | P1/2 | P3/2 |
|---:|---|---|---|
| 1 | 9.720(3) | | |
| 2 | 14.899(3) | 1.5097(2) | −2.1333(2) |
| 3 | 15.242(3) | | |
| 4 | 15.115(3) | | |
| 5 | 14.941(3) | | |
| 6 (text, extrapolated) | 14.8(1) | | |
| 8 (text, extrapolated) | 14.7(2) | | |

All other ℓ > 0 states (4P, all D): G_REC(α) = 0 with the 0.01 E_R uncertainty above.

---

## 3. Self energy (C22 Sec. III.A.3)

source: arXiv:2409.03787v1, Eqs. (35), (36), unnumbered display after Eq. (36), Table VII, Sec. III.A.3

```
E_SE^(2) = (α/π) [(Zα)⁴ / n³] (m_r/m_e)³ F(Zα) m_e c²                        (35)

F(Zα) = A41 ℒ + A40 + (Zα) A50
        + (Zα)² [ A62 ℒ² + A61 ℒ + G_SE(Zα) ]                               (36)

ℒ = ln[ (m_e/m_r) (Zα)^-2 ]

A41 = (4/3) δ_ℓ0

A40 = −(4/3) ln k_0(n,ℓ) + (10/9) δ_ℓ0 − [ (m_e/m_r) / (2κ(2ℓ+1)) ] (1 − δ_ℓ0)

A50 = (139/32 − 2 ln 2) π δ_ℓ0

A62 = −δ_ℓ0

A61 = [ 4(1 + 1/2 + ··· + 1/n) + (28/3) ln 2 − 4 ln n − 601/180 − 77/(45 n²) ] δ_ℓ0
      + [(n² − 1)/n²] ( 2/15 + (1/3) δ_{j,1/2} ) δ_ℓ1
      + [96 n² − 32 ℓ(ℓ+1)] (1 − δ_ℓ0) / ( 3 n² (2ℓ−1)(2ℓ)(2ℓ+1)(2ℓ+2)(2ℓ+3) )
```

"Values for G_SE(α) in Eq. (36) are listed in Table VII. The uncertainty of the self-energy contribution is due
to the uncertainty of G_SE(α) listed in the table and is taken to be type u_n. See Mohr, Taylor, and Newell
(2012) for details."

**Reduced-mass rule.** In C22 it is built into the formulas above rather than stated in words: the overall
factor `(m_r/m_e)³` in (35), the factor `m_e/m_r` inside the magnetic-moment term of A40 (so that term scales
as `(m_r/m_e)²` overall), and the modified logarithm argument in ℒ. [note: C18 states the same rule as prose:
"F(Zα) is multiplied by the factor (m_r/m_e)³, except the magnetic-moment term −1/[2κ(2ℓ+1)] in A40, which is
instead multiplied by the factor (m_r/m_e)², and the argument (Zα)^-2 of the logarithms is replaced by
(m_e/m_r)(Zα)^-2."] The same pattern holds in §4 (VP), §5 (B40) and §6 (C40).

**[note]** The A61 formula covers S states (first bracket), P states (second and third terms) and ℓ ≥ 2 states
(third term only); the third term is zero for S because of `(1 − δ_ℓ0)` (its denominator contains `2ℓ`, so do
not evaluate it at ℓ = 0).

### C22 Table VII — G_SE(α)

Caption: "Values of the function G_SE(α)."

| n | S1/2 | P1/2 | P3/2 | D3/2 | D5/2 |
|---:|---|---|---|---|---|
| 1 | −30.290 240(20) | | | | |
| 2 | −31.185 150(90) | −0.973 50(20) | −0.486 50(20) | | |
| 3 | −31.047 70(90) | | | | |
| 4 | −30.9120(40) | −1.1640(20) | −0.6090(20) | | 0.031 63(22) |
| 6 | −30.711(47) | | | | 0.034 17(26) |
| 8 | −30.606(47) | | | 0.007 940(90) | 0.034 84(22) |
| 12 | | | | 0.009 130(90) | 0.035 12(22) |

---

## 4. Vacuum polarization (C22 Sec. III.A.4)

source: arXiv:2409.03787v1, Eqs. (37)–(43), unnumbered display after Eq. (40), Table VIII, Sec. III.A.4

```
E_VP^(2) = (α/π) [(Zα)⁴ / n³] (m_r/m_e)³ H(Zα) m_e c²                        (37)

H(Zα) = H^(1)(Zα) + H^(R)(Zα)                                               (38)

H^(1)(Zα) = V40 + Zα V50 + (Zα)² [ V61 ℒ + G_VP^(1)(Zα) ]                    (39)

H^(R)(Zα) = (Zα)² G_VP^(R)(Zα)                                              (40)

V40 = −(4/15) δ_ℓ0
V50 = (5π/48) δ_ℓ0
V61 = −(2/15) δ_ℓ0

G_VP^(R)(Zα) = 19/45 − π²/27 + (1/16 − 31π²/2880) π Zα + ···                 (41)   for ℓ = 0
```

"Values of G_VP^(1)(α) are given in Table VIII" and, for Eq. (41), "Higher-order and higher-ℓ terms are
negligible." ℒ is the same as in §3.

### C22 Table VIII — G_VP^(1)(α)

Caption: "Values of the function G_VP^(1)(α)."

| n | S1/2 | P1/2 | P3/2 | D3/2 | D5/2 |
|---:|---|---|---|---|---|
| 1 | −0.618 724 | | | | |
| 2 | −0.808 872 | −0.064 006 | −0.014 132 | | |
| 3 | −0.814 530 | | | | |
| 4 | −0.806 579 | −0.080 007 | −0.017 666 | | −0.000 000 |
| 6 | −0.791 450 | | | | −0.000 000 |
| 8 | −0.781 197 | | | −0.000 000 | −0.000 000 |
| 12 | | | | −0.000 000 | −0.000 000 |

(The D-state entries are printed as "−0.000 000" in the source.) No uncertainties are given.

### Muonic and hadronic vacuum polarization

```
E_μVP^(2) = (α/π) [(Zα)⁴ / n³] [ −(4/15) δ_ℓ0 ] (m_e/m_μ)² (m_r/m_e)³ m_e c²   (42)

E_hadVP^(2) = 0.671(15) E_μVP^(2)                                            (43)
```

"Uncertainties are of type u_0. The muonic and hadronic vacuum-polarization contributions are negligible for
higher-ℓ states."

---

## 5. Two-photon corrections (C22 Sec. III.A.5)

source: arXiv:2409.03787v1, Eqs. (44)–(46), unnumbered displays after Eq. (45), Tables IX and X, Sec. III.A.5

```
E^(4) = (α/π)² [(Zα)⁴ / n³] (m_r/m_e)³ F^(4)(Zα) m_e c²                      (44)

F^(4)(Zα) = B40 + Zα B50
            + (Zα)² [ B63 ℒ³ + B62 ℒ² + B61 ℒ + G^(4)(Zα) ]                  (45)

B40 = [ (3π²/2) ln 2 − 10π²/27 − 2179/648 − (9/4) ζ(3) ] δ_ℓ0
      + [ (π² ln 2)/2 − π²/12 − 197/144 − 3ζ(3)/4 ] (m_e/m_r) (1 − δ_ℓ0) / (κ(2ℓ+1))

B50 = −21.554 47(13) δ_ℓ0

B63 = −(8/27) δ_ℓ0

B62 = (16/9) [ 71/60 − ln 2 + ψ(n) + γ − ln n − 1/n + 1/(4n²) ] δ_ℓ0
      + (4/27) [(n² − 1)/n²] δ_ℓ1

B61 = { 413 581/64 800 + 4 N(nS)/3 + 2027π²/864 − 616 ln 2/135
        − 2π² ln 2/3 + 40 ln² 2/9 + ζ(3)
        + (304/135 − 32 ln 2/9) × [ 3/4 + γ + ψ(n) − ln n − 1/n + 1/(4n²) ]
        − 43/36 + 709π²/3456 } δ_ℓ0
      + [ (4/3) N(nP)
          + [(n² − 1)/n²] ( 31/405 + (1/3) δ_{j,1/2} − (8/27) ln 2 ) ] δ_ℓ1
```

"where the relevant values and uncertainties for the function N(nℓ) are given in Table IX. The term B61
includes an updated value for the light-by-light contribution by Szafron, Korzinin, Shelyuto, Ivanov, and
Karshenboim (2019)" [Phys. Rev. A 100, 032507].

**[note]** The light-by-light part of B61(nS) is the last line of the braces, `−43/36 + 709π²/3456`. C18 and
YPP have `−43/36 + 133π²/864` there. This is the one analytic coefficient of this section that changed
between C18 and C22.

### C22 Table IX — N(nℓ)

Caption: "Values of N(nℓ) used in the 2022 adjustment and taken from Jentschura (2003) [J. Phys. A 36, L229]
and Jentschura, Czarnecki, and Pachucki (2005) [Phys. Rev. A 72, 062102]."

| n | N(nS) | N(nP) |
|---:|---|---|
| 1 | 17.855 672 03(1) | |
| 2 | 12.032 141 58(1) | 0.003 300 635(1) |
| 3 | 10.449 809(1) | |
| 4 | 9.722 413(1) | −0.000 394 332(1) |
| 6 | 9.031 832(1) | |
| 8 | 8.697 639(1) | |

### B72 and B71

source: unnumbered displays between Table IX and Table X; attributed to Karshenboim and Ivanov (2018b)
[Phys. Rev. A 98, 022522]

```
B72 = ( −427/144 + (4 ln 2)/3 ) π δ_ℓ0

B71(nS) − B71(1S) = π ( 427/36 − (16/3) ln 2 )
                    × [ 3/4 − 1/n + 1/(4n²) + ψ(n) + γ − ln n ]              for S states

B71(nP) = π ( 427/432 − (4 ln 2)/9 ) (1 − 1/n²)                              for P states

B71(nℓ) = 0                                                                  for ℓ > 1
```

### Remainder G^(4)

```
G^(4)(Zα) = B60 + Zα [ B72 ln²(Zα)^-2 + B71 ln(Zα)^-2 + … ]                  (46)
```

**CHECK:** Eq. (46) is printed with `ln(Zα)^-2`, not with ℒ. C22 does not say whether the reduced-mass
argument `(m_e/m_r)(Zα)^-2` is meant here. (C18 says for the whole two-photon correction "the argument (Zα)^-2
of the logarithms is replaced by (m_e/m_r)(Zα)^-2".) [note: for hydrogen 1S the two readings differ by well
under 1 Hz.]

How B60 and B71 are fixed (C22 text, in full):

"We determine the coefficients B60(1S) and B71(1S) by combining the analytical expression for B72 and the
values and uncertainties for the remainder [Eq. (46)] for the 1S state extrapolated to x ≤ 2α by Yerokhin,
Pachucki, and Patkóš (2019) from numerical calculations of G_QED2(x) as a function of x for x = Zα with Z ≥ 15
given by Yerokhin, Indelicato, and Shabaev (2008) and Yerokhin (2009, 2018). Specifically, the remainder has
three contributions. The largest by far has been evaluated at x = 0 and α. The remaining two are available for
x = α and 2α. Fits to each of the three contributions give corresponding contributions to B60(1S) and B71(1S).
We assign a type-u_0 state-independent standard uncertainty of 9.3 for B60(1S) and a 10 % type-u_0 uncertainty
to B71(1S). The difference B60(nS) − B60(1S), given by Jentschura, Czarnecki, and Pachucki (2005), is then
used to obtain B60(nS) for n > 1 and adds an additional small state-dependent uncertainty. Similarly, the
expression for B71(nS) − B71(1S) [above] is used to determine B71(nS)."

"Values for B60 for nP and nD states with n = 1, …, 6 are those published by Jentschura, Czarnecki, and
Pachucki (2005) and Jentschura (2006), but using in place of the results in Eqs. (A3) and (A6) of the latter
paper the corrected results given in Eqs. (24) and (25) by Yerokhin, Pachucki, and Patkóš (2019). For n > 6,
we use B60 = g_0 + g_1/n with g_0 and g_1 determined from the values and uncertainties of B60 at n = 5 and 6."

"Relevant values and uncertainties for B60(nℓ) and B71(1S) are listed in Table X. For the B60 of S states, the
first number in parentheses is the state-dependent uncertainty of type u_n, while the second number in
parentheses is the state-independent uncertainty of type u_0. … For B71(1S) and B60(nℓ) with ℓ > 0, the
uncertainties are of type u_0."

### C22 Table X — B60 and B71(nS1/2)

Caption (verbatim, including the year): "Values of B60 and B71(nS1/2) used in the 2018 adjustment. The
uncertainties of B60 are explained in the text."

| n | B60(nS1/2) | B60(nP1/2) | B60(nP3/2) | B60(nD3/2) | B60(nD5/2) | B71(nS1/2) |
|---:|---|---|---|---|---|---|
| 1 | −78.7(0.3)(9.3) | | | | | −116(12) |
| 2 | −63.6(0.3)(9.3) | −1.8(3) | −1.8(3) | | | −100(12) |
| 3 | −60.5(0.6)(9.3) | | | | | −94(12) |
| 4 | −58.9(0.8)(9.3) | −2.5(3) | −2.5(3) | | 0.178(2) | −91(12) |
| 6 | −56.9(0.8)(9.3) | | | | 0.207(4) | −88(12) |
| 8 | −55.9(2.0)(9.3) | | | 0.245(5) | 0.221(5) | −86(12) |
| 12 | | | | 0.259(7) | 0.235(7) | |

**[note]** The caption says "2018" in the 2022 paper, and the numbers are identical to C18 Table VII. The
table is the one C22 uses. The B71(nS) uncertainty 12 is the 10 % of B71(1S) and is the same (fully
correlated, type u_0) for every n.

---

## 6. Three-photon corrections (C22 Sec. III.A.6)

source: arXiv:2409.03787v1, Eqs. (47), (48), unnumbered displays after Eq. (48), Sec. III.A.6

```
E^(6) = (α/π)³ [(Zα)⁴ / n³] (m_r/m_e)³ F^(6)(Zα) m_e c²                      (47)

F^(6)(Zα) = C40 + Zα C50 + (Zα)² [ C63 ℒ³ + C62 ℒ² + C61 ℒ + C60 ] + ···     (48)

C40 = [ −568 a_4/9 + 85 ζ(5)/24 − 121 π² ζ(3)/72 − 84 071 ζ(3)/2304
        − 71 ln⁴2/27 − 239 π² ln²2/135 + 4787 π² ln 2/108
        + 1591 π⁴/3240 − 252 251 π²/9720 + 679 441/93 312 ] δ_ℓ0
      + [ −100 a_4/3 + 215 ζ(5)/24 − 83 π² ζ(3)/72 − 139 ζ(3)/18
          − 25 ln⁴2/18 + 25 π² ln²2/18 + 298 π² ln 2/9
          + 239 π⁴/2160 − 17 101 π²/810 − 28 259/5184 ] (m_e/m_r) (1 − δ_ℓ0) / (κ(2ℓ+1))

a_4 = Σ_{n=1}^{∞} 1/(2ⁿ n⁴) = 0.517 479 061…

C50 = −3.3(10.5) δ_ℓ0

C63 = 0

C62 = −(2/3) ( −2179/648 − 10π²/27 + (3/2) π² ln 2 − (9/4) ζ(3) ) δ_ℓ0

C61(nP) = (2/9) [(n² − 1)/n²] ( −2179/648 − 10π²/27 + (3/2) π² ln 2 − (9/4) ζ(3) )

C61(nℓ) = 0   for ℓ > 1
```

Text: C50 is "An estimate for the complete value … given by Karshenboim and Shelyuto (2019) [Phys. Rev. A 100,
032513] and Karshenboim, Ozawa, Shelyuto, and Szafron (2019b) [Phys. Lett. B 795, 432] … which reduces the
uncertainty of this term by a factor of three compared to the value used in CODATA 2018. The uncertainty is
taken to be type u_0."

C63, C62, C61(nP) are from Karshenboim and Ivanov (2018b). "They also gave an expression for the difference
C61(nS) − C61(1S) … We do not use the expression for the difference. Instead, we assume that C61(nS) = 0 with
an uncertainty of 10 of type u_n. Finally, we set C60 = 0 with uncertainty 1 of type u_n for P and higher-ℓ
states. For S states we also use C60 = 0, but do not need to specify an uncertainty as the uncertainty of their
three-photon correction is determined by the uncertainties of C50 and C61."

"The contribution from four photons is negligible at the level of uncertainty of current interest, as shown by
Laporta (2020)" [Phys. Lett. B 800, 135137].

**[note]** The bracket in C62 and C61(nP) is the S-state part of B40, so C62 = −(2/3) B40(S) (YPP writes it
that way).

---

## 7. Finite nuclear size and polarizability (C22 Sec. III.A.7)

source: arXiv:2409.03787v1, Eqs. (49)–(62), Sec. III.A.7

"Finite-nuclear-size and nuclear-polarizability corrections are ordered by powers of α, following Yerokhin,
Pachucki, and Patkóš (2019), rather than by finite size and polarizability."

```
E_nucl = Σ_{i=4}^{∞} E_nucl^(i)                                              (49)
```

"where index i indicates the order in α."

### Order α⁴ (pure finite size)

```
E_nucl^(4) = (2/3) m_e c² [(Zα)⁴ / n³] (m_r/m_e)³ (r_N/ƛ_C)² δ_ℓ0             (50)
```

"and is solely due to the finite rms charge radius r_N of nucleus N. Here, ƛ_C = ħ/m_e c is the reduced
Compton wavelength of the electron."

### Order α⁵ (two-photon exchange: size + polarizability)

"The α⁵ correction has both nuclear-size and polarizability contributions and has been computed by Tomalak
(2019) [Eur. Phys. J. A 55, 64]. For hydrogen, the correction is parametrized as"

```
E_nucl^(5)(H) = −(1/3) m_e c² [(Zα)⁵ / n³] (m_r/m_e)³ (r_pF/ƛ_C)³ δ_ℓ0        (51)

r_pF = 1.947(75) fm        (effective Friar radius for the proton)           (52)
```

"The functional form of Eq. (51) is inspired by the results of Friar (1979) and his definition of the third
Zemach moment."

"For deuterium, the α⁵ correction is parametrized as [YPP]"

```
E_nucl^(5)(D) = −(1/3) m_e c² [(Zα)⁵ / n³] (m_r/m_e)³
                × [ Z (r_pF/ƛ_C)³ + (A − Z) (r_nF/ƛ_C)³ ] δ_ℓ0
                + E_pol^(5)(D)                                               (53)

r_nF = 1.43(16) fm         (effective Friar radius for the neutron)          (54)

E_pol^(5)(D)/h = −21.78(22) δ_ℓ0 / n³  kHz     (two-photon polarizability)   (55)
```

"with atomic number A" [note: A is the mass number; A = 2, Z = 1 for the deuteron]. "In principle, the
effective Friar radius for the proton might be different in hydrogen and deuterium. Similarly, the Friar
radius of the neutron extracted from electron-neutron scattering can be different from that in a deuteron. We
assume that such changes in the Friar radii are smaller than the quoted uncertainties."

**[note]** There is no separate proton two-photon polarizability term: for hydrogen it is inside r_pF.

### Order α⁶ (three-photon exchange size + polarizability, and radiative size)

"The α⁶ correction has finite-nuclear-size, nuclear-polarizability, and radiative finite-nuclear-size
contributions and can thus be written as E_nucl^(6) = E_fns^(6) + E_pol^(6) + E_rad^(6). The
finite-nuclear-size and nuclear-polarizability contributions are given by Pachucki, Patkóš, and Yerokhin
(2018) [Phys. Rev. A 97, 062511]."

```
E_fns^(6) = m_e c² [(Zα)⁶ / n³] (m_r/m_e)³ (r_N/ƛ_C)²
            × { −(2/3) [ 9/(4n²) − 3 − 1/n + 2γ − ln(n/2) + ψ(n)
                         + ln( (m_r/m_e) (r_N2/ƛ_C) Zα ) ] δ_ℓ0
                + (1/6) (1 − 1/n²) δ_κ1 }                                    (56)

E_pol^(6)(H)/h = 0.393 δ_ℓ0 / n³  kHz      "with a 100 % uncertainty"        (57)

E_pol^(6)(D)/h = −0.541 δ_ℓ0 / n³  kHz     "with a 75 % uncertainty"         (58)

r_N2 = 1.068 497 r_N                                                         (59)
```

"The model-dependent effective radius r_N2 describes high-energy contributions". `δ_κ1` selects nP1/2 states.

```
E_rad^(6) = (2/3) m_e c² [α (Zα)⁵ / n³] (m_r/m_e)³ (r_N/ƛ_C)² (4 ln 2 − 5) δ_ℓ0   (60)
```

(attributed to Eides, Grotch, and Shelyuto (2001)).

**CHECK:** Eq. (60) is printed with prefactor `α(Zα)⁵/n³` and **no** 1/π. YPP's corresponding Eq. (62)
(label `eq:fns:5`) is printed the same way, also without 1/π. The next-order terms (61), (62) do carry 1/π.

### Order α⁷ (radiative size, logarithmic terms)

"Next-order radiative finite-nuclear-size corrections of order α⁷ also have logarithmic dependencies on Zα; see
Yerokhin (2011) [Phys. Rev. A 83, 012507]. In fact, for nS states we have"

```
E_nucl^(7) = (2/3) m_e c² [α (Zα)⁶ / (π n³)] (m_r/m_e)³ (r_N/ƛ_C)²
             × [ −(2/3) ln²(Zα)^-2 + ln²( (m_r/m_e) (r_N/ƛ_C) ) ]            (61)   nS states
```

"We assume a zero value with uncertainty 1 for the uncomputed coefficient of ln(Zα)^-2 inside the square
brackets, i.e., that the coefficient is equal to 0(1). For nP_j states we have"

```
E_nucl^(7) = (1/6) m_e c² [α (Zα)⁶ / (π n³)] (m_r/m_e)³ (r_N/ƛ_C)² (1 − 1/n²)
             × [ (8/9) ln(Zα)^-2 − (8/9) ln 2 + 11/27 + δ_κ1
                 + (4n²/(n² − 1)) N(nP) ]                                    (62)   nP_j states
```

"with a zero value for the uncomputed coefficient of Zα inside the square brackets with an uncertainty of 1.
[This equation fixes a typographical error in Eq. (64) of Yerokhin, Pachucki, and Patkóš (2019). See also
Eq. (31) of Jentschura (2003).] We assume a zero value for states with ℓ > 1."

"Uncertainties in this subsection are of type u_0."

**[note]** `ln²(x)` in (61) means `[ln x]²`. N(nP) is from Table IX. YPP Eq. (64) has `166/135` where C22 has
`11/27 + δ_κ1` (for nP1/2).

### Values for proton and deuteron (collected)

| Quantity | Value | C22 Eq. |
|---|---|---|
| r_pF, effective Friar radius, proton | 1.947(75) fm | (52) |
| r_nF, effective Friar radius, neutron | 1.43(16) fm | (54) |
| E_pol^(5)(D)/h, two-photon polarizability | −21.78(22) δ_ℓ0/n³ kHz | (55) |
| E_pol^(6)(H)/h, three-photon polarizability | 0.393 δ_ℓ0/n³ kHz, 100 % uncertainty | (57) |
| E_pol^(6)(D)/h, three-photon polarizability | −0.541 δ_ℓ0/n³ kHz, 75 % uncertainty | (58) |
| r_N2 / r_N | 1.068 497 | (59) |
| r_p (adjusted constant; 2022 recommended) | 0.840 75(64) fm | Table XVI / XXXIII |
| r_d (adjusted constant; 2022 recommended) | 2.127 78(27) fm | Table XVI / XXXIII |

All nuclear terms above are ∝ δ_ℓ0/n³ except the `δ_κ1` (nP1/2) piece of (56) and the nP_j formula (62).

---

## 8. Radiative recoil, nucleus self energy, other small terms (C22 Secs. III.A.8, III.A.9)

source: arXiv:2409.03787v1, Eqs. (63), (64), Secs. III.A.8 and III.A.9

### Radiative-recoil corrections

```
E_RR = [m_r³ / (m_e² m_N)] [α (Zα)⁵ / (π² n³)] m_e c² δ_ℓ0
       × [ 6 ζ(3) − 2 π² ln 2 + 35 π²/36 − 448/27
           + (2/3) π (Zα) ln²(Zα)^-2 + ··· ]                                 (63)
```

"We assume a zero value for the uncomputed coefficient of (Zα) ln(Zα)^-2 inside the square brackets with an
uncertainty of 10 of type u_0 and 1 for type u_n. Corrections for higher-ℓ states vanish at the order of
α(Zα)⁵."

### Nucleus self energy

```
E_SEN = [4 Z² α (Zα)⁴ / (3 π n³)] (m_r³ / m_N²) c²
        × [ ln( m_N / (m_r (Zα)²) ) δ_ℓ0 − ln k_0(n,ℓ) ]                     (64)
```

"with an uncertainty of 0.5 for S states in the constant (α-independent) term in square brackets. This
uncertainty is of type u_0 and given by Eq. (64) with the factor in the square brackets replaced by 0.5. For
higher ℓ states, the correction is negligibly small compared to current experimental uncertainties."

### Other terms

- Muonic and hadronic vacuum polarization: Eqs. (42), (43) in §4.
- Four-photon contribution: negligible (§6).
- Hyperfine structure / off-diagonal hyperfine mixing: not included (levels are centroids; see §0 item 4 and
  the YPP remark in §11 about the 2P off-diagonal hfs shift, which C22 does not include).
- Weak interaction: not mentioned in C22 Sec. III.

---

## 9. Total theoretical energies and the uncertainty model (C22 Sec. III.B)

source: arXiv:2409.03787v1, Eq. (65), unnumbered displays after Eq. (65), Tables XII and XIII, Sec. III.B

"The theoretical energy of centroid E_n(L) of a relativistic level L = nℓ_j is the sum of the contributions
given in Secs. III.A.1−III.A.9, with atom X = H or D. Uncertainties in the adjusted constants that enter the
theoretical expressions are found by the least-squares adjustment. The most important adjusted constants are
R∞ = α² m_e c²/2hc, α, r_p, and r_d."

"The uncertainty in the theoretical energy is taken into account by introducing additive corrections to the
energies. Specifically, we write

```
E_X(L) → E_X(L) + δ_th(X,L)
```

for relativistic levels L = nℓ_j in atom X. The energy δ_th(X,L) is treated as an adjusted constant and we
include δ_X(L) as an input datum with zero value and an uncertainty that is the square root of the sum of the
squares of the uncertainties of the individual contributions. That is,

```
u²[δ_X(L)] = Σ_i [ u_0i²(X,L) + u_ni²(X,L) ]                                 (65)
```

where energies u_0i(X,L) and u_ni(X,L) are type u_0 and u_n uncertainties of contribution i. The observational
equation is δ_X(L) ≐ δ_th(X,L)."

"Covariances among the corrections δ_X(L) are accounted for in the adjustment. We assume that nonzero
covariances for a given atom X only occur between states with the same ℓ and j. We then have

```
u[δ_X(n1 ℓ_j), δ_X(n2 ℓ_j)] = Σ_i u_0i(X, n2 ℓ_j) u_0i(X, n1 ℓ_j)
```

when n1 ≠ n2 and only uncertainties of type u_0 are present. Covariances between the corrections δ for hydrogen
and deuterium in the same electronic state L are

```
u[δ_H(L), δ_D(L)] = Σ_{i ∈ {i_c}} [ u_0i(H,L) u_0i(D,L) + u_ni(H,L) u_ni(D,L) ]
```

and for n1 ≠ n2

```
u[δ_H(n1 ℓ_j), δ_D(n2 ℓ_j)] = Σ_{i ∈ {i_c}} u_0i(H, n1 ℓ_j) u_0i(D, n2 ℓ_j)
```

where the summation over i is only over the uncertainties common to hydrogen and deuterium. This excludes, for
example, contributions that depend on the nuclear-charge radii."

"Values and standard uncertainties of δ_X(L) are given in Table XII and the covariances greater than 0.0001 of
the corrections δ are given as correlation coefficients in Table XIII."

### Where each uncertainty comes from (collected from §§2–8; every entry is a quotation located above)

| Contribution | Uncertain quantity | Size | Type |
|---|---|---|---|
| Recoil E_S + E_R, nS (n ≤ 5), 2P | π G_REC(α) | Table VI | u_0 |
| Recoil, 6S, 8S | π G_REC(α), extrapolated | 14.8(1), 14.7(2) | u_0 |
| Recoil, other ℓ > 0 | G_REC = 0 | 0.01 E_R | u_0 |
| Self energy | G_SE(α) | Table VII | u_n |
| Muonic + hadronic VP | coefficient 0.671(15) | Eq. (43) | u_0 |
| Two-photon | B50 | −21.554 47(13) | (type not stated) |
| Two-photon, nS | B60 | Table X: first parenthesis u_n, second (9.3) u_0 | u_n and u_0 |
| Two-photon, nS | B71 | 10 % of B71(1S) = 12 | u_0 |
| Two-photon, ℓ > 0 | B60 | Table X | u_0 |
| Three-photon | C50 | −3.3(10.5) δ_ℓ0 | u_0 |
| Three-photon, nS | C61 | 0(10) | u_n |
| Three-photon, ℓ > 0 | C60 | 0(1) | u_n |
| Nuclear α⁵ | r_pF, r_nF, E_pol^(5)(D) | Eqs. (52), (54), (55) | u_0 |
| Nuclear α⁶ | E_pol^(6)(H) 100 %, E_pol^(6)(D) 75 % | Eqs. (57), (58) | u_0 |
| Nuclear α⁷, nS | coefficient of ln(Zα)^-2 in (61) | 0(1) | u_0 |
| Nuclear α⁷, nP | "coefficient of Zα" in (62) | 0(1) | u_0 |
| Radiative recoil | coefficient of (Zα) ln(Zα)^-2 in (63) | 0 ± 10 (u_0) and ± 1 (u_n) | both |
| Nucleus self energy, nS | constant in brackets of (64) | 0.5 | u_0 |

**[note]** The uncertainties of r_p and r_d themselves are not part of δ_X(L): the radii are adjusted
constants. "N(nS)", "N(nP)" uncertainties (Table IX) are given but no type is stated.

### C22 Table XII — additive corrections δ_X(nℓ_j) (input data B1–B25)

Caption: "Summary of input data for the additive energy corrections to account for missing contributions to the
theoretical description of the electronic hydrogen (H) and deuterium (D) energy levels. These correspond to 25
additive corrections δ_H,D(nℓ_j) for the centroids of levels nℓ_j. The label in the first column is used in
Table XIII to list correlation coefficients among these data and in Table XVII for observational equations.
Relative uncertainties are with respect to the binding energy."

| Label | Input datum | Value (kHz) | Rel. stand. uncert. u_r |
|---|---|---|---|
| B1 | δ_H(1S1/2)/h | 0.0(1.6) | 4.9 × 10⁻¹³ |
| B2 | δ_H(2S1/2)/h | 0.00(20) | 2.4 × 10⁻¹³ |
| B3 | δ_H(3S1/2)/h | 0.000(59) | 1.6 × 10⁻¹³ |
| B4 | δ_H(4S1/2)/h | 0.000(25) | 1.2 × 10⁻¹³ |
| B5 | δ_H(6S1/2)/h | 0.000(12) | 1.3 × 10⁻¹³ |
| B6 | δ_H(8S1/2)/h | 0.0000(51) | 9.9 × 10⁻¹⁴ |
| B7 | δ_H(2P1/2)/h | 0.0000(39) | 4.8 × 10⁻¹⁵ |
| B8 | δ_H(4P1/2)/h | 0.0000(16) | 7.6 × 10⁻¹⁵ |
| B9 | δ_H(2P3/2)/h | 0.0000(39) | 4.8 × 10⁻¹⁵ |
| B10 | δ_H(4P3/2)/h | 0.0000(16) | 7.6 × 10⁻¹⁵ |
| B11 | δ_H(8D3/2)/h | 0.000 000(13) | 2.6 × 10⁻¹⁶ |
| B12 | δ_H(12D3/2)/h | 0.000 0000(40) | 1.8 × 10⁻¹⁶ |
| B13 | δ_H(4D5/2)/h | 0.000 00(17) | 8.2 × 10⁻¹⁶ |
| B14 | δ_H(6D5/2)/h | 0.000 000(58) | 6.3 × 10⁻¹⁶ |
| B15 | δ_H(8D5/2)/h | 0.000 000(22) | 4.2 × 10⁻¹⁶ |
| B16 | δ_H(12D5/2)/h | 0.000 0000(64) | 2.8 × 10⁻¹⁶ |
| B17 | δ_D(1S1/2)/h | 0.0(1.5) | 4.5 × 10⁻¹³ |
| B18 | δ_D(2S1/2)/h | 0.00(18) | 2.2 × 10⁻¹³ |
| B19 | δ_D(4S1/2)/h | 0.000(23) | 1.1 × 10⁻¹³ |
| B20 | δ_D(8S1/2)/h | 0.0000(49) | 9.6 × 10⁻¹⁴ |
| B21 | δ_D(8D3/2)/h | 0.000 0000(95) | 1.8 × 10⁻¹⁶ |
| B22 | δ_D(12D3/2)/h | 0.000 0000(28) | 1.2 × 10⁻¹⁶ |
| B23 | δ_D(4D5/2)/h | 0.000 00(15) | 7.5 × 10⁻¹⁶ |
| B24 | δ_D(8D5/2)/h | 0.000 000(19) | 3.8 × 10⁻¹⁶ |
| B25 | δ_D(12D5/2)/h | 0.000 0000(58) | 2.5 × 10⁻¹⁶ |

So the quoted total theoretical uncertainties are **1.6 kHz for H 1S, 0.20 kHz for H 2S, 1.5 kHz for D 1S,
0.18 kHz for D 2S** (before the expansion factor of §10.4), with r(B1,B2) = 0.9946, r(B17,B18) = 0.9955,
r(B1,B17) = 0.9700, r(B2,B18) = 0.9700, r(B1,B18) = 0.9653, r(B2,B17) = 0.9653 (Table XIII below).

**[note]** C22 gives no 1S–2S number. From the rounded entries above,
sqrt(1.6² + 0.20² − 2·0.9946·1.6·0.20) ≈ 1.40 kHz for ν_H(1S–2S). This is the transcriber's arithmetic.

**CHECK:** Table XII is identical, digit for digit, to C18 Table VIII, although C22 reduced the C50
uncertainty from 30 to 10.5 (§6, §12). C22 Sec. I.B.3 says only that "the uncertainties of the theoretical
expressions … have not changed significantly from those used in the 2018 adjustment". The transcriber's rough
budget for H 1S from the formulas above gives about 1.6 kHz with the 2018 C50 uncertainty and about 1.3 kHz
with the 2022 one (see §13), so the 2022 table may simply have been carried over. An implementer who rebuilds
u[δ_H(1S)] from the 2022 formulas should not expect to reproduce 1.6 kHz.

### C22 Table XIII — correlation coefficients among A1–A29 and among B1–B25

Caption: "Correlation coefficients r(x_i,x_j) > 0.0001 among the input data for the hydrogen and deuterium
energy levels given in Tables XI and XII. Coefficients r are strictly zero between input data An and Bm for
positive integers n and m."

Experimental data (A labels, Table XI in §10):

```
r(A1,A2)=0.1049  r(A1,A3)=0.2095  r(A1,A4)=0.0404  r(A2,A3)=0.0271  r(A2,A4)=0.0467
r(A3,A4)=0.0110  r(A6,A7)=0.7069  r(A10,A11)=0.3478  r(A10,A12)=0.4532  r(A10,A13)=0.1225
r(A10,A14)=0.1335  r(A10,A15)=0.1419  r(A10,A16)=0.0899  r(A10,A17)=0.1206  r(A10,A18)=0.0980
r(A10,A19)=0.1235  r(A10,A20)=0.0225  r(A10,A21)=0.0448  r(A11,A12)=0.4696  r(A11,A13)=0.1273
r(A11,A14)=0.1387  r(A11,A15)=0.1475  r(A11,A16)=0.0934  r(A11,A17)=0.1253  r(A11,A18)=0.1019
r(A11,A19)=0.1284  r(A11,A20)=0.0234  r(A11,A21)=0.0466  r(A12,A13)=0.1648  r(A12,A14)=0.1795
r(A12,A15)=0.1908  r(A12,A16)=0.1209  r(A12,A17)=0.1622  r(A12,A18)=0.1319  r(A12,A19)=0.1662
r(A12,A20)=0.0303  r(A12,A21)=0.0602  r(A13,A14)=0.5699  r(A13,A15)=0.6117  r(A13,A16)=0.1127
r(A13,A17)=0.1512  r(A13,A18)=0.1229  r(A13,A19)=0.1548  r(A13,A20)=0.0282  r(A13,A21)=0.0561
r(A14,A15)=0.6667  r(A14,A16)=0.1228  r(A14,A17)=0.1647  r(A14,A18)=0.1339  r(A14,A19)=0.1687
r(A14,A20)=0.0307  r(A14,A21)=0.0612  r(A15,A16)=0.1305  r(A15,A17)=0.1750  r(A15,A18)=0.1423
r(A15,A19)=0.1793  r(A15,A20)=0.0327  r(A15,A21)=0.0650  r(A16,A17)=0.4750  r(A16,A18)=0.0901
r(A16,A19)=0.1136  r(A16,A20)=0.0207  r(A16,A21)=0.0412  r(A17,A18)=0.1209  r(A17,A19)=0.1524
r(A17,A20)=0.0278  r(A17,A21)=0.0553  r(A18,A19)=0.5224  r(A18,A20)=0.0226  r(A18,A21)=0.0449
r(A19,A20)=0.0284  r(A19,A21)=0.0566  r(A20,A21)=0.1412  r(A24,A25)=0.0834
```

Additive theory corrections (B labels, Table XII above):

```
r(B1,B2)=0.9946  r(B1,B3)=0.9937  r(B1,B4)=0.9877  r(B1,B5)=0.6140  r(B1,B6)=0.6124
r(B1,B17)=0.9700  r(B1,B18)=0.9653  r(B1,B19)=0.9575  r(B1,B20)=0.5644  r(B2,B3)=0.9937
r(B2,B4)=0.9877  r(B2,B5)=0.6140  r(B2,B6)=0.6124  r(B2,B17)=0.9653  r(B2,B18)=0.9700
r(B2,B19)=0.9575  r(B2,B20)=0.5644  r(B3,B4)=0.9869  r(B3,B5)=0.6135  r(B3,B6)=0.6119
r(B3,B17)=0.9645  r(B3,B18)=0.9645  r(B3,B19)=0.9567  r(B3,B20)=0.5640  r(B4,B5)=0.6097
r(B4,B6)=0.6082  r(B4,B17)=0.9586  r(B4,B18)=0.9586  r(B4,B19)=0.9704  r(B4,B20)=0.5605
r(B5,B6)=0.3781  r(B5,B17)=0.5959  r(B5,B18)=0.5959  r(B5,B19)=0.5911  r(B5,B20)=0.3484
r(B6,B17)=0.5944  r(B6,B18)=0.5944  r(B6,B19)=0.5896  r(B6,B20)=0.9884  r(B11,B12)=0.6741
r(B11,B21)=0.9428  r(B11,B22)=0.4803  r(B12,B21)=0.4782  r(B12,B22)=0.9428  r(B13,B14)=0.2061
r(B13,B15)=0.2391  r(B13,B16)=0.2421  r(B13,B23)=0.9738  r(B13,B24)=0.1331  r(B13,B25)=0.1352
r(B14,B15)=0.2225  r(B14,B16)=0.2253  r(B14,B23)=0.1128  r(B14,B24)=0.1238  r(B14,B25)=0.1258
r(B15,B16)=0.2614  r(B15,B23)=0.1309  r(B15,B24)=0.9698  r(B15,B25)=0.1459  r(B16,B23)=0.1325
r(B16,B24)=0.1455  r(B16,B25)=0.9692  r(B17,B18)=0.9955  r(B17,B19)=0.9875  r(B17,B20)=0.5821
r(B18,B19)=0.9874  r(B18,B20)=0.5821  r(B19,B20)=0.5774  r(B21,B22)=0.3407  r(B23,B24)=0.0729
r(B23,B25)=0.0740  r(B24,B25)=0.0812
```

---

## 10. Input data that determine R∞, r_p, r_d

### 10.1 C22 Table XI — measured H and D transition frequencies (input data A1–A29)

source: arXiv:2409.03787v1, Table XI, Sec. III.C

Caption: "Summary of measured transition frequencies ΔE_X(i−i′)/h between states i and i′ for electronic
hydrogen (X = H) and electronic deuterium (X = D) considered as input data for the determination of the
Rydberg constant R∞. The label in the first column is used in Table XIII to list correlation coefficients
among these data and in Table XVII for observational equations. Columns two and three give the reference and
an abbreviation of the name of the laboratory in which the experiment has been performed."

Below, ν_X(a–b) stands for the paper's ΔE_X(a−b)/h. A blank reference means "same as the row above". Journal
references are from the paper's bibliography.

| Label | Reference | Lab. | Energy interval(s) | Reported value ΔE/h (kHz) | Rel. stand. uncert. u_r |
|---|---|---|---|---|---|
| A1 | Weitz et al. (1995), Phys. Rev. A 52, 2664 | MPQ | ν_H(2S1/2–4S1/2) − (1/4) ν_H(1S1/2–2S1/2) | 4 797 338(10) | 2.1 × 10⁻⁶ |
| A2 | | | ν_H(2S1/2–4D5/2) − (1/4) ν_H(1S1/2–2S1/2) | 6 490 144(24) | 3.7 × 10⁻⁶ |
| A3 | | | ν_D(2S1/2–4S1/2) − (1/4) ν_D(1S1/2–2S1/2) | 4 801 693(20) | 4.2 × 10⁻⁶ |
| A4 | | | ν_D(2S1/2–4D5/2) − (1/4) ν_D(1S1/2–2S1/2) | 6 494 841(41) | 6.3 × 10⁻⁶ |
| A5 | Parthey et al. (2010), Phys. Rev. Lett. 104, 233001 | MPQ | ν_D(1S1/2–2S1/2) − ν_H(1S1/2–2S1/2) | 670 994 334.606(15) | 2.2 × 10⁻¹¹ |
| A6 | Parthey et al. (2011), Phys. Rev. Lett. 107, 203001 | MPQ | ν_H(1S1/2–2S1/2) | 2 466 061 413 187.035(10) | 4.2 × 10⁻¹⁵ |
| A7 | Matveev et al. (2013), Phys. Rev. Lett. 110, 230801 | MPQ | ν_H(1S1/2–2S1/2) | 2 466 061 413 187.018(11) | 4.4 × 10⁻¹⁵ |
| A8 | Beyer et al. (2017), Science 358, 79 | MPQ | ν_H(2S1/2–4P) | 616 520 931 626.8(2.3) | 3.7 × 10⁻¹² |
| A9 | Grinin et al. (2020), Science 370, 1061 | MPQ | ν_H(1S1/2–3S1/2) | 2 922 743 278 665.79(72) | 2.5 × 10⁻¹³ |
| A10 | de Beauvoir et al. (1997), Phys. Rev. Lett. 78, 440 | LKB/SYRTE | ν_H(2S1/2–8S1/2) | 770 649 350 012.0(8.6) | 1.1 × 10⁻¹¹ |
| A11 | | | ν_H(2S1/2–8D3/2) | 770 649 504 450.0(8.3) | 1.1 × 10⁻¹¹ |
| A12 | | | ν_H(2S1/2–8D5/2) | 770 649 561 584.2(6.4) | 8.3 × 10⁻¹² |
| A13 | | | ν_D(2S1/2–8S1/2) | 770 859 041 245.7(6.9) | 8.9 × 10⁻¹² |
| A14 | | | ν_D(2S1/2–8D3/2) | 770 859 195 701.8(6.3) | 8.2 × 10⁻¹² |
| A15 | | | ν_D(2S1/2–8D5/2) | 770 859 252 849.5(5.9) | 7.7 × 10⁻¹² |
| A16 | Schwob et al. (1999), Phys. Rev. Lett. 82, 4960; (E) 86, 4193 (2001) | LKB/SYRTE | ν_H(2S1/2–12D3/2) | 799 191 710 472.7(9.4) | 1.2 × 10⁻¹¹ |
| A17 | | | ν_H(2S1/2–12D5/2) | 799 191 727 403.7(7.0) | 8.7 × 10⁻¹² |
| A18 | | | ν_D(2S1/2–12D3/2) | 799 409 168 038.0(8.6) | 1.1 × 10⁻¹¹ |
| A19 | | | ν_D(2S1/2–12D5/2) | 799 409 184 966.8(6.8) | 8.5 × 10⁻¹² |
| A20 | Bourzeix et al. (1996), Phys. Rev. Lett. 76, 384 | LKB | ν_H(2S1/2–6S1/2) − (1/4) ν_H(1S1/2–3S1/2) | 4 197 604(21) | 4.9 × 10⁻⁶ |
| A21 | | | ν_H(2S1/2–6D5/2) − (1/4) ν_H(1S1/2–3S1/2) | 4 699 099(10) | 2.2 × 10⁻⁶ |
| A22 | Fleurbaey et al. (2018), Phys. Rev. Lett. 120, 183001 | LKB | ν_H(1S1/2–3S1/2) | 2 922 743 278 671.5(2.6) | 8.9 × 10⁻¹³ |
| A23 | Brandt et al. (2022), Phys. Rev. Lett. 128, 023001 | CSU | ν_H(2S1/2–8D5/2) | 770 649 561 570.9(2.0) | 2.6 × 10⁻¹² |
| A24 | Berkeland, Hinds, and Boshier (1995), Phys. Rev. Lett. 75, 2470 | Yale | ν_H(2S1/2–4P1/2) − (1/4) ν_H(1S1/2–2S1/2) | 4 664 269(15) | 3.2 × 10⁻⁶ |
| A25 | | | ν_H(2S1/2–4P3/2) − (1/4) ν_H(1S1/2–2S1/2) | 6 035 373(10) | 1.7 × 10⁻⁶ |
| A26 | Newton, Andrews, and Unsworth (1979), Philos. Trans. R. Soc. London, Ser. A 290, 373 | Sussex | ν_H(2P1/2–2S1/2) | 1 057 862(20) | 1.9 × 10⁻⁵ |
| A27 | Lundeen and Pipkin (1981), Phys. Rev. Lett. 46, 232 | Harvard | ν_H(2P1/2–2S1/2) | 1 057 845.0(9.0) | 8.5 × 10⁻⁶ |
| A28 | Hagley and Pipkin (1994), Phys. Rev. Lett. 72, 1172 | Harvard | ν_H(2S1/2–2P3/2) | 9 911 200(12) | 1.2 × 10⁻⁶ |
| A29 | Bezginov et al. (2019), Science 365, 1007 | York | ν_H(2P1/2–2S1/2) | 1 057 829.8(3.2) | 3.0 × 10⁻⁶ |

Text (Sec. III.C): "All but two data are the same as in the 2018 report." The new data are A9 (MPQ 1S–3S,
supersedes Yost et al. (2016)) and A23 (CSU 2S–8D5/2). "The earlier LKB measurement by Arnoult et al. (2010),
listed among the 2018 data, is not included in Table XI." A9 and A22 differ "by a combined standard deviation
of 2.1"; A12 and A23 (same transition) "differ by 13.3(6.7) kHz".

**The two entries asked for specifically:**

- ν_H(1S1/2–2S1/2): A6 = 2 466 061 413 187.035(10) kHz and A7 = 2 466 061 413 187.018(11) kHz, both MPQ,
  r(A6,A7) = 0.7069.
- H–D isotope shift ν_D(1S1/2–2S1/2) − ν_H(1S1/2–2S1/2): A5 = 670 994 334.606(15) kHz, MPQ, Parthey et al. (2010).

### 10.2 Muonic-atom Lamb-shift inputs (C22 Sec. IV.A)

source: arXiv:2409.03787v1, Eqs. (66)–(68), Tables XIV and XV, Sec. IV.A

Muonic Lamb shift definition: "E_L(X) = E_{2P1/2}(X) − E_{2S1/2}(X)".

```
E_L^(th)(X) = E_QED(X) + 𝒞_X r_X² + E_NS(X)        for X = p, d, h, α        (66)

E_L^(exp)(X) ≐ E_L^(th)(X) + δ_th(μX)                                        (67)

δ_L(μX) ≐ δ_th(μX)                                                           (68)
```

"with adjusted constants r_X and δ_th(μX). The input data δ_L(μX) = 0 with standard uncertainty
sqrt( u²(E_QED(X)) + u²(E_NS(X)) ) account for the uncertainty from uncomputed terms in the theoretical
expression for the muonic Lamb shift." Theory follows Pachucki, Lensky, Hagelstein, Muli, Bacca, and Pohl,
Rev. Mod. Phys. 96, 015001 (2024), arXiv:2212.13782.

C22 Table XV — "Values and standard uncertainties for theoretical coefficients E_QED(X), 𝒞_X, and E_NS(X) for
nuclei X = p, d, and α that determine the theoretical Lamb shift for μH, μD, and μ⁴He⁺, respectively."

| X | E_QED(X) (meV) | 𝒞_X (meV fm⁻²) | E_NS(X) (meV) |
|---|---|---|---|
| p | 206.034 4(3) | −5.2259 | 0.0289(25) |
| d | 228.744 0(3) | −6.1074 | 1.7503(200) |
| α | 1 668.491(7) | −106.209 | 9.276(433) |

C22 Table XIV — "Input data that determine the radii of the proton, deuteron, and α particle."

| Label | Input datum | Value | Rel. stand. unc. u_r | Lab. | Reference(s) |
|---|---|---|---|---|---|
| C1 | E_L^(exp)(μH) | 202.3706(23) meV | 1.1 × 10⁻⁵ | CREMA-13 | Antognini et al. (2013), Science 339, 417 |
| C2 | δ_L(μH) | 0.0000(25) meV | [1.2 × 10⁻⁵] | theory | Pachucki et al. (2024) |
| C3 | E_L^(exp)(μD) | 202.8785(34) meV | 1.7 × 10⁻⁵ | CREMA-16 | Pohl et al. (2016), Science 353, 669 |
| C4 | δ_L(μD) | 0.0000(200) meV | [1.0 × 10⁻⁴] | theory | Pachucki et al. (2024) |
| C5 | E_L^(exp)(μ⁴He⁺) | 1378.521(48) meV | 3.5 × 10⁻⁵ | CREMA-21 | Krauth et al. (2021), Nature 589, 527 |
| C6 | δ_L(μ⁴He⁺) | 0.000(433) meV | [3.1 × 10⁻⁴] | theory | Pachucki et al. (2024) |

Correlations between electronic and muonic theory (Sec. IV.A): "For levels of electronic H and D, described in
Sec. III, the Friar contribution is negligible compared to the final theoretical uncertainty. Therefore, at
the current state of theory, we do not need to account for correlations between the energy levels of H and μH
beyond those due to r_p. Similarly, there is no correlation between energy levels of D and μD."

Scattering data (Sec. I.B): "Although values of the root-mean-square (rms) charge radius of the proton r_p and
of the deuteron r_d obtained from such experiments are included in the 2018 adjustment, after due
consideration the Task Group decided that the scattering values of r_p and r_d should not be included in the
2022 adjustment."

### 10.3 C22 Table XVII — observational equations

source: arXiv:2409.03787v1, Table XVII

Caption (part): "Here, the symbol Γ_X represents the six adjusted constants R∞, α, A_r(e), m_e/m_μ, A_r(N),
and r_N such that when X = H the nucleus N = p is the proton, when X = D the nucleus N = d is the deuteron,
and when X = ⁴He the nucleus N = α is the α particle."

```
A1–A4, A20, A21, A24, A25:
  ν_X(n1 ℓ1_j1 − n2 ℓ2_j2) − (1/4) ν_X(n3 ℓ3_j3 − n4 ℓ4_j4)
    ≐ { E_X(n2 ℓ2_j2; Γ_X) + δ_X(n2 ℓ2_j2) − E_X(n1 ℓ1_j1; Γ_X) − δ_X(n1 ℓ1_j1)
        − (1/4) [ E_X(n4 ℓ4_j4; Γ_X) + δ_X(n4 ℓ4_j4) − E_X(n3 ℓ3_j3; Γ_X) − δ_X(n3 ℓ3_j3) ] } / h

A5:
  ν_D(1S1/2 − 2S1/2) − ν_H(1S1/2 − 2S1/2)
    ≐ { E_D(2S1/2; Γ_D) + δ_D(2S1/2) − E_D(1S1/2; Γ_D) − δ_D(1S1/2)
        − [ E_H(2S1/2; Γ_H) + δ_H(2S1/2) − E_H(1S1/2; Γ_H) − δ_H(1S1/2) ] } / h

A6, A7, A9–A19, A22, A23, A26–A29:
  ν_X(n1 ℓ1_j1 − n2 ℓ2_j2)
    ≐ [ E_X(n2 ℓ2_j2; Γ_X) + δ_X(n2 ℓ2_j2) − E_X(n1 ℓ1_j1; Γ_X) − δ_X(n1 ℓ1_j1) ] / h

A8:
  ν_H(2S1/2 − 4P, centroid)
    ≐ { ( E_H(4P1/2; Γ_H) + δ_H(4P1/2) ) / 3 + 2 ( E_H(4P3/2; Γ_H) + δ_H(4P3/2) ) / 3
        − E_H(2S1/2; Γ_H) − δ_H(2S1/2) } / h

B1–B25:       δ_X(nℓ_j) ≐ δ_X(nℓ_j)

C1, C3, C5:   ΔE_LS(μX) ≐ E_0X + E_2X r_N² + δ_th(μX)

C2, C4, C6:   δE_LS(μX) ≐ δ_th(μX)
```

**[note]** The C rows of Table XVII use a different notation from Eq. (66): `E_0X` there corresponds to
`E_QED(X) + E_NS(X)` and `E_2X` to `𝒞_X`. The B row is printed with δ_X(nℓ_j) on both sides; the text (§9)
has δ_X(L) ≐ δ_th(X,L). For A26, A27, A29 the interval is written (2P1/2–2S1/2), so by the
rule "E(second) − E(first)" the positive number is E(2S1/2) − E(2P1/2).

### 10.4 Treatment in the adjustment (C22 Sec. XV.A)

source: arXiv:2409.03787v1, Sec. XV.A

"The 79 adjusted constants used in the observational equations for the 133 input data …. The degrees of
freedom for adjustments with this dataset is ν = N − M = 133 − 79 = 54. For the initial least-squares
adjustment without expansion factors, χ² = 109.6, p(109.6|54) = 0.001 %, and R_B = 1.42. This large value of
χ² is mainly due to the following eight input data, each with a normalized residual greater than 2: In Table
XI, data A12 through A15 and A22 and A23 …; and in Table XXV, data D3 and D4 …. The residuals of these eight
data are 3.1, 2.5, 2.5, 3.1, 2.7, 3.4, −2.3, and 4.7, respectively."

"The expansion factors of the uncertainties of the data to reduce these residuals to 2 or less are: (i) 1.7 for
the 29 measured transition energies in Table XI (A1 through A29) and the 25 additive corrections to the
theoretical expressions for the transitions in Table XII (B1 through B25); (ii) 1.7 for the six muonic H, D,
and ⁴He⁺ Lamb-shift data in Table XIV (C1 through C6); and (iii) 2.5 for the six data related to the
determination of α …. The expansion factor 1.7 is applied to the uncertainties of all the data in Tables XI
and XII to maintain their original relative weights and correlations and is also applied to the six muonic
atom Lamb-shift data for the same reason."

"when the same expansion factor is applied to the a priori assigned uncertainties of both members of a
correlated pair of input data …, its square is also applied to their covariance so that their correlation
coefficient is unchanged."

Final adjustment: "χ² = 44.2, p(44.2|54) = 0.83, and R_B = 0.90".

Self-sensitivity (Sec. XVI.C.3): S_c of A12–A15 is "0.08 %, 0.04 %, 0.05 %, and 0.07 %"; of A22 "0.28 %"; of
A23 "1.8 %".

### 10.5 Which data determine R∞, r_p, r_d (C22 Sec. IV.B)

source: arXiv:2409.03787v1, Table XVI, Eq. (69), Sec. IV.B

C22 Table XVI — "Results of various least-squares adjustments."

| Constant | Complete | No muonic atom data | No electronic atom data |
|---|---|---|---|
| R∞/m⁻¹ | 10 973 731.568 157(12) [1.1 × 10⁻¹²] | 10 973 731.568 276(44) [3.9 × 10⁻¹²] | Not applicable |
| r_p/fm | 0.840 75(64) [7.6 × 10⁻⁴] | 0.8529(43) [51 × 10⁻⁴] | 0.840 60(66) [7.8 × 10⁻⁴] |
| r_d/fm | 2.127 78(27) [1.3 × 10⁻⁴] | 2.1326(17) [8.1 × 10⁻⁴] | 2.126 43(133) [6.2 × 10⁻⁴] |
| r_α/fm | 1.6785(21) [12 × 10⁻⁴] | No data available | 1.6785(21) [12 × 10⁻⁴] |

"(i) … Including the muonic data lowers the value of R∞ by 2.7 times the uncertainty of the value that results
when the muonic data are omitted and reduces the uncertainty of that value of R∞ by a factor of 3.5."

"(ii) … For both r_p and r_d the H-D alone value exceeds the muonic value by 2.8 σ".

On the isotope shift: "the isotope shift in electronic atoms (item A5 in Table XI) provides a link between the
deuteron and proton radii which translates to a link between the muonic hydrogen and muonic deuterium theory.
… This phenomenon has been confirmed by running the complete least-squares adjustment with the exclusion of
the electronic isotope-shift measurement. The result is r_d = 2.1266(13) with u_r = 6.1 × 10⁻⁴. … without the
isotope shift data, the electronic-only value for the deuteron radius is r_d = 2.1362(63) with u_r =
29 × 10⁻⁴."

"The deuteron-proton squared-radius difference r_d² − r_p² is somewhat constrained by the μH and μD Lamb-shift
measurements, but mainly by the measurement of the isotope shift of the 1S−2S transition in H and D by Parthey
et al. (2010), item A5 in Table XI. The 2022 CODATA value is

```
r_d² − r_p² = 3.820 36(41) fm²                                               (69)
```
"

**CHECK (typos in C22):** Sec. I.B.4 quotes the no-muonic proton radius as "0.8529(13) [51 × 10⁻⁴]", Table XVI
has 0.8529(43); the relative uncertainty 51 × 10⁻⁴ matches (43). Table XVI prints the r_α complete-adjustment
relative uncertainty as "[12×10]⁻⁴". Table XXXVIII lists u_r(r_p) = 7.7 × 10⁻⁴ where Tables XVI and XXXIII
have 7.6 × 10⁻⁴.

### 10.6 Correlation coefficients among R∞, r_p, r_d

Not in C22. From the NIST constants web site, pages labelled "Source: 2022 CODATA", retrieved 2026-12-06:

| Pair | r |
|---|---|
| R∞, r_p | 0.51503 |
| R∞, r_d | 0.60917 |
| r_p, r_d | 0.92816 |
| R∞, α | 0.00125 |
| r_p, α | 0.00010 |
| r_d, α | 0.00036 |
| R∞, m_p/m_e | 0.04138 |
| R∞, r_α | 0.00000 |

### 10.7 2022 recommended values an implementer needs

source: arXiv:2409.03787v1, Table XXXIII ("The CODATA recommended values of the fundamental constants … based
on the 2022 adjustment")

| Quantity | Symbol | Value | u_r |
|---|---|---|---|
| fine-structure constant | α | 7.297 352 5643(11) × 10⁻³ | 1.6 × 10⁻¹⁰ |
| inverse fine-structure constant | α⁻¹ | 137.035 999 177(21) | 1.6 × 10⁻¹⁰ |
| Rydberg frequency α² m_e c²/2h = E_h/2h | c R∞ | 3.289 841 960 2500(36) × 10¹⁵ Hz | 1.1 × 10⁻¹² |
| Rydberg constant | R∞ | 10 973 731.568 157(12) m⁻¹ | 1.1 × 10⁻¹² |
| electron–muon mass ratio | m_e/m_μ | 4.836 331 70(11) × 10⁻³ | 2.2 × 10⁻⁸ |
| muon–electron mass ratio | m_μ/m_e | 206.768 2827(46) | 2.2 × 10⁻⁸ |
| electron–proton mass ratio | m_e/m_p | 5.446 170 214 889(94) × 10⁻⁴ | 1.7 × 10⁻¹¹ |
| proton–electron mass ratio | m_p/m_e | 1836.152 673 426(32) | 1.7 × 10⁻¹¹ |
| electron–deuteron mass ratio | m_e/m_d | 2.724 437 107 629(47) × 10⁻⁴ | 1.7 × 10⁻¹¹ |
| deuteron–electron mass ratio | m_d/m_e | 3670.482 967 655(63) | 1.7 × 10⁻¹¹ |
| reduced Compton wavelength ħ/m_e c = α a_0 | ƛ_C | 3.861 592 6744(12) × 10⁻¹³ m | 3.1 × 10⁻¹⁰ |
| proton rms charge radius | r_p | 8.4075(64) × 10⁻¹⁶ m | 7.6 × 10⁻⁴ |
| deuteron rms charge radius | r_d | 2.127 78(27) × 10⁻¹⁵ m | 1.3 × 10⁻⁴ |

**[note]** `m_e c²/h = 2 c R∞ / α²` converts the dimensionless level formulas to frequency.

---

## 11. Numerical cross-check table: YPP, contributions to the 1S, 2S, 2P1/2 Lamb shift

C22 has no such table (§0). The table below is from **YPP** (arXiv:1809.00462v3), 7th table in the source
(label `tab:EL`), Sec. "Numerical results". It is the review C22's nuclear section and two-loop remainder are
built on, but it predates C22 and uses different inputs and a different split of terms, so read §11.2
before comparing.

### 11.1 The table

source: arXiv:1809.00462v3, table `tab:EL` (Table 7 by order of appearance)

Caption: "Individual contributions to the Lamb shift E_L, in MHz. Abbreviations are as follows: "SE" is the
one-loop self-energy, "Ue" is the Uehling one-loop vacuum polarization, "WK" is the Wichmann-Kroll one-loop
vacuum-polarization, "Ue(μhad)" is the Uehling muon and hadronic vacuum polarization, "SESE" is the two-loop
self-energy, "SEVP" is the electron self-energy with vacuum-polarization insertions, "VPVP" is the two-loop
vacuum-polarization, "QED(ho)" is the three-loop QED correction, "RRM" is the relativistic reduced mass
correction (see text), "REC" is the recoil correction E_REC, "REC(ho)" is the sum of higher-order recoil
corrections E_REC,2, E_REC,hfs, and E_RREC, "FNS" is the leading-order fns correction E_nucl^(4), "NUCL5" is
the (Zα)⁵ nuclear correction E_nucl^(5), "NUCL6" is the (Zα)⁶ nuclear correction E_nucl^(6), "FNS(rad)" is
the radiative fns correction E_fns,rad, "NSE" is the nuclear self-energy correction E_NSE."

**Z = 1, ¹H, R_C = 0.840 87(39) fm, M/m = 1 836.152 673 346(81)** — all values in MHz

| Term | 1S | 2S | 2P1/2 |
|---|---|---|---|
| SE | 8 396.453 556(1) | 1 072.958 455 | −12.858 661(1) |
| Ue | −215.170 186 | −26.897 303 | −0.000 347 |
| WK | 0.002 415 | 0.000 302 | 0 |
| Ue(μhad) | −0.008 48(8) | −0.001 06(1) | 0 |
| SESE | 2.335 0(13) | 0.292 48(16) | 0.027 253(4) |
| SEVP | 0.288 39(16) | 0.036 015(20) | −0.001 241 |
| VPVP | −1.895 224 | −0.236 911 | −0.000 003 |
| QED(ho) | 0.001 83(96) | 0.000 23(12) | −0.000 216 |
| RRM | −12.765 917 | −1.633 931 | 0.011 741 |
| REC | 2.402 830 | 0.340 469 | −0.016 656 |
| REC(ho) | 0.013 16(74) | −0.003 227(92) | −0.001 335(4) |
| FNS | 1.107 6(10) | 0.138 45(13) | 0 |
| NUCL5 | −0.000 109(1) | −0.000 014 | 0 |
| NUCL6 | 0.001 07(39) | 0.000 140(49) | 0.000 001 |
| FNS(rad) | −0.000 135(1) | −0.000 017 | 0 |
| NSE | 0.004 63(16) | 0.000 585(20) | 0.000 001(20) |
| **Total** | **8 172.770 4(18)(10)** | **1 044.994 66(23)(13)** | **−12.839 463(21)(0)** |

**Z = 2, ⁴He⁺, R_C = 1.6810(40) fm, M/m = 7 294.299 541 36(24)** — all values in MHz

| Term | 1S | 2S | 2P1/2 |
|---|---|---|---|
| SE | 111 054.170 69(1) | 14 257.035 60(2) | −204.794 17(2) |
| Ue | −3 415.099 45 | −426.952 77 | −0.022 109 |
| WK | 0.152 06 | 0.019 01 | 0.000 002 |
| Ue(μhad) | −0.135 7(12) | −0.016 97(15) | 0 |
| SESE | 32.569(64) | 4.095 9(80) | 0.440 50(25) |
| SEVP | 4.956 8(88) | 0.617 9(11) | −0.020 086 |
| VPVP | −30.047 28 | −3.756 393(1) | −0.000 210 |
| QED(ho) | 0.029(31) | 0.003 6(38) | −0.003 468 |
| RRM | −41.915 19 | −5.393 65 | 0.046 950 |
| REC | 17.676 28 | 2.533 38 | −0.130 835 |
| REC(ho) | −0.121(10) | −0.020 0(13) | 0.000 549 |
| FNS | 70.82(34) | 8.853(42) | 0 |
| NUCL5 | −0.034 6(32) | −0.004 33(40) | 0 |
| NUCL6 | 0.152 0(35) | 0.020 66(43) | 0.000 354 |
| FNS(rad) | −0.017 43(39) | −0.002 179(50) | 0.000 007 |
| NSE | 0.018 75(65) | 0.002 372(82) | 0.000 005(82) |
| **Total** | **107 693.18(7)(34)** | **13 837.035(9)(42)** | **−204.482 51(26)(0)** |

YPP text on the table: "The results for the QED and the leading fns correction are presented in the nonrecoil
limit (i.e., with m_r → 1). The contribution due to the reduced mass in all formulas is summed up and tabulated
separately as the relativistic reduced mass (RRM) correction. The uncertainty of the fns correction is due to
the uncertainty of the nuclear charge radius R_C, whose values are specified in the table. The total results
for the Lamb shift E_L are given with two uncertainties. The first one is the theoretical uncertainty, whereas
the second one comes from the uncertainty of the nuclear charge radius."

YPP inputs for this table (Sec. "Numerical results"): "R_p = 0.84087(39) fm and R_d = 2.12562(78) fm",
"c R∞ = 3 289 841 960 248.9(3.0) kHz" (YPP Eq. (66)), "α = 1/137.035 999 139(31)" (YPP Eq. (67)).

Transition energies from YPP's 8th table (label `tab:energy`, "Theoretical transition energies of light
hydrogen-like atoms (in GHz), in comparison with available experimental results"), H and D rows only:

| Z | Atom | R_C [fm] | M/m | 2S–1S (GHz) | 2S–2P1/2 (GHz) |
|---|---|---|---|---|---|
| 1 | ¹H | 0.84087(39) | 1 836.152 673 346(81) | 2 466 061.413 1869(18)(10) | 1.057 834 12(23)(13); expt 1.057 847(9)ᵃ |
| 1 | ²D | 2.12562(78) | 3 670.482 967 85(13) | 2 466 732.407 5345(17)(52) | 1.059 219 91(21)(65) |

ᵃ "Experiment by Lundeen and Pipkin; the original result is shifted by 1.88 kHz due to the off-diagonal hfs
correction, in order to comply with the present definition of the Lamb shift". "The first [uncertainty] is the
theoretical uncertainty, whereas the second one is induced by uncertainties of nuclear radii and masses. The
uncertainty due to the Rydberg constant R∞ is not included." YPP's R∞ was itself derived from the H 1S–2S
measurements, so the H 2S–1S entry is not an independent prediction.

### 11.2 YPP definitions needed to use the table against the C22 formulas

source: arXiv:1809.00462v3; YPP equation numbers by count, labels in backticks. YPP uses units m = ħ = c = 1
(m = electron mass, M = nuclear mass); "to convert any energy correction in relativistic units to arbitrary
units, it is sufficient to multiply it by 2𝓡/α², where 𝓡 = h c R∞".

```
E_njl = E_D + E_M + E_L                                              YPP (2)  `eq1a`

E_D = sqrt(1 − (Zα)²/N²) − 1                                         YPP (3)  `eq2`
N   = sqrt( (n_r + γ)² + (Zα)² ),  γ = sqrt(κ² − (Zα)²),  n_r = n − |κ|,
      κ = (l − j)(2j + 1)                                            YPP (4)  `eq:N`

E_M = (m/M) (Zα)²/(2N²) − (m/M)² [(Zα)²/(2n²)] (m_r/m)               YPP (5)  `eq3`
```

**[note]** YPP's E_D is the binding energy with the rest mass subtracted, so it is negative; the first term of
E_M is positive. Expanding, E_D + E_M = −(m_r/m)(Zα)²/(2n²) + O((Zα)⁴). YPP Eq. (6) prints the nonrelativistic
limit as "E_D + E_M = (m_r/m)(Zα)²/(2n²) + …", i.e. without the minus sign. Using Eqs. (3)–(5) exactly as
printed reproduces YPP's totals (§13), so the slip is in Eq. (6) only.

YPP on the difference from CODATA's E_M: "Our choice of E_M (and, therefore, our definition of the Lamb shift
E_L) … differs slightly from the popular definition based on the Barker-Glover formula and, as a consequence,
from the definition of the CODATA review …. Both definitions are equivalent through orders (m/M)(Zα)^{2+n}
and (m/M)^{2+n}(Zα)², with n ≥ 0. The difference is that our present definition of Eq. (5) does not contain
any contribution of order (m/M)²(Zα)⁴ (which depends on the nuclear spin) or any spurious higher-order terms.
The correction of order (m/M)²(Zα)⁴ is included into the Lamb shift; it is given by the first line of
Eq. (41)."

Recoil terms of the table:

```
E_REC = (m/M) [(Zα)⁵/(π n³)] [ (m_r/m)³ ln(Zα)^-2 D51 + (m_r/m)³ D50
                               + (Zα) D60 + (Zα)² G_REC(Zα) ]        YPP (36) `rec:1`

D51 = (1/3) δ_ℓ0
D50 = −(8/3) ln k_0 + (14/3) [ 1 − 1/42 − 1/(2n) + ln(2/n) + ψ(n+1) − ψ(1) ] δ_ℓ0
      − (7/3) [l(l+1)(2l+1)]^-1 (1 − δ_ℓ0)
D60 = (4 ln 2 − 7/2) π δ_ℓ0 + 2π [3 − l(l+1)/n²] [(4l² − 1)(2l + 3)]^-1 (1 − δ_ℓ0)
      (YPP table `tab:rec`; numerical values 1S, 2S, 2P1/2:
       D50 = 2.165 899 582, 2.890 835 841, −0.308 844 332;
       D60 = −2.285 229 926, −2.285 229 926, 1.047 197 551)

G_REC(Z=1): 9.720(3) (1S), 14.899(3) (2S), 1.509 7(2) (2P1/2)       (YPP table `tab:rec:ho`)

E_REC,2 = (m/M)² [(Zα)⁴/n³] [ 3/(4n) − 1/(2l+1) + (1/2) δ_ℓ0 δ_{I,1/2}
                              − (Zα) (2/π) (1 + (m/M) ln(m/M)) δ_ℓ0 ]   YPP (41) `rec:3`

E_REC,hfs(nP) = (m/m_p)² [α² (Zα)²/n³] (μ/μ_N)² [2I(I+1)/81] (−1)^{j+1/2} δ_ℓ1   YPP (42) `rec:4`

E_RREC = (m/M) (m_r/m)³ [α (Zα)⁵/(π² n³)] δ_ℓ0
         × [ 6ζ(3) − 2π² ln 2 + 35π²/36 − 448/27 + (2/3) π (Zα) ln²(Zα)^-2 ]   YPP (43) `rec:2`

E_NSE = (m/M)² [4 Z (Zα)⁵ / (3π n³)] [ ln( M/(m (Zα)²) ) δ_ℓ0 − ln k_0(n,l) ]      YPP (65) `nse`
```

"This correction [E_REC,hfs] shifts the 2P1/2 centroid energy by −1.88 kHz for hydrogen, by −0.47 kHz for
deuterium …. We note that this correction was not included in the definition of the energy levels in the
CODATA review".

Row-by-row mapping onto C22 **[note — transcriber's reading, not stated in either paper]**:

| YPP row | C22 counterpart | Known differences |
|---|---|---|
| SE | Eq. (35) with m_r → m_e, ℒ → ln(Zα)^-2 | YPP G_SE(2P1/2, Z=1) = −0.973 45(19); C22 Table VII has −0.973 50(20) |
| Ue | Eqs. (37), (39) with m_r → m_e | same G_VP^(1) values as C22 Table VIII (YPP "G_Ueh" at Z = 1: −0.618 724, −0.808 872, −0.064 006) |
| WK | Eqs. (37), (40), (41) | YPP uses numerical G_WK(Z=1) = 0.055 721 (1S, 2S), 0.000 002 (2P1/2); C22 uses the two-term expansion (41) and nothing for ℓ > 0 |
| Ue(μhad) | Eqs. (42) + (43) | — |
| SESE + SEVP + VPVP | Eq. (44) | YPP uses G_QED2 totals −75.9(12.6) − 12.9(1.6) − 2.76(2) (1S), −61.2(12.6) − 11.3(1.6) − 3.37 (2S); C22 uses B60 and B71 of Table X in Eq. (46); B61 light-by-light term differs (§5 note) |
| QED(ho) | Eq. (47) | YPP: C50 = ±30 δ_ℓ0 with zero central value, no C63/C61(nS); C22: C50 = −3.3(10.5) |
| RRM | the (m_r/m_e) factors and ℒ inside Eqs. (35), (37), (44), (47), (50) | C22 never separates this |
| REC | E_S (32) + E_R (34) | C22's E_S is to all orders in m_e/m_N; YPP's E_REC is first order with (m_r/m)³ on D51, D50, and puts the (m/M)² remainder into E_REC,2 |
| REC(ho) | part of E_M (30)/(31) [the (m/M)²(Zα)⁴ piece], part of E_S, and E_RR (63) | C22 has no E_REC,hfs |
| FNS | Eq. (50) with m_r → m_e | — |
| NUCL5 | Eq. (51) | same r_pF |
| NUCL6 | Eqs. (56) + (57) | — |
| FNS(rad) | Eqs. (60) + (61)/(62) | P-state formula differs (C22 says YPP Eq. (64) has a typo) |
| NSE | Eq. (64) | — |

Because the recoil split differs, compare **sums**: `E_D + E_M + E_L` of YPP against the C22 total, or the
QED, nuclear and NSE rows one by one. See §13 for what such a comparison gave.

---

## 12. Differences between CODATA 2018 (C18) and CODATA 2022 (C22) that affect an implementer

Established by reading C18 Sec. VII (publisher PDF via `pdftotext`) next to the C22 source.

1. **B61(nS), light-by-light part**: C18 `−43/36 + 133π²/864` (Czarnecki and Szafron 2016); C22
   `−43/36 + 709π²/3456` (Szafron et al. 2019).
2. **C50**: C18 "C50 = 0 with uncertainty 30 δ_ℓ0 of type u_0"; C22 `C50 = −3.3(10.5) δ_ℓ0`.
3. **Four-photon term**: C18 "expected to be negligible"; C22 "negligible …, as shown by Laporta (2020)".
4. **Reduced-mass factors** are written into the C22 formulas (`(m_r/m_e)³` prefactors, `m_e/m_r` in A40, B40,
   C40, ℒ in place of ln(Zα)^-2). C18 printed the formulas without them and stated the rule in prose. Same
   physics.
5. **Recoil**: C18 names `D60` and writes `G_REC(x) = D72 ln²(x^-2) + D71 ln(x^-2) + D70 + ···` with
   `D72 = −11/(60π) δ_ℓ0`; C22 writes the D60 terms out inside Eq. (34) and quotes only the leading logarithm.
   Same numbers (Table VI = C18 Table III). C22 has the undefined `E_R^{(1)}` (§2).
6. **Unchanged**: Dirac/mass terms, E_S, self-energy coefficients and G_SE table, VP, B40, B50, B63, B62, B72,
   B71, B60/B71 table, C40, C63, C62, C61, and the **entire nuclear size/polarizability section** (r_pF, r_nF,
   E_pol values, Eqs. (49)–(62)), radiative recoil, nucleus self energy, and the δ_X(nℓ_j) table. [B72, B71(nP)
   and C62 are printed with different-looking fractions in C18, e.g. `−139/48 + 4 ln 2/3 − 5/72` versus
   `−427/144 + 4 ln 2/3`; they are equal.] The YPP-based ordering of nuclear effects by powers of α was
   already adopted in C18; it is not new in C22.
7. **Data**: C22 replaces Yost et al. (2016) 1S–3S by Grinin et al. (2020) (A9), drops Arnoult et al. (2010)
   1S–3S, adds Brandt et al. (2022) 2S–8D5/2 (A23). Labels A8, A9, A22, A23 and A26–A28 are therefore **not**
   the same items as in C18 (C18: A8 = Yost 1S–3S, A9 = Beyer 2S–4P, A22 = Arnoult, A23 = Fleurbaey,
   A26 = Hagley, A27 = Newton, A28 = Lundeen). All values that appear in both tables are unchanged.
8. **Muonic theory**: C22 uses Pachucki et al. (2024) coefficients (Table XV) and adds μ⁴He⁺; **electron
   scattering radii are no longer input data**; the expansion factor on the H and D data is 1.7 in C22
   (applied to all A, B and C data), where C18 states "the 1.6 expansion factor applied to these data".

---

## 13. Transcription sanity check (transcriber's own calculation, not from any paper)

Purpose: catch transcription errors. The formulas of §§1–8 were typed into a throw-away script, cross-read
line by line against the code blocks of this file, and evaluated for hydrogen 1S, 2S and 2P1/2. The script is
not kept in the repo.
Nothing in this section is a statement by CODATA or YPP.

**Check A — against the YPP table of §11.1.** Inputs as YPP: α⁻¹ = 137.035 999 139, M/m = 1836.152 673 346,
c R∞ = 3 289 841 960 248.9 kHz, R_p = 0.840 87 fm; to imitate YPP, the B61 light-by-light term was set to the
C18/YPP form `−43/36 + 133π²/864` and C50 to 0. QED and FNS rows are in the nonrecoil limit (m_r → m_e,
ℒ → ln(Zα)^-2); "RRM" is the sum of the differences to the full-mass evaluation.

| YPP row | computed from (C22 Eq.) | 1S (MHz) | YPP 1S | 2S (MHz) | YPP 2S | 2P1/2 (MHz) | YPP 2P1/2 |
|---|---|---|---|---|---|---|---|
| SE | (35), (36), Tables V, VII | 8396.453 556 | 8396.453 556 | 1072.958 455 | 1072.958 455 | −12.858 662 | −12.858 661 |
| Ue | (37), (39), Table VIII | −215.170 186 | −215.170 186 | −26.897 303 | −26.897 303 | −0.000 347 | −0.000 347 |
| WK | (40), (41) | 0.002 413 | 0.002 415 | 0.000 302 | 0.000 302 | 0 | 0 |
| Ue(μhad) | (42), (43) | −0.008 483 | −0.008 48 | −0.001 060 | −0.001 06 | 0 | 0 |
| SESE+SEVP+VPVP | (44)–(46), Tables IX, X | 0.728 173 | 0.728 166 | 0.091 590 | 0.091 584 | 0.026 008 | 0.026 009 |
| QED(ho) | (47), (48) | 0.001 825 | 0.001 83 | 0.000 228 | 0.000 23 | −0.000 216 | −0.000 216 |
| RRM | mass factors in (35)–(62) | −12.765 917 | −12.765 917 | −1.633 931 | −1.633 931 | 0.011 741 | 0.011 741 |
| FNS | (50) | 1.107 565 | 1.107 6 | 0.138 446 | 0.138 45 | 0 | 0 |
| NUCL5 | (51), (52) | −0.000 109 | −0.000 109 | −0.000 014 | −0.000 014 | 0 | 0 |
| NUCL6 | (56), (57), (59) | 0.001 069 | 0.001 07 | 0.000 140 | 0.000 140 | 0.000 001 | 0.000 001 |
| FNS(rad) | (60), (61), (62) | −0.000 135 | −0.000 135 | −0.000 017 | −0.000 017 | 0.000 000 | 0 |
| NSE | (64) | 0.004 618 | 0.004 63 | 0.000 584 | 0.000 585 | 0.000 001 | 0.000 001 |
| REC | YPP (36) as transcribed in §11.2 | 2.402 830 | 2.402 830 | 0.340 469 | 0.340 469 | −0.016 656 | −0.016 656 |
| REC(ho) | YPP (41) + (42) + (43) | 0.013 179 | 0.013 16 | −0.003 224 | −0.003 227 | −0.001 335 | −0.001 335 |

The rows agree to a few 10⁻⁶ MHz, except: FNS 1S (YPP prints four decimals), NSE (12 Hz for 1S; C22 Eq. (64)
has m_r³/m_N², YPP Eq. (65) has (m/M)², a relative difference of about 3 m_e/m_p, and YPP prints three
significant digits), the two-photon sum (7 Hz; B60 and
B71 of Table X are rounded) and REC(ho) 1S (19 Hz, unexplained, below YPP's stated uncertainty of 0.74 kHz).
The value μ_p/μ_N = 2.792 8473 used for the 2P1/2 REC(ho) row is not from any of the sources above.

**Totals.** [sum of all C22 terms, Eqs. (30), (32), (34), (35), (37), (42), (43), (44), (47), (50), (51),
(56), (57), (60)–(64)] minus [YPP E_D + E_M, Eqs. (3)–(5), evaluated with 60-digit arithmetic], compared with
YPP's total Lamb shift:

| State | computed (MHz) | YPP total E_L (MHz) | difference |
|---|---|---|---|
| 1S | 8172.770 364 | 8172.770 4(18)(10) | −0.000 036 |
| 2S | 1044.994 665 | 1044.994 66(23)(13) | +0.000 005 |
| 2P1/2 | −12.837 592 | −12.839 463(21)(0) | +0.001 871 |

The 2P1/2 difference is YPP's off-diagonal hyperfine term E_REC,hfs (−1.88 kHz for hydrogen), which C22 does
not include. With YPP's inputs the C22 formulas give ν_H(1S–2S) = 2 466 061 413 186.96 kHz; YPP's table has
2 466 061.413 1869(18)(10) GHz. So the C22 split of mass and recoil terms (Eqs. (30), (32), (34), (63)) and the
YPP split (E_M, REC, REC(ho), RRM) do add up to the same total, as both papers say.

This also settles two of the readings flagged above: Eq. (60) without a factor 1/π reproduces YPP's FNS(rad)
row, and YPP's E_D + E_M must be taken as E_D (negative) plus E_M exactly as printed in YPP Eq. (5); the
right-hand side of YPP Eq. (6) is then missing an overall minus sign.

**Check B — effect of the 2022 changes.** Same inputs, but with the C22 B61 (`709π²/3456`) and
C50 = −3.3: the totals move by +0.39 kHz (1S) and +0.05 kHz (2S); ν_H(1S–2S) moves by −0.35 kHz.

**Check C — 2022 recommended constants.** With α⁻¹, c R∞, m_p/m_e, r_p of §10.7 and all δ_th = 0, the formulas
give ν_H(1S1/2–2S1/2) = 2 466 061 413 187.76 kHz (measured A6: …187.035(10), A7: …187.018(11); difference
about 0.7 kHz, inside the theoretical uncertainty of §9) and E(2S1/2) − E(2P1/2) = 1 057 832.27 kHz (A29:
1 057 829.8(3.2)). The adjustment absorbs such differences in the adjusted δ_th(X,L), whose values the paper
does not list.

**Rough uncertainty budget for δ_H(1S)** (kHz, 1S hydrogen, from the uncertainty assignments collected in §9):
B60 u_0 9.3 → 0.936; C50 → 0.961 (if ±30, as C18) or 0.336 (if ±10.5, as C22); radiative recoil u_0 → 0.739;
E_pol^(6)(H) → 0.393; nucleus self energy → 0.161; B71 → 0.087; μ/hadronic VP → 0.076; radiative recoil u_n →
0.074; B60 u_n → 0.030; C61 → 0.023; r_pF → 0.013; the rest below 0.002. Root sum of squares: **1.60 kHz with
the C18 value of u(C50), 1.32 kHz with the C22 value.** Table XII prints 1.6 kHz. This is the basis of the
CHECK in §9.

Not checked numerically: deuterium (Eqs. (31), (53)–(55), (58)), all states with n ≥ 3 and ℓ = 2, the
P3/2 entries, Eq. (62) beyond the size of the 2P1/2 value, and the covariance rules of §9.
