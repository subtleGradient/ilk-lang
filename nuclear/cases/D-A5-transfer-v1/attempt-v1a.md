# v1a — UNRATIFIED arithmetic diagnostic, not a physical test

K = `3838e2c`, case `D-A5-transfer-v1`. F is the commit adding this file.
Use the registration, printed inputs, exclusions and ceilings in `contract.md`.
The target is not mounted in the calculation. No independent claim is possible
from this input set regardless of numerics. An unavailable `bwrap` or denied
namespace is a failed delivery; do not change host configuration or weaken
isolation to turn it into a pass.

Controller command after H review:

```sh
D=nuclear/cases/D-A5-transfer-v1
F=$(git log --format=%H --diff-filter=A -- "$D/attempt-v1a.md")
pin=$(git show "$F:$D/SHA256SUMS" | sha256sum | cut -d' ' -f1)
mkdir -p "$D/results/v1a"
test ! -e "$D/results/v1a/tosh.json" && tools/ilk-remote --no-merge --fetch "$D/results/v1a/tosh.json" tosh -- bash "$D/stage.sh" "$F" "$pin"
```

Verify the returned JSON pins and complete trial roster locally. “Warm” denotes
subsequent invocations on the primed host, not an in-process kernel timer.
