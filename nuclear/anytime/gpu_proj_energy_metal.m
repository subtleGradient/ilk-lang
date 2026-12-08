// Metal host for gpu_proj_energy.h. argv[1]: source directory; argv[2]: "fast" | "safe" math.
// stdin: int32 na, ncfg, nrot, ncon; float32 recs[ncfg*CFG_STRIDE], rm[nrot*9], logw[nrot], con[ncon].
// stdout: float32 [ncfg*nrot][5] = logdet, base, r2, e_c3, e_locv (last two zero for screened rotations).
// stderr: one JSON line.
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
 "struct P { int ncfg; int nrot; };\n"
 "kernel void k_en_prep(const device float *cfg [[buffer(0)]], const device float *rm [[buffer(1)]],"
 " const device float *con [[buffer(2)]], device float *st [[buffer(3)]], constant P &p [[buffer(4)]],"
 " uint t [[thread_position_in_grid]]) {"
 " en_prep(cfg + (t / p.nrot) * CFG_STRIDE, rm + 9 * (t % p.nrot), con, st + (size_t)t * ST_STRIDE); }\n"
 "kernel void k_en_centre(const device float *cfg [[buffer(0)]], const device float *st [[buffer(1)]],"
 " const device float *con [[buffer(2)]], const device int *active [[buffer(3)]], device float *out [[buffer(5)]],"
 " constant P &p [[buffer(4)]], threadgroup float2 *part [[threadgroup(0)]],"
 " uint a [[threadgroup_position_in_grid]], uint tid [[thread_position_in_threadgroup]],"
 " uint bs [[threads_per_threadgroup]]) {"
 " int t = active[a]; float2 s = 0, c = 0;"
 " for (int centre = tid; centre < NCENTRE; centre += bs) {"
 "   float e[2]; en_centre(cfg + (t / p.nrot) * CFG_STRIDE, st + (size_t)t * ST_STRIDE, con, centre, e);"
 "   float2 y = float2(e[0], e[1]) - c, u = s + y; c = (u - s) - y; s = u; }"
 " part[tid] = s; threadgroup_barrier(mem_flags::mem_threadgroup);"
 " if (tid == 0) { float2 sum = 0; for (uint i = 0; i < bs; i++) sum += part[i];"
 "   out[2 * a] = sum.x; out[2 * a + 1] = sum.y; } }\n";

static void die(const char *m) { fprintf(stderr, "%s\n", m); exit(1); }

static double finish(id<MTLCommandBuffer> cmd) {
    [cmd commit];
    [cmd waitUntilCompleted];
    if (cmd.status != MTLCommandBufferStatusCompleted) die(cmd.error.localizedDescription.UTF8String);
    return cmd.GPUEndTime - cmd.GPUStartTime;
}

int main(int argc, char **argv) { @autoreleasepool {
    int32_t h[4];
    if (argc < 3 || fread(h, 4, 4, stdin) != 4) die("bad header");
    NSUInteger na = h[0], ncfg = h[1], nrot = h[2], ncon = h[3];
    NSUInteger cs = na * 3 + 2 * na * na + na * 9 + 3, ss = 2 * na * na + na * 3 + 12;
    NSUInteger ncentre = (na * (na + 1) / 2) * (na * (na + 1) / 2), all = ncfg * nrot;
    id<MTLDevice> gpu = MTLCreateSystemDefaultDevice();
    if (!gpu) die("no Metal device");
    NSError *err = nil;
    NSString *body = [NSString stringWithContentsOfFile:[@(argv[1]) stringByAppendingPathComponent:@"gpu_proj_energy.h"]
                                               encoding:NSUTF8StringEncoding error:&err];
    if (!body) die("no kernel source");
    MTLCompileOptions *opt = [MTLCompileOptions new];
    opt.mathMode = !strcmp(argv[2], "fast") ? MTLMathModeFast : MTLMathModeSafe;
    NSString *src = [NSString stringWithFormat:@"%@#define NA %lu\n%@%@", prelude, (unsigned long)na, body, entries];
    id<MTLLibrary> lib = [gpu newLibraryWithSource:src options:opt error:&err];
    if (!lib) die(err.localizedDescription.UTF8String);
    id<MTLComputePipelineState> prep = [gpu newComputePipelineStateWithFunction:[lib newFunctionWithName:@"k_en_prep"]
                                                                          error:&err];
    if (!prep) die(err.localizedDescription.UTF8String);
    id<MTLComputePipelineState> centre =
        [gpu newComputePipelineStateWithFunction:[lib newFunctionWithName:@"k_en_centre"] error:&err];
    if (!centre) die(err.localizedDescription.UTF8String);
    id<MTLBuffer> (^make)(NSUInteger) = ^(NSUInteger n) {
        id<MTLBuffer> b = [gpu newBufferWithLength:n * 4 options:MTLResourceStorageModeShared];
        if (!b) die("alloc");
        return b;
    };
    id<MTLBuffer> recs = make(ncfg * cs), rm = make(nrot * 9), logw = make(nrot), con = make(ncon);
    for (id<MTLBuffer> b in @[recs, rm, logw, con])
        if (fread(b.contents, 1, b.length, stdin) != b.length) die("short input");
    id<MTLBuffer> st = make(all * ss), act = make(all), out = make(all * 2);
    struct { int ncfg, nrot; } P = {(int)ncfg, (int)nrot};
    id<MTLCommandQueue> queue = [gpu newCommandQueue];

    double t0 = NSProcessInfo.processInfo.systemUptime;
    id<MTLCommandBuffer> cmd = [queue commandBuffer];
    id<MTLComputeCommandEncoder> enc = [cmd computeCommandEncoder];
    [enc setComputePipelineState:prep];
    NSArray *bufs = @[recs, rm, con, st];
    for (int i = 0; i < 4; i++) [enc setBuffer:bufs[i] offset:0 atIndex:i];
    [enc setBytes:&P length:sizeof P atIndex:4];
    NSUInteger w = MIN((NSUInteger)64, prep.maxTotalThreadsPerThreadgroup);
    [enc dispatchThreads:MTLSizeMake(all, 1, 1) threadsPerThreadgroup:MTLSizeMake(w, 1, 1)];
    [enc endEncoding];
    double gpu_prep = finish(cmd);

    const float *S = st.contents, *lw = logw.contents;
    int *A = act.contents;
    NSUInteger nact = 0;
    for (NSUInteger c = 0; c < ncfg; c++) {
        double top = -INFINITY;
        for (NSUInteger e = 0; e < nrot; e++) top = fmax(top, lw[e] + 4.0 * S[(c * nrot + e) * ss + ss - 3]);
        for (NSUInteger e = 0; e < nrot; e++)
            if (exp(lw[e] + 4.0 * S[(c * nrot + e) * ss + ss - 3] - top) > 1e-6) A[nact++] = (int)(c * nrot + e);
    }
    double t1 = NSProcessInfo.processInfo.systemUptime, gpu_centre = 0;
    NSUInteger bs = MIN((NSUInteger)128, centre.maxTotalThreadsPerThreadgroup);
    bs = (bs / centre.threadExecutionWidth) * centre.threadExecutionWidth;
    NSUInteger chunk = MAX((NSUInteger)1, (NSUInteger)(1000000000ull / (ncentre * na * na)));
    for (NSUInteger a = 0; a < nact; a += chunk) {
        NSUInteger m = MIN(chunk, nact - a);
        cmd = [queue commandBuffer];
        enc = [cmd computeCommandEncoder];
        [enc setComputePipelineState:centre];
        [enc setBuffer:recs offset:0 atIndex:0];
        [enc setBuffer:st offset:0 atIndex:1];
        [enc setBuffer:con offset:0 atIndex:2];
        [enc setBuffer:act offset:a * 4 atIndex:3];
        [enc setBytes:&P length:sizeof P atIndex:4];
        [enc setBuffer:out offset:a * 8 atIndex:5];
        [enc setThreadgroupMemoryLength:bs * 8 atIndex:0];
        [enc dispatchThreadgroups:MTLSizeMake(m, 1, 1) threadsPerThreadgroup:MTLSizeMake(bs, 1, 1)];
        [enc endEncoding];
        gpu_centre += finish(cmd);
    }
    double t2 = NSProcessInfo.processInfo.systemUptime;

    float *res = calloc(all * 5, 4);
    if (!res) die("alloc");
    for (NSUInteger t = 0; t < all; t++) memcpy(res + 5 * t, S + t * ss + ss - 3, 12);
    const float *O = out.contents;
    for (NSUInteger a = 0; a < nact; a++) memcpy(res + 5 * A[a] + 3, O + 2 * a, 8);
    fwrite(res, 4, all * 5, stdout);
    fprintf(stderr, "{\"device\":\"%s\",\"prep_s\":%.9f,\"centre_s\":%.9f,\"prep_gpu_s\":%.9f,\"centre_gpu_s\":%.9f,"
            "\"active\":%lu,\"threadgroup\":%lu}\n", gpu.name.UTF8String, t1 - t0, t2 - t1, gpu_prep, gpu_centre,
            (unsigned long)nact, (unsigned long)bs);
    free(res);
    return 0;
} }
