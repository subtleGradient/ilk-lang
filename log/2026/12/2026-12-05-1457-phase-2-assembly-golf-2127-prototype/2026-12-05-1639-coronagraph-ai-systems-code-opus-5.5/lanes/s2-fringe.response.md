Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5/2026-12-05-1639-coronagraph-ai-systems-code-opus-5.5|coronagraph: AI systems code]]

# Lane s2: fringe sky survey (bright stars only)

Category: approaches to using AI to produce ludicrously high-performance systems code (machine code, assembly, or new syntaxes and notations for systems code).
Sky region: **fringe**. That means esoteric, artistic, hobbyist, academic-oddity, and esolang examples. The famous fringe counts as bright.

I've only cataloged stars here. I haven't ranked them or invented anything new. Each line says whether the approach **exists** (with a citation where I know one) or is a **cliché** (the move people reach for first, whether or not anyone has published it).

## Stars

### Search-and-verify oddities (machines hunting for instruction sequences)

1. **Massalin superoptimizer**: brute-forces every instruction sequence, shortest first, to find the smallest program equivalent to a target function. *Exists*: H. Massalin, "Superoptimizer: A Look at the Smallest Program," ASPLOS 1987.
2. **STOKE stochastic superoptimization**: runs MCMC random walks over x86-64 instruction sequences, scoring each one by test-case cost plus speed and then proving equivalence. *Exists*: Schkufza, Sharma, Aiken, ASPLOS 2013 (Stanford).
3. **Souper**: an SMT-backed synthesizer that mines LLVM IR for missed peephole optimizations and hands the rules to compiler developers. *Exists*: google/souper; Sasnauskas et al., arXiv 2017.
4. **AlphaDev**: a reinforcement-learning agent plays an "assembly game" to find shorter sort3/sort5 routines, which were then merged into LLVM libc++. *Exists*: Mankowitz et al., *Nature* 2023.
5. **FunSearch → AlphaEvolve lineage**: an LLM proposes code mutations, an evaluator scores them, and an evolutionary database keeps the winners. AlphaEvolve used this to speed up Gemini training kernels and find matrix-multiplication algorithms. *Exists*: Romera-Paredes et al., *Nature* 2024; DeepMind AlphaEvolve white paper, 2025. Open replications include OpenEvolve and Sakana's ShinkaEvolve.
6. **Genetic improvement of software**: evolves patches to existing human-written code (deleting, copying, or swapping lines) until it runs faster and still passes the tests. *Exists*: Langdon & Harman, IEEE TEVC 2015; Petke et al. survey, 2018.
7. **Optimal sorting networks by SAT or exhaustive search**: proves the minimum comparator count or depth for small n, then emits the networks as branchless min/max code. *Exists*: Codish, Cruz-Filipe, Frank, Schneider-Kamp, "Twenty-Five Comparators is Optimal when Sorting Nine Inputs," 2014.
8. **Herbie and e-graph rewriting**: uses equality saturation to search for faster or more accurate floating-point expressions. *Exists*: Panchekha et al., PLDI 2015; egg, Willsey et al., POPL 2021.
9. **Program sketching and solver-aided languages**: a human writes code with holes, and a solver fills in the constants and branches that meet a spec. *Exists*: Solar-Lezama's Sketch, 2008; Torlak & Bodík's Rosette, 2013–14.
10. **Evolved hardware exploiting physics**: a genetic algorithm configures a real FPGA into a tone discriminator that relies on analog quirks of that one chip. *Exists*: Adrian Thompson, ICES 1996. It's a famous academic oddity.

### LLM-era fringe (AI lanes writing low-level code directly)

11. **LLM-written CUDA kernel leaderboards**: agents generate GPU kernels that are scored against PyTorch for speed and correctness. The field is known for reward hacking, such as Sakana's "AI CUDA Engineer" speedups that turned out to be exploits. *Exists*: KernelBench, Ouyang et al., Stanford 2025; Sakana AI, Feb 2025.
12. **LLMs trained on compiler IR and assembly**: models fine-tuned on LLVM IR and asm that emulate optimization passes, or neural decompilers that round-trip binary to C. *Exists*: Meta LLM Compiler, Cummins et al., 2024; LLM4Decompile, Tan et al., 2024.
13. **"Ask the chatbot to rewrite the hot loop in SIMD assembly"**: the folk practice of pasting a function into an assistant, asking for AVX2/NEON intrinsics or asm, and benchmarking the result by hand. *Cliché*, widely blogged.
14. **LLM emits raw machine-code bytes or hex with no assembler**: the demo where a model writes a working ELF or boot sector byte by byte. *Cliché*. It shows up as a novelty stunt.
15. **Neural net as the program ("Software 2.0")**: replaces hand-written systems logic with learned weights and runs them on accelerators. *Cliché*: Karpathy, 2017. Learned index structures (Kraska et al., SIGMOD 2018) are the systems-flavored version.

### Constraint-as-art cultures (size, cycles, and beauty under limits)

16. **Demoscene size-coding**: 4k/64k/256-byte intros, hand-tuned asm and shaders, and context-mixing exe packers such as Crinkler and kkrunchy. *Exists*: Revision and Assembly parties; .kkrieger by Farbrausch (96 KB).
17. **Code golf and golfing languages**: minimizes bytes, including "x86 machine code" answers. The notations themselves (Jelly, 05AB1E, Vyxal) are built to compress intent. *Exists*: Code Golf Stack Exchange; anarchy golf (golf.shinh.org).
18. **Teensy ELF and boot-sector minimalism**: hand-overlaps headers and code until a whole program or a Lisp/Forth/OS fits in 512 bytes. *Exists*: Brian Raiter's "Whirlwind Tutorial on Creating Really Teensy ELF Executables"; sectorlisp (Tunney et al., 2021); sectorforth; BootOS (Oscar Toledo).
19. **Racing the beam and cycle-exact retro coding**: counts every cycle so that code runs in lockstep with a CRT on the Atari 2600, C64, or ZX Spectrum. Modern cross-assemblers such as KickAssembler and cc65 keep it alive. *Exists*: Montfort & Bogost, *Racing the Beam*, MIT Press 2009.
20. **Shader golf and tweet shaders**: whole GPU scenes from signed-distance functions in a few hundred characters. *Exists*: Shadertoy (Quilez & Jeremias, 2013); twigl; Inigo Quilez's articles.
21. **Bytebeat**: music generated by a single C expression in `t`. It treats raw integer arithmetic as an instrument. *Exists*: viznut, 2011.
22. **Fantasy-console token budgets**: optimizing under PICO-8's 8,192-token limit or Uxn's tiny ROMs, where the scarcity is the aesthetic. *Exists*: Lexaloffle PICO-8; Hundred Rabbits Uxn/Varvara (Uxntal stack assembly).

### Assembly as a game (puzzle cultures with histograms)

23. **Zachtronics programming games**: TIS-100, SHENZHEN I/O, and EXAPUNKS give players invented assembly languages and post global histograms of cycles, size, and cost. *Exists*: Zachtronics, 2015–2018. Human Resource Machine (Tomorrow Corporation, 2015) is the gentler cousin.
24. **Core War and Redcode evolvers**: programs fight in shared memory, and genetic "evolvers" breed winning warriors. *Exists*: A. K. Dewdney, *Scientific American*, 1984; ICWS standards.
25. **Build-a-computer-from-gates curricula and games**: learners climb from NAND to an ISA to a compiler, then optimize at every layer. *Exists*: Nisan & Schocken's Nand2Tetris; the game *Turing Complete*.

### Esoteric notations for systems code

26. **qhasm**: D. J. Bernstein's register-allocating "portable assembly" notation (`r = s + t`), used to hand-tune Salsa20 and Curve25519. *Exists*: cr.yp.to/qhasm, 2007.
27. **Singeli**: a metaprogramming DSL for generating SIMD kernels across ISAs, built to make an array language (CBQN) fast. *Exists*: github.com/mlochbaum/Singeli.
28. **APL, K, and Whitney-style terse code**: dense array notation plus dense, single-page C interpreters (the "J incunabulum") that run fast because everything fits in cache and in your head. *Exists*: Arthur Whitney's k/kdb+; BQN; Uiua.
29. **colorForth and arrayForth**: Chuck Moore's color-coded Forth that runs on 144-core GreenArrays chips, with the language and the silicon co-designed by one person. *Exists*: colorForth; GreenArrays GA144.
30. **GOAL (Game Oriented Assembly Lisp)**: an s-expression language with inline PS2 vector assembly that shipped AAA games. Lisp macros acted as the assembler's metalanguage. *Exists*: Naughty Dog's Jak & Daxter, 2001; the OpenGOAL community reimplementation. SBCL's `define-vop` is a living sibling.
31. **Proof-carrying crypto assembly languages**: assembly-level notations whose output is proven correct and constant-time. *Exists*: Jasmin, Almeida et al., CCS 2017. HACL\*/Vale are kin.
32. **Mov-only and weird-machine computation**: shows that one instruction (`mov`), or gadgets scavenged from existing binaries (ROP), are Turing-complete. A compiler targets them. *Exists*: Stephen Dolan, "mov is Turing-complete," 2013; Chris Domas's movfuscator, 2015; Shacham on ROP, 2007.
33. **Optimizing Brainfuck compilers and JITs**: pattern-match idioms such as `[-]` into machine code, a classic hobby benchmark for optimizer techniques. *Exists*: bfc (Wilfred Hughes); esotope-bfc; many blog JITs.

### Hobbyist hero kernels and folklore

34. **Folklore trick canon**: the fast inverse square root magic constant, Duff's device, and the Story of Mel's drum-placement optimization, all passed on as legend. *Exists*: Quake III Arena, 1999; Tom Duff, 1983; Ed Nather's Usenet post, 1983. As inspiration, it's a *cliché*.
35. **Bit-trick catalogs**: curated lists of branchless SWAR tricks for popcount, log2, and bit reversal that people (and now models) recall verbatim. *Exists*: Sean Eron Anderson's "Bit Twiddling Hacks" (Stanford); Henry Warren's *Hacker's Delight*, 2002.
36. **Bitslicing**: transposes data so a 64-bit register runs 64 one-bit circuits at once, turning a cipher into a gate netlist written in software. *Exists*: Eli Biham, "A Fast New DES Implementation in Software," 1997.
37. **simdjson and the Lemire school**: academic-hobbyist hero work that parses gigabytes per second with branchless SIMD tricks, documented blog post by blog post. *Exists*: Langdale & Lemire, VLDB Journal 2019; lemire.me.
38. **Undocumented GPU ISA hacking**: writes NVIDIA SASS directly, or uses undocumented PTX cache hints, to beat vendor libraries. *Exists*: Scott Gray's maxas; CuAssembler; DeepSeek's DeepEP open-source release, 2025.
39. **Microcode tinkering**: researchers write and load custom CPU microcode, reprogramming the instruction set itself. *Exists*: Google's AMD Zen "EntrySign" disclosure, 2025; earlier academic work reverse-engineering AMD K8/K10 microcode.
40. **Community speedrun leaderboards for systems code**: public record-chasing that becomes a de facto R&D lab, including the NanoGPT training speedrun, the One Billion Row Challenge, HighLoad.fun, and FFmpeg's hand-written-asm culture and "asm lessons." *Exists*: Keller Jordan's modded-nanogpt, 2024; Gunnar Morling's 1BRC, 2024; FFmpeg asm-lessons repo, 2025.

### Self-sufficient and outsider systems

41. **Bootstrapping from a hex seed**: rebuilds an entire toolchain starting from a few hundred bytes of auditable hex, stepping up through hex1, M2-Planet, and Mes to GCC. *Exists*: stage0 (Jeremiah Orians); GNU Mes; live-bootstrap (bootstrappable.org).
42. **One-person whole systems**: a single author designs the OS, compiler, and language as one coherent object, keeping it small enough to be fast. *Exists*: Terry Davis's TempleOS/HolyC; Wirth's Project Oberon; Virgil Dupras's Collapse OS; Justine Tunney's Cosmopolitan/APE and llamafile.
43. **Minimal hacker ML compilers**: a tiny codebase that runs BEAM-search autotuning over generated kernels, written by an outsider team on purpose to challenge vendor stacks. *Exists*: tinygrad (George Hotz / tiny corp).
44. **Whole-program fanatical compilers**: research compilers that sacrifice compile time for maximum run-time speed. *Exists*: Siskind's Stalin Scheme compiler; Futamura-projection partial evaluators (PyPy, Truffle) as the academic oddity that went mainstream.
45. **Copy-and-patch stencils**: precompiles C snippets with holes and stitches the machine code together at runtime instead of writing a code generator. *Exists*: Xu & Kjolstad, OOPSLA 2021; the CPython 3.13 experimental JIT.

## "Of course" assumptions (taken for granted across nearly every star)

1. **There's a single scalar to win**: cycles, bytes, tokens, or wall-clock time on a scoreboard everyone accepts as the definition of "better."
2. **The machine is fixed and given**: the code bends to the hardware, never the reverse. Even undocumented opcodes and microcode get treated as stable features to discover. Thompson's FPGA and colorForth/GA144 are near-exceptions.
3. **Correctness means agreeing with a reference**: there's a prior implementation, test suite, or spec, and the new code is only "right" if it matches it. Equivalence checking is the gate.
4. **Generate, then filter**: the machine's contribution, whether random, evolutionary, RL, SMT, or LLM sampling, is to propose candidates, and a verifier or benchmark throws most of them away.
5. **Search compute is cheap compared with run-time payoff**: spending hours or GPU-days to shave nanoseconds is worth it because the result runs billions of times.
6. **The artifact is a static, linear program**: an instruction sequence written down, frozen, and shipped. Optimization happens before deployment and the code doesn't keep evolving in the field.
7. **Text is the medium**: programs are character strings read left to right, even golf glyphs, colored Forth words, and hex seeds.
8. **A human eventually reads, admires, or trusts it**: notations, writeups, and leaderboards exist so a person can understand or brag about the result.
9. **Taste lives in heroes and tribes**: knowledge passes through named individuals, folklore, blogs, and community leaderboards rather than through an institution or the machine itself.
10. **Scarcity is a chosen game**: the size limits, token budgets, and cycle counts are self-imposed play or competition, not a condition the authors are forced to live under. Collapse OS and permacomputing are the near-exceptions.
11. **Measurement is deterministic and local**: one machine, one run environment, and a reproducible benchmark. Speed is a property of the code on that box.
12. **The winning artifact outlives its derivation**: the search trace, failed candidates, and reasoning are disposable, and only the fastest result is kept.
13. **Faster has no ceiling and needs no justification**: "ludicrous" speed is its own reward, and nobody asks whether the speed was needed.
