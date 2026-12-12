// The assembly half of the native harness (AArch64; macOS or Linux). See a64native.c for the whole design.
//
// ctx layout (a64native.c asserts it): x0..x30 at 0, sp at 248, nzcv at 256, entry veneer address at 264,
// FPCR at 280 (the case's), 288 (the harness's own), 296 (read back before the case), 304 (read after it),
// v0..v31 at 384, the sandbox memory at 1024..1279, then the harness's own saved registers at 1280.
// a64_run saves the harness's callee-saved registers, loads the pre-state from ctx (all but x0, which the
// entry veneer in the JIT page loads from a literal) and jumps to the veneer, which falls into the
// instruction under test. Every word the instruction can continue at is `brk #0`: the SIGTRAP handler in
// a64native.c copies the post-state out of the signal context and resumes at a64_resume, which restores
// the harness's registers and returns from a64_run. No register or system register is borrowed on the way
// out, so nothing can be clobbered by a context switch between the instruction and the capture.
// x18 is the platform register on macOS: it is not loaded here (and the generator never names it). On Linux it is
// an ordinary temporary, so a64_run records the live value in ctx (offset 272) for the case's pre-state.
#ifdef __APPLE__
#define SYM(name) _##name
#define G_CTX_PAGE _g_ctx@PAGE
#define G_CTX_OFF _g_ctx@PAGEOFF
#else
#define SYM(name) name
#define G_CTX_PAGE g_ctx
#define G_CTX_OFF :lo12:g_ctx
#endif
	.text
	.p2align 4
	.globl SYM(a64_run)
SYM(a64_run):
	str x18, [x0, #272]
	add x2, x0, #1024
	stp x19, x20, [x2, #256]
	stp x21, x22, [x2, #272]
	stp x23, x24, [x2, #288]
	stp x25, x26, [x2, #304]
	stp x27, x28, [x2, #320]
	stp x29, x30, [x2, #336]
	mov x1, sp
	str x1, [x0, #1376]
	stp d8, d9, [x2, #368]
	stp d10, d11, [x2, #384]
	stp d12, d13, [x2, #400]
	stp d14, d15, [x2, #416]
	adrp x1, G_CTX_PAGE
	str x0, [x1, G_CTX_OFF]
	mrs x1, fpcr                    // the harness's own FPCR, restored in a64_resume
	str x1, [x0, #288]
	ldr x1, [x0, #280]              // the case's FPCR
	msr fpcr, x1
	mrs x1, fpcr                    // what the register holds after the write: that is the pre-state
	str x1, [x0, #296]
	ldp q0, q1, [x0, #384]
	ldp q2, q3, [x0, #416]
	ldp q4, q5, [x0, #448]
	ldp q6, q7, [x0, #480]
	ldp q8, q9, [x0, #512]
	ldp q10, q11, [x0, #544]
	ldp q12, q13, [x0, #576]
	ldp q14, q15, [x0, #608]
	ldp q16, q17, [x0, #640]
	ldp q18, q19, [x0, #672]
	ldp q20, q21, [x0, #704]
	ldp q22, q23, [x0, #736]
	ldp q24, q25, [x0, #768]
	ldp q26, q27, [x0, #800]
	ldp q28, q29, [x0, #832]
	ldp q30, q31, [x0, #864]
	ldr x1, [x0, #256]
	msr nzcv, x1
	ldr x1, [x0, #248]
	mov sp, x1
	ldp x1, x2, [x0, #8]
	ldp x3, x4, [x0, #24]
	ldp x5, x6, [x0, #40]
	ldp x7, x8, [x0, #56]
	ldp x9, x10, [x0, #72]
	ldp x11, x12, [x0, #88]
	ldp x13, x14, [x0, #104]
	ldp x15, x16, [x0, #120]
	ldr x17, [x0, #136]
	ldp x19, x20, [x0, #152]
	ldp x21, x22, [x0, #168]
	ldp x23, x24, [x0, #184]
	ldp x25, x26, [x0, #200]
	ldp x27, x28, [x0, #216]
	ldp x29, x30, [x0, #232]
	ldr x0, [x0, #264]
	br x0

	.p2align 4
	.globl SYM(a64_resume)
SYM(a64_resume):
	adrp x0, G_CTX_PAGE
	ldr x0, [x0, G_CTX_OFF]
	mrs x1, fpcr                    // a second reading of the post-state's FPCR (the first is the signal context's)
	str x1, [x0, #304]
	ldr x1, [x0, #288]
	msr fpcr, x1
	add x2, x0, #1024
	ldp d8, d9, [x2, #368]
	ldp d10, d11, [x2, #384]
	ldp d12, d13, [x2, #400]
	ldp d14, d15, [x2, #416]
	ldr x1, [x0, #1376]
	mov sp, x1
	ldp x19, x20, [x2, #256]
	ldp x21, x22, [x2, #272]
	ldp x23, x24, [x2, #288]
	ldp x25, x26, [x2, #304]
	ldp x27, x28, [x2, #320]
	ldp x29, x30, [x2, #336]
	ret

// a64_fmul4(uint32_t y[4], const uint32_t a[4], const uint32_t b[4], uint64_t fpcr, uint64_t seen[2])
// The bulk product test (a64native --fmul): FMUL .4S on one pair of vectors with FPCR = fpcr.
// seen[0] is FPCR read back before the multiply, seen[1] FPCR read after it. The caller's FPCR is restored.
	.p2align 4
	.globl SYM(a64_fmul4)
SYM(a64_fmul4):
	mrs x9, fpcr
	msr fpcr, x3
	mrs x10, fpcr
	ld1 {v0.4s}, [x1]
	ld1 {v1.4s}, [x2]
	fmul v0.4s, v0.4s, v1.4s
	mrs x11, fpcr
	st1 {v0.4s}, [x0]
	msr fpcr, x9
	stp x10, x11, [x4]
	ret
