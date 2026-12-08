// Metal host for gpu_proj_radius.h. argv[1]: source directory; argv[2] (optional): "fast" enables fast math.
// stdin: int32 na, ncfg, nrot, repeats; float inv4b2; float32 pts[ncfg*na*3], rm[nrot*9], logw[nrot], bank[15].
// stdout: float32 red[ncfg*3], sigma_pairs[ncfg*na*na]; stderr: one JSON line (median wall and GPU seconds).
#import <Foundation/Foundation.h>
#import <Metal/Metal.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static NSString *const prelude =
@"#include <metal_stdlib>\n"
 "using namespace metal;\n"
 "#define REAL float\n"
 "#define INLINE static inline\n"
 "#define G device\n"
 "#define EXP(x) exp(x)\n"
 "#define LOG(x) log(x)\n"
 "#define FABS(x) fabs(x)\n"
 "#define FMAX(a, b) fmax(a, b)\n";

static NSString *const entries =
@"\n"
 "struct P { int ncfg; int nrot; float inv4b2; };\n"
 "kernel void k_rot(const device float *pts [[buffer(0)]], const device float *rm [[buffer(1)]],"
 " device float *out [[buffer(2)]], constant P &p [[buffer(3)]], uint t [[thread_position_in_grid]]) {"
 " uint c = t / p.nrot, e = t % p.nrot; proj_rot(pts + c * NA * 3, rm + 9 * e, p.inv4b2, out + 2 * t); }\n"
 "kernel void k_reduce(const device float *rot [[buffer(0)]], const device float *logw [[buffer(1)]],"
 " device float *out [[buffer(2)]], constant P &p [[buffer(3)]], uint c [[thread_position_in_grid]]) {"
 " reduce_cfg(rot + 2 * c * p.nrot, logw, p.nrot, out + 3 * c); }\n"
 "kernel void k_sig_prep(const device float *pts [[buffer(0)]], device float *s [[buffer(1)]],"
 " device float *pp [[buffer(2)]], constant P &p [[buffer(3)]], uint c [[thread_position_in_grid]]) {"
 " sig_prep(pts + c * NA * 3, p.inv4b2, s + c * NA * NA, pp + c * NA * NA); }\n"
 "kernel void k_sig_pair(const device float *pts [[buffer(0)]], const device float *s [[buffer(1)]],"
 " const device float *pp [[buffer(2)]], const device float *bank [[buffer(4)]], device float *out [[buffer(5)]],"
 " constant P &p [[buffer(3)]], uint t [[thread_position_in_grid]]) {"
 " uint c = t / (NA * NA); out[t] = sig_pair(pts + c * NA * 3, s + c * NA * NA, pp + c * NA * NA, bank, t % (NA * NA)); }\n";

static void die(const char *m) { fprintf(stderr, "%s\n", m); exit(1); }

static int cmp(const void *a, const void *b) { double x = *(const double *)a, y = *(const double *)b; return x < y ? -1 : x > y; }

static void dispatch(id<MTLComputeCommandEncoder> enc, id<MTLComputePipelineState> p, NSUInteger n) {
    [enc setComputePipelineState:p];
    NSUInteger w = MIN(p.threadExecutionWidth * 2, p.maxTotalThreadsPerThreadgroup);
    [enc dispatchThreads:MTLSizeMake(n, 1, 1) threadsPerThreadgroup:MTLSizeMake(w, 1, 1)];
    [enc memoryBarrierWithScope:MTLBarrierScopeBuffers];
}

int main(int argc, char **argv) { @autoreleasepool {
    int32_t h[4];
    float inv4b2;
    if (argc < 2 || fread(h, 4, 4, stdin) != 4 || fread(&inv4b2, 4, 1, stdin) != 1) die("bad header");
    NSUInteger na = h[0], ncfg = h[1], nrot = h[2];
    int repeats = h[3] < 1 ? 1 : h[3] > 31 ? 31 : h[3];
    id<MTLDevice> gpu = MTLCreateSystemDefaultDevice();
    if (!gpu) die("no Metal device");
    NSError *err = nil;
    NSString *body = [NSString stringWithContentsOfFile:[@(argv[1]) stringByAppendingPathComponent:@"gpu_proj_radius.h"]
                                               encoding:NSUTF8StringEncoding error:&err];
    if (!body) die("no kernel source");
    MTLCompileOptions *opt = [MTLCompileOptions new];
    opt.mathMode = argc > 2 && !strcmp(argv[2], "fast") ? MTLMathModeFast : MTLMathModeSafe;
    NSString *src = [NSString stringWithFormat:@"%@#define NA %lu\n%@%@", prelude, (unsigned long)na, body, entries];
    id<MTLLibrary> lib = [gpu newLibraryWithSource:src options:opt error:&err];
    if (!lib) die(err.localizedDescription.UTF8String);
    id<MTLComputePipelineState> pipe[4];
    NSArray *names = @[@"k_rot", @"k_reduce", @"k_sig_prep", @"k_sig_pair"];
    for (int i = 0; i < 4; i++) {
        pipe[i] = [gpu newComputePipelineStateWithFunction:[lib newFunctionWithName:names[i]] error:&err];
        if (!pipe[i]) die(err.localizedDescription.UTF8String);
    }
    id<MTLBuffer> (^make)(NSUInteger) = ^(NSUInteger n) {
        id<MTLBuffer> b = [gpu newBufferWithLength:n * 4 options:MTLResourceStorageModeShared];
        if (!b) die("alloc");
        return b;
    };
    id<MTLBuffer> pts = make(ncfg * na * 3), rm = make(nrot * 9), logw = make(nrot), bank = make(15);
    for (id<MTLBuffer> b in @[pts, rm, logw, bank])
        if (fread(b.contents, 1, b.length, stdin) != b.length) die("short input");
    id<MTLBuffer> rot = make(ncfg * nrot * 2), red = make(ncfg * 3), s = make(ncfg * na * na),
                  pp = make(ncfg * na * na), sp = make(ncfg * na * na);
    struct { int ncfg, nrot; float inv4b2; } P = {(int)ncfg, (int)nrot, inv4b2};
    id<MTLCommandQueue> queue = [gpu newCommandQueue];
    NSUInteger step = MAX((NSUInteger)1, (NSUInteger)(1 << 17) / nrot);    // configs per command buffer
    double wall[2][31], busy[2][31];
    for (int r = 0; r < repeats; r++) {
        double t0 = NSProcessInfo.processInfo.systemUptime, g = 0;
        for (NSUInteger a = 0; a < ncfg; a += step) {
            NSUInteger m = MIN(step, ncfg - a);
            id<MTLCommandBuffer> cmd = [queue commandBuffer];
            id<MTLComputeCommandEncoder> enc = [cmd computeCommandEncoder];
            [enc setBuffer:pts offset:a * na * 3 * 4 atIndex:0];
            [enc setBuffer:rm offset:0 atIndex:1];
            [enc setBuffer:rot offset:a * nrot * 2 * 4 atIndex:2];
            [enc setBytes:&P length:sizeof P atIndex:3];
            dispatch(enc, pipe[0], m * nrot);
            [enc setBuffer:rot offset:a * nrot * 2 * 4 atIndex:0];
            [enc setBuffer:logw offset:0 atIndex:1];
            [enc setBuffer:red offset:a * 3 * 4 atIndex:2];
            dispatch(enc, pipe[1], m);
            [enc endEncoding];
            [cmd commit];
            [cmd waitUntilCompleted];
            if (cmd.status != MTLCommandBufferStatusCompleted) die("radius command buffer failed");
            g += cmd.GPUEndTime - cmd.GPUStartTime;
        }
        double t1 = NSProcessInfo.processInfo.systemUptime;
        id<MTLCommandBuffer> cmd = [queue commandBuffer];
        id<MTLComputeCommandEncoder> enc = [cmd computeCommandEncoder];
        [enc setBytes:&P length:sizeof P atIndex:3];
        [enc setBuffer:pts offset:0 atIndex:0];
        [enc setBuffer:s offset:0 atIndex:1];
        [enc setBuffer:pp offset:0 atIndex:2];
        dispatch(enc, pipe[2], ncfg);
        [enc setBuffer:pts offset:0 atIndex:0];
        [enc setBuffer:s offset:0 atIndex:1];
        [enc setBuffer:pp offset:0 atIndex:2];
        [enc setBuffer:bank offset:0 atIndex:4];
        [enc setBuffer:sp offset:0 atIndex:5];
        dispatch(enc, pipe[3], ncfg * na * na);
        [enc endEncoding];
        [cmd commit];
        [cmd waitUntilCompleted];
        if (cmd.status != MTLCommandBufferStatusCompleted) die("sigma command buffer failed");
        wall[0][r] = t1 - t0;
        wall[1][r] = NSProcessInfo.processInfo.systemUptime - t1;
        busy[0][r] = g;
        busy[1][r] = cmd.GPUEndTime - cmd.GPUStartTime;
    }
    for (int k = 0; k < 2; k++) qsort(wall[k], repeats, 8, cmp), qsort(busy[k], repeats, 8, cmp);
    fwrite(red.contents, 1, red.length, stdout);
    fwrite(sp.contents, 1, sp.length, stdout);
    int m = repeats / 2;
    fprintf(stderr, "{\"device\":\"%s\",\"rot_s\":%.9f,\"sigma_s\":%.9f,\"rot_gpu_s\":%.9f,\"sigma_gpu_s\":%.9f}\n",
            gpu.name.UTF8String, wall[0][m], wall[1][m], busy[0][m], busy[1][m]);
    return 0;
} }
