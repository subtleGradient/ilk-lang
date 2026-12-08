"""Viola–Seaborg (Sobiczewski 1989) and Royer (2000) α partial half-lives."""
import math

from common import HERE, measured_properties, measured_value, observed_branch, write_csv

VS_SOURCE = "Sobiczewski-Patyk-Cwiok-1989"
ROYER_SOURCE = "Royer-2000"
# (Z % 2, N % 2). Royer's coefficients multiply (1, A^(1/6)*sqrt(Z), Z/sqrt(Q)).
HINDRANCE = {(0, 0): 0.0, (0, 1): 1.066, (1, 0): 0.772, (1, 1): 1.114}
ROYER = {
    (0, 0): (-25.31, -1.1629, 1.5864),
    (0, 1): (-26.65, -1.0859, 1.5848),
    (1, 0): (-25.68, -1.1423, 1.5920),
    (1, 1): (-29.48, -1.1130, 1.6971),
}


def alpha_logs(z, n, q_mev):
    parity = (z % 2, n % 2)
    a, b, c = ROYER[parity]
    root_q = math.sqrt(q_mev)
    vs = (1.66175 * z - 8.5166) / root_q - 0.20228 * z - 33.9069 + HINDRANCE[parity]
    royer = a + b * (z + n) ** (1 / 6) * math.sqrt(z) + c * z / root_q
    return vs, royer


def rows():
    cards = measured_properties({"q_alpha", "half_life", "branch[A]"})
    for card_id, props in cards.items():
        parts = card_id.split("-")
        if len(parts) != 3:  # AME Qα is defined for ground-state masses only.
            continue
        q = props.get("q_alpha")
        life = props.get("half_life")
        branch = props.get("branch[A]")
        if not (observed_branch(branch) and measured_value(q) and measured_value(life)):
            continue
        if {"upper_limit", "lower_limit"}.intersection(life["flags"].split(";")):
            continue
        z, n = map(int, parts[1:])
        q_mev = float(q["value"]) / 1000
        if q_mev <= 0:
            continue
        vs, royer = alpha_logs(z, n, q_mev)
        partial = (
            f"{100 * float(life['value']) / float(branch['value']):.9g}"
            if branch["value"] != "?" and "lower_limit" not in branch["flags"].split(";") else ""
        )
        yield (card_id, z, n, z + n, q["value"], q["unc"], q["source_id"], life["value"],
               life["unc"], life["flags"], branch["value"], branch["unc"], branch["flags"],
               life["source_id"], partial, f"{vs:.7f}", VS_SOURCE, f"{royer:.7f}", ROYER_SOURCE)


def main():
    write_csv(
        HERE / "alpha_decay.csv",
        "card_id Z N A q_alpha_keV q_alpha_unc_keV q_source total_half_life_s total_half_life_unc_s "
        "half_life_flags alpha_pct alpha_pct_unc alpha_branch_flags decay_source nominal_alpha_half_life_s "
        "vs_log10_half_life_s vs_source royer_log10_half_life_s royer_source",
        sorted(rows(), key=lambda row: row[1:3]),
    )


if __name__ == "__main__":
    main()
