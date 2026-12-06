# ANE reference material: sources, revisions, licenses

Fetched 2026-12-06 by `proto/ane/fetch.sh`; this folder is its `--curate` output.
Full clones live in `repos/ane/` (gitignored). Only MIT or BSD-3-Clause material
is committed here; each folder keeps its upstream `LICENSE`. Files marked
`GPL-2.0-only OR MIT` are used under MIT.

| Folder | Upstream | Revision | License | What it is for |
| --- | --- | --- | --- | --- |
| `mil-hwx-compiler/` | https://github.com/joshuaswarren/mil-hwx-compiler | `bc1c5a43319b8a3580215f71f0bbb85c08060f54` | MIT | The MIL → ANEC/HWX compiler used by the proof mark. `docs-ane/`: decoded container formats (ANEC, HWX Mach-O), task descriptors, numerics (ties-away rounding), memory model, Linux/macOS stacks, bibliography. `fixtures-h13/`: the eight device-proven H13 MIL programs. `receipt-…/`: the M1 device gate those programs passed. |
| `omarchy-ane/` | https://github.com/joshuaswarren/omarchy-ane | `b1859625de0b4e1920c932914fc2126560902d02` | MIT (uapi: GPL-2.0-only OR MIT) | The packaged driver/runtime stack (`omarchy-ane` 0.5.14). libane public headers, the DRM uapi (`DRM_ANE_SUBMIT` etc.), README. |
| `eiln-ane/` | https://github.com/eiln/ane | `0dcea9976fae0b500a236a62fca69cd4d39f0809` | MIT (driver headers: GPL-2.0-only OR MIT) | Eileen Yoon's original reverse-engineered Linux ANE driver and libane, the base omarchy-ane grew from. libane source, task-manager header, uapi, and a minimal matmul example. |
| `tinygrad-ane/` | https://github.com/tinygrad/tinygrad, `extra/accel/ane/` | `d0e752003da3fc023fa85094d7f5b65b47dd5091` (last tree before removal in `3ece2e4`, 2025-06-08) | MIT | Early macOS-side HWX research: README, `hwx_parse.py`, `struct_recover.py`, the `aneregs.json` register map, `ane.py`. Apple-compiled `.hwx` op samples stay uncommitted (Apple compiler output). |
| `hollance-neural-engine/` | https://github.com/hollance/neural-engine | `beef0000ab38df4807acef6dc331ddc97525b897` | MIT | User-level ANE facts: fp16, supported/unsupported layers, devices, how to tell a model runs on the ANE. |
| `coreml_to_ane_hwx/` | https://github.com/freedomtan/coreml_to_ane_hwx | `8a7fddb83e0c3004b82073715768075b02edca6d` | BSD-3-Clause | HWX format guide, per-generation feature support, PE condition-encoding investigation. |

Fetched but not curated (gitignored clone only; re-get with `fetch.sh`):

| Clone | Upstream | Revision | License | Why not copied |
| --- | --- | --- | --- | --- |
| `ane-linux-experiments/` | https://github.com/joshuaswarren/ane-linux-experiments | `2ee9cd8b56967212b1419b3c8dc4cbe046cbf649` | MIT | 175 MB of experiments (gemm/softmax/attention on M1 Linux). Read in place. |
| `ane-baremetal/` | https://github.com/joshuaswarren/ane-baremetal | `4adc33830f66c437669f0caeca7edbad64db8c72` | MIT | ANE program run over m1n1 with no OS. Read in place. |
| `pkg/mil-hwx-compiler/` | https://pkgs.omarchy.org/stable/aarch64/mil-hwx-compiler-0.1.0-1-aarch64.pkg.tar.zst | sha256 `2566e899…41e48f` (matches the pacman sync DB) | MIT + LGPL-2.1-or-later (bundled GNUstep) | Binary package, extracted not installed. |

Not fetched, cited for follow-up: Asahi Linux docs (https://github.com/AsahiLinux/docs, no
license asserted; ANE accelerator page at https://asahilinux.org/docs/hw/soc/accelerators/)
and the m1n1 ANE experiment (`proxyclient/experiments/ane.py`, MIT, cited at
`940439b9` in `mil-hwx-compiler/docs-ane/linux-stack.md`).
