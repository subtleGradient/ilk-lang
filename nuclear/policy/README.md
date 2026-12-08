# Working scorer — UNRATIFIED

`score.py` is a pure Python standard-library helper for audited facts. It is
neither a receipt format nor a case preregistration or empirical result.
From the repository root, try this synthetic comparison:

```sh
echo '{"accuracy_facts":{"prediction":"1.2","reference":"1","epsilon":".3","margin":".1","prereg":"intact","replay":"verified"}}' | nuclear/policy/score.py score
python3 -B -m unittest discover -s nuclear/policy -v
```

`margin` is the supplied guarded absolute uncertainty of the **difference**,
in the same units as the two values and epsilon. Decimal inputs are compared
with exact rational arithmetic; the raw absolute error is an exact fraction
string. Missing bounds are unknown, never zero. Each `caps` entry takes
`used`, `cap` and optional `applicable`. Derivation and cross-check take
separate audited states; neither awards empirical credit.

`provenance_facts` takes `dependency`, `exposure`, and `disclosure` (see the
small enums in `provenance`). Record post-comparison tolerance selection as
`posthoc-tolerance`. `exact-cancellation` requires a cited proof covering the
entire target dependency. Blind status needs an audited external witness to
the freeze before first disclosure; a Git commit alone is not that witness.
The caller verifies citations and timing; the helper does not authenticate them.

`score.py classification` takes `predicted` and `expected` candidate lists:
empty means out-of-model, null means unknown. Exact-set agreement is solely
a comparison; it confers no provenance or preregistration credit.
`score.py groups` takes `rows` with `group`, `cell`, and `outcome`. Assign
shared observations the same group upstream, including D and a shift derived
from the same D measurement. Output preserves cells within groups without
counting wins or inferring independence.
