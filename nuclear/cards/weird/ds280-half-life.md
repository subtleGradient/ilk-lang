# ²⁸⁰Ds: NUBASE2020 25(20) ms vs the 2021 event at 518 µs

Resolves [weird.md item 1](../samples/weird.md), and the ²⁸⁰Ds part of item 11. Card: [nuc-110-170](../dossiers/nuc-110-170.md).

## Question

What is NUBASE2020's 25(20) ms based on, and how should it sit next to the 2021 TASCA event?

## Sources

**NUBASE2020** (Kondev et al., CPC 45, 030001), table row: `280 Ds … 25 ms 20 0+ 19 … 1999 SF=100`. Remarks, verbatim:

```
280 Ds  I : the identification in 17Ka66 is tentative and it needs to be confirmed
280 Ds  T : symmetrized from 17Ka66=6.7(+31.9-3); others 01Og01-3 events at 6.93 s,
280 Ds  T : 14.3 s and 7.4 s yield 6.6(+9.0-2.4) s, but data were later reassigned
280 Ds  T : to the 293 Lv chain
```

**ENSDF** "ADOPTED LEVELS:TENTATIVE", Balraj Singh, NDS 156, 148 (2019), cut-off 31-Jan-2019:

```
280DS  L  0            0+                7 MS    +32-2                         ?
280DS2 L %SF AP 100
280DS cL T$6.7 ms {I+319-30} (2017Ka66) from one possible correlated event.
```

The ENSDF comment gives RIKEN chain #3, second interpretation: α1 10.66 MeV, Δt 4.1 ms (²⁹²Lv); escaped α, 9.0 ms (²⁸⁸Fl); escaped α, 282 ms (²⁸⁴Cn); then "E{-SF}=163 MeV, |Dt{-4}=9.6 ms, assigned to {+280}Ds". ENSDF also states that the first interpretation is simply SF of ²⁸⁴Cn. It also says the NUBASE2016 value of 11(6) s "is erroneous" because 2001Og01 was reassigned to ²⁹³Lv.

**2017Ka66.** Kaji et al., [J. Phys. Soc. Jpn. 86, 034201 (2017)](https://doi.org/10.7566/JPSJ.86.034201). Abstract: "A possible observation of an α-decay branch of ^284Cn populating the new spontaneously fissioning nucleus ^280Ds is discussed."

**Såmark-Roth et al.,** [PRL 126, 032503 (2021)](https://doi.org/10.1103/PhysRevLett.126.032503). Title "…Discovery of Ds280…". Abstract: "In one case, a Qα=9.46(1)-MeV decay from Cn284 into Ds280 was observed, with Ds280 fissioning after only 518 μs."

## Arithmetic (ours)

- NUBASE symmetrization (§3.3) of 6.7 (+31.9 −3.0) ms: m = 6.7 + 0.64 × 28.9 = 25.2 ms, σ = √(0.3634 × 28.9² + 31.9 × 3.0) = 20.0 ms → **25(20) ms**. This reproduces the table value exactly.
- Single-event maximum-likelihood T½ = ln 2 × t gives 6.65 ms for the 9.6 ms RIKEN event (matching ENSDF/Kaji's 6.7 ms), and **0.359 ms** for the 518 µs TASCA event.
- The Wikipedia figure of 360 µs is consistent with ln 2 × 518 µs. Its quoted errors were not traced.

## Verdict

**evaluation**, high confidence. NUBASE2020's 25(20) ms is the symmetrized form of **one tentative RIKEN event**: Δt = 9.6 ms, modal T½ 6.7 ms. The symmetrization moves the centre up by a factor of about 4. The 2021 event is outside the NUBASE2020 cut-off.

The 9.6 ms and 518 µs decay times are consistent with one exponential. For two independent draws from the same exponential, the chance that one is at least 18 times the other is 2/(1+18) ≈ 0.11 (our arithmetic). So these two times alone do not show that the RIKEN event was misassigned. The "factor 50" in weird.md compares a symmetrized mean with a single raw decay time, which overstates the tension.

The discovery-year difference (NUBASE 1999 vs FRIB 2021) follows from the same history. 1999 refers to the Dubna chain that was later reassigned to ²⁹³Lv, so the NUBASE2020 discovery year looks stale. That is our reading; NUBASE gives no remark on the year.

## Minor ENSDF inconsistency (low stakes)

The ²⁸⁰Ds L-record says `7 MS +32-2`, while its comment says 6.7 ms (+31.9 −3.0). A −3.0 lower error rounds to −3, not −2. NUBASE quotes −3. This is probably a rounding/typing slip in the 2019 ENSDF record; medium confidence.

## What the card data should do

- `half_life` on nuc-110-170: headline "1 event (2021): fission after 518 µs; 1 tentative event (2017): 9.6 ms". If a single number is needed, show NUBASE2020 25(20) ms with flags `nubase_symmetrized_few_event`, `tentative_identification` and `superseded_by_post_cutoff_data`.
- Do not average the two events into a "measured" value ourselves. If combined, label it as our derivation: with two events the ML estimate is ln 2 × (9.6 + 0.518)/2 ≈ 3.5 ms, with very wide errors.
- Discovery year: show both (NUBASE2020 1999, FRIB 2021), flag `discovery_year_disputed`, and prefer 2021 for "firm identification".
