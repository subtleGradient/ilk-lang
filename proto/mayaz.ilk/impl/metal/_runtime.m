/* the metal tier's runtime (the C API and its rules are in _runtime.h). Objective-C with ARC: Metal objects kept in
   the C structs are retained with CFBridgingRetain and released with CFBridgingRelease. */
#import <Foundation/Foundation.h>
#import <Metal/Metal.h>
#include <math.h>
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "_prelude.h"
#include "_runtime.h"

long ilk_guard_violations = 0;

struct metal_ctx {
  void *dev, *queue;                     /* id<MTLDevice>, id<MTLCommandQueue> */
  void *pipe[64];                        /* id<MTLComputePipelineState>, made on first use */
  int bad[64];                           /* a kernel that would not compile: every later dispatch of it fails */
  void *live;                            /* NSMutableArray of every live buffer: all of them are made resident */
  pthread_mutex_t lock;
};
struct metal_cmd { metal_ctx *g; void *cb, *enc; int bound, failed; };

static metal_ctx *metal_g;
static pthread_once_t metal_once = PTHREAD_ONCE_INIT;

/* Metal's defaults are fast math; the laws need IEEE results (exp and erfc keep relative accuracy in the tails) */
static MTLCompileOptions *options(void) {
  MTLCompileOptions *o = [MTLCompileOptions new];
  o.languageVersion = MTLLanguageVersion3_1;
  if (@available(macOS 15.0, *)) {
    o.mathMode = MTLMathModeSafe;
    o.mathFloatingPointFunctions = MTLMathFloatingPointFunctionsPrecise;
  }
  return o;
}

static void init_once(void) {
  @autoreleasepool {
    id<MTLDevice> dev = MTLCreateSystemDefaultDevice();
    id<MTLCommandQueue> q = dev ? [dev newCommandQueue] : nil;
    if (!q) return;
    metal_ctx *g = calloc(1, sizeof *g);
    if (!g) return;
    g->dev = (void *)CFBridgingRetain(dev);
    g->queue = (void *)CFBridgingRetain(q);
    g->live = (void *)CFBridgingRetain([NSMutableArray new]);
    pthread_mutex_init(&g->lock, NULL);
    metal_g = g;
  }
}

metal_ctx *metal_default(void) {
  pthread_once(&metal_once, init_once);
  return metal_g;
}

int metal_alloc(metal_ctx *g, metal_buf *b, size_t bytes) {
  memset(b, 0, sizeof *b);
  b->size = bytes ? bytes : 4;
  @autoreleasepool {
    id<MTLDevice> dev = (__bridge id<MTLDevice>)g->dev;
    id<MTLBuffer> buf = [dev newBufferWithLength:b->size
                                         options:MTLResourceStorageModeShared | MTLResourceHazardTrackingModeUntracked];
    if (!buf) return -1;
    b->host = buf.contents;
    b->addr = buf.gpuAddress;
    b->buf = (void *)CFBridgingRetain(buf);
    pthread_mutex_lock(&g->lock);
    [(__bridge NSMutableArray *)g->live addObject:buf];
    pthread_mutex_unlock(&g->lock);
  }
  return 0;
}

void metal_release(metal_ctx *g, metal_buf *b) {
  if (b->buf) {
    @autoreleasepool {
      id<MTLBuffer> buf = CFBridgingRelease(b->buf);
      pthread_mutex_lock(&g->lock);
      [(__bridge NSMutableArray *)g->live removeObjectIdenticalTo:buf];
      pthread_mutex_unlock(&g->lock);
    }
  }
  memset(b, 0, sizeof *b);
}

void metal_tmp_in(metal_ctx *g, metal_tmp *t, const void *src, size_t bytes, int copy) {
  memset(t, 0, sizeof *t);
  if (!src) return;
  if (metal_alloc(g, &t->b, bytes + 2 * METAL_GUARD)) { fprintf(stderr, "metal: out of memory\n"); abort(); }
  t->owned = 1; t->bytes = bytes; t->addr = t->b.addr + METAL_GUARD;
  memset(t->b.host, 0xFF, METAL_GUARD);
  memset(t->b.host + METAL_GUARD + bytes, 0xFF, METAL_GUARD);
  if (copy) memcpy(t->b.host + METAL_GUARD, src, bytes); else memset(t->b.host + METAL_GUARD, 0xFF, bytes);
}

void metal_tmp_out(metal_tmp *t, void *dst) { if (t->owned && dst) memcpy(dst, t->b.host + METAL_GUARD, t->bytes); }

void metal_tmp_free(metal_ctx *g, metal_tmp *t) {
  if (!t->owned) return;
  for (size_t i = 0; i < METAL_GUARD; i++)
    if (t->b.host[i] != 0xFF || t->b.host[METAL_GUARD + t->bytes + i] != 0xFF) { ilk_guard_violations++; break; }
  metal_release(g, &t->b);
  t->owned = 0;
}

static id<MTLComputePipelineState> pipeline(metal_ctx *g, int i) {
  pthread_mutex_lock(&g->lock);
  if (!g->pipe[i] && !g->bad[i]) {
    @autoreleasepool {
      NSError *e = nil;
      id<MTLDevice> dev = (__bridge id<MTLDevice>)g->dev;
      id<MTLLibrary> lib = [dev newLibraryWithSource:@(ilk_metal_src[i]) options:options() error:&e];
      NSString *name = [NSString stringWithFormat:@"ilk_%s", ilk_metal_names[i]];
      id<MTLFunction> fn = lib ? [lib newFunctionWithName:name] : nil;
      id<MTLComputePipelineState> ps = fn ? [dev newComputePipelineStateWithFunction:fn error:&e] : nil;
      if (ps && ps.threadExecutionWidth != 32) {        /* the kernels are written for 32-wide simdgroups */
        fprintf(stderr, "metal: %s: simdgroups are %lu wide, not 32\n", ilk_metal_names[i], (unsigned long)ps.threadExecutionWidth);
        ps = nil;
      }
      if (ps) g->pipe[i] = (void *)CFBridgingRetain(ps);
      else {
        fprintf(stderr, "metal: kernel %s: %s\n", ilk_metal_names[i], e ? e.localizedDescription.UTF8String : "no such function");
        g->bad[i] = 1;
      }
    }
  }
  pthread_mutex_unlock(&g->lock);
  return (__bridge id<MTLComputePipelineState>)g->pipe[i];
}

metal_cmd *metal_begin(metal_ctx *g) {
  metal_cmd *k = calloc(1, sizeof *k);
  if (!k) return NULL;
  k->g = g; k->bound = -1;
  @autoreleasepool {
    id<MTLCommandBuffer> cb = [(__bridge id<MTLCommandQueue>)g->queue commandBufferWithUnretainedReferences];
    id<MTLComputeCommandEncoder> enc = [cb computeCommandEncoderWithDispatchType:MTLDispatchTypeConcurrent];
    if (!enc) { free(k); return NULL; }
    /* kernels reach buffers through GPU addresses, so Metal cannot see which: make every live buffer resident */
    pthread_mutex_lock(&g->lock);
    NSArray *live = [(__bridge NSMutableArray *)g->live copy];
    pthread_mutex_unlock(&g->lock);
    for (id<MTLBuffer> b in live) [enc useResource:b usage:MTLResourceUsageRead | MTLResourceUsageWrite];
    k->cb = (void *)CFBridgingRetain(cb);
    k->enc = (void *)CFBridgingRetain(enc);
  }
  return k;
}

void metal_dispatch(metal_cmd *k, int pipe, const void *pc, uint32_t size, uint32_t gx, uint32_t gy, uint32_t gz,
                    uint32_t tx, uint32_t ty, uint32_t tz) {
  if (!gx || !gy || !gz || k->failed) return;
  id<MTLComputePipelineState> ps = pipeline(k->g, pipe);
  if (!ps) { k->failed = 1; return; }
  id<MTLComputeCommandEncoder> enc = (__bridge id<MTLComputeCommandEncoder>)k->enc;
  if (k->bound != pipe) { [enc setComputePipelineState:ps]; k->bound = pipe; }
  [enc setBytes:pc length:size atIndex:0];
  [enc dispatchThreadgroups:MTLSizeMake(gx, gy, gz) threadsPerThreadgroup:MTLSizeMake(tx, ty, tz)];
}

void metal_barrier(metal_cmd *k) {
  [(__bridge id<MTLComputeCommandEncoder>)k->enc memoryBarrierWithScope:MTLBarrierScopeBuffers];
}

int metal_submit_wait(metal_cmd *k) {
  int r;
  @autoreleasepool {
    id<MTLComputeCommandEncoder> enc = CFBridgingRelease(k->enc);
    id<MTLCommandBuffer> cb = CFBridgingRelease(k->cb);
    [enc endEncoding];
    [cb commit];
    [cb waitUntilCompleted];
    if (cb.error) fprintf(stderr, "metal: %s\n", cb.error.localizedDescription.UTF8String);
    r = k->failed ? -1 : cb.status == MTLCommandBufferStatusCompleted ? 0 : -2;
  }
  free(k);
  return r;
}

int metal_compile_check(const char *path, char *msg, unsigned long n) {
  @autoreleasepool {
    metal_ctx *g = metal_default();
    if (!g) { snprintf(msg, n, "no Metal device"); return -1; }
    NSError *e = nil;
    NSString *src = [NSString stringWithContentsOfFile:@(path) encoding:NSUTF8StringEncoding error:&e];
    id<MTLLibrary> lib = src ? [(__bridge id<MTLDevice>)g->dev newLibraryWithSource:src options:options() error:&e] : nil;
    if (!lib) { snprintf(msg, n, "%s", e ? e.localizedDescription.UTF8String : "unreadable"); return -1; }
    return 0;
  }
}

mayaz_gpu *mayaz_gpu_open(mayaz_model *m) {
  metal_ctx *g = metal_default();
  mayaz_gpu *G = g ? calloc(1, sizeof *G) : NULL;
  if (!G) return NULL;
  G->g = g; G->host_w = m->packed;
  const long Lp = MAXL;
  G->a_floats = 256 * Lp * 4 + 512 * Lp + Lp * 256 + 768 * Lp + 384 * Lp + 6 * Lp * Lp + 64 * Lp + 4 * Lp
                + 512 * 32 + 512 * 64 + 256 * 32 * 3 + 256 * 64 * 2 + 4096 + 3 * METAL_IO;
  if (metal_alloc(g, &G->w, m->packed_floats * 4) || metal_alloc(g, &G->a, G->a_floats * 4)) {
    mayaz_gpu_close(G);
    return NULL;
  }
  memcpy(G->w.host, m->packed, m->packed_floats * 4);
  memset(G->a.host, 0, G->a_floats * 4);
  return G;
}

void mayaz_gpu_close(mayaz_gpu *G) {
  if (G) { metal_release(G->g, &G->w); metal_release(G->g, &G->a); free(G); }
}

void mayaz_gpu_poison(mayaz_gpu *G) { float *a = (float *)G->a.host; for (size_t i = 0; i < G->a_floats; i++) a[i] = NAN; }
