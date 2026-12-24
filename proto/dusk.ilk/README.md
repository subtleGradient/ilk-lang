# dusk: a photo turned to dusk in machine code, and a page that teaches with it

**[Open the page](web/index.html).** It is one file: double-click it. It asks the network for nothing.

A photo of a day is turned to dusk. Every colour goes up by the light (× 1.6), then down by the tint (× 0.8 red, × 0.49 green, × 0.45 blue),
is rounded, and stops at 255. That is the whole program: 164 bytes of WebAssembly, or 17 lines and 8 numbers for an Arm chip. It is small enough to hold in your head and does
something you can judge by looking, so a designer can learn what machine code is by changing it. The page edits the package's real
[listings](impl/wasm/dusk.ilk.wasm.htm), assembles them again on every change, and runs the result on the photo. A second program, `look`, is
there for the neural chip, whose programs are tables of numbers rather than lines.

## What the reader does, and what they come away with

| chapter | what you do | the idea | what runs |
|---|---|---|---|
| 1 Change a number | drag a number in a line and watch the photo and the bytes follow | machine code, instruction, constant | the module, reassembled on every frame |
| 2 Follow one pixel | move a ring over the photo; four numbers go through every step | trace | the module, with a probe after each line |
| 3 Find the step that flattened the clouds | two rings lie on a white and a grey part of a cloud: find the step after which their numbers are the same, and take it out | clipping: cut as late as you can; with layers, darken first and brighten last | the module with and without the step |
| 4 Now the whole photo | run it pixel by pixel and ever faster, with the place it is at enlarged; change how far the loop steps | loop | the module, stopped where you hold it |
| 5 Fast: four at once | turn the photo into a film and watch it stutter one number at a time, and run four at once; let time pass on one pixel, done both ways | vector, SIMD | both, compared byte for byte and timed on your machine; every picture of the film is one run, over about as many pixels as four at once can do in time there |
| 6 Faster: thousands at once | drag the same numbers, drawn by the graphics chip; let time pass on two chips side by side | shader, running in parallel | [dusk.frag](web/src/dusk.frag) on your graphics chip, compared with the processor's picture |
| 7 A table instead of lines | paint what a new pixel takes from the old ones around it | training, weights, matrix multiplication | what an M1's neural chip answered, or the same law worked out in the page |
| 8 Take it with you | save the picture; copy your version as a CSS filter; copy or save it for each chip; read the whole listing with its story | which chip for which job | your version |
| Extra: the lines an Arm chip runs | step through the lines and watch the boxes | register | the page's own reading of the [Arm listing](impl/aarch64/dusk.ilk.a64.htm) |

The page starts from a draft with one step too many, an early stop at 255. The reader finds it in chapter 3. Taking it out gives the
published program, byte for byte; the page calls that one the finished program.

## What has been checked, and how far

| program | where | on what | label |
|---|---|---|---|
| [Arm lines](impl/aarch64/dusk.ilk.a64.htm) | M4 (macOS), M1 (Linux) | `ilk check` | `sampled` |
| [C99](impl/c99/dusk.c) | M4, M1, x86-64 | `ilk check` | `sampled` |
| [Vulkan](impl/vulkan/dusk.comp) | M1, GTX 1080 | `ilk check` | `sampled` |
| [WebAssembly](impl/wasm/dusk.ilk.wasm.htm) | Node, Chromium, WebKit, Firefox | all 1,024 inputs, in Node for 200 edited versions of it too, in [web/test.js](web/test.js) | none: `ilk check` has no WebAssembly runner |
| the page's shader, [dusk.frag](web/src/dusk.frag) | [M1](ref/results/gpu-m1.json), [GTX 1080](ref/results/gpu-gtx1080.json) | all 1,024 inputs, 0 of 262,144 bytes wrong on each | none: recorded by [ref/m1.py](ref/m1.py) |
| the CSS filter, and the rule about layers | Chromium, WebKit, Firefox | every value of each colour, in [web/test.js](web/test.js): the filter is within 1 of the program for 12 versions of it, except that Firefox puts one value of the first draft 2 away; Color Dodge in #606060 with Multiply in #CC7D73 on top makes every bright value the same, and in the other order stays within 2 of the finished program | none; no design tool has been tried |
| `look`, the neural chip's program | [M1](ref/results/npu-m1.json) | the four looks and 33 painted tables, 32 of them random; worst error 0.0013 of full brightness | none: recorded by [ref/m1.py](ref/m1.py); the [C99 cell](impl/c99/look.c) is `sampled` |

A result byte depends on one input byte and which of the four it is, so there are 1,024 cases in all. `ilk check` draws pixels at random;
[ref/coverage.py](ref/coverage.py) shows that its first draw meets every one of the 1,024. No case comes nearer than 0.004 to the middle
between two whole numbers, so chips that round a half differently still agree. The label stays `sampled`, because the ladder reserves
`swept` for a cell whose evidence line says it covers everything. The laws are drafts, not ratified. Nothing here is proved.

What a reader edits is checked in the page: after every change it runs the new program on all 1,024 inputs and compares the answers with
plain arithmetic. One edit can't be checked that way, a loop made to skip pixels, and there the page claims nothing. What was measured on
real chips is the published program, and the page says so.

The page has been tried in Chromium on Linux, and on an M4 Mac in Chrome, in Firefox and in WebKit, which is Safari's engine. All 39 tests that need no
graphics chip pass in each, and so does the one that does. Not tried: the Safari app itself, and a real phone. A phone is imitated, and in WebKit and
Firefox a finger that drags is really the mouse.

How much four at once gains depends on the browser as much as on the chip. For the same bytes, chapter 5 found it 2.4 times as fast in Chrome, 2.2 in
Firefox and 1.7 in WebKit on that Mac, and 4.1 in Chromium on an x86-64 PC. So the page gives the reader's own number and promises none.

The shader rounds by itself, twice. The first version left that to the chip, was right on the M1, and gave 14 of the 1,024 answers one too low
on a GTX 1080, which goes up to the next byte at 0.544 and not at a half. An edited version can still come out one apart where an answer lands
almost exactly on a half: over 200 of them, 4 of 204,800 answers, on either chip. Chapter 6 compares the two pictures on the reader's own chip
and says what it finds.

## Why it looks like this

The failing scene was a product designer hovering `lsl x11, x6, #2` in a listing and reading `UBFM_32M_bitfield … F=3 r=62 k=61 n=6 d=11`:
no picture, no input, no result. Three rules came out of it.

- **The result stays in view.** The photo stays on screen, on a desk and on a phone, and what is under the hand doesn't move when it changes. An
  answer stands under the button that was pressed, and in short under the photo.
- **Do first, name after.** The word for a thing comes at the end of its chapter, once there is something to call by it.
- **No drawing pretends to be the machine.** What moves on the page was run, or the page says what it is instead: the Arm lines are read by
  the page, the neural chip's answers were recorded, and a browser without a graphics chip shows [the times of an M1](ref/results/page-m1.json)
  and says that they are an M1's.

Everything beyond that is a prediction. No product designer has used the page yet. Language models playing one have, and what stopped them
changed it:

- The first would have quit at the Arm lines, in the middle of the page. They are an extra now.
- The second would have quit at the table in chapter 7, where the board slid away under the hand and the stripes meant nothing. It had found the
  culprit of chapter 3 by comparing two places on the cloud in its notes, while the page told it to look at which pixels a step changes, which didn't
  help. The two rings are that comparison. It also asked why any of this beats a blend mode, and the page had no answer; the rule about layers and
  the CSS filter are the answer.
- The third found the culprit by the numbers in the two rings, and could say afterwards why taking it out worked. It would have left in chapter 5,
  which gave it nothing to change, only milliseconds to read. Now the reader's own machine makes a film there, and the slower way stutters because it
  is slower. It also couldn't say what machine code is, because the page said so in small print; that now stands above the first number to drag. The
  striped picture of the table, which had stopped both of them, is folded away.
- The fourth would not have left. But it had turned the light down to 1.3 in chapter 1, and then the grey place under ring B was no longer cut: the two rings
  never became the same, and chapter 3 had no answer. The rings now look for two places that the reader's own numbers cut. Where there are none, as in a dark
  photo, the page says so and offers the way out. It also found two rules that contradicted each other: this program only has to cut last, while layers, which each stop at 255, have to darken
  first. Afterwards it answered seven questions about machine code correctly, which says little: a language model knew the answers before.

The first thing to watch for in a person is whether they find the culprit in chapter 3 without help, and can say afterwards why taking it out worked.

## Change it

```sh
python3 proto/dusk.ilk/web/build.py                                  # after any edit in web/src, a cell, or the viewer
tools/ilk-remote tosh -- node --test proto/dusk.ilk/web/test.js      # the logic in Node, then every chapter in Chromium by mouse, finger and keys
tools/ilk-remote cake -- nix shell nixpkgs#nodejs -c env ENGINE=webkit node --test proto/dusk.ilk/web/test.js      # in Safari's engine, or firefox
tools/ilk-remote tosh -- env DUSK_GPU=gl-egl node --test proto/dusk.ilk/web/test.js      # and on tosh's real graphics chip
tools/ilk-remote tosh -- ilk check proto/dusk.ilk                    # the cells
tools/gold-slot python3 proto/dusk.ilk/ref/m1.py gpu                 # on an M1 under Linux; also npu, and page for the times that chapter 6 shows
```

| file | what |
|---|---|
| [web/src/page.js](web/src/page.js) | the chapters: what they say, show and let you move |
| [web/src/core.js](web/src/core.js) | the program as data: edits, one pixel's walk, the Arm reading, the files it leaves as |
| [web/src/page.css](web/src/page.css), [page.html](web/src/page.html), [scene.js](web/src/scene.js) | the look, the shell, and the photo (drawn by code, so nobody's picture is in it) |
| [web/build.py](web/build.py) | puts them, the listings, their stories and the records into [web/index.html](web/index.html) |
| [impl/ane/](impl/ane/README.md) | the neural chip's program |
| [spec.ilk](spec.ilk) | the contract of `dusk` and `look` |

The Vulkan cell's own listing is not on the page, and the `.anec` file in chapter 8 runs only on an M1 under Linux.
