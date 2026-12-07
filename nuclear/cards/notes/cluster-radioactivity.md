# Cluster radioactivity

Some heavy nuclei very rarely emit a fragment heavier than an α particle, such as ¹⁴C, ²³F, ²⁴Ne or ²⁸Mg, leaving a daughter near doubly-magic ²⁰⁸Pb. The branching ratios relative to α decay are tiny, about 10⁻⁹ to 10⁻¹⁶. Measuring them needs track detectors or magnetic spectrometers that can reject an enormous α background.

On cards, values in [NUBASE2020](https://www-nds.iaea.org/amdc/ame2020/nubase_4.mas20.txt) are given as percent of all decays:

| Card | Branch | Value |
|---|---|---|
| [²³¹Pa](../dossiers/nuc-91-140.md) | ²⁴Ne | 🍌 13.4(17) × 10⁻¹⁰ % |
| ²³¹Pa | ²³F | 🍌 9.9 × 10⁻¹³ % (one event) |
| [²²⁵Ac](../dossiers/nuc-89-136.md) | ¹⁴C | 🍌 5.3(13) × 10⁻¹⁰ % |
| ²²³Ra (on the ²³¹Pa chain) | ¹⁴C | 🍌 8.9(4) × 10⁻⁸ % |
| ²³⁷Np | ³⁰Mg | upper limit < 4 × 10⁻¹² % |

**Measurement example.** Price et al. collected about 2100 tracks from ²³¹Pa in phosphate glass detectors with σ_Z = 0.23 charge units. They found B(Ne/α) = (13.4 ± 1.7) × 10⁻¹², 2.2 times the earlier Tretyakova et al. value, plus one ²³F event. Models had predicted B(Ne/F) between 3 and 400; the measurement gave 1347 (+6440 −940), so ²³F is emitted *less* often relative to ²⁴Ne than any model predicted. The paper's "4σ" refers to the charge identification of that one event ([PRC 46, 1939 (1992)](https://doi.org/10.1103/PhysRevC.46.1939); see [pa231-cluster-branch](../weird/pa231-cluster-branch.md)).

**Theory.** Two families of models describe cluster decay. One is preformation plus tunnelling (α-decay-like). The other is super-asymmetric fission. Both reproduce the general trend, which follows a Geiger–Nuttall-like dependence on Q and the cluster charge, but they disagree by large factors on individual branches. Related: [decay modes](decay-modes.md), [fission](fission.md).
