# Existence status (ground-state cards)

This classification is ours, computed from NUBASE2020 (property `existence`, flag `derived_from=discovery_year`):

- **observed**: NUBASE2020 gives a discovery year.
- **estimated_only**: listed in AME2020/NUBASE2020 without a discovery year. Its mass and other properties come from systematics, and nobody had reported observing it by the evaluation's cut-off. 218 ground states are in this class.
- **unknown** (hatched cells on the map): not in the tables at all, so there is no card and no data.

Some ground-state cards exist only through later ENSDF data, e.g. nuclides reported after 2020. They have no `existence` row from NUBASE.

What these classes do not mean:

- They do not say a nuclide is bound. Several "observed" nuclides are particle-unbound resonances with negative S_n or S_p; see [separation-energies](separation-energies.md).
- They are not a drip line. Placing one beyond the measured masses needs a mass model, which would be a `conventional` or `derived` property.

NUBASE2020's own `EU` and `RN` codes (existence uncertain, reported non-existent) are kept separately as `nubase_existence_code`.
