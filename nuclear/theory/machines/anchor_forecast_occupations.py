"""The closed-shell forecast roster; occupations are inputs, not fitted levels."""

from dataclasses import dataclass

from anchor_slater import design_occupation


@dataclass(frozen=True)
class Nucleus:
    z: int
    n: int
    split: str
    remove_n: tuple = ()
    exposure: str = "calculator-unseen"

    @property
    def id(self):
        return f"nuc-{self.z}-{self.n}"

    @property
    def a(self):
        return self.z + self.n

    def occupation(self):
        return design_occupation(self.z), design_occupation(self.n, self.remove_n)


ROSTER = {
    "48Ca": Nucleus(20, 28, "dev"),
    "68Ni": Nucleus(28, 40, "lockbox"),
    "78Ni": Nucleus(28, 50, "holdout"),
    "90Zr": Nucleus(40, 50, "holdout"),
    "100Sn": Nucleus(50, 50, "lockbox"),
    "132Sn": Nucleus(50, 82, "dev"),
    "146Gd": Nucleus(64, 82, "dev"),
    "208Pb": Nucleus(82, 126, "holdout"),
    "40Ca": Nucleus(20, 20, "holdout", exposure="exposed"),
    "66Ni": Nucleus(28, 38, "lockbox", ((1, 1, 1),)),
    "206Pb": Nucleus(82, 124, "dev", ((2, 1, 1),)),
    "56Ni": Nucleus(28, 28, "lockbox", exposure="exposed; ordering only"),
}

# [heavier, lighter], in the units of the corresponding panel after division.
NEUTRON_PAIRS = {
    "68Ni S2n": ("68Ni", "66Ni", 1),
    "208Pb S2n": ("208Pb", "206Pb", 1),
    "Ca mean gain": ("48Ca", "40Ca", 8),
    "Sn mean gain": ("132Sn", "100Sn", 32),
}
