# ¹⁰He: NUBASE2020 260 ys vs ENSDF width 0.3 MeV (≈ 1.5 zs)

Raised by the coordinator (follow-up to weird.md items 29–35).

## Question

NUBASE2020 gives T½ = 260(40) ys. ENSDF gives Γ = 300(200) keV, which converts to about 1.5 zs. Why are they a factor of about 6 apart?

## Sources

**ENSDF Adopted Levels** (J.H. Kelley, C.G. Sheu, J.L. Godwin et al., NP A745, 155 (2004), cut-off 31-Mar-2004):

```
 10HE  L 0.0         (0+)              300 KEV   200
 10HE2 L ISPIN=3 $ %N=100
 10HE cL E         |G: from {+10}Be({+14}C,{+14}O) (1994Os04).
```

**NUBASE2020.** `10He 49200 90 260 ys 40 0+ 07 1994 2n=100`. Remarks, verbatim:

```
10 He  D : most probably 2 neutron emitter from S2n=-1440(90) keV
10 He  T : from width=1.76(0.27) MeV, average 10Ko43=1.8(4) and 10Jo06=1.73(0.36),
10 He  T : the latter average of 1.11(0.76), assuming a single narrow resonance,
10 He  T : and 1.91(0.41), assuming two overlapping resonances; others:
10 He  T : width=2 MeV in 12Si07, 100-500 keV in 94Os04, <1.2 MeV in 94Ko16
```

## Arithmetic (ours)

With T½ = ħ ln 2 / Γ and ħ = 6.582119569 × 10⁻¹⁶ eV s:

- Γ = 300 keV gives 1.52 × 10⁻²¹ s (1.5 zs). The 1994 range of 100–500 keV gives 0.9–4.6 zs.
- Γ = 1.76 MeV gives 2.59 × 10⁻²² s = 259 ys, with a 15 % relative error, i.e. 40 ys. This reproduces NUBASE's **260(40) ys**.

## Verdict

**evaluation** (cut-off lag), high confidence.

- The ENSDF A=10 evaluation (2004) still adopts the 1994 width (NSR key 1994Os04) from ¹⁰Be(¹⁴C,¹⁴O).
- NUBASE2020 adopts the average of two 2010 measurements, 1.8(4) and 1.73(0.36) MeV, and lists the 1994 value under "others".
- The conversion is the same in both, and there is no transcription error. The factor of about 6 is the change in measured width.

Note that the 2010Jo06 value itself depends on the resonance model: 1.11 MeV for a single narrow resonance, 1.91 MeV for two overlapping ones.

## What the card data should do

- `half_life` on ¹⁰He: prefer NUBASE2020's 260(40) ys. Add flags `from_width` and `model_dependent_width`, and note "ENSDF (2004) Γ=0.3(2) MeV from 1994Os04, superseded".
- If an ENSDF width is shown, label it with its 2004 cut-off.
