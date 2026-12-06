# t8132: the Apple M4 tier (AArch64, NEON and AMX; macOS)

A CPU tier: it overrides `../c99/` column by column. It is used on a host whose device tree names the M4's SoC.
macOS exposes the device tree through `ioreg`, where the `arm-io` node reads `arm-io,t8132`. `--target t8132`
forces it.

- **The code is the M1's.** The M4 still runs the M1's AMX instructions from user space under macOS; a probe checked
  LDX, LDY, FMA32 and STZ. So every file here is `../t8103/<column>.s` with only its symbol lines changed for Mach-O.
  The body and the macros are identical.
- **`<column>.s`** defines `_ilk_<column>__t8132`. Mach-O names carry a leading underscore and take no `.type` or
  `.size`. A column without a file here runs from c99.
- **`_prelude.inc`** is the t8103 prelude with its own include guard. Apple's assembler takes the GNU macro syntax
  (`.macro`, `\arg`, `.if`, `.ifndef`, `.inst`).

**Rules the laws can't see.** These are the t8103 tier's, plus one for macOS:
- **AAPCS64,** as Apple uses it: arguments 1–8 in `x0`–`x7`, the rest on the stack (all of ours are 8 bytes, so
  Apple's packing of stack arguments changes nothing).
- **Callee-saved registers:** save `x19`–`x30` and `d8`–`d15` if you touch them.
- **`x18` is reserved by macOS.** No cell here touches it.
- **AMX pair loads** fault below 128-byte alignment, and `AMX_SET` … `AMX_CLR` must bracket every path.
- **A cell is a leaf:** no calls, no syscalls, no global data (`ilk cap` lints this).

The M4 also has SME2 (512-bit streaming vectors, outer products into ZA), which Apple's own libraries now use for
matrix work. An SME2 `gemm.s` here would be the next step; this tier doesn't use SME2 yet.

**To change a cell:** edit `<column>.s`, then run `ilk check --col <column>` on the M4. Once it passes, `ilk build`
binds it.
