#!/usr/bin/env bash
# See bench.c. Builds C99's cell as the package has it, with ilk's flags that matter here.
set -eu
cd "$(dirname "$0")"; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
{ echo '#include <stdint.h>'; sed -e '/#include/d' -e 's/ilk_gather__c99/c99/' ../../dllm.ilk/impl/c99/gather.c; } > "$T/c99.c"
cc -O2 -ffp-contract=off -fno-math-errno bench.c "$T/c99.c" variants.S -o "$T/b" && "$T/b"
