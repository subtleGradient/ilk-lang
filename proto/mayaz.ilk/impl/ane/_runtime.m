/* the ane tier's runtime (the C API and its rules are in _runtime.h). Objective-C with ARC: Core ML objects kept in
   the C struct are retained with CFBridgingRetain and released with CFBridgingRelease. */
#import <CoreML/CoreML.h>
#import <Foundation/Foundation.h>
#include <CommonCrypto/CommonDigest.h>
#include <math.h>
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "_prelude.h"
#include "_runtime.h"

static ane_ctx ane_g;
static ane_ctx *ane_p;
static pthread_once_t ane_once = PTHREAD_ONCE_INIT;

static void init_once(void) {
  if (@available(macOS 15.0, *)) {
    @autoreleasepool {
      for (id<MLComputeDeviceProtocol> d in MLAllComputeDevices())
        if ([(id)d isKindOfClass:[MLNeuralEngineComputeDevice class]]) {
          ane_g.cores = ((MLNeuralEngineComputeDevice *)d).totalCoreCount;
          ane_p = &ane_g;
        }
    }
  }
}

ane_ctx *ane_default(void) {
  pthread_once(&ane_once, init_once);
  return ane_p;
}

/* ---- the weight file: the canonical tensors of _graph.py (tensors()), in its order, as fp16 */

enum { T_VEC, T_QKV, T_MAT };
typedef struct { int kind; const float *src; long K, N; } canon_t;    /* MAT, QKV: packed panels of a K x N matrix */

static int canon_list(const mayaz_model *m, canon_t *t) {
  int n = 0;
  for (int l = 0; l < 8; l++) {
    const layer_w *W = &m->layer[l];
    if (l) t[n++] = (canon_t){T_VEC, W->attn_norm, 256, 1};
    t[n++] = (canon_t){T_QKV, W->wqkv, 256, 768};
    t[n++] = (canon_t){T_MAT, W->wo, 256, 256};
    t[n++] = (canon_t){T_VEC, W->mlp_norm, 256, 1};
    t[n++] = (canon_t){T_MAT, W->wi, 256, 768};
    t[n++] = (canon_t){T_MAT, W->wmo, 384, 256};
    if (l == 6) t[n++] = (canon_t){T_VEC, m->final_norm, 256, 1};
  }
  t[n++] = (canon_t){T_VEC, m->head_norm, 256, 1};
  t[n++] = (canon_t){T_VEC, m->head_norm_b, 256, 1};
  return n;
}

static long canon_elems(const canon_t *c) { return c->kind == T_VEC ? c->K : c->kind == T_QKV ? 1280 * c->K : c->N * c->K; }

/* element (k, n) of a K x N matrix packed by _model.c into N/32 panels [K][32] */
static float panel(const float *P, long K, long n, long k) { return P[((n / 32) * K + k) * 32 + n % 32]; }

/* matrices go out (out, in): row n holds column n of the packed (in, out) matrix. QKV is [q; rot q; k; rot k; v]
   with rot the rotate-half of each 64-row head (rot[j] = -x[j+32], rot[j+32] = x[j]); q is already scaled by 1/8 */
static void canon_write(const canon_t *c, _Float16 *d) {
  if (c->kind == T_VEC) { for (long i = 0; i < c->K; i++) d[i] = (_Float16)c->src[i]; return; }
  if (c->kind == T_MAT) {
    for (long n = 0; n < c->N; n++) for (long k = 0; k < c->K; k++) d[n * c->K + k] = (_Float16)panel(c->src, c->K, n, k);
    return;
  }
  for (long r = 0; r < 1280; r++) {
    const long blk = r / 256, rr = r % 256, h = rr / 64, j = rr % 64;
    const long rot = j < 32 ? j + 32 : j - 32;
    const long n = blk == 0 ? rr : blk == 1 ? h * 64 + rot : blk == 2 ? 256 + rr : blk == 3 ? 256 + h * 64 + rot : 512 + rr;
    const float s = (blk == 1 || blk == 3) && j < 32 ? -1.0f : 1.0f;
    for (long k = 0; k < 256; k++) d[r * 256 + k] = (_Float16)(s * panel(c->src, 256, n, k));
  }
}

/* graph.txt: "buckets B...", "weights PATH BYTES COUNT", then "blob META DATA INDEX ELEMENTS DTYPE" per blob */
typedef struct { long nb, Lb[ANE_MAXB]; char wpath[256]; long wbytes, nblob; } graph_t;

static int graph_head(graph_t *g, const char **blobs) {
  memset(g, 0, sizeof *g);
  const char *s = ilk_ane_graph;
  if (strncmp(s, "buckets", 7)) return -1;
  s += 7;
  while (*s == ' ') {
    char *e; long v = strtol(s, &e, 10);
    if (e == s || g->nb == ANE_MAXB) return -1;
    g->Lb[g->nb++] = v; s = e;
  }
  if (*s++ != '\n' || sscanf(s, "weights %255s %ld %ld", g->wpath, &g->wbytes, &g->nblob) != 3) return -1;
  s = strchr(s, '\n');
  if (!s || !g->nb) return -1;
  *blobs = s + 1;
  return 0;
}

long ane_weights(const mayaz_model *m, unsigned char **out) {
  graph_t g; const char *s;
  canon_t t[64];
  const int nt = canon_list(m, t);
  if (graph_head(&g, &s)) return -1;
  unsigned char *b = calloc(1, g.wbytes);
  if (!b) return -2;
  ((uint32_t *)b)[0] = (uint32_t)g.nblob; ((uint32_t *)b)[1] = 2;          /* storage header: count, version 2 */
  long at = 64;
  for (long i = 0; i < g.nblob; i++) {
    long meta, off, idx, n, dt;
    if (sscanf(s, "blob %ld %ld %ld %ld %ld", &meta, &off, &idx, &n, &dt) != 5 || meta != at || off != meta + 64 ||
        idx < 0 || idx >= nt || n != canon_elems(&t[idx]) || dt != 1 || off + 2 * n > g.wbytes) { free(b); return -3; }
    uint32_t *mh = (uint32_t *)(b + meta);
    mh[0] = 0xDEADBEEFu; mh[1] = (uint32_t)dt;                              /* sentinel, dtype (1: fp16) */
    *(uint64_t *)(b + meta + 8) = (uint64_t)(2 * n); *(uint64_t *)(b + meta + 16) = (uint64_t)off;
    canon_write(&t[idx], (_Float16 *)(b + off));
    at = (off + 2 * n + 63) / 64 * 64;
    s = strchr(s, '\n');
    if (!s) { free(b); return -3; }
    s++;
  }
  if (at != g.wbytes) { free(b); return -3; }
  *out = b;
  return g.wbytes;
}

/* ---- the compiled graph: one per (graph, weights, OS), in ~/Library/Caches/mayaz-ane/<key>/model.mlmodelc */

static NSURL *compiled_model(const unsigned char *w, long wbytes, const graph_t *g) {
  NSFileManager *fm = NSFileManager.defaultManager;
  CC_SHA256_CTX h; unsigned char d[CC_SHA256_DIGEST_LENGTH];
  CC_SHA256_Init(&h);
  const char *os = NSProcessInfo.processInfo.operatingSystemVersionString.UTF8String;
  CC_SHA256_Update(&h, os, (CC_LONG)strlen(os));
  CC_SHA256_Update(&h, ilk_ane_graph, (CC_LONG)strlen(ilk_ane_graph));
  for (int i = 0; i < ilk_ane_count; i++) {
    CC_SHA256_Update(&h, ilk_ane_names[i], (CC_LONG)strlen(ilk_ane_names[i]) + 1);
    CC_SHA256_Update(&h, ilk_ane_data[i], (CC_LONG)ilk_ane_sizes[i]);
  }
  CC_SHA256_Update(&h, w, (CC_LONG)wbytes);
  CC_SHA256_Final(d, &h);
  NSMutableString *key = [NSMutableString string];
  for (int i = 0; i < 12; i++) [key appendFormat:@"%02x", d[i]];
  NSURL *caches = [fm URLsForDirectory:NSCachesDirectory inDomains:NSUserDomainMask].firstObject;
  NSURL *dir = [[caches URLByAppendingPathComponent:@"mayaz-ane"] URLByAppendingPathComponent:key];
  NSURL *mlmodelc = [dir URLByAppendingPathComponent:@"model.mlmodelc"];
  if ([fm fileExistsAtPath:mlmodelc.path]) return mlmodelc;
  /* not compiled yet: write the package (the embedded files and this weight file), compile it, publish atomically */
  NSURL *tmp = [caches URLByAppendingPathComponent:
                [NSString stringWithFormat:@"mayaz-ane/.%@-%d", key, (int)getpid()]];
  [fm removeItemAtURL:tmp error:nil];
  NSURL *pkg = [tmp URLByAppendingPathComponent:@"mayaz_ane.mlpackage"];
  for (int i = 0; i <= ilk_ane_count; i++) {
    const int weights = i == ilk_ane_count;
    NSURL *f = [pkg URLByAppendingPathComponent:@(weights ? g->wpath : ilk_ane_names[i])];
    [fm createDirectoryAtURL:f.URLByDeletingLastPathComponent withIntermediateDirectories:YES attributes:nil error:nil];
    NSData *bytes = [NSData dataWithBytesNoCopy:(void *)(weights ? w : ilk_ane_data[i])
                                         length:weights ? (NSUInteger)wbytes : ilk_ane_sizes[i] freeWhenDone:NO];
    if (![bytes writeToURL:f atomically:NO]) { [fm removeItemAtURL:tmp error:nil]; return nil; }
  }
  NSError *e = nil;
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wdeprecated-declarations"
  NSURL *built = [MLModel compileModelAtURL:pkg error:&e];
#pragma clang diagnostic pop
  if (!built) {
    fprintf(stderr, "ane: compiling the graph: %s\n", e.localizedDescription.UTF8String);
    [fm removeItemAtURL:tmp error:nil];
    return nil;
  }
  NSURL *staged = [tmp URLByAppendingPathComponent:@"model.mlmodelc"];
  BOOL ok = [fm moveItemAtURL:built toURL:staged error:&e];
  [fm removeItemAtURL:pkg error:nil];
  [fm createDirectoryAtURL:dir.URLByDeletingLastPathComponent withIntermediateDirectories:YES attributes:nil error:nil];
  if (ok && rename(tmp.path.fileSystemRepresentation, dir.path.fileSystemRepresentation)) ok = NO;
  [fm removeItemAtURL:tmp error:nil];               /* a concurrent open may have published the same key first */
  return [fm fileExistsAtPath:mlmodelc.path] ? mlmodelc : nil;
}

static MLMultiArray *wrap(float *p, NSArray<NSNumber *> *shape) {
  NSMutableArray<NSNumber *> *strides = [NSMutableArray arrayWithCapacity:shape.count];
  long s = 1;
  for (NSInteger i = (NSInteger)shape.count - 1; i >= 0; i--) { [strides insertObject:@(s) atIndex:0]; s *= shape[i].longValue; }
  return [[MLMultiArray alloc] initWithDataPointer:p shape:shape dataType:MLMultiArrayDataTypeFloat32 strides:strides
                                       deallocator:nil error:nil];
}

mayaz_npu *mayaz_npu_open(mayaz_model *m) {
  if (!ane_default()) return NULL;
  if (@available(macOS 15.0, *)) {
    graph_t g; const char *s;
    if (graph_head(&g, &s)) { fprintf(stderr, "ane: the embedded graph has no buckets\n"); return NULL; }
    mayaz_npu *N = calloc(1, sizeof *N);
    if (!N) return NULL;
    N->host_w = m->packed; N->nb = (int)g.nb;
    memcpy(N->Lb, g.Lb, sizeof g.Lb);
    const long Lm = g.Lb[g.nb - 1];
    N->a_floats = 256 * Lm + 2 * 32 * Lm + 2 * Lm * Lm + 256 * Lm + 512 * 32 + 512 * 64 + 2 * 256 * 32 + 2 * 256 * 64
                  + 256 * 32 + 64;
    if (posix_memalign((void **)&N->a, 128, N->a_floats * sizeof(float))) { free(N); return NULL; }
    memset(N->a, 0, N->a_floats * sizeof(float));
    float *w = N->a;
    N->x0 = w; w += 256 * Lm; N->cs = w; w += 32 * Lm; N->sn = w; w += 32 * Lm; N->mg = w; w += Lm * Lm;
    N->ml = w; w += Lm * Lm; N->h = w; w += 256 * Lm; N->qv = w; w += 512 * 32; N->ov = w; w += 512 * 64;
    N->qp = w; w += 256 * 32; N->qn = w; w += 256 * 32; N->vp = w; w += 256 * 64; N->vn = w; w += 256 * 64;
    N->u = w;
    @autoreleasepool {
      unsigned char *wb = NULL;
      long wbytes = ane_weights(m, &wb);
      NSURL *url = wbytes > 0 ? compiled_model(wb, wbytes, &g) : nil;
      free(wb);
      if (!url) { fprintf(stderr, "ane: no compiled graph (weights %ld)\n", wbytes); mayaz_npu_close(N); return NULL; }
      for (int b = 0; b < N->nb; b++) {
        const long L = N->Lb[b];
        MLModelConfiguration *c = [MLModelConfiguration new];
        c.computeUnits = MLComputeUnitsCPUAndNeuralEngine;
        c.functionName = [NSString stringWithFormat:@"L%ld", L];
        NSError *e = nil;
        MLModel *mdl = [MLModel modelWithContentsOfURL:url configuration:c error:&e];
        if (!mdl) {
          fprintf(stderr, "ane: loading L%ld: %s\n", L, e.localizedDescription.UTF8String);
          mayaz_npu_close(N);
          return NULL;
        }
        NSDictionary *in = @{@"x0": wrap(N->x0, @[@1, @256, @1, @(L)]), @"cs": wrap(N->cs, @[@1, @32, @1, @(L)]),
                             @"sn": wrap(N->sn, @[@1, @32, @1, @(L)]), @"mg": wrap(N->mg, @[@(L), @(L)]),
                             @"ml": wrap(N->ml, @[@(L), @(L)])};
        MLDictionaryFeatureProvider *fp = [[MLDictionaryFeatureProvider alloc] initWithDictionary:in error:&e];
        MLMultiArray *h = wrap(N->h, @[@1, @256, @1, @(L)]);
        MLPredictionOptions *o = [MLPredictionOptions new];
        o.outputBackings = @{@"h": h};
        if (!fp || !h) { mayaz_npu_close(N); return NULL; }
        N->model[b] = (void *)CFBridgingRetain(mdl);
        N->in[b] = (void *)CFBridgingRetain(fp);
        N->opt[b] = (void *)CFBridgingRetain(o);
        N->out[b] = (void *)CFBridgingRetain(h);
        if (ane_predict(N, b)) { fprintf(stderr, "ane: L%ld does not run\n", L); mayaz_npu_close(N); return NULL; }
      }
    }
    return N;
  }
  return NULL;
}

int ane_bucket(const mayaz_npu *N, long L) {
  for (int b = 0; b < N->nb; b++) if (N->Lb[b] >= L) return b;
  return -1;
}

int ane_predict(mayaz_npu *N, int b) {
  @autoreleasepool {
    NSError *e = nil;
    MLModel *mdl = (__bridge MLModel *)N->model[b];
    id<MLFeatureProvider> r = [mdl predictionFromFeatures:(__bridge id<MLFeatureProvider>)N->in[b]
                                                  options:(__bridge MLPredictionOptions *)N->opt[b] error:&e];
    if (!r) { fprintf(stderr, "ane: prediction: %s\n", e.localizedDescription.UTF8String); return -1; }
    MLMultiArray *h = [r featureValueForName:@"h"].multiArrayValue;
    if (!h) return -1;
    if (h.dataPointer != N->h) {                  /* Core ML did not use the backing: copy, by the result's strides */
      const long L = N->Lb[b], s1 = h.strides[1].longValue, s3 = h.strides[3].longValue;
      if (h.dataType != MLMultiArrayDataTypeFloat32 || h.shape[1].longValue != 256 || h.shape[3].longValue != L) return -1;
      [h getBytesWithHandler:^(const void *bytes, NSInteger size) {
        (void)size;
        const float *src = bytes;
        for (long k = 0; k < 256; k++) for (long l = 0; l < L; l++) N->h[k * L + l] = src[k * s1 + l * s3];
      }];
    }
  }
  return 0;
}

void mayaz_npu_close(mayaz_npu *N) {
  if (!N) return;
  for (int b = 0; b < ANE_MAXB; b++) {
    if (N->model[b]) CFBridgingRelease(N->model[b]);
    if (N->in[b]) CFBridgingRelease(N->in[b]);
    if (N->opt[b]) CFBridgingRelease(N->opt[b]);
    if (N->out[b]) CFBridgingRelease(N->out[b]);
  }
  free(N->a);
  free(N);
}

void mayaz_npu_poison(mayaz_npu *N) { for (size_t i = 0; i < N->a_floats; i++) N->a[i] = NAN; }
