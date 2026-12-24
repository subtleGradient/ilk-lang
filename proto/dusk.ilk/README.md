# dusk: one small program for four kinds of chip, and a page that teaches with it

**[Open the page](web/index.html).** It is one file: double-click it. It asks the network for nothing.

A photo of a day is turned to dusk. Every colour goes up by the light (× 1.6), then down by the tint (× 0.8 red, × 0.49 green, × 0.45 blue),
is rounded, and stops at 255. That is the whole program: 164 bytes of WebAssembly, or 25 lines for an Arm chip. It is small enough to hold in your head and does
something you can judge by looking, so a designer can learn what machine code is by changing it. The page edits the package's real
[listings](impl/wasm/dusk.ilk.wasm.htm), assembles them again on every change, and runs the result on the photo.

## What the reader does, and what they come away with

| chapter | what you do | the idea | what runs |
|---|---|---|---|
| 1 Change a number | drag a number in a line and watch the photo and the bytes follow | instruction, constant | the module, reassembled on every frame |
| 2 Follow one pixel | move a ring over the photo; four numbers go through every step | trace, vector | the module, with a probe after each line |
| 3 Find the line that flattened the clouds | point at a step to see which pixels it changes; take the guilty one out | clipping, and why order matters | the module with and without the step |
| 4 Four at once | compare the same work done one number at a time, and time both | SIMD | both, on your machine |
| 5 Round and round | drag down the photo; change how far the loop steps | loop | the module, stopped where you hold it |
| 6 The chip's own words | step through the Arm lines | register | the page's own reading of the [Arm listing](impl/aarch64/dusk.ilk.a64.htm) |
| 7 Everyone at once | drag the same numbers, drawn by the graphics chip | shader, running in parallel | [dusk.frag](web/src/dusk.frag), on your graphics chip |
| 8 The numbers are the program | paint what a dot takes from its neighbours | weights, matrix multiplication | what an M1's neural chip answered, or the same law worked out in the page |
| 9 Take it with you | copy or save your version for each chip; read the whole listing with its story | which chip for which job | |

The page starts from a draft with one line too many, an early stop at 255. The reader finds it in chapter 3. Taking it out gives the
published program, byte for byte.

## What has been checked, and how far

| program | where | on what | label |
|---|---|---|---|
| [Arm lines](impl/aarch64/dusk.ilk.a64.htm) | M4 (macOS), M1 (Linux) | `ilk check` | `sampled` |
| [C99](impl/c99/dusk.c) | M4, M1, x86-64 | `ilk check` | `sampled` |
| [Vulkan](impl/vulkan/dusk.comp) | M1, GTX 1080 | `ilk check` | `sampled` |
| [WebAssembly](impl/wasm/dusk.ilk.wasm.htm) | Node and Chromium (V8) | all 1,024 inputs, and 200 edited versions of it, in [web/test.js](web/test.js) | none: `ilk check` has no WebAssembly runner |
| the page's shader ([dusk.frag](web/src/dusk.frag)) and its compute twin | M1 | all 1,024 inputs, 0 of 262,144 bytes wrong: [gpu-m1.json](ref/results/gpu-m1.json) | none: recorded by [ref/m1.py](ref/m1.py) |
| `look`, the neural chip's program | M1 | 13 tables, worst error 0.0009 of full brightness: [npu-m1.json](ref/results/npu-m1.json) | none: recorded by [ref/m1.py](ref/m1.py); the [C99 cell](impl/c99/look.c) is `sampled` |

A result byte depends on one input byte and which of the four it is, so there are 1,024 cases in all. `ilk check` draws pixels at random;
[ref/coverage.py](ref/coverage.py) shows that its first draw meets every one of the 1,024. No case comes nearer than 0.004 to the middle
between two whole numbers, so chips that round a half differently still agree. The label stays `sampled`, because the ladder reserves
`swept` for a cell whose evidence line says it covers everything. The laws are drafts, not ratified. Nothing here is proved.

What a reader edits is checked in the page: after every change it runs the new program on all 1,024 inputs and compares the answers with
plain arithmetic. One edit can't be checked that way, a loop made to skip pixels, and there the page claims nothing. What was measured on
real chips is the published program, and the page says so.

## Why it looks like this

The failing scene was a product designer hovering `lsl x11, x6, #2` in a listing and reading `UBFM_32M_bitfield … F=3 r=62 k=61 n=6 d=11`:
no picture, no input, no result. Three rules came out of it.

- **The result stays in view.** The photo stays on screen, on a desk and on a phone, and what is under the hand doesn't move when it changes.
- **Do first, name after.** The word for a thing comes at the end of its chapter, once there is something to call by it.
- **No drawing pretends to be the machine.** What moves on the page was run, or the page says what it is instead: the Arm lines are read by
  the page, the neural chip's answers were recorded, and a browser without a graphics chip says its times mean nothing.

Everything beyond that is a prediction. No product designer has used the page yet. The first thing to watch for is whether someone
finds the culprit in chapter 3 without help, and can say afterwards why taking it out worked.

## Change it

```sh
python3 proto/dusk.ilk/web/build.py                                  # after any edit in web/src, a cell, or the viewer
tools/ilk-remote tosh -- node --test proto/dusk.ilk/web/test.js      # the logic in Node, then every chapter in Chromium by mouse, finger and keys
tools/ilk-remote tosh -- ilk check proto/dusk.ilk                    # the cells
python3 proto/dusk.ilk/ref/m1.py gpu                                 # on an M1 under Linux; also npu
```

| file | what |
|---|---|
| [web/src/page.js](web/src/page.js) | the chapters: what they say, show and let you move |
| [web/src/core.js](web/src/core.js) | the program as data: edits, one pixel's walk, the Arm reading, the files it leaves as |
| [web/src/page.css](web/src/page.css), [page.html](web/src/page.html), [scene.js](web/src/scene.js) | the look, the shell, and the photo (drawn by code, so nobody's picture is in it) |
| [web/build.py](web/build.py) | puts them, the listings, their stories and the records into [web/index.html](web/index.html) |
| [impl/ane/](impl/ane/README.md) | the neural chip's program |
| [spec.ilk](spec.ilk) | the contract of `dusk` and `look` |

The Vulkan cell's own listing is not on the page, and the `.anec` file in chapter 9 runs only on an M1 under Linux.
