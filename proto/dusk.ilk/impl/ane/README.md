# look on an M1's neural chip

The neural chip in an M1 takes no list of instructions. It takes a set-up, which says "multiply these 512 numbers by a table", and the table.
[look.form.txt](look.form.txt) is that set-up: 4,736 bytes, the same for every look. The table after it, 512 × 512 numbers of 16 bits, says
what the program does: keep, mirror, soften, smear, or whatever someone paints in [the page](../../web/index.html)'s chapter 8.

An `.anec` file, the container the Linux driver reads, is the form with the strength filled in, followed by the table. `anec` in
[core.js](../../web/src/core.js) puts it together, for the page's download and for the test alike.

## Where the form comes from

It was made once with [mil-hwxc 0.1.0](https://github.com/joshuaswarren/mil-hwx-compiler) (MIT) for target H13, from one matmul of `[1, 512]`
by a constant `[512, 512]` with an all-zero table. Three other tables gave the same 4,736 bytes, which is how we know the table is all that
differs. The header of the form file says where the strength and each number of the table go. No Apple file is in it.

## What ran

`python3 proto/dusk.ilk/ref/m1.py npu` on gold (Apple M1, Linux, omarchy-ane 0.5.14), 2026-12-24:
[npu-m1.json](../../ref/results/npu-m1.json).

- Four looks at strengths 0.5, 1 and 1.5, and one lopsided painted pattern with a negative number in it: 13 programs on three colours, five
  times each, 195 jobs. The driver counted exactly those, and the chip was not wedged afterwards.
- Every answer is within 0.0009 of `s * (w @ x)` worked out exactly from the 16-bit numbers the chip was given. The contract in
  [spec.ilk](../../spec.ilk) says 0.002.
- One colour takes about 0.03 ms, by the driver's own clock.

## Limits

- The chip works in 16-bit numbers, and a sum snaps to steps of 2^-16. As bytes, up to 153 of a picture's 1,536 differ by one from the exact
  sum (at strength 1.5).
- 512 dots, no more and no fewer. Another size needs another form.
- An M1 under Linux with the open driver. macOS offers no way to hand over such a file; there Core ML writes the program.
- `ilk check` has no runner for this chip, so there is no ledger record and no label. What it did is recorded by `ref/m1.py`, and
  [web/test.js](../../web/test.js) holds the record to the law again on every run.
