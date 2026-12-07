# Nuclear charge radius (rms)

The **rms charge radius** ⟨r²⟩^½ measures the size of the nucleus's charge (proton) distribution. Three families of experiments measure it.

1. **Elastic electron scattering.** Electrons scatter off the charge distribution. Dividing the measured cross section by the point-charge cross section gives the charge form factor F(q), whose slope at zero momentum transfer gives ⟨r²⟩: F(q) ≈ 1 − q²⟨r²⟩/6 + …. The method traditionally needs a stable or long-lived target; newer facilities scatter electrons off radioactive ions.
2. **Muonic-atom X-ray spectroscopy.** A negative muon is about 207 times heavier than an electron, so its atomic orbits lie much closer to the nucleus. The finite nuclear size shifts the muonic levels strongly, and the measured X-ray energies give the radius with little model dependence. The muonic hydrogen and helium Lamb-shift measurements are the most precise use of this method.
3. **Isotope shifts (optical, or electronic K X-rays).** Laser spectroscopy measures how an atomic transition shifts between two isotopes of the same element. After the mass shift is removed, the remaining field shift is proportional to the *change* δ⟨r²⟩ between the isotopes. The method works for short-lived isotopes but needs atomic field-shift and mass-shift factors. Absolute radii come from anchoring the isotope chain to isotopes measured by method 1 or 2.

**On the cards:**

- `charge_radius` (fm, 1σ) is the published rms column of I. Angeli and K.P. Marinova, *Table of experimental nuclear ground state charge radii: An update*, At. Data Nucl. Data Tables 99, 69–95 (2013). We use the IAEA electronic table frozen in [the atlas charge-radius census](../../atlas/charge-radii/README.md). The table combines all three methods but does not say which method fixed each row.
- `charge_radius_preliminary` is the table's separate preliminary column. It is never merged with the published one.
- The free neutron has a signed **mean-square** charge radius instead (`charge_ms_radius`, fm²).
- The 2013 table predates the CODATA 2018 and 2022 proton radius (0.8414 fm and 0.84075 fm). Its ¹H row (0.8783 fm) reflects the electronic-hydrogen and scattering value of that time. See `nuclear/data/refs.toml` for the newer values.
