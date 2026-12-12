"""Build a run-indexed detector input map. Provenance only; no scoring or selection."""


def build_input_map(recipes, rows):
    """Check each row against its independently supplied run.json. Reject the whole batch on error."""
    result = {}
    for row in rows:
        key = row.get("run_id")
        if not key or key not in recipes or recipes[key].get("run_id") != key:
            raise ValueError(f"unbound run: {key}")
        for source, record in (("row", row), ("recipe", recipes[key])):
            if (record.get("kind") != "evidence" or record.get("synthetic") is not False
                    or record.get("generator") == "zoo3"):
                raise ValueError(f"{source} refused: {key} ({record.get('kind')})")
        result.setdefault(key, []).append(row)
    return result
