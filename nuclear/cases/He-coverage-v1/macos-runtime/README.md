# Cake Nix Python startup: synthetic receipt

On cake (arm64, macOS 27.0.1 build 26A434), [runtime.sb](runtime.sb)
launched the underlying CPython 3.14.10 directly. The interpreter recorded in
the [frozen receipt](../801da96a9b7e4d258e3c62395eef90ea-cake.jsonl)
is a compiled Nix environment wrapper; its embedded `makeCWrapper` description
points to the interpreter below. No wrapper or store-wide exec rule is needed.

Use the parameter binding and argv in [check.py](check.py): supply the actual
interpreter as `PYTHON`, its own `lib` directory as `LIB`, and two canonical
file paths staged outside the worktree as `SCRIPT` and `PACKET`. Start with
cwd `/`, closed extra descriptors, and isolated Python (`-I -B -S`).
Keep the controller's existing limits and watchdog when adopting this recipe.

In a synthetic comparison the direct binary still exited `-6` with explicit
read/map grants on Python and system libraries. Adding Apple's
`dyld-support.sb` to that profile produced exit 0. Removing the extra system
library, global metadata and sysctl grants then also passed. This isolates a
working bootstrap rule set, not the single failing syscall in the frozen run.
The imported Apple profile handles cryptex paths and loader operations; inspect
it again on OS upgrades. Local unified-log access was denied on cake.

From repository root:

```sh
tools/ilk-remote --no-merge --lane he-macos-runtime cake -- ilk-python -IBS nuclear/cases/He-coverage-v1/macos-runtime/check.py
```

Final output from cake ([synthetic child](child.py)):

```text
python /nix/store/8300vahrrhky5gal8kxgxgaqjc1rwwpv-python3-3.14.10/bin/python3.14 7fe9070a85d5d2e8166a02de4270ffdc9bd9b924e0d067966816cdbb143d41f5
packet 0a5a69d372fcdf1f08893ed92293add3075c33c44fa65689f8b816154bd9ae82
catalogue EPERM
worktree EPERM
write EPERM
loopback bind EPERM
spawn EPERM
exit 0
```

SHA-256: `runtime.sb` `94693dc1afd11945289c7aa814dbcaef0bee85e162c020291135f43761fce78f`;
cake's `/System/Library/Sandbox/Profiles/dyld-support.sb`
`bdfc2354c683c8fb95a39e63fbc8610e9739b0256c89ab880564edefbe73a5ce`.
The denied reads target existing synthetic fixtures. The spawn probe targets
the same Python executable allowed for startup. This receipt covers the
observed import and denial paths only; it is not a score or a frozen-run retry.
