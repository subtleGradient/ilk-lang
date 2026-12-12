/*
 * The native half of the AArch64 differential test (macOS on AArch64: cake; or Linux on AArch64: renegade, built
 * static on another AArch64 Linux host, since renegade has no compiler). See README.md.
 *
 * For each admitted encoding (the ids and masks in ../test/encodings.txt) it generates cases: a random
 * instruction word of that encoding plus a random pre-state. It runs the single instruction natively and
 * writes one record per case to stdout: the word, the pre-state, the post-state, the next PC. The Lean
 * half (A64Diff.lean) reads the stream, runs the same word on the same pre-state in the model, and
 * compares the two post-states. This program does not know the model: its only knowledge of instruction
 * meaning is what an operand field is (register, immediate, condition) and what it takes to keep one
 * instruction safe to run (a pointer into the sandbox for a load or store, a landing pad for a branch).
 *
 * How one instruction runs. A 16 KiB MAP_JIT page holds, around the instruction under test:
 *   - an entry veneer: loads x0 from a literal written per case and falls into the instruction;
 *   - around the instruction, every word within BR_K words is `brk #0` (and so is each far branch target).
 *     Wherever the instruction continues, it traps there. The SIGTRAP handler copies the post-state out of
 *     the signal context (X0-X30, SP, NZCV, V0-V31 and the PC the trap came from, which is the next PC)
 *     and resumes at a64_resume (a64stub.S), which restores the harness's callee-saved registers.
 *   FPCR is part of the state: written and read back before the case, taken from the signal context after it,
 *   and read once more in a64_resume (the two readings must agree).
 *   No register or system register is borrowed between the instruction and the capture. (An earlier exit
 *   parked x0 in TPIDR_EL0 for two instructions; macOS does not keep that register across a context switch
 *   there, and 2 of 3,578,224 cases came back with x0 = 0x1008 or 0x1009: a harness fault, not the model's.)
 * Memory instructions touch only the 256-byte sandbox inside the context.
 *
 * Not exercised natively (the model's behaviour there is stated, not tested; see README.md): x18 (the
 * macOS platform register) as an operand; RET through XZR; B and B.cond offsets other than the near ones
 * (+-BR_K words) and the 16 far ones listed in far_init. A misaligned SP used as a base is run: the hardware
 * raises SIGBUS before it does anything, the handler captures the unchanged state, the record is flagged (mode bit 1).
 */
#define _DARWIN_C_SOURCE 1
#define _GNU_SOURCE 1
#ifdef __APPLE__
#include <libkern/OSCacheControl.h>
#include <pthread.h>
#else
#include <ucontext.h>
#endif
#include <signal.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>

/* ------------------------------------------------------------------------------------------ context */

typedef struct {
  uint64_t x[31];
  uint64_t sp, nzcv, veneer, tp;
  uint64_t fpcr, fpcr_own, fpcr_set, fpcr_after; /* the case's; the harness's; read back before; read after */
  uint64_t pad1[9];
  uint8_t v[32][16];
  uint8_t pad2[128];
  uint8_t mem[256];
  uint64_t sx[12], ssp, pad3, sd[8], stp;
} Ctx;
_Static_assert(offsetof(Ctx, sp) == 248 && offsetof(Ctx, nzcv) == 256 && offsetof(Ctx, veneer) == 264, "ctx");
_Static_assert(offsetof(Ctx, fpcr) == 280 && offsetof(Ctx, fpcr_set) == 296 && offsetof(Ctx, fpcr_after) == 304, "ctx");
_Static_assert(offsetof(Ctx, v) == 384 && offsetof(Ctx, mem) == 1024 && offsetof(Ctx, sx) == 1280, "ctx");
_Static_assert(offsetof(Ctx, ssp) == 1376 && offsetof(Ctx, sd) == 1392 && offsetof(Ctx, stp) == 1456, "ctx");

/* A machine state as it is written to the stream. */
typedef struct {
  uint64_t x[31], sp, nzcv, fpcr;
  uint8_t v[32][16];
  uint8_t mem[256];
} Img;

typedef struct {
  uint16_t enc, mode;
  uint32_t word;
  uint64_t pc, buf, nextpc;
  Img pre, post;
} Rec;
_Static_assert(sizeof(Rec) == 2112, "record layout is read by A64Diff.lean");

uint64_t g_ctx; /* read by a64stub.S */
extern void a64_run(Ctx *);
extern void a64_resume(void);
extern void a64_fmul4(uint32_t *y, const uint32_t *a, const uint32_t *b, uint64_t fpcr, uint64_t *seen);

static Ctx *ctx;
static uint32_t *jit;
static uint64_t g_x18;

enum { PAGE_WORDS = 4096, SLOT = 2048, BR_K = 1024, LIT = 12 };
#define BRK 0xD4200000u /* brk #0 */

/* The two hosts differ in three places only: how a page of code is made writable and then run (macOS: MAP_JIT and a
   per-thread switch; Linux: one read-write-execute mapping), how the instruction cache is flushed, and the layout
   of the signal context (on_fault). On Linux x18 is an ordinary temporary, so compiled code may change it between
   two cases: a64_run stores the live x18 in ctx->tp on entry, and that is the case's x18 (exec_native). */
#ifdef __APPLE__
#define JIT_FLAGS (MAP_PRIVATE | MAP_ANON | MAP_JIT)
#define jit_writable(on) pthread_jit_write_protect_np(!(on))
#define jit_flush(p, n) sys_icache_invalidate((p), (n))
#else
#define JIT_FLAGS (MAP_PRIVATE | MAP_ANONYMOUS)
#define jit_writable(on) ((void)0)
#define jit_flush(p, n) __builtin___clear_cache((char *)(p), (char *)(p) + (n))
#endif

/* ------------------------------------------------------------------------------------------ the JIT page */

static uint32_t b_to(uint32_t from, uint32_t to, uint32_t op) { return op | (((uint32_t)(to - from)) & 0x3ffffff); }

static void jit_init(void) {
  /* The page sits in the middle of an address range reserved for it (PROT_NONE costs nothing), so that a far
     branch target 128 MiB either side lies inside memory this program owns and may map over. */
  uint64_t span = 272ull << 20;
  char *res = mmap(NULL, span, PROT_NONE, MAP_PRIVATE | MAP_ANONYMOUS | MAP_NORESERVE, -1, 0);
  if (res == MAP_FAILED) { perror("mmap reserve"); exit(2); }
  void *mid = (void *)(((uint64_t)res + span / 2) & ~16383ull);
  munmap(res, span); /* MAP_JIT cannot be MAP_FIXED: free the range and map at the address as a hint */
  jit = mmap(mid, PAGE_WORDS * 4, PROT_READ | PROT_WRITE | PROT_EXEC, JIT_FLAGS, -1, 0);
  if (jit != mid) { perror("mmap MAP_JIT"); exit(2); }
  jit_writable(1);
  for (int i = 0; i < PAGE_WORDS; i++) jit[i] = BRK;
  jit[0] = 0x58000000 | (LIT << 5);             /* ldr x0, [literal at word LIT]: the case's x0 */
  jit[1] = b_to(1, SLOT, 0x14000000);           /* b slot */
  jit_writable(0);
  jit_flush(jit, PAGE_WORDS * 4);
}

/* Far branch targets. A taken B or B.cond reaches PC + 4 * offset with offsets up to +-2^25 (B) and +-2^18
   (B.cond) words, which tests the sign extension of the whole immediate. Each far target lies on a page of its
   own (mapped at its address as a hint; the run stops if the kernel gives another) holding `brk #0`. */
static const int far19[8] = {262143, -262144, 200000, -200000, 131071, -131072, 4096, -4096};
static const int far26[8] = {33554431, -33554432, 20000000, -20000000, 16777215, -16777216, 1048576, -1048576};
static void far_init(void) {
  uint64_t a = (uint64_t)(void *)&jit[SLOT];
  for (int k = 0; k < 16; k++) {
    int off = k < 8 ? far19[k] : far26[k - 8];
    uint64_t t = a + 4 * (int64_t)off, page = t & ~16383ull;
    void *p = mmap((void *)page, 16384, PROT_READ | PROT_WRITE | PROT_EXEC, JIT_FLAGS, -1, 0);
    if (p != (void *)page) { fprintf(stderr, "a64native: no page at %llx for far branch offset %d\n", (unsigned long long)page, off); exit(2); }
    jit_writable(1);
    for (int i = 0; i < 4096; i++) ((uint32_t *)p)[i] = BRK;
    jit_writable(0);
    jit_flush(p, 16384);
  }
}

/* ------------------------------------------------------------------------------------------ random */

typedef struct { uint64_t s; } Rng;
static uint64_t rng(Rng *r) {
  uint64_t z = (r->s += 0x9e3779b97f4a7c15ull);
  z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ull;
  z = (z ^ (z >> 27)) * 0x94d049bb133111ebull;
  return z ^ (z >> 31);
}
static uint64_t below(Rng *r, uint64_t n) { return rng(r) % n; }

/* A 64-bit register value: edge values and sign boundaries often, random patterns otherwise. */
static uint64_t rv64(Rng *r, int edge) {
  uint64_t sel = below(r, edge ? 12 : 17);
  uint64_t u = rng(r);
  switch (sel) {
  case 0: return 0;
  case 1: return 1;
  case 2: return ~0ull;
  case 3: return 0x8000000000000000ull;
  case 4: return 0x7fffffffffffffffull;
  case 5: return 0x80000000ull;
  case 6: return 0x7fffffffull;
  case 7: return 0xffffffffull;
  case 8: return 0xffffffff80000000ull;
  case 9: return 0x100000000ull;
  case 10: return u & 0xff;
  case 11: return -(u & 0xff);
  case 12: return u >> below(r, 64);                 /* random width, zero-extended */
  case 13: return (uint64_t)(int64_t)((int64_t)u >> below(r, 64)); /* random width, sign-extended */
  case 14: return u & 0xffffffffull;
  default: return u;
  }
}

static uint32_t rv32(Rng *r, int edge) {
  uint64_t sel = below(r, edge ? 9 : 13);
  uint32_t u = (uint32_t)rng(r);
  switch (sel) {
  case 0: return 0;
  case 1: return 1;
  case 2: return 0xffffffffu;
  case 3: return 0x80000000u;
  case 4: return 0x7fffffffu;
  case 5: return 2;
  case 6: return 0xfffffffeu;
  case 7: return 0x80000001u;
  case 8: return 0x7ffffffeu;
  case 9: return u >> below(r, 32);
  default: return u;
  }
}

/* ------------------------------------------------------------------------------------------ encodings */

enum Kind {
  K_ADDIMM, K_SUBSIMMW, K_UBFM, K_ANDIMM, K_ADDEXT, K_SUBEXT, K_ADDSH, K_SUBSSH, K_ORRSH, K_MOVZ32, K_MOVZ64,
  K_MOVN32, K_MADD, K_CSINVW, K_BCOND, K_B, K_RET, K_LDRW, K_STRW, K_DUP, K_MOVI, K_INS, K_ORRV, K_ANDV, K_BICV,
  K_LD1, K_ST1, K_CMEQZ, K_CMGEZ, K_CMEQ, K_CMGE, K_SUBV, K_ADDV, K_ABS, K_FMUL, K_LD1X4, K_LD1X4P, K_ST1X4P,
  K_ADR, K_UDIV, K_MSUB, K_LDRB, K_STRB, K_SETUP
};
/* gpr: which of the fields are general-purpose register numbers (so they must avoid x18) */
enum { D = 1, N = 2, M = 4, A = 8 };
typedef struct { const char *id; enum Kind kind; int gpr; } Meta;
static const Meta metas[] = {
  {"ADD_64_addsub_imm", K_ADDIMM, D | N}, {"SUBS_32S_addsub_imm", K_SUBSIMMW, D | N},
  {"UBFM_64M_bitfield", K_UBFM, D | N}, {"AND_64_log_imm", K_ANDIMM, D | N},
  {"ADD_64_addsub_ext", K_ADDEXT, D | N | M}, {"SUB_64_addsub_ext", K_SUBEXT, D | N | M},
  {"ADD_64_addsub_shift", K_ADDSH, D | N | M}, {"SUBS_64_addsub_shift", K_SUBSSH, D | N | M},
  {"ORR_64_log_shift", K_ORRSH, D | N | M}, {"MOVZ_32_movewide", K_MOVZ32, D}, {"MOVZ_64_movewide", K_MOVZ64, D},
  {"MOVN_32_movewide", K_MOVN32, D}, {"MADD_64A_dp_3src", K_MADD, D | N | M | A},
  {"CSINV_32_condsel", K_CSINVW, D | N | M}, {"B_only_condbranch", K_BCOND, 0}, {"B_only_branch_imm", K_B, 0},
  {"RET_64R_branch_reg", K_RET, 0}, {"LDR_32_ldst_regoff", K_LDRW, D | N | M}, {"STR_32_ldst_regoff", K_STRW, D | N | M},
  {"DUP_asimdins_DR_r", K_DUP, N}, {"MOVI_asimdimm_L_sl", K_MOVI, 0}, {"INS_asimdins_IR_r", K_INS, N},
  {"ORR_asimdsame_only", K_ORRV, 0}, {"AND_asimdsame_only", K_ANDV, 0}, {"BIC_asimdsame_only", K_BICV, 0},
  {"LD1_asisdlsep_I1_i1", K_LD1, N}, {"ST1_asisdlsep_I1_i1", K_ST1, N}, {"CMEQ_asimdmisc_Z", K_CMEQZ, 0},
  {"CMGE_asimdmisc_Z", K_CMGEZ, 0}, {"CMEQ_asimdsame_only", K_CMEQ, 0}, {"CMGE_asimdsame_only", K_CMGE, 0},
  {"SUB_asimdsame_only", K_SUBV, 0}, {"ADD_asimdsame_only", K_ADDV, 0}, {"ABS_asimdmisc_R", K_ABS, 0},
  {"FMUL_asimdsame_only", K_FMUL, 0}, {"LD1_asisdlse_R4_4v", K_LD1X4, N}, {"LD1_asisdlsep_I4_i4", K_LD1X4P, N},
  {"ST1_asisdlsep_I4_i4", K_ST1X4P, N},
  {"ADR_only_pcreladdr", K_ADR, D}, {"UDIV_64_dp_2src", K_UDIV, D | N | M}, {"MSUB_64A_dp_3src", K_MSUB, D | N | M | A},
  {"LDRB_32BL_ldst_regoff", K_LDRB, D | N | M}, {"STRB_32BL_ldst_regoff", K_STRB, D | N | M},
};

/* UDIV's edge operands: every ordered pair is run as (dividend, divisor). Zero as a divisor, the largest dividend
   by one, the sign boundaries (a signed divide differs there), powers of two and their neighbours, and pairs whose
   quotient is 0, 1 or just under a power of two. */
static const uint64_t divpool[] = {
  0, 1, 2, 3, 7, 10, 0xff, 0x100, 0xffffffffull, 0x100000000ull, 0x100000001ull, 0x7fffffffffffffffull,
  0x8000000000000000ull, 0x8000000000000001ull, 0xfffffffffffffffeull, 0xffffffffffffffffull, 9999999999ull,
  10000000000ull, 0x123456789abcdef0ull, 0xfedcba9876543210ull,
};
enum { NDIV = (int)(sizeof divpool / sizeof divpool[0]) };
/* ADR's 21-bit immediates for the edge set: both ends, both sides of zero and of the sign bit, single bits. */
static const int adrlist[32] = {0, 1, 2, 3, 4, -1, -2, -3, -4, 1048575, -1048576, 1048574, -1048575, 524288, -524288,
                                524287, -524289, 4096, -4096, 4095, -4097, 65536, -65536, 255, 256, -255, -256,
                                0x55555, -0x55556, 0xaaaab - 0x100000, 0x74, 0x114};

/* ------------------------------------------------------------------------------------------ float32 operands */

/* The edge pool for FMUL, as positive words; every value is also used negated. */
static const uint32_t fpool[] = {
  0x00000000, 0x00000001, 0x00000002, 0x00000003, 0x00400000, 0x007ffffe, 0x007fffff, /* zero; subnormals, smallest to largest */
  0x00800000, 0x00800001, 0x00ffffff, 0x01000000,                                     /* the smallest normals */
  0x1f800000, 0x1fffffff, 0x20000000, 0x20000001, 0x20800000, /* 2^-64, 2^-63, 2^-62: their products land on the normal border */
  0x3f000000, 0x3f7fffff, 0x3f800000, 0x3f800001, 0x3fc00000, 0x3fffffff, 0x40000000, 0x40400000, /* 0.5, 1 and its neighbours, 1.5, 2, 3 */
  0x5f000000, 0x5f7fffff, 0x5f800000, 0x5f800001,                                     /* 2^63, 2^64: products at the overflow border */
  0x7f000000, 0x7f7ffffe, 0x7f7fffff,                                                 /* the largest finite */
  0x7f800000,                                                                         /* infinity */
  0x7f800001, 0x7fa00000, 0x7fbfffff,                                                 /* signalling NaNs */
  0x7fc00000, 0x7fc00001, 0x7fd12345, 0x7fffffff,                                     /* quiet NaNs */
};
enum { NPOOL = 2 * (int)(sizeof fpool / sizeof fpool[0]), NPAIRS = NPOOL * NPOOL };
static uint32_t pool_at(int i) { return fpool[i / 2] | ((uint32_t)(i & 1) << 31); }
/* Ordered pair number k of the pool, 0 <= k < NPAIRS. */
static void pool_pair(uint64_t k, uint32_t *a, uint32_t *b) { *a = pool_at((int)(k / NPOOL)); *b = pool_at((int)(k % NPOOL)); }

/* A 23-bit fraction: random, short (so that products are exact or tie), or an end of the range. */
static uint32_t ffrac(Rng *r) {
  switch (below(r, 6)) {
  case 0: return 0;
  case 1: return 0x7fffff;
  case 2: return (uint32_t)below(r, 2048) << 12;
  case 3: { int k = 1 + (int)below(r, 23); return ((uint32_t)rng(r) & ((1u << k) - 1)) << (23 - k); }
  case 4: return 1u << below(r, 23);
  default: return (uint32_t)rng(r) & 0x7fffff;
  }
}
static uint32_t clampe(int e) { return (uint32_t)(e < 0 ? 0 : e > 254 ? 254 : e); }

/* One pair of FMUL operands, aimed by `kind`:
   0 pool x pool · 1 pool x random bits · 2 random bits x pool · 3 random bits x random bits
   4 a tie in the normal range, by construction, or one unit either side of it
   5 results around the subnormal border and below · 6 results around the overflow border · 7 any exponent, short fractions */
enum { NKINDS = 8 };
static void fpair(Rng *r, int kind, uint32_t *a, uint32_t *b) {
  uint32_t sa = (uint32_t)below(r, 2) << 31, sb = (uint32_t)below(r, 2) << 31;
  switch (kind) {
  case 0: *a = pool_at((int)below(r, NPOOL)); *b = pool_at((int)below(r, NPOOL)); return;
  case 1: *a = pool_at((int)below(r, NPOOL)); *b = (uint32_t)rng(r); return;
  case 2: *a = (uint32_t)rng(r); *b = pool_at((int)below(r, NPOOL)); return;
  case 3: *a = (uint32_t)rng(r); *b = (uint32_t)rng(r); return;
  case 4: {
    /* (2^23 + f) * (2^23 + 2^(23-j)) with the low j bits of f equal to 100..0 has, below the 24 bits kept when the product
       is under 2^47, exactly a half. One unit added to or taken from f makes it just over or just under. */
    int j = 1 + (int)below(r, 23);
    uint32_t f = ((uint32_t)rng(r) & 0x7fffff & ~((1u << j) - 1)) | (1u << (j - 1));
    uint32_t nudge = (uint32_t)below(r, 4);
    if (nudge == 0) f = (f + 1) & 0x7fffff;
    if (nudge == 1) f = (f - 1) & 0x7fffff;
    int ea = 1 + (int)below(r, 254), lo = 129 - ea < 1 ? 1 : 129 - ea, hi = 379 - ea > 254 ? 254 : 379 - ea;
    int eb = lo + (int)below(r, (uint64_t)(hi - lo + 1));
    uint32_t x = (uint32_t)ea << 23 | f, y = (uint32_t)eb << 23 | (j == 23 ? 1u : (1u << (23 - j)));
    if (below(r, 2)) { uint32_t t = x; x = y; y = t; }
    *a = sa | x; *b = sb | y; return;
  }
  default: {
    int e = below(r, 2) ? 1 + (int)below(r, 254) : 1 + (int)below(r, 127);
    int target = kind == 5 ? (int)below(r, 34) - 30 : kind == 6 ? 250 + (int)below(r, 8) : 1 + (int)below(r, 253);
    uint32_t x = (uint32_t)e << 23 | ffrac(r), y = clampe(target + 127 - e) << 23 | ffrac(r);
    if (below(r, 2)) { uint32_t t = x; x = y; y = t; }
    *a = sa | x; *b = sb | y; return;
  }
  }
}

/* Statistics only: is the exact product of two finite floats exactly half way between two neighbouring float32
   values? (The comparison never uses this; the count shows that the ties were there.) */
static int is_tie(uint32_t a, uint32_t b) {
  uint32_t ea = a >> 23 & 255, eb = b >> 23 & 255, fa = a & 0x7fffff, fb = b & 0x7fffff;
  if (ea == 255 || eb == 255) return 0;
  uint64_t p = (uint64_t)(ea ? fa | 0x800000 : fa) * (eb ? fb | 0x800000 : fb);
  if (!p) return 0;
  int e = (int)(ea ? ea : 1) + (int)(eb ? eb : 1) - 300;  /* the product is p * 2^e */
  int drop = 64 - __builtin_clzll(p) - 24;                /* bits below the 24 a normal result keeps */
  if (-149 - e > drop) drop = -149 - e;                   /* a subnormal result keeps fewer */
  if (drop <= 0 || drop > 62) return 0;
  return (p & ((1ull << drop) - 1)) == 1ull << (drop - 1);
}

typedef struct { char id[64]; uint32_t mask, value; const Meta *meta; } Enc;
static Enc encs[256];
static int nenc;

static const int offlist[16] = {1, -1, 2, -2, 3, -3, 5, -5, 100, -100, 512, -512, 1023, -1023, 1024, -1024};
static const uint16_t imm16list[16] = {0, 1, 2, 0x7fff, 0x8000, 0x8001, 0xffff, 0x00ff, 0xff00, 0x1234,
                                       0xabcd, 0x5555, 0xaaaa, 0xfffe, 0x0100, 0x4000};

/* The structured edge set of a kind: `ne` combinations of the fields it enumerates, each run with `reps`
   different pre-states drawn from the edge pool. */
static void edge_size(enum Kind k, uint64_t *ne, uint64_t *reps) {
  switch (k) {
  case K_ADDIMM: case K_SUBSIMMW: *ne = 8192; *reps = 2; break;
  case K_SETUP: *ne = 256; *reps = 8; break;
  case K_UBFM: *ne = 4096; *reps = 2; break;
  case K_ANDIMM: *ne = 8192; *reps = 2; break;
  case K_ADDEXT: case K_SUBEXT: *ne = 5; *reps = 64; break;
  case K_ADDSH: case K_SUBSSH: case K_ORRSH: *ne = 64; *reps = 16; break;
  case K_MOVZ32: case K_MOVN32: *ne = 32; *reps = 8; break;
  case K_MOVZ64: *ne = 64; *reps = 4; break;
  case K_MADD: case K_MSUB: *ne = 1; *reps = 4096; break;
  case K_ADR: *ne = 32; *reps = 64; break;
  case K_UDIV: *ne = NDIV * NDIV; *reps = 8; break;
  case K_LDRB: case K_STRB: *ne = 256; *reps = 8; break;
  case K_CSINVW: *ne = 256; *reps = 16; break;
  case K_BCOND: *ne = 16 * 16 * 24; *reps = 1; break;
  case K_B: *ne = 2 * BR_K + 16; *reps = 1; break;
  case K_RET: *ne = 30 * 16; *reps = 2; break;
  case K_LDRW: case K_STRW: *ne = 2 * 253; *reps = 4; break;
  case K_LD1: case K_ST1: *ne = 241; *reps = 8; break;
  case K_LD1X4: case K_LD1X4P: case K_ST1X4P: *ne = 193; *reps = 8; break;
  case K_FMUL: *ne = NPAIRS / 4; *reps = 2; break;
  case K_MOVI: *ne = 1024; *reps = 2; break;
  case K_INS: *ne = 4; *reps = 1024; break;
  case K_DUP: *ne = 1; *reps = 4096; break;
  default: *ne = 1; *reps = 8192; break;
  }
}

/* ------------------------------------------------------------------------------------------ one case */

typedef struct { uint32_t word; int mis; Img pre; uint64_t buf; } Case;
static int64_t g_fpcr_all = -1; /* --fpcr V: every case runs with FPCR = V (a run that must fail on FMUL) */

static uint32_t setf(uint32_t w, int lo, int width, uint32_t val) {
  uint32_t m = ((1u << width) - 1) << lo;
  return (w & ~m) | ((val << lo) & m);
}
static uint32_t getf(uint32_t w, int lo, int width) { return (w >> lo) & ((1u << width) - 1); }
static int free_field(uint32_t mask, int lo, int width) { return (mask & (((1u << width) - 1) << lo)) == 0; }

/* DecodeBitMasks' reservation rule for a 64-bit AND (immediate), written afresh from the Arm pseudocode. */
static int andimm_valid(uint32_t w) {
  uint32_t n = getf(w, 22, 1), imms = getf(w, 10, 6);
  uint32_t t = (n << 6) | (~imms & 0x3f);
  int len = -1;
  for (int i = 6; i >= 0; i--) if (t >> i & 1) { len = i; break; }
  if (len < 1) return 0;
  uint32_t levels = (1u << len) - 1;
  if ((imms & levels) == levels) return 0;
  return 1;
}

static int nonx18(Rng *r) { int v = (int)below(r, 30); return v >= 18 ? v + 1 : v; } /* 0..30 without 18 */

static void gen_state(Rng *r, Img *p, int edge) {
  for (int i = 0; i < 31; i++) p->x[i] = rv64(r, edge);
  for (int i = 0; i < 31; i++) if (below(r, 8) == 0) p->x[i] = p->x[below(r, 31)];
  p->x[18] = g_x18;
  p->sp = rv64(r, edge);
  p->nzcv = (uint64_t)below(r, 16) << 28;
  /* FPCR: 0 in half of the cases; otherwise RMode, FZ and DN at random (bits 22-25). No admitted instruction
     but FMUL depends on it, and none writes it; FMUL's cases set it to 0 (the model defines nothing else). */
  p->fpcr = below(r, 2) ? 0 : (uint64_t)below(r, 16) << 22;
  for (int i = 0; i < 32; i++) {
    uint32_t l[4];
    for (int j = 0; j < 4; j++) l[j] = rv32(r, edge);
    memcpy(p->v[i], l, 16);
  }
  for (int i = 0; i < 32; i++) {
    if (below(r, 4) == 0) { uint32_t *a = (uint32_t *)p->v[i], *b = (uint32_t *)p->v[below(r, 32)]; for (int j = 0; j < 4; j++) if (below(r, 3) == 0) a[j] = b[j]; }
    if (below(r, 12) == 0) memcpy(p->v[i], p->v[below(r, 32)], 16);
    if (below(r, 16) == 0) memset(p->v[i], 0, 16);
  }
  for (int i = 0; i < 256; i++) p->mem[i] = (uint8_t)rng(r);
  for (int i = 0; i < 256; i += 4) if (below(r, 4) == 0) { uint32_t e = rv32(r, 1); memcpy(p->mem + i, &e, 4); }
}

/* Build the case: returns 0 when this index of an enumeration is not a valid instruction (skipped). */
static int gen_case(const Enc *e, Rng *r, int edge, uint64_t idx, Case *c) {
  const Meta *m = e->meta;
  uint32_t w = e->value | ((uint32_t)rng(r) & ~e->mask);
  uint64_t ne, reps;
  edge_size(m->kind, &ne, &reps);
  uint64_t combo = edge ? idx / reps : 0;
  c->mis = 0;
  c->buf = (uint64_t)(void *)ctx->mem;
  gen_state(r, &c->pre, edge);
  uint32_t rn, rm;

  /* operand register fields: sometimes SP/XZR (31), sometimes equal to each other */
  if (free_field(e->mask, 5, 5) && below(r, 8) == 0) w = setf(w, 5, 5, 31);
  if (free_field(e->mask, 0, 5) && below(r, 8) == 0) w = setf(w, 0, 5, getf(w, 5, 5));
  if (free_field(e->mask, 0, 5) && below(r, 12) == 0) w = setf(w, 0, 5, 31);
  if (free_field(e->mask, 16, 5) && below(r, 8) == 0) w = setf(w, 16, 5, getf(w, 5, 5));
  if (free_field(e->mask, 16, 5) && below(r, 12) == 0) w = setf(w, 16, 5, 31);
  if (m->kind == K_MADD || m->kind == K_MSUB) {
    if (below(r, 4) == 0) w = setf(w, 10, 5, 31);
    else if (below(r, 6) == 0) w = setf(w, 10, 5, getf(w, 0, 5));
  }
  if (m->gpr & D && getf(w, 0, 5) == 18) w = setf(w, 0, 5, nonx18(r));
  if (m->gpr & N && getf(w, 5, 5) == 18) w = setf(w, 5, 5, nonx18(r));
  if (m->gpr & M && getf(w, 16, 5) == 18) w = setf(w, 16, 5, nonx18(r));
  if (m->gpr & A && getf(w, 10, 5) == 18) w = setf(w, 10, 5, nonx18(r));

  switch (m->kind) {
  case K_SETUP: {
    uint32_t op = w >> 24;
    if (op == 0xb9 || op == 0xf9) {
      unsigned bytes = op == 0xb9 ? 4 : 8;
      unsigned off = (edge ? combo : rng(r)) % (257 - bytes);
      c->pre.x[27] = c->buf + off - bytes * getf(w, 10, 12);
    } else if (edge && (op == 0xb5 || op == 0xb7)) {
      c->pre.x[w & 31] = divpool[idx % NDIV];
    }
    break;
  }
  case K_ADDIMM: case K_SUBSIMMW:
    if (edge) w = setf(setf(w, 22, 1, combo >> 12), 10, 12, combo & 0xfff);
    else if (below(r, 4) == 0) { static const uint16_t s[5] = {0, 1, 0xfff, 0x800, 0x7ff}; w = setf(w, 10, 12, s[below(r, 5)]); }
    break;
  case K_UBFM:
    if (edge) w = setf(setf(w, 16, 6, combo >> 6), 10, 6, combo & 63);
    break;
  case K_ANDIMM:
    if (edge) w = setf(setf(setf(w, 22, 1, combo >> 12), 16, 6, (combo >> 6) & 63), 10, 6, combo & 63);
    if (!andimm_valid(w)) { if (edge) return 0; do w = setf(w, 10, 6, rng(r)); while (!andimm_valid(w)); }
    break;
  case K_ADDEXT: case K_SUBEXT:
    w = setf(w, 10, 3, edge ? combo : below(r, 5));
    break;
  case K_ADDSH: case K_SUBSSH: case K_ORRSH:
    if (edge) w = setf(w, 10, 6, combo);
    break;
  case K_MOVZ32: case K_MOVN32:
    if (edge) w = setf(setf(w, 21, 1, combo & 1), 5, 16, imm16list[combo >> 1]);
    else if (below(r, 4) == 0) w = setf(w, 5, 16, imm16list[below(r, 16)]);
    break;
  case K_MOVZ64:
    if (edge) w = setf(setf(w, 21, 2, combo & 3), 5, 16, imm16list[combo >> 2]);
    else if (below(r, 4) == 0) w = setf(w, 5, 16, imm16list[below(r, 16)]);
    break;
  case K_CSINVW:
    if (edge) { w = setf(w, 12, 4, combo & 15); c->pre.nzcv = (uint64_t)((combo >> 4) & 15) << 28; }
    break;
  case K_BCOND: case K_B: case K_RET: {
    int off;
    if (m->kind == K_B) off = !edge ? 0 : idx < BR_K ? (int)idx - BR_K : idx < 2 * BR_K ? (int)idx - BR_K + 1
                          : (idx - 2 * BR_K < 8 ? far19[idx - 2 * BR_K] : far26[idx - 2 * BR_K - 8]);
    else if (m->kind == K_RET) off = edge ? offlist[combo & 15] : 0;
    else { uint32_t oi = (combo >> 8) % 24; off = !edge ? 0 : oi < 16 ? offlist[oi] : far19[oi - 16]; }
    if (!edge) {
      do off = (int)below(r, 2 * BR_K + 1) - BR_K; while (off == 0);
      if (below(r, 3) == 0) off = (int)below(r, 7) - 3;
      if (off == 0) off = 1;
      if (below(r, 6) == 0 && m->kind == K_B) off = below(r, 2) ? far19[below(r, 8)] : far26[below(r, 8)];
      if (below(r, 6) == 0 && m->kind == K_BCOND) off = far19[below(r, 8)];
    }
    if (m->kind == K_BCOND) {
      if (edge) { w = setf(w, 0, 4, combo & 15); c->pre.nzcv = (uint64_t)((combo >> 4) & 15) << 28; }
      w = setf(w, 5, 19, (uint32_t)off);
    } else if (m->kind == K_B) {
      w = setf(w, 0, 26, (uint32_t)off);
    } else {
      uint32_t i = edge ? (uint32_t)(combo >> 4) : (uint32_t)below(r, 30);
      uint32_t reg = i >= 18 ? i + 1 : i;
      if (!edge && below(r, 3) == 0) reg = 30;
      w = setf(w, 5, 5, reg);
      c->pre.x[reg] = (uint64_t)(void *)&jit[SLOT] + 4 * (int64_t)off;
    }
    break;
  }
  case K_LDRW: case K_STRW: {
    /* The address is Xn|SP + (Xm << sh), and it must be T, four bytes inside the sandbox. Xn and Xm are
       solved for T, so the high bits of both stay random: the sum wraps modulo 2^64 as the hardware's does. */
    uint32_t s = edge ? (combo & 1) : getf(w, 12, 1);
    w = setf(w, 12, 1, s);
    uint32_t t = edge ? (uint32_t)(combo >> 1) : (uint32_t)below(r, 253);
    uint32_t sh = s ? 2 : 0;
    rn = getf(w, 5, 5); rm = getf(w, 16, 5);
    /* SP as the base, once in six, is left misaligned: the hardware faults before it touches memory */
    c->mis = rn == 31 && (edge ? idx % 6 == 0 : below(r, 6) == 0);
    if (rn == 31 && (rm == 31 || s)) t &= ~3u;   /* SP is 16-byte aligned: T - SP must be a multiple of 4 */
    if (rn == 31 && rm == 31) { t &= ~15u; if (c->mis) t += 1 + (uint32_t)below(r, 3); }
    if (rm == rn && rn != 31 && !s) t &= ~1u;    /* 2 Xn = T needs an even T */
    uint64_t T = c->buf + t;
    if (rm == 31) {
      if (rn == 31) c->pre.sp = T; else c->pre.x[rn] = T;
    } else if (rm == rn) {
      c->pre.x[rn] = s ? T * 0xcccccccccccccccdull /* 5^-1 mod 2^64: Xn + 4 Xn = T */
                       : (T >> 1) | ((rng(r) & 1) << 63);
    } else {
      uint64_t mk = (1ull << sh) - 1, xn;
      if (rn == 31) {
        uint64_t lo = c->mis ? (s ? 4 * (1 + below(r, 3)) : 1 + below(r, 15)) : 0;
        xn = (rng(r) & ~15ull) | lo; c->pre.sp = xn;
      } else { xn = (rv64(r, edge) & ~mk) | (T & mk); c->pre.x[rn] = xn; }
      c->pre.x[rm] = ((T - xn) >> sh) | (sh ? ((rng(r) & mk) << (64 - sh)) : 0);
    }
    break;
  }
  case K_ADR:
    /* PC-relative and nothing else: safe wherever it runs. The model is given the slot's real address as PC. */
    if (edge) { uint32_t imm = (uint32_t)adrlist[combo] & 0x1fffff; w = setf(setf(w, 29, 2, imm & 3), 5, 19, imm >> 2); }
    break;
  case K_UDIV:
    /* The edge set puts every ordered pair of divpool in (Xn, Xm), where the two are different registers and
       neither is XZR; with XZR as the divisor or Xn = Xm the case is still run (division by zero, x / x). */
    rn = getf(w, 5, 5); rm = getf(w, 16, 5);
    if (edge) {
      if (rn != 31) c->pre.x[rn] = divpool[combo / NDIV];
      if (rm != 31 && rm != rn) c->pre.x[rm] = divpool[combo % NDIV];
    } else if (below(r, 4) == 0 && rm != 31) c->pre.x[rm] = below(r, 3) == 0 ? 0 : 1 + below(r, 16);
    break;
  case K_LDRB: case K_STRB: {
    /* The address is Xn|SP + Xm, and it must be T, one byte inside the sandbox; solved as for K_LDRW with no shift. */
    uint32_t t = edge ? (uint32_t)combo : (uint32_t)below(r, 256);
    rn = getf(w, 5, 5); rm = getf(w, 16, 5);
    c->mis = rn == 31 && (edge ? idx % 6 == 0 : below(r, 6) == 0);
    if (rn == 31 && rm == 31) { t &= ~15u; if (c->mis) t += 1 + (uint32_t)below(r, 15); }
    if (rm == rn && rn != 31) t &= ~1u;          /* 2 Xn = T needs an even T */
    uint64_t T = c->buf + t;
    if (rm == 31) {
      if (rn == 31) c->pre.sp = T; else c->pre.x[rn] = T;
    } else if (rm == rn) {
      c->pre.x[rn] = (T >> 1) | ((rng(r) & 1) << 63);
    } else {
      uint64_t xn;
      if (rn == 31) { xn = (rng(r) & ~15ull) | (c->mis ? 1 + below(r, 15) : 0); c->pre.sp = xn; }
      else { xn = rv64(r, edge); c->pre.x[rn] = xn; }
      c->pre.x[rm] = T - xn;
    }
    break;
  }
  case K_LD1: case K_ST1: {
    uint32_t t = edge ? (uint32_t)combo : (uint32_t)below(r, 241);
    rn = getf(w, 5, 5);
    c->mis = rn == 31 && (edge ? idx % 6 == 0 : below(r, 6) == 0);
    if (rn == 31) {
      t &= ~15u;
      if (c->mis) { if (t == 240) t = 224; t += 1 + (uint32_t)below(r, 15); }
      c->pre.sp = c->buf + t;
    } else c->pre.x[rn] = c->buf + t;
    break;
  }
  case K_LD1X4: case K_LD1X4P: case K_ST1X4P: {
    /* 64 bytes inside the sandbox; Rt is left random, so the four register numbers wrap past 31 in 3 cases of 32 */
    uint32_t t = edge ? (uint32_t)combo : (uint32_t)below(r, 193);
    rn = getf(w, 5, 5);
    c->mis = rn == 31 && (edge ? idx % 6 == 0 : below(r, 6) == 0);
    if (!edge && below(r, 4) == 0) w = setf(w, 0, 5, 29 + (uint32_t)below(r, 3));
    if (rn == 31) {
      t &= ~15u;
      if (c->mis) { if (t == 192) t = 176; t += 1 + (uint32_t)below(r, 15); }
      c->pre.sp = c->buf + t;
    } else c->pre.x[rn] = c->buf + t;
    break;
  }
  case K_FMUL: {
    /* Lane j of Vn and Vm holds one pair of operands. The edge set is every ordered pair of the pool, four to a
       case, with Vn and Vm different registers; a random case aims each lane by its own kind (fpair), and with
       Vn = Vm it squares. FPCR is 0. */
    rn = getf(w, 5, 5); rm = getf(w, 16, 5);
    if (edge && rm == rn) { rm = (rn + 1) & 31; w = setf(w, 16, 5, rm); }
    uint32_t a[4], b[4];
    for (int j = 0; j < 4; j++) {
      if (edge) pool_pair(4 * combo + (uint64_t)j, &a[j], &b[j]); else fpair(r, (int)below(r, NKINDS), &a[j], &b[j]);
    }
    memcpy(c->pre.v[rn], a, 16);
    memcpy(c->pre.v[rm], b, 16);
    c->pre.fpcr = 0;
    break;
  }
  case K_MOVI:
    if (edge) w = setf(setf(setf(w, 13, 2, combo >> 8), 16, 3, (combo & 255) >> 5), 5, 5, combo & 31);
    break;
  case K_INS:
    if (edge) w = setf(w, 19, 2, combo);
    break;
  default: break;
  }
  c->word = w;
  c->pre.x[18] = g_x18;
  c->pre.nzcv &= 0xf0000000ull;
  if (g_fpcr_all >= 0) c->pre.fpcr = (uint64_t)g_fpcr_all;
  return 1;
}

/* ------------------------------------------------------------------------------------------ execution */

static volatile uint32_t cur_word;
static volatile int expect_fault, faulted, captured;
static volatile uint64_t g_nextpc;

/* The exit. A `brk` pad (SIGTRAP), or on a case that expects it the SP-alignment fault (SIGBUS or SIGSEGV
   at the instruction itself, before it does anything): copy the machine state out of the signal context into
   ctx and resume at a64_resume. Anything else is a harness bug: report the word and stop. */
static void on_fault(int sig, siginfo_t *si, void *uctx) {
  ucontext_t *uc = (ucontext_t *)uctx;
#ifdef __APPLE__
  uint64_t pc = uc->uc_mcontext->__ss.__pc, slot = (uint64_t)(void *)&jit[SLOT];
#else
  uint64_t pc = uc->uc_mcontext.pc, slot = (uint64_t)(void *)&jit[SLOT];
  /* Linux keeps V0-V31 and FPCR in a record of the context's reserved area, found by its magic number. */
  struct fpsimd_context *fp = NULL;
  for (struct _aarch64_ctx *h = (struct _aarch64_ctx *)uc->uc_mcontext.__reserved; h->magic; h = (struct _aarch64_ctx *)((char *)h + h->size))
    if (h->magic == FPSIMD_MAGIC) { fp = (struct fpsimd_context *)h; break; }
#endif
  int pad = sig == SIGTRAP && pc != slot && *(uint32_t *)pc == BRK;
  int spf = expect_fault && (sig == SIGBUS || sig == SIGSEGV) && pc == slot;
  if (!captured && (pad || spf)) {
#ifdef __APPLE__
    for (int i = 0; i < 29; i++) ctx->x[i] = uc->uc_mcontext->__ss.__x[i];
    ctx->x[29] = uc->uc_mcontext->__ss.__fp;
    ctx->x[30] = uc->uc_mcontext->__ss.__lr;
    ctx->sp = uc->uc_mcontext->__ss.__sp;
    ctx->nzcv = uc->uc_mcontext->__ss.__cpsr & 0xf0000000u;
    memcpy(ctx->v, (const void *)uc->uc_mcontext->__ns.__v, sizeof ctx->v);
    ctx->fpcr = uc->uc_mcontext->__ns.__fpcr;
#else
    if (!fp) { static const char m[] = "a64native: no FPSIMD record in the signal context\n"; (void)!write(2, m, sizeof m - 1); _exit(3); }
    for (int i = 0; i < 31; i++) ctx->x[i] = uc->uc_mcontext.regs[i];
    ctx->sp = uc->uc_mcontext.sp;
    ctx->nzcv = uc->uc_mcontext.pstate & 0xf0000000u;
    memcpy(ctx->v, (const void *)fp->vregs, sizeof ctx->v);
    ctx->fpcr = fp->fpcr;
#endif
    g_nextpc = pc;
    faulted = spf;
    captured = 1;
#ifdef __APPLE__
    uc->uc_mcontext->__ss.__pc = (uint64_t)(void *)a64_resume;
#else
    uc->uc_mcontext.pc = (uint64_t)(void *)a64_resume;
#endif
    return;
  }
  char b[160];
  int n = snprintf(b, sizeof b, "a64native: signal %d at %llx (pc %llx) running word %08x natively (code at %llx)\n", sig,
                   (unsigned long long)si->si_addr, (unsigned long long)pc, cur_word, (unsigned long long)slot);
  (void)!write(2, b, n);
  _exit(3);
}

static void exec_native(Case *c, Rec *rec) {
  memcpy(ctx->x, c->pre.x, sizeof c->pre.x);
  ctx->sp = c->pre.sp;
  ctx->nzcv = c->pre.nzcv;
  ctx->fpcr = c->pre.fpcr;
  memcpy(ctx->v, c->pre.v, sizeof ctx->v);
  memcpy(ctx->mem, c->pre.mem, 256);
  ctx->veneer = (uint64_t)(void *)&jit[0];
  cur_word = c->word;
  expect_fault = c->mis; faulted = 0; captured = 0;
  jit_writable(1);
  jit[SLOT] = c->word;
  jit[LIT] = (uint32_t)c->pre.x[0];
  jit[LIT + 1] = (uint32_t)(c->pre.x[0] >> 32);
  jit_writable(0);
  jit_flush(&jit[SLOT], 4);
  a64_run(ctx);
  expect_fault = 0;
  if (!captured) { fprintf(stderr, "a64native: word %08x returned without a capture\n", c->word); exit(3); }
  /* FPCR. The pre-state is what the register read back after the write, which must be the value asked for
     (a bit this CPU does not implement would read 0). The post-state is the signal context's; a64_resume reads
     the register again after the handler returns, and the two must agree, or the harness is at fault. */
  if (ctx->fpcr_set != c->pre.fpcr) { fprintf(stderr, "a64native: FPCR %llx read back as %llx\n", (unsigned long long)c->pre.fpcr, (unsigned long long)ctx->fpcr_set); exit(3); }
  if (ctx->fpcr_after != ctx->fpcr) { fprintf(stderr, "a64native: word %08x: FPCR is %llx in the signal context and %llx read after it\n", c->word, (unsigned long long)ctx->fpcr, (unsigned long long)ctx->fpcr_after); exit(3); }
  rec->mode = faulted ? 2 : 0;
  memcpy(rec->post.x, ctx->x, sizeof ctx->x);
  rec->post.sp = ctx->sp;
  rec->post.nzcv = ctx->nzcv;
  rec->post.fpcr = ctx->fpcr;
  memcpy(rec->post.v, ctx->v, sizeof ctx->v);
  memcpy(rec->post.mem, ctx->mem, 256);
  rec->pc = (uint64_t)(void *)&jit[SLOT];
  rec->buf = c->buf;
  rec->word = c->word;
  rec->pre = c->pre;
#ifndef __APPLE__
  rec->pre.x[18] = ctx->tp;   /* x18 as it was when a64_run was entered (the instruction never names it) */
#endif
  rec->nextpc = g_nextpc;
}

/* ------------------------------------------------------------------------------------------ main */

/* ------------------------------------------------------------------------------------------ the bulk product test */

/* a64native --fmul N [--fpcr V] [-s SEED]: at least N lane products of FMUL .4S, four to a case, each case run
   with FPCR = V (default 0) written before it and read back before and after. First every ordered pair of the
   pool, then the eight kinds of fpair in turn. The stream is "A64F", version, case count, then per case a[4],
   b[4], y[4] (32-bit words) and the two FPCR readings (64-bit): 64 bytes. FmulDiff.lean checks it. */
static int fmul_bulk(uint64_t n, uint64_t seed, uint64_t fpcr) {
  uint64_t own;
  __asm__ volatile("mrs %0, fpcr" : "=r"(own));
  fprintf(stderr, "a64native: FPCR of this process as it started: 0x%llx\n", (unsigned long long)own);
  uint64_t cases = (n + 3) / 4;
  if (cases < NPAIRS / 4) cases = NPAIRS / 4;
  static char obuf[1 << 20];
  setvbuf(stdout, obuf, _IOFBF, sizeof obuf);
  uint32_t hdr[3] = {0x46343641u, 1, (uint32_t)cases};
  fwrite(hdr, 4, 3, stdout);
  Rng r = {seed ^ 0xf00dull};
  uint64_t ties = 0, kinds[NKINDS + 1] = {0};
  struct { uint32_t a[4], b[4], y[4]; uint64_t seen[2]; } rec;
  _Static_assert(sizeof rec == 64, "bulk record layout is read by FmulDiff.lean");
  for (uint64_t i = 0; i < cases; i++) {
    for (int j = 0; j < 4; j++) {
      if (i < NPAIRS / 4) { pool_pair(4 * i + (uint64_t)j, &rec.a[j], &rec.b[j]); kinds[NKINDS]++; }
      else { int k = (int)((4 * i + (uint64_t)j) % NKINDS); fpair(&r, k, &rec.a[j], &rec.b[j]); kinds[k]++; }
      ties += (uint64_t)is_tie(rec.a[j], rec.b[j]);
    }
    a64_fmul4(rec.y, rec.a, rec.b, fpcr, rec.seen);
    fwrite(&rec, sizeof rec, 1, stdout);
  }
  fflush(stdout);
  fprintf(stderr, "a64native: %llu lane products with FPCR 0x%llx: %llu every pair of the %d-value pool", (unsigned long long)(4 * cases),
          (unsigned long long)fpcr, (unsigned long long)kinds[NKINDS], NPOOL);
  for (int k = 0; k < NKINDS; k++) fprintf(stderr, ", kind %d %llu", k, (unsigned long long)kinds[k]);
  fprintf(stderr, "; %llu exact ties (counted by this program in 64-bit integers)\n", (unsigned long long)ties);
  return 0;
}

int main(int argc, char **argv) {
  uint64_t n = 100000, seed = 0x1badc0de, bulk = 0;
  const char *only = NULL, *file = NULL;
  int noedge = 0, shard = 0, nshard = 1;
  for (int i = 1; i < argc; i++) {
    if (!strcmp(argv[i], "-n") && i + 1 < argc) n = strtoull(argv[++i], 0, 0);
    else if (!strcmp(argv[i], "-s") && i + 1 < argc) seed = strtoull(argv[++i], 0, 0);
    else if (!strcmp(argv[i], "--only") && i + 1 < argc) only = argv[++i];
    else if (!strcmp(argv[i], "--no-edge")) noedge = 1;
    else if (!strcmp(argv[i], "--fpcr") && i + 1 < argc) g_fpcr_all = (int64_t)strtoull(argv[++i], 0, 0);
    else if (!strcmp(argv[i], "--fmul") && i + 1 < argc) bulk = strtoull(argv[++i], 0, 0);
    else if (!strcmp(argv[i], "--shard") && i + 2 < argc) { shard = atoi(argv[i + 1]); nshard = atoi(argv[i + 2]); i += 2; }
    else file = argv[i];
  }
  if (bulk) return fmul_bulk(bulk, seed, g_fpcr_all >= 0 ? (uint64_t)g_fpcr_all : 0);
  if (!file) { fprintf(stderr, "usage: a64native [-n RANDOM_CASES] [-s SEED] [--only ID] [--no-edge] [--fpcr V] [--shard I N] encodings.txt | a64native --fmul N [--fpcr V] [-s SEED]\n"); return 2; }
  if (!strcmp(file, "setup")) {
    static const Meta setup = {"setup", K_SETUP, 0};
    static const uint32_t words[] = {
      0xf9025369, 0xf9025769, 0xb5002700, 0xb9049369, 0xb9049769,
      0xb26d0129, 0xb9049b69, 0xb26d0021, 0xb7f82520, 0xb500005c,
      0xb5002380, 0xb5002280, 0xb9048369, 0xb50020c0, 0xb5002020,
      0xb7f81f40, 0xb7f81e60, 0xf9420f6a, 0xf2a77349, 0xf2a001eb,
      0xcb0a012a, 0xcb09014a, 0xf9025b6d, 0xf9025f7f, 0xf902636c,
      0xf902676a, 0xb5001ac0, 0xb904d369, 0xf9026f62, 0xb5001980,
      0xb5001860
    };
    for (size_t k = 0; k < sizeof words / sizeof *words; k++) {
      Enc *e = &encs[nenc++];
      snprintf(e->id, sizeof e->id, "word%u", words[k]);
      e->mask = UINT32_MAX; e->value = words[k]; e->meta = &setup;
    }
  } else {
  FILE *f = fopen(file, "r");
  if (!f) { perror(file); return 2; }
  char line[256];
  while (fgets(line, sizeof line, f)) {
    Enc *e = &encs[nenc];
    if (sscanf(line, "%63s %x %x", e->id, &e->mask, &e->value) != 3) continue;
    for (size_t k = 0; k < sizeof metas / sizeof metas[0]; k++) if (!strcmp(metas[k].id, e->id)) e->meta = &metas[k];
    if (!e->meta) { fprintf(stderr, "a64native: no generator for %s: add it to metas[] and gen_case\n", e->id); return 2; }
    nenc++;
  }
  fclose(f);
  }

  ctx = aligned_alloc(4096, 4096);
  memset(ctx, 0, 4096);
  __asm__ volatile("mov %0, x18" : "=r"(g_x18));
  jit_init();
  far_init();
  stack_t ss = {.ss_sp = malloc(1 << 16), .ss_size = 1 << 16, .ss_flags = 0};
  sigaltstack(&ss, NULL);
  struct sigaction sa;
  memset(&sa, 0, sizeof sa);
  sa.sa_sigaction = on_fault;
  sa.sa_flags = SA_ONSTACK | SA_SIGINFO;
  sigaction(SIGILL, &sa, NULL); sigaction(SIGTRAP, &sa, NULL); sigaction(SIGSEGV, &sa, NULL); sigaction(SIGBUS, &sa, NULL); sigaction(SIGTRAP, &sa, NULL);

  /* stream header: "A64D", version, count, then each encoding id (length byte, bytes) */
  FILE *o = stdout;
  static char obuf[1 << 20];
  setvbuf(o, obuf, _IOFBF, sizeof obuf);
  uint32_t hdr[3] = {0x44343641u, 1, (uint32_t)nenc};
  fwrite(hdr, 4, 3, o);
  for (int i = 0; i < nenc; i++) { uint8_t l = (uint8_t)strlen(encs[i].id); fwrite(&l, 1, 1, o); fwrite(encs[i].id, 1, l, o); }

  static Rec rec;
  for (int ei = 0; ei < nenc; ei++) {
    Enc *e = &encs[ei];
    if (only && strcmp(only, e->id)) continue;
    if (ei % nshard != shard) continue;
    Rng r = {seed ^ (0x1234567ull * (uint64_t)(ei + 1))};
    uint64_t ne, reps, nedge = 0, nrand = 0, nskip = 0;
    edge_size(e->meta->kind, &ne, &reps);
    Case c;
    for (uint64_t i = 0; i < (noedge ? 0 : ne * reps); i++) {
      if (!gen_case(e, &r, 1, i, &c)) { nskip++; continue; }
      exec_native(&c, &rec);
      rec.enc = (uint16_t)ei; rec.mode |= 0;
      fwrite(&rec, sizeof rec, 1, o);
      nedge++;
    }
    for (uint64_t i = 0; i < n; i++) {
      while (!gen_case(e, &r, 0, i, &c)) {}
      exec_native(&c, &rec);
      rec.enc = (uint16_t)ei; rec.mode |= 1;
      fwrite(&rec, sizeof rec, 1, o);
      nrand++;
    }
    fprintf(stderr, "a64native: %-24s edge %7llu (skipped %llu invalid) random %7llu\n", e->id,
            (unsigned long long)nedge, (unsigned long long)nskip, (unsigned long long)nrand);
  }
  memset(&rec, 0, sizeof rec);
  rec.enc = 0xffff;
  fwrite(&rec, sizeof rec, 1, o);
  fflush(o);
  return 0;
}
