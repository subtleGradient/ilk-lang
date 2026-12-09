/*
 * The native half of the AArch64 differential test (macOS on AArch64; run on cake). See README.md.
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
 *   - an entry veneer: restores x0 and falls into the instruction;
 *   - after the instruction, a pad of words that each jump to an exit veneer. A taken branch lands on a
 *     pad word too: a pad word is `b exit` for ordinary instructions, `bl exit` for branches (class 1),
 *     where the exit PC is read back from x30. A branch's own x30 is then not observed, and the record
 *     carries the pre-state x30 as its post-state x30: neither B, B.cond nor RET writes x30.
 *   - the exit veneer saves x0 in TPIDR_EL0 and jumps to a64_after (a64stub.S), which stores the whole
 *     post-state into the context and restores the harness's callee-saved registers.
 * Memory instructions touch only the 256-byte sandbox inside the context.
 *
 * Not exercised natively (the model's behaviour there is stated, not tested; see README.md): x18 (the
 * macOS platform register) as an operand; RET through XZR; B and B.cond offsets other than the near ones
 * (+-BR_K words) and the 16 far ones listed in far_init. A misaligned SP used as a base is run: the hardware
 * raises SIGBUS before it does anything, the handler resumes at a64_after, the record is flagged (mode bit 1).
 */
#define _DARWIN_C_SOURCE 1
#include <libkern/OSCacheControl.h>
#include <pthread.h>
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
  uint64_t pad1[13];
  uint8_t v[32][16];
  uint8_t pad2[128];
  uint8_t mem[256];
  uint64_t sx[12], ssp, pad3, sd[8], stp;
} Ctx;
_Static_assert(offsetof(Ctx, sp) == 248 && offsetof(Ctx, nzcv) == 256 && offsetof(Ctx, veneer) == 264, "ctx");
_Static_assert(offsetof(Ctx, v) == 384 && offsetof(Ctx, mem) == 1024 && offsetof(Ctx, sx) == 1280, "ctx");
_Static_assert(offsetof(Ctx, ssp) == 1376 && offsetof(Ctx, sd) == 1392 && offsetof(Ctx, stp) == 1456, "ctx");

/* A machine state as it is written to the stream. */
typedef struct {
  uint64_t x[31], sp, nzcv;
  uint8_t v[32][16];
  uint8_t mem[256];
} Img;

typedef struct {
  uint16_t enc, mode;
  uint32_t word;
  uint64_t pc, buf, nextpc;
  Img pre, post;
} Rec;
_Static_assert(sizeof(Rec) == 2096, "record layout is read by A64Diff.lean");

uint64_t g_ctx; /* read by a64stub.S */
extern void a64_run(Ctx *);
extern void a64_after(void);

static Ctx *ctx;
static uint32_t *jit;
static uint64_t g_x18;
static int jit_class = -1;

enum { PAGE_WORDS = 4096, SLOT = 2048, BR_K = 1024 };

/* ------------------------------------------------------------------------------------------ the JIT page */

static uint32_t b_to(uint32_t from, uint32_t to, uint32_t op) { return op | (((uint32_t)(to - from)) & 0x3ffffff); }

static void jit_init(void) {
  /* The page sits in the middle of an address range reserved for it (PROT_NONE costs nothing), so that a far
     branch target 128 MiB either side lies inside memory this program owns and may map over. */
  uint64_t span = 272ull << 20;
  char *res = mmap(NULL, span, PROT_NONE, MAP_PRIVATE | MAP_ANON | MAP_NORESERVE, -1, 0);
  if (res == MAP_FAILED) { perror("mmap reserve"); exit(2); }
  void *mid = (void *)(((uint64_t)res + span / 2) & ~16383ull);
  munmap(res, span); /* MAP_JIT cannot be MAP_FIXED: free the range and map at the address as a hint */
  jit = mmap(mid, PAGE_WORDS * 4, PROT_READ | PROT_WRITE | PROT_EXEC, MAP_PRIVATE | MAP_ANON | MAP_JIT, -1, 0);
  if (jit != mid) { perror("mmap MAP_JIT"); exit(2); }
  pthread_jit_write_protect_np(0);
  jit[0] = 0xD53BD040;                          /* mrs x0, tpidr_el0 */
  jit[1] = b_to(1, SLOT, 0x14000000);           /* b slot */
  jit[4] = 0xD51BD040;                          /* msr tpidr_el0, x0 */
  jit[5] = 0x58000000 | ((8 - 5) << 5);         /* ldr x0, [literal at word 8] */
  jit[6] = 0xD61F0000;                          /* br x0 */
  uint64_t a = (uint64_t)(void *)a64_after;
  jit[8] = (uint32_t)a;
  jit[9] = (uint32_t)(a >> 32);
  pthread_jit_write_protect_np(1);
  sys_icache_invalidate(jit, PAGE_WORDS * 4);
}

/* Far branch targets. A taken B or B.cond reaches PC + 4 * offset with offsets up to +-2^25 (B) and +-2^18
   (B.cond) words, which tests the sign extension of the whole immediate. Each far target lies on a page of its
   own (mapped at its address as a hint; the run stops if the kernel gives another) holding a single `bl exit`. */
static const int far19[8] = {262143, -262144, 200000, -200000, 131071, -131072, 4096, -4096};
static const int far26[8] = {33554431, -33554432, 20000000, -20000000, 16777215, -16777216, 1048576, -1048576};
static void far_init(void) {
  uint64_t a = (uint64_t)(void *)&jit[SLOT], ex = (uint64_t)(void *)&jit[4];
  for (int k = 0; k < 16; k++) {
    int off = k < 8 ? far19[k] : far26[k - 8];
    uint64_t t = a + 4 * (int64_t)off, page = t & ~16383ull;
    void *p = mmap((void *)page, 16384, PROT_READ | PROT_WRITE | PROT_EXEC, MAP_PRIVATE | MAP_ANON | MAP_JIT, -1, 0);
    if (p != (void *)page) { fprintf(stderr, "a64native: no page at %llx for far branch offset %d\n", (unsigned long long)page, off); exit(2); }
    if (t - page > 16384 - 64) { fprintf(stderr, "a64native: far branch offset %d leaves no room on its page\n", off); exit(2); }
    /* `bl` reaches 128 MiB, and the exit veneer in the main page can be farther than that from a far target:
       each far page carries its own copy of the veneer, 8 bytes on. x30 is the target + 4 as everywhere. */
    uint32_t *w = (uint32_t *)t;
    pthread_jit_write_protect_np(0);
    w[0] = 0x94000002;          /* bl .+8 */
    w[1] = 0xD503201F;          /* nop */
    w[2] = 0xD51BD040;          /* msr tpidr_el0, x0 */
    w[3] = 0x58000060;          /* ldr x0, [pc + 12] */
    w[4] = 0xD61F0000;          /* br x0 */
    w[5] = 0xD503201F;
    uint64_t af = (uint64_t)(void *)a64_after;
    w[6] = (uint32_t)af; w[7] = (uint32_t)(af >> 32);
    (void)ex;
    pthread_jit_write_protect_np(1);
    sys_icache_invalidate((void *)t, 32);
  }
}

/* Class 0: only the word after the instruction is a pad (`b exit`). Class 1: every word within BR_K of the
   instruction is a pad (`bl exit`). */
static void jit_class_set(int cls) {
  if (cls == jit_class) return;
  pthread_jit_write_protect_np(0);
  for (int i = SLOT - BR_K; i <= SLOT + BR_K; i++) jit[i] = 0xD503201F; /* nop */
  if (cls == 0) jit[SLOT + 1] = b_to(SLOT + 1, 4, 0x14000000);
  else for (int i = SLOT - BR_K; i <= SLOT + BR_K; i++) if (i != SLOT) jit[i] = b_to(i, 4, 0x94000000);
  pthread_jit_write_protect_np(1);
  sys_icache_invalidate(jit, PAGE_WORDS * 4);
  jit_class = cls;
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
  K_LD1, K_ST1, K_CMEQZ, K_CMGEZ, K_CMEQ, K_CMGE, K_SUBV, K_ADDV, K_ABS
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
};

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
  case K_UBFM: *ne = 4096; *reps = 2; break;
  case K_ANDIMM: *ne = 8192; *reps = 2; break;
  case K_ADDEXT: case K_SUBEXT: *ne = 5; *reps = 64; break;
  case K_ADDSH: case K_SUBSSH: case K_ORRSH: *ne = 64; *reps = 16; break;
  case K_MOVZ32: case K_MOVN32: *ne = 32; *reps = 8; break;
  case K_MOVZ64: *ne = 64; *reps = 4; break;
  case K_MADD: *ne = 1; *reps = 4096; break;
  case K_CSINVW: *ne = 256; *reps = 16; break;
  case K_BCOND: *ne = 16 * 16 * 24; *reps = 1; break;
  case K_B: *ne = 2 * BR_K + 16; *reps = 1; break;
  case K_RET: *ne = 30 * 16; *reps = 2; break;
  case K_LDRW: case K_STRW: *ne = 2 * 253; *reps = 4; break;
  case K_LD1: case K_ST1: *ne = 241; *reps = 8; break;
  case K_MOVI: *ne = 1024; *reps = 2; break;
  case K_INS: *ne = 4; *reps = 1024; break;
  case K_DUP: *ne = 1; *reps = 4096; break;
  default: *ne = 1; *reps = 8192; break;
  }
}

/* ------------------------------------------------------------------------------------------ one case */

typedef struct { uint32_t word; int cls, mis; Img pre; uint64_t buf; } Case;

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
  c->cls = 0;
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
  if (m->kind == K_MADD) {
    if (below(r, 4) == 0) w = setf(w, 10, 5, 31);
    else if (below(r, 6) == 0) w = setf(w, 10, 5, getf(w, 0, 5));
  }
  if (m->gpr & D && getf(w, 0, 5) == 18) w = setf(w, 0, 5, nonx18(r));
  if (m->gpr & N && getf(w, 5, 5) == 18) w = setf(w, 5, 5, nonx18(r));
  if (m->gpr & M && getf(w, 16, 5) == 18) w = setf(w, 16, 5, nonx18(r));
  if (m->gpr & A && getf(w, 10, 5) == 18) w = setf(w, 10, 5, nonx18(r));

  switch (m->kind) {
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
    c->cls = 1;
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
  return 1;
}

/* ------------------------------------------------------------------------------------------ execution */

static volatile uint32_t cur_word;
static volatile int expect_fault, faulted;
/* A SIGBUS (or SIGSEGV) on a case that expects an SP-alignment fault: note it and resume at a64_after, with
   the pre-state intact, because the fault comes before the instruction does anything. Anything else is a
   harness bug: report the word and stop. */
static void on_fault(int sig, siginfo_t *si, void *uctx) {
  if (expect_fault && (sig == SIGBUS || sig == SIGSEGV)) {
    ucontext_t *uc = (ucontext_t *)uctx;
    faulted = 1;
    uint64_t x0 = uc->uc_mcontext->__ss.__x[0];
    __asm__ volatile("msr tpidr_el0, %0" : : "r"(x0));
    uc->uc_mcontext->__ss.__pc = (uint64_t)(void *)a64_after;
    return;
  }
  char b[160];
  int n = snprintf(b, sizeof b, "a64native: signal %d at %llx running word %08x natively (code at %llx)\n", sig,
                   (unsigned long long)si->si_addr, cur_word, (unsigned long long)(void *)&jit[SLOT]);
  (void)!write(2, b, n);
  _exit(3);
}

static void exec_native(Case *c, Rec *rec) {
  jit_class_set(c->cls);
  memcpy(ctx->x, c->pre.x, sizeof c->pre.x);
  ctx->sp = c->pre.sp;
  ctx->nzcv = c->pre.nzcv;
  memcpy(ctx->v, c->pre.v, sizeof ctx->v);
  memcpy(ctx->mem, c->pre.mem, 256);
  ctx->veneer = (uint64_t)(void *)&jit[0];
  cur_word = c->word;
  expect_fault = c->mis; faulted = 0;
  pthread_jit_write_protect_np(0);
  jit[SLOT] = c->word;
  pthread_jit_write_protect_np(1);
  sys_icache_invalidate(&jit[SLOT], 4);
  a64_run(ctx);
  expect_fault = 0;
  rec->mode = faulted ? 2 : 0;
  memcpy(rec->post.x, ctx->x, sizeof ctx->x);
  rec->post.sp = ctx->sp;
  rec->post.nzcv = ctx->nzcv & 0xf0000000ull;
  memcpy(rec->post.v, ctx->v, sizeof ctx->v);
  memcpy(rec->post.mem, ctx->mem, 256);
  rec->pc = (uint64_t)(void *)&jit[SLOT];
  rec->buf = c->buf;
  rec->word = c->word;
  rec->pre = c->pre;
  if (c->cls == 0) rec->nextpc = rec->pc + 4;
  else { rec->nextpc = ctx->x[30] - 4; rec->post.x[30] = c->pre.x[30]; }
}

/* ------------------------------------------------------------------------------------------ main */

int main(int argc, char **argv) {
  uint64_t n = 100000, seed = 0x1badc0de;
  const char *only = NULL, *file = NULL;
  int noedge = 0, shard = 0, nshard = 1;
  for (int i = 1; i < argc; i++) {
    if (!strcmp(argv[i], "-n") && i + 1 < argc) n = strtoull(argv[++i], 0, 0);
    else if (!strcmp(argv[i], "-s") && i + 1 < argc) seed = strtoull(argv[++i], 0, 0);
    else if (!strcmp(argv[i], "--only") && i + 1 < argc) only = argv[++i];
    else if (!strcmp(argv[i], "--no-edge")) noedge = 1;
    else if (!strcmp(argv[i], "--shard") && i + 2 < argc) { shard = atoi(argv[i + 1]); nshard = atoi(argv[i + 2]); i += 2; }
    else file = argv[i];
  }
  if (!file) { fprintf(stderr, "usage: a64native [-n RANDOM_CASES] [-s SEED] [--only ID] [--no-edge] [--shard I N] encodings.txt\n"); return 2; }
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
  sigaction(SIGILL, &sa, NULL); sigaction(SIGSEGV, &sa, NULL); sigaction(SIGBUS, &sa, NULL); sigaction(SIGTRAP, &sa, NULL);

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
