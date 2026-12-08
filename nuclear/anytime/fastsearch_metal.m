// Long-lived Metal host for the reverse-mode gradient (fastsearch_gpu_adj.h over gpu_proj_energy.h). OURS.
// argv[1]: directory holding the two kernel headers. Device and per-na pipelines are made once.
// Each request on stdin: int32 na, nrot, ncon; float32 rec[CFG_STRIDE], rm[nrot*9], logw[nrot], con[ncon].
// Each reply on stdout: float32 tails[nrot*3], then out[nrot*OUT_STRIDE] (zero for screened rotations).
// The process exits on end of input, or with a message on stderr on any error.
#import <Foundation/Foundation.h>
#import <Metal/Metal.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static NSString *const prelude =
@"#include <metal_stdlib>\n"
 "using namespace metal;\n"
 "#define REAL float\n"
 "#define INLINE static inline\n"
 "#define G device\n"
 "#define THREAD thread\n"
 "#define EXP(x) exp(x)\n"
 "#define LOG(x) log(x)\n"
 "#define FABS(x) fabs(x)\n"
 "#define FMAX(a, b) fmax(a, b)\n";

static NSString *const entries =
@"\n"
 "kernel void k_fwd(const device float *cfg [[buffer(0)]], const device float *rm [[buffer(1)]],"
 " const device float *con [[buffer(2)]], device float *st [[buffer(3)]], uint t [[thread_position_in_grid]]) {"
 " en_prep(cfg, rm + 9 * t, con, st + (size_t)t * ST_STRIDE); }\n"
 "kernel void k_adj_centre(const device float *cfg [[buffer(0)]], const device float *st [[buffer(3)]],"
 " const device float *con [[buffer(2)]], const device int *active [[buffer(4)]],"
 " device atomic_float *acc [[buffer(5)]], uint a [[threadgroup_position_in_grid]],"
 " uint tid [[thread_position_in_threadgroup]], uint bs [[threads_per_threadgroup]]) {"
 " float local[ACC_STRIDE]; for (int q = 0; q < ACC_STRIDE; q++) local[q] = 0;"
 " for (int centre = tid; centre < NCENTRE; centre += bs)"
 "   adj_centre(cfg, st + (size_t)active[a] * ST_STRIDE, con, centre, local);"
 " for (int q = 0; q < ACC_STRIDE; q++) if (local[q] != 0)"
 "   atomic_fetch_add_explicit(acc + (size_t)a * ACC_STRIDE + q, local[q], memory_order_relaxed); }\n"
 "kernel void k_adj_prep(const device float *cfg [[buffer(0)]], const device float *rm [[buffer(1)]],"
 " const device float *con [[buffer(2)]], const device float *st [[buffer(3)]],"
 " const device int *active [[buffer(4)]], const device float *acc [[buffer(5)]], device float *out [[buffer(6)]],"
 " uint a [[thread_position_in_grid]]) {"
 " int t = active[a]; adj_prep(cfg, rm + 9 * t, con, st + (size_t)t * ST_STRIDE,"
 "   acc + (size_t)a * ACC_STRIDE, out + (size_t)a * OUT_STRIDE); }\n";

static void die(const char *m) { fprintf(stderr, "fastsearch_metal: %s\n", m); exit(1); }

static void finish(id<MTLCommandBuffer> cmd) {
    [cmd commit];
    [cmd waitUntilCompleted];
    if (cmd.status != MTLCommandBufferStatusCompleted) die(cmd.error.localizedDescription.UTF8String);
}

int main(int argc, char **argv) { @autoreleasepool {
    if (argc < 2) die("usage: fastsearch_metal KERNEL_DIR");
    id<MTLDevice> gpu = MTLCreateSystemDefaultDevice();
    if (!gpu) die("no Metal device");
    id<MTLCommandQueue> queue = [gpu newCommandQueue];
    NSError *err = nil;
    NSString *dir = @(argv[1]);
    NSString *forward = [NSString stringWithContentsOfFile:[dir stringByAppendingPathComponent:@"gpu_proj_energy.h"]
                                                  encoding:NSUTF8StringEncoding error:&err];
    NSString *reverse = [NSString stringWithContentsOfFile:[dir stringByAppendingPathComponent:@"fastsearch_gpu_adj.h"]
                                                  encoding:NSUTF8StringEncoding error:&err];
    if (!forward || !reverse) die("no kernel source");
    NSMutableDictionary<NSNumber *, NSArray *> *cache = [NSMutableDictionary dictionary];

    for (;;) @autoreleasepool {
        int32_t h[3];
        if (fread(h, 4, 3, stdin) != 3) return 0;
        NSUInteger na = h[0], nrot = h[1], ncon = h[2];
        if (na < 2 || na > 32 || nrot < 1) die("bad request");
        NSUInteger cs = na * 3 + 2 * na * na + na * 9 + 3, ss = 2 * na * na + na * 3 + 12;
        NSUInteger as = 2 * na * na + 6 * na + 12, os = 1 + cs + 3 * na;
        NSUInteger ncentre = (na * (na + 1) / 2) * (na * (na + 1) / 2);
        NSArray *pipes = cache[@(na)];
        if (!pipes) {
            MTLCompileOptions *opt = [MTLCompileOptions new];
            opt.mathMode = MTLMathModeSafe;
            NSString *src = [NSString stringWithFormat:@"%@#define NA %lu\n%@%@%@", prelude, (unsigned long)na, forward,
                             reverse, entries];
            id<MTLLibrary> lib = [gpu newLibraryWithSource:src options:opt error:&err];
            if (!lib) die(err.localizedDescription.UTF8String);
            NSMutableArray *made = [NSMutableArray array];
            for (NSString *name in @[@"k_fwd", @"k_adj_centre", @"k_adj_prep"]) {
                id<MTLComputePipelineState> p =
                    [gpu newComputePipelineStateWithFunction:[lib newFunctionWithName:name] error:&err];
                if (!p) die(err.localizedDescription.UTF8String);
                [made addObject:p];
            }
            cache[@(na)] = pipes = made;
        }
        id<MTLBuffer> (^make)(NSUInteger) = ^(NSUInteger n) {
            id<MTLBuffer> b = [gpu newBufferWithLength:(n ? n : 1) * 4 options:MTLResourceStorageModeShared];
            if (!b) die("alloc");
            return b;
        };
        id<MTLBuffer> rec = make(cs), rm = make(nrot * 9), logw = make(nrot), con = make(ncon);
        for (id<MTLBuffer> b in @[rec, rm, logw, con])
            if (fread(b.contents, 1, b.length, stdin) != b.length) die("short input");
        id<MTLBuffer> st = make(nrot * ss), act = make(nrot);

        id<MTLComputePipelineState> p = pipes[0];
        id<MTLCommandBuffer> cmd = [queue commandBuffer];
        id<MTLComputeCommandEncoder> enc = [cmd computeCommandEncoder];
        [enc setComputePipelineState:p];
        NSArray *bufs = @[rec, rm, con, st];
        for (int i = 0; i < 4; i++) [enc setBuffer:bufs[i] offset:0 atIndex:i];
        [enc dispatchThreads:MTLSizeMake(nrot, 1, 1)
            threadsPerThreadgroup:MTLSizeMake(MIN((NSUInteger)32, p.maxTotalThreadsPerThreadgroup), 1, 1)];
        [enc endEncoding];
        finish(cmd);

        const float *S = st.contents, *lw = logw.contents;
        int *A = act.contents;
        NSUInteger nact = 0;
        double top = -INFINITY;
        for (NSUInteger e = 0; e < nrot; e++) top = fmax(top, lw[e] + 4.0 * S[e * ss + ss - 3]);
        for (NSUInteger e = 0; e < nrot; e++)
            if (exp(lw[e] + 4.0 * S[e * ss + ss - 3] - top) > 1e-6) A[nact++] = (int)e;
        if (!nact) die("no rotation passes the weight screen");
        id<MTLBuffer> acc = make(nact * as), out = make(nact * os);
        memset(acc.contents, 0, acc.length);

        p = pipes[1];
        NSUInteger bs = MIN((NSUInteger)128, p.maxTotalThreadsPerThreadgroup);
        bs = (bs / p.threadExecutionWidth) * p.threadExecutionWidth;
        NSUInteger chunk = MAX((NSUInteger)1, (NSUInteger)(400000000ull / (ncentre * na * na)));
        for (NSUInteger a = 0; a < nact; a += chunk) {
            NSUInteger m = MIN(chunk, nact - a);
            cmd = [queue commandBuffer];
            enc = [cmd computeCommandEncoder];
            [enc setComputePipelineState:p];
            [enc setBuffer:rec offset:0 atIndex:0];
            [enc setBuffer:con offset:0 atIndex:2];
            [enc setBuffer:st offset:0 atIndex:3];
            [enc setBuffer:act offset:a * 4 atIndex:4];
            [enc setBuffer:acc offset:a * as * 4 atIndex:5];
            [enc dispatchThreadgroups:MTLSizeMake(m, 1, 1) threadsPerThreadgroup:MTLSizeMake(bs, 1, 1)];
            [enc endEncoding];
            finish(cmd);
        }
        p = pipes[2];
        cmd = [queue commandBuffer];
        enc = [cmd computeCommandEncoder];
        [enc setComputePipelineState:p];
        bufs = @[rec, rm, con, st, act, acc, out];
        for (int i = 0; i < 7; i++) [enc setBuffer:bufs[i] offset:0 atIndex:i];
        [enc dispatchThreads:MTLSizeMake(nact, 1, 1)
            threadsPerThreadgroup:MTLSizeMake(MIN((NSUInteger)32, p.maxTotalThreadsPerThreadgroup), 1, 1)];
        [enc endEncoding];
        finish(cmd);

        float *tails = malloc(nrot * 3 * 4), *full = calloc(nrot * os, 4);
        if (!tails || !full) die("alloc");
        for (NSUInteger e = 0; e < nrot; e++) memcpy(tails + 3 * e, S + e * ss + ss - 3, 12);
        const float *O = out.contents;
        for (NSUInteger a = 0; a < nact; a++) memcpy(full + (NSUInteger)A[a] * os, O + a * os, os * 4);
        if (fwrite(tails, 4, nrot * 3, stdout) != nrot * 3 || fwrite(full, 4, nrot * os, stdout) != nrot * os ||
            fflush(stdout))
            die("short output");
        free(tails);
        free(full);
    }
} }
