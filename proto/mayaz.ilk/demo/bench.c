/* bench: the MayaZ-17M primitive without Python in the way, over the pre-tokenized golden items.
   `ilk build` compiles it against each platform's libraries into bin/<platform>/bench; the runner (bin/mayaz) and
   the demos call it. The GPU library (the platform's device tier, named in the PLATFORM file beside this program)
   is loaded only when a GPU mode asks for it, so the CPU build needs no GPU stack. Linux and macOS.

     bench selftest [gpu|npu]          one golden decision against onnxruntime, on the CPU (or the GPU, or the NPU at
                                       its fp16 tolerance): exit 0 if it matches
     bench route gpu|npu               the device tier whose library holds that engine's driver (exit 1: none)
     bench latency [cpu|gpu|auto|npu]  every golden item: median / min / p90 µs over 50 warm calls, max |dlogit|
     bench engines                     every golden item on the CPU and on the GPU, and what decide_auto picks
     bench duo [SECONDS] [ID]          CPU and GPU decisions at the same time, on separate handles
     bench sustain SECONDS ID          one item in a tight loop: per-second decisions, median µs, P-core MHz, power
     bench energy SECONDS ID [gpu]     idle power for SECONDS, then loaded power for SECONDS: joules per decision (Linux)

   Input: $MAYAZ_DATA/items.bin (proto/bench/export_items.py) and the packed weights: $MAYAZ_WEIGHTS, else
   $MAYAZ_DATA/weights.f32 (the runner resolves and exports MAYAZ_WEIGHTS; proto/mayaz_paths.py has the full order).
   Pin with taskset -c 4. */
#define _GNU_SOURCE
#include <dlfcn.h>
#include <limits.h>
#include <math.h>
#include <pthread.h>
#include <sched.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <unistd.h>
#ifdef __APPLE__
#include <mach-o/dyld.h>
#define SO ".dylib"
#else
#define SO ".so"
#endif
#include "ilk.h"                          /* every column's C ABI, generated from spec.ilk */

typedef struct mayaz_model mayaz_model;   /* the model handle (impl/c99/_model.c): not a column */
mayaz_model *mayaz_open(const char *path);
void mayaz_close(mayaz_model *m);

/* the device tiers, resolved at run time from lib<NAME>_<device> beside this program: each engine's library is the
   one device tier (PLATFORM devices=) that exports its driver, whatever the order of the list */
static __typeof__(ilk_decide_gpu) *decide_gpu;
static __typeof__(ilk_decide_auto) *decide_auto;
static __typeof__(ilk_decide_npu) *decide_npu;
static void *(*gpu_open)(mayaz_model *m);
static void *(*npu_open)(mayaz_model *m);
static char device[64], npu_device[64];
#define NPU_TOL 5e-2                      /* spec.ilk, decide_npu \ev: fp16 on the Neural Engine */

static int exe_dir(char *dir, size_t n) {           /* this program's folder, with a trailing slash */
#ifdef __APPLE__
  uint32_t size = (uint32_t)n;
  char raw[PATH_MAX];
  if (_NSGetExecutablePath(raw, &size) || !realpath(raw, dir)) return -1;
#else
  ssize_t len = readlink("/proc/self/exe", dir, n - 1);
  if (len <= 0) return -1;
  dir[len] = 0;
#endif
  strrchr(dir, '/')[1] = 0;
  return 0;
}

/* the device library holding `sym`: dlopen each tier named in devices= and keep the one that exports it */
static void *load_device(const char *sym, char *tier) {
  char dir[PATH_MAX], path[PATH_MAX + 64], line[512], *found = NULL;
  void *hit = NULL;
  if (exe_dir(dir, sizeof dir)) return NULL;
  snprintf(path, sizeof path, "%sPLATFORM", dir);
  FILE *f = fopen(path, "r");
  while (f && fgets(line, sizeof line, f))
    if (!strncmp(line, "devices=", 8)) { found = line + 8; break; }
  if (f) fclose(f);
  for (char *t = found ? strtok(found, " \n") : NULL; t; t = strtok(NULL, " \n")) {
    snprintf(path, sizeof path, "%slibmayaz_%s" SO, dir, t);
    void *h = dlopen(path, RTLD_NOW);
    if (h && dlsym(h, sym)) {
      if (hit) { fprintf(stderr, "two device tiers hold %s\n", sym); return NULL; }
      hit = h; snprintf(tier, 64, "%s", t);
    }
  }
  if (!hit) fprintf(stderr, "no device tier here holds %s (%sPLATFORM)\n", sym, dir);
  return hit;
}

static int load_gpu(void) {
  void *h = load_device("ilk_decide_gpu", device);
  if (!h) return -1;
  decide_gpu = (__typeof__(decide_gpu))dlsym(h, "ilk_decide_gpu");
  decide_auto = (__typeof__(decide_auto))dlsym(h, "ilk_decide_auto");
  gpu_open = (void *(*)(mayaz_model *))dlsym(h, "mayaz_gpu_open");
  return decide_gpu && decide_auto && gpu_open ? 0 : -1;
}

static int load_npu(void) {
  void *h = load_device("ilk_decide_npu", npu_device);
  if (!h) return -1;
  decide_npu = (__typeof__(decide_npu))dlsym(h, "ilk_decide_npu");
  npu_open = (void *(*)(mayaz_model *))dlsym(h, "mayaz_npu_open");
  return decide_npu && npu_open ? 0 : -1;
}

typedef struct { char id[32]; int32_t L, K, qs, qe; int32_t *ids, *pos, *seg, *os, *oe; float *ref; } item;
typedef enum { CPU, GPU, AUTO, NPU } engine;
static const char *ENGINE[] = { "cpu", "gpu", "auto", "npu" };

static double now_us(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e6 + t.tv_nsec / 1e3; }
static int cmpd(const void *a, const void *b) { double x = *(const double *)a, y = *(const double *)b; return (x > y) - (x < y); }
static long readl(const char *path) { FILE *f = fopen(path, "r"); long v = -1; if (f) { if (fscanf(f, "%ld", &v) != 1) v = -1; fclose(f); } return v; }

static item *load_items(const char *path, int *n) {
  FILE *f = fopen(path, "rb");
  if (!f) { perror(path); exit(2); }
  int32_t cnt; if (fread(&cnt, 4, 1, f) != 1) exit(2);
  item *it = calloc(cnt, sizeof *it);
  for (int i = 0; i < cnt; i++) {
    item *t = &it[i];
    if (fread(t->id, 1, 32, f) != 32 || fread(&t->L, 4, 4, f) != 4) exit(2);
    t->ids = malloc(t->L * 4); t->pos = malloc(t->L * 4); t->seg = malloc(t->L * 4);
    t->os = malloc(t->K * 4); t->oe = malloc(t->K * 4); t->ref = malloc(t->K * 4);
    if (fread(t->ids, 4, t->L, f) != (size_t)t->L || fread(t->pos, 4, t->L, f) != (size_t)t->L ||
        fread(t->seg, 4, t->L, f) != (size_t)t->L || fread(t->os, 4, t->K, f) != (size_t)t->K ||
        fread(t->oe, 4, t->K, f) != (size_t)t->K || fread(t->ref, 4, t->K, f) != (size_t)t->K) exit(2);
  }
  fclose(f);
  *n = cnt;
  return it;
}

static double run(engine e, mayaz_model *m, void *ag, item *t, float *z) {
  double t0 = now_us();
  long r = e == GPU ? decide_gpu(m, ag, t->ids, t->pos, t->seg, t->os, t->oe, z, t->L, t->qs, t->qe, t->K)
         : e == AUTO ? decide_auto(m, ag, t->ids, t->pos, t->seg, t->os, t->oe, z, t->L, t->qs, t->qe, t->K)
         : e == NPU ? decide_npu(m, ag, t->ids, t->pos, t->seg, t->os, t->oe, z, t->L, t->qs, t->qe, t->K)
         : ilk_decide(m, t->ids, t->pos, t->seg, t->os, t->oe, z, t->L, t->qs, t->qe, t->K);
  double dt = now_us() - t0;
  if (r) { fprintf(stderr, "decide refused %s (code %ld)\n", t->id, r); exit(1); }
  return dt;
}

static double median(engine e, mayaz_model *m, void *ag, item *t, float *z, double *lo, double *p90) {
  double ts[50];
  for (int w = 0; w < 5; w++) run(e, m, ag, t, z);
  for (int r = 0; r < 50; r++) ts[r] = run(e, m, ag, t, z);
  qsort(ts, 50, sizeof(double), cmpd);
  if (lo) *lo = ts[0];
  if (p90) *p90 = ts[44];
  return ts[25];
}

static double dlogit(const item *t, const float *z) {
  double d = 0;
  for (int k = 0; k < t->K; k++) d = fmax(d, fabs(z[k] - t->ref[k]));
  return d;
}

#define HW "/sys/class/hwmon/hwmon0/"     /* Linux only: on macOS the sensors read -1 */
/* duo: CPU decisions on core 4 and GPU decisions from core 5 at the same time, each on its own handle */
typedef struct { mayaz_model *m; void *ag; item *t; int core; double secs; long calls; } lane;
static void *lane_run(void *arg) {
  lane *ln = arg;
#ifdef __linux__
  cpu_set_t cs; CPU_ZERO(&cs); CPU_SET(ln->core, &cs); pthread_setaffinity_np(pthread_self(), sizeof cs, &cs);
#endif
  float z[64]; double end = now_us() + ln->secs * 1e6;
  while (now_us() < end) { run(ln->ag ? GPU : CPU, ln->m, ln->ag, ln->t, z); ln->calls++; }
  return NULL;
}

static item *find(item *items, int n, const char *id) {
  for (int i = 0; i < n; i++) if (!strcmp(items[i].id, id)) return &items[i];
  fprintf(stderr, "no golden item %s\n", id);
  exit(2);
}

int main(int argc, char **argv) {
  const char *mode = argc > 1 ? argv[1] : "latency";
  if (!strcmp(mode, "route")) {                     /* for the runner: which tier serves this engine here */
    int npu = argc > 2 && !strcmp(argv[2], "npu");
    if (npu ? load_npu() : load_gpu()) return 1;
    printf("%s\n", npu ? npu_device : device);
    return 0;
  }
  const char *data = getenv("MAYAZ_DATA") ? getenv("MAYAZ_DATA") : "../golden";
  char items_path[PATH_MAX], weights[PATH_MAX];
  snprintf(items_path, sizeof items_path, "%s/items.bin", data);
  if (getenv("MAYAZ_WEIGHTS") && *getenv("MAYAZ_WEIGHTS")) snprintf(weights, sizeof weights, "%s", getenv("MAYAZ_WEIGHTS"));
  else snprintf(weights, sizeof weights, "%s/weights.f32", data);
  engine e = CPU;
  for (int i = 2; i < argc; i++) {
    if (!strcmp(argv[i], "gpu")) e = GPU;
    if (!strcmp(argv[i], "auto")) e = AUTO;
    if (!strcmp(argv[i], "npu")) e = NPU;
  }
  int gpu_mode = e == GPU || e == AUTO || !strcmp(mode, "engines") || !strcmp(mode, "duo");
  int n; item *items = load_items(items_path, &n);
  double t0 = now_us();
  mayaz_model *m = mayaz_open(weights);
  if (!m) { fprintf(stderr, "mayaz_open failed for %s (set MAYAZ_WEIGHTS to the packed weights.f32)\n", weights); return 2; }
  float z[64];
  if (!strcmp(mode, "selftest")) {                  /* the runner's probe: it runs this in a child process */
    void *ag = NULL;
    if (e == GPU && (load_gpu() || !(ag = gpu_open(m)))) { printf("FAIL: no usable GPU\n"); return 1; }
    if (e == NPU && (load_npu() || !(ag = npu_open(m)))) { printf("FAIL: no usable NPU\n"); return 1; }
    const double tol = e == NPU ? NPU_TOL : 1e-4;
    double d = (run(e, m, ag, &items[0], z), dlogit(&items[0], z));
    printf("%s %s on the %s: |dlogit| %.2e (tol %.0e)\n", d <= tol ? "ok" : "FAIL", items[0].id, ENGINE[e], d, tol);
    return d <= tol ? 0 : 1;
  }
  printf("# mayaz_open: %.1f ms (read 70.7 MB f32, pack panels, tables, arena) from %s\n", (now_us() - t0) / 1e3, weights);
  void *ag = NULL;
  if (gpu_mode) {
    if (load_gpu()) return 2;
    t0 = now_us(); ag = gpu_open(m);
    if (!ag) { fprintf(stderr, "mayaz_gpu_open failed (%s)\n", device); return 2; }
    printf("# GPU: the %s tier; mayaz_gpu_open %.1f ms (device, weights into GPU memory)\n", device, (now_us() - t0) / 1e3);
  }
  if (e == NPU) {
    if (load_npu()) return 2;
    t0 = now_us(); ag = npu_open(m);
    if (!ag) { fprintf(stderr, "mayaz_npu_open failed (%s)\n", npu_device); return 2; }
    printf("# NPU: the %s tier; mayaz_npu_open %.1f ms (fp16 weights, the compiled graph, every length loaded)\n",
           npu_device, (now_us() - t0) / 1e3);
  }
  if (!strcmp(mode, "latency")) {
    printf("# engine %s\n%-14s %5s %3s %10s %10s %10s %12s\n", ENGINE[e], "item", "L", "K", "median µs", "min µs", "p90 µs", "max|dlogit|");
    double worst = 0;
    for (int i = 0; i < n; i++) {
      item *t = &items[i];
      double lo, p90, med = median(e, m, ag, t, z, &lo, &p90), d = dlogit(t, z);
      worst = fmax(worst, d);
      printf("%-14s %5d %3d %10.1f %10.1f %10.1f %12.2e\n", t->id, t->L, t->K, med, lo, p90, d);
    }
    printf("# worst |dlogit| over all items: %.2e\n", worst);
  } else if (!strcmp(mode, "engines")) {
    printf("%-14s %5s %3s %10s %10s %8s  %s\n", "item", "L", "K", "cpu µs", "gpu µs", "faster", "decide_auto picks");
    for (int i = 0; i < n; i++) {
      item *t = &items[i];
      float zc[64], zg[64];
      double c = median(CPU, m, ag, t, zc, NULL, NULL), g = median(GPU, m, ag, t, zg, NULL, NULL);
      run(AUTO, m, ag, t, z);                        /* which engine did it use? its logits are that engine's, bit for bit */
      int picks_gpu = memcmp(z, zc, t->K * sizeof(float)) != 0;
      printf("%-14s %5d %3d %10.1f %10.1f %8s  %s%s\n", t->id, t->L, t->K, c, g, c <= g ? "cpu" : "gpu",
             picks_gpu ? "gpu" : "cpu", (picks_gpu ? g < c : c <= g) ? "" : "  (the slower one)");
    }
  } else if (!strcmp(mode, "duo")) {
    int secs = argc > 2 ? atoi(argv[2]) : 10;
    item *t = find(items, n, argc > 3 ? argv[3] : "synthetic/020");
    mayaz_model *m2 = mayaz_open(weights);
    void *ag2 = gpu_open(m2);
    lane a = { m, NULL, t, 4, secs, 0 }, b = { m2, ag2, t, 5, secs, 0 };
    pthread_t ta, tb;
    pthread_create(&ta, NULL, lane_run, &a); pthread_join(ta, NULL);
    double ca = a.calls / (double)secs; a.calls = 0;
    pthread_create(&tb, NULL, lane_run, &b); pthread_join(tb, NULL);
    double cb = b.calls / (double)secs; b.calls = 0;
    pthread_create(&ta, NULL, lane_run, &a); pthread_create(&tb, NULL, lane_run, &b);
    pthread_join(ta, NULL); pthread_join(tb, NULL);
#ifdef __linux__
    printf("# %s (%d tokens), %d s per run; the CPU lane on core 4, the GPU lane's host thread on core 5\n", t->id, t->L, secs);
#else
    printf("# %s (%d tokens), %d s per run; two threads, placed by the OS\n", t->id, t->L, secs);
#endif
    printf("cpu alone %7.1f decisions/s · gpu alone %7.1f · together: cpu %7.1f + gpu %7.1f = %7.1f decisions/s\n",
           ca, cb, a.calls / (double)secs, b.calls / (double)secs, (a.calls + b.calls) / (double)secs);
  } else if (!strcmp(mode, "sustain") || !strcmp(mode, "energy")) {
    int secs = argc > 2 ? atoi(argv[2]) : 60;
    item *t = find(items, n, argc > 3 && strcmp(argv[3], "gpu") && strcmp(argv[3], "cpu") ? argv[3] : "synthetic/012");
    if (!strcmp(mode, "energy")) {
      double idle = 0; int k = 0; double end = now_us() + secs * 1e6;
      while (now_us() < end) { struct timespec s = {0, 200000000}; nanosleep(&s, NULL); idle += readl(HW "power1_input"); k++; }
      idle /= k;
      double load = 0; long calls = 0; k = 0; end = now_us() + secs * 1e6; double next = now_us() + 2e5;
      double start = now_us();
      while (now_us() < end) { run(e, m, ag, t, z); calls++; if (now_us() >= next) { load += readl(HW "power1_input"); k++; next += 2e5; } }
      double el = (now_us() - start) / 1e6;
      load /= k;
      printf("# %s (%d tokens), engine %s: idle system power %.2f W, loaded %.2f W, %ld decisions in %.1f s\n",
             t->id, t->L, ENGINE[e], idle / 1e6, load / 1e6, calls, el);
      printf("# energy above idle: %.1f mJ per decision (%.1f decisions per joule above idle)\n",
             (load - idle) / 1e6 * el / calls * 1e3, calls / ((load - idle) / 1e6 * el));
      return 0;
    }
    printf("%4s %10s %10s %8s %9s %9s %9s\n", "s", "decisions", "median µs", "P MHz", "system W", "pipe W", "NAND °C");
    double *ts = malloc(sizeof(double) * 200000);
    for (int s = 0; s < secs; s++) {
      double end = now_us() + 1e6; int c = 0;
      while (now_us() < end && c < 200000) ts[c++] = run(e, m, ag, t, z);
      qsort(ts, c, sizeof(double), cmpd);
      printf("%4d %10d %10.1f %8ld %9.2f %9.2f %9.1f\n", s + 1, c, ts[c / 2],
             readl("/sys/devices/system/cpu/cpu4/cpufreq/scaling_cur_freq") / 1000,
             readl(HW "power1_input") / 1e6, readl(HW "power3_input") / 1e6, readl(HW "temp1_input") / 1e3);
      fflush(stdout);
    }
  } else {
    fprintf(stderr, "bench: unknown mode %s (selftest, latency, engines, duo, sustain, energy)\n", mode);
    return 2;
  }
  mayaz_close(m);
  return 0;
}
