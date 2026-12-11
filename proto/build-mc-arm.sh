for p in mayaz common; do ilk list proto/$p.ilk; done
ilk check proto/mayaz.ilk 2>&1 | tail -15
ilk check proto/common.ilk 2>&1 | tail -15
ilk prove proto/mayaz.ilk; ilk prove proto/dllm.ilk
ilk status proto/mayaz.ilk | grep -E "aarch64" ; ilk status proto/dllm.ilk | grep -E "gather/aarch64|lean"; ilk status proto/common.ilk | grep aarch64
