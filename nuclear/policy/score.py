#!/usr/bin/env python3
"""UNRATIFIED working policy. Score normalized facts, not receipt files."""

import json
import sys
from decimal import Decimal, InvalidOperation
from fractions import Fraction


def number(value, *, bound=False):
    if value is None:
        return None
    if isinstance(value, bool) or not isinstance(value, (str, int, Decimal)):
        raise ValueError("use an exact decimal number")
    try:
        decimal = Decimal(value)
    except InvalidOperation as exc:
        raise ValueError("invalid decimal") from exc
    if not decimal.is_finite() or (bound and decimal < 0):
        raise ValueError("expected a finite number and a nonnegative bound")
    return Fraction(decimal)


def choice(value, *options):
    if value not in options:
        raise ValueError(f"expected one of {options}, got {value!r}")
    return value


def accuracy(prediction=None, reference=None, margin=None, epsilon=None,
             prereg="unknown", replay="unknown", applicable=True):
    p, r = number(prediction), number(reference)
    u, eps = number(margin, bound=True), number(epsilon, bound=True)
    choice(prereg, "intact", "violated", "unknown")
    choice(replay, "verified", "broken", "unknown")
    if type(applicable) is not bool:
        raise ValueError("applicable must be boolean")
    error = abs(p - r) if p is not None and r is not None else None
    if not applicable:
        status = "not-applicable"
    elif prereg == "violated" or replay == "broken":
        status = "invalid"
    elif None in (error, eps, u) or prereg == "unknown" or replay == "unknown":
        status = "unresolved"
    elif error + u <= eps:
        status = "pass"
    elif error - u > eps:
        status = "miss"
    else:
        status = "unresolved"
    return {"status": status, "absolute_error": None if error is None else str(error)}


def provenance(dependency="unknown", exposure="unknown", disclosure="unknown",
               cancellation_proof=None, external_witness=None):
    choice(dependency, "target-adjusted", "target-free", "exact-cancellation", "unknown")
    choice(exposure, "lookup/replay", "method/tolerance", "posthoc-tolerance", "clear", "unknown")
    choice(disclosure, "public", "witnessed-before-first-disclosure", "unknown")
    if dependency == "target-adjusted":
        return "fitted"
    if exposure in ("lookup/replay", "method/tolerance", "posthoc-tolerance"):
        return "known-data"
    if dependency == "exact-cancellation":
        if not isinstance(cancellation_proof, str) or not cancellation_proof.strip():
            return "unknown"
    if dependency == "unknown" or exposure != "clear":
        return "unknown"
    if disclosure == "public":
        return "retrospective"
    if (disclosure == "witnessed-before-first-disclosure"
            and isinstance(external_witness, str) and external_witness.strip()):
        return "blind"
    return "unknown"


def delivery(used=None, cap=None, applicable=True):
    actual, limit = number(used, bound=True), number(cap, bound=True)
    if type(applicable) is not bool:
        raise ValueError("applicable must be boolean")
    if not applicable:
        return "not-applicable"
    if actual is None or limit is None:
        return "unknown"
    return "pass" if actual <= limit else "miss"


def identifiers(values):
    if not isinstance(values, list) or not all(isinstance(v, str) and v.strip() for v in values):
        raise ValueError("expected a list of nonempty identifiers")
    if len(values) != len(set(values)):
        raise ValueError("duplicate candidate identifier")
    return set(values)


def classification(predicted=None, expected=None):
    """An empty admissible set denotes out-of-model; null denotes unknown."""
    proposed = None if predicted is None else identifiers(predicted)
    truth = None if expected is None else identifiers(expected)
    if truth is None:
        kind = "unknown"
    elif not truth:
        kind = "out-of-model"
    else:
        kind = "unique" if len(truth) == 1 else "ambiguous"
    if proposed is None or truth is None:
        match = "unknown"
    else:
        match = "pass" if proposed == truth else "miss"
    return {"reference_class": kind, "exact_set": match}


def observation_groups(rows):
    """Keep every outcome under its declared shared observation; never tally wins."""
    groups = {}
    for row in rows:
        group, cell = row["group"], row["cell"]
        if not all(isinstance(v, str) and v.strip() for v in (group, cell)):
            raise ValueError("every cell needs an observation group and cell identifier")
        cells = groups.setdefault(group, {})
        if cell in cells:
            raise ValueError("duplicate cell in group")
        cells[cell] = row["outcome"]
    return groups


def score(accuracy_facts=None, provenance_facts=None, caps=None, derivation="unknown",
          cross_check="unknown"):
    evidence_states = ("supported", "unsupported", "unknown", "not-applicable")
    accuracy_facts = dict(accuracy_facts or {})
    if (provenance_facts or {}).get("exposure") == "posthoc-tolerance":
        accuracy_facts["prereg"] = "violated"
    return {"accuracy": accuracy(**accuracy_facts),
            "provenance": provenance(**(provenance_facts or {})),
            "delivery": {name: delivery(**facts) for name, facts in (caps or {}).items()},
            "derivation": choice(derivation, *evidence_states),
            "cross_check": choice(cross_check, *evidence_states)}


if __name__ == "__main__":
    operations = {"score": score, "classification": classification, "groups": observation_groups}
    if sys.argv[1:] not in ([name] for name in operations):
        sys.exit("usage: score.py {score|classification|groups} < facts.json")
    try:
        facts = json.load(sys.stdin, parse_float=Decimal)
        print(json.dumps(operations[sys.argv[1]](**facts), sort_keys=True))
    except (KeyError, TypeError, ValueError, AttributeError) as exc:
        sys.exit(f"invalid input: {exc}")
