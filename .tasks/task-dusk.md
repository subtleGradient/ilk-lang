---
id: task-dusk
level: low
status: done
blocked_by: ["task-ilk-mc-people"]
---

# `dusk`: an ILK program that teaches machine code by letting people change it

The user (2026-12-23): "design a new ILK program that progressively teaches people machine code concepts without bogging them down with the technical
minutiae".

One small program (a photo of a day turned to dusk), written for the processor, the graphics chip and the neural chip, and one page that teaches with it.
[What it is and what was checked](../proto/dusk.ilk/README.md); [the page](../proto/dusk.ilk/web/index.html).

Done when:

1. The page opens from a double-click, offline, on a desk and on a phone, and every chapter works by mouse, finger and keyboard.
2. What the reader edits is the package's real code, and what they see is that code's result. Anything recorded or imitated says so on the page.
3. The page's starting program, once the reader has fixed it, is the published module byte for byte.
4. Every cell that `ilk check` can run passes on the hosts that have its chip, and the programs it can't run (the browser's shader, the neural chip's
   table) have a recorded run against the law on the real chip.

## Evidence (2026-12-24)

1. [web/test.js](../proto/dusk.ilk/web/test.js) on tosh, 28 of 28, and the 29th, which wants a real graphics chip, on tosh's GTX 1080. Twelve of them drive a
   browser: all nine chapters open at desk and phone size, and what each chapter asks for is done once with a mouse, once with a finger and once with the
   keyboard alone, where every place is reached with Tab. (That last test found that a step's pixels, a dot's sources and a line's words could not be had
   from the keyboard. Now they can.) While something is dragged or pressed, a frame of the page costs 1.3 to 10 ms in the middle on tosh, with no graphics
   chip in use, and 33 ms once, when a number of the shader is first taken hold of.
2. The page is built from the cells' own listings by [web/build.py](../proto/dusk.ilk/web/build.py), whose `--check` is one of the tests. After each edit the page
   runs the new program on all 1,024 inputs and compares it with plain arithmetic. What was recorded or is imitated says so where it stands.
3. Tested in Node and in the browser: 164 bytes, equal to `ilk words -o` of [the listing](../proto/dusk.ilk/impl/wasm/dusk.ilk.wasm.htm).
4. All 10 cell records pass with 0 wrong on gold (M1), cake (M4) and tosh (x86-64, GTX 1080); label `sampled`, though
   [coverage.py](../proto/dusk.ilk/ref/coverage.py) shows they meet all 1,024 cases. The page's shader gave 0 wrong bytes of 262,144 on the
   [M1](../proto/dusk.ilk/ref/results/gpu-m1.json) and on the [GTX 1080](../proto/dusk.ilk/ref/results/gpu-gtx1080.json), where its first version had been wrong
   14 times in 1,024. 45 neural chip programs, 32 of them painted at random, stayed within 0.0013 of the law on the
   [M1](../proto/dusk.ilk/ref/results/npu-m1.json).

What the page says was read against the code by a second model, which found 49 things to correct (29 sentences false in some state of the page, 4 faults).
All of them are dealt with, and web/test.js holds the ones that a test can hold.

**A prediction, not evidence:** that someone learns from it. No product designer has used it ([task](task-dusk-first-reader.md)). Models playing one have
read it twice; the first reading put the Arm lines last.
