# Penning-trap mass measurement (how most precise masses are measured)

An ion of charge q and mass m in a uniform magnetic field B circles at the **cyclotron frequency** ν_c = qB / (2πm). A Penning trap holds the ion with that magnetic field plus a weak electrostatic quadrupole field that confines it along the field axis. The ion's motion then splits into three eigenmotions, and ν_c is determined from them, for example through the sideband relation ν_c = ν₊ + ν₋ (reduced-cyclotron plus magnetron frequency).

B is never known well enough, so the experiment measures the **frequency ratio** between the ion of interest and a reference ion of well-known mass in the same field. The field cancels: m/m_ref = (q/q_ref)·(ν_c,ref / ν_c). The atomic mass then follows by adding back the missing electrons' masses and their binding energies.

Common detection methods:

- **TOF-ICR** (time-of-flight ion cyclotron resonance): the ion is excited and then ejected. Its flight time to a detector is shortest when the excitation is resonant with ν_c.
- **PI-ICR** (phase-imaging ICR): the phase of the ion's motion is imaged on a position-sensitive detector. It is faster than TOF-ICR and separates nearby states such as isomers.
- **FT-ICR / image-current** detection of single stored ions, used for the most precise measurements on stable ions.

Short-lived nuclides are produced at rare-isotope facilities and measured within milliseconds to seconds. AME2020 also uses other direct methods: storage-ring mass spectrometry (Schottky and isochronous modes) and multi-reflection time-of-flight (MR-TOF) spectrometers. AME combines all of these with the indirect Q-value data; see [ame-mass-evaluation](ame-mass-evaluation.md).

The card tables do not record which method contributed to a nuclide's mass. AME2020 lists that per input datum, and those lists are not in the files used here.
