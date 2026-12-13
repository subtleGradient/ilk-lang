# What if the machine code were the source?

Ask a server how many clients it has and you might get three perfectly reasonable answers.
How many connections has Linux opened? How many has the server accepted into its table?
How many are actually receiving the stream?

We built a little server called `tick` that sends the time and a client count once a second.
At its limit, it can have 43,001 open connections, 43,000 enrolled clients and fewer still
ready for the next update. We had to decide which number belonged on the screen, at what
instant, and how to tell whether the machine code really sent it.

That's the question behind this part of ILK: **how far can we follow an intention all the
way down to the bytes that run?**

## Start with something small enough to see

ILK began with numerical operations. In [Mayaz](../../proto/mayaz.ilk/spec.ilk), for example,
we can say what adding a bias means once, then try different implementations on different
chips. We call that statement a *law*. It gives us something stable to test while we change
everything about how the work gets done.

Then we tried taking away the conventional source file. Could we write a new program,
review it, change it and run it with just a law and a readable listing of the machine code?
[Hello](../../proto/notes/ilk-mc-hello.md) was the first experiment. Printing a greeting
was enough to find out whether we could get from a page of instructions to a running process.

The page is literally HTML. You can open it in a browser, inspect a change one instruction
at a time in Git, or turn it back into the exact bytes. A generator can help write the page.
The next reader doesn't need the generator to recover the program.

We thought a compact notation would make this cheaper for small AI models. Then we asked
them to edit real instructions. They did better with familiar Arm spelling. We kept the
longer files. The [listing design](../../proto/notes/ilk-mc-listing-design.md) records
both the original bet and the evidence that changed our minds.

## A clock that made us define “connected”

[Tick](../../proto/tick.ilk/README.md) was the next test. It has one event loop, a
16-byte slot per file descriptor and one shared update per second. It counts once,
renders once and offers the same bytes to everyone in that snapshot. If a client can't
take a whole update, the server closes that connection rather than making everyone wait.

On our small Arm board, renegade, one loop kept 43,000 streams intact. Splitting the work
across cores improved some timings but lost streams under load. We kept one loop.
Keeping a stream intact and getting its update there within 100 milliseconds are different
tests. The 43,000 figure answers only the first.

The proof forced us to slow the clock down to individual instructions. A successful header
send makes a client eligible for updates *before* the instruction that records it as
streaming. A failed send can end that eligibility *before* the slot is cleared. A law
saying the table and the network history always agree would be false.

They have to agree **when we count**. We used Lean to follow each connection's history,
even when Linux reuses its descriptor, and show that the count at that point matches the
clients entitled to the update. And that 43,001st connection? The next system call has
to close it. It never gets a slot.

The [whole-program check](../../proto/tick.ilk/README.md#whole-program-gate-ticklinuxa64v1)
now ties startup, memory use, responses and progress to the shipped executable under
explicit Linux assumptions. Its status is `lean pass (draft law)`. Independent review of
the rule for awarding a nonreturning program a proof label is still open. Even a correct
loop can't promise when Linux will schedule it or when a packet will arrive.

## The same bytes on two different machines

With [Flight](../../proto/flight.ilk/README.md) we had a different advantage: React
already had an encoder we could ask. Give it a JavaScript value, collect the bytes and
see whether our Arm and WebAssembly implementations produce exactly the same stream.
We started with ordinary values: numbers, strings, arrays and plain objects.

That gave us a way to test our tests. After freezing the input sets, we planted
[32 plausible mistakes](../../.tasks/task-flight-a64.md#blind-aarch64-mutant-evidence-2026-12-12-laneflight-mutants)
in the Arm code. React comparisons caught 30. Our bounded tests also caught 30.
**They missed different mistakes.** React's output couldn't tell us that a routine had
clobbered a register. Our bounded inputs missed a string of 1,023 euro signs: 3,069
UTF-8 bytes, but still one UTF-16 unit short of React's long-text threshold.

The stopwatch changed our priorities too. On renegade the Arm encoder processed a
500-product listing 7.4 times as fast as React when the input was already laid out in
memory. Starting with JavaScript objects brought the advantage down to about 1.2 times.
Most of the work was now getting the data *to* the encoder.

On WebAssembly we can follow the proof through [complete streams of flat arrays](../../proto/flight.ilk/impl/wasm/README.md#checked-flat-array-streams)
of four literal values, and through [quoting valid WTF-8 strings](../../proto/flight.ilk/impl/wasm/README.md#checked-string-segments-and-examples),
including lone surrogates. Those results cover specific paths. They don't yet add up to
a proof of the entire encoder.

## What we wanted to do with it

In the [two-machine demo](../../proto/flight.ilk/demo/README.md), Bun opens a counter
in Node on another machine. Node calls back into Bun to double seven. The answer, 14,
arrives through both a promise and an async iterator. Then we cut the connection while
three operations are waiting and check that all three fail instead of hanging.

The Wasm encoder writes every message. JavaScript manages the live objects and decides
when to send each result. Tailcat authenticates the connection. Each side chooses which
methods to expose. The calls and lifetimes are our extension to Flight.

That's where the clock and the counter meet. We'd like using a remote object to feel
as ordinary as using a local one. To make that work, the implementation has to be very
precise about the moments when the difference matters: when a value becomes available,
when a client counts, and what happens to a promise when the other machine disappears.
