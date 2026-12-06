/* bench: the MayaZ-17M interlinear primitive without Python in the way (period tools only: C, gcc, sysfs).

     ./bench latency [cpu|agx]       every golden item: median / min / p90 µs over 50 warm calls, max |dlogit| vs onnxruntime
     ./bench sustain SECONDS ID      one item in a tight loop: per-second decisions, median µs, P-core MHz, power, temps
     ./bench energy SECONDS ID       idle power for SECONDS, then loaded power for SECONDS: joules per decision

   Build: gcc -O2 -o bench bench.c -L../build -lmayaz_agx -lmayaz -Wl,-rpath,'$ORIGIN/../build' -lm -lpthread
   Input: ../golden/items.bin (written by export_items.py) and ../golden/weights.f32. Pin with taskset -c 4. */
#define _GNU_SOURCE
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <pthread.h>
#include <sched.h>

typedef struct mayaz_model mayaz_model;
mayaz_model *mayaz_open(const char *path);
void mayaz_close(mayaz_model *m);
long ilk_decide(void *m, const int32_t *ids, const int32_t *pos, const int32_t *seg, const int32_t *os,
                const int32_t *oe, float *z, long L, long qs, long qe, long K);
long ilk_decide_agx(void *m, void *ag, const int32_t *ids, const int32_t *pos, const int32_t *seg, const int32_t *os,
                    const int32_t *oe, float *z, long L, long qs, long qe, long K);
void *mayaz_agx_open(mayaz_model *m);
extern double agx_last_gpu_us;
static void *gpu = NULL;                  /* set: the GPU driver (agx tier); NULL: the CPU driver */

typedef struct { char id[32]; int32_t L, K, qs, qe; int32_t *ids, *pos, *seg, *os, *oe; float *ref; } item;

static double now_us(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e6 + t.tv_nsec / 1e3; }
static int cmpd(const void *a, const void *b) { double x = *(const double *)a, y = *(const double *)b; return (x > y) - (x < y); }
static long readl(const char *path) { FILE *f = fopen(path, "r"); long v = -1; if (f) { if (fscanf(f, "%ld", &v) != 1) v = -1; fclose(f); } return v; }

static item *load_items(const char *path, int *n) {
  FILE *f = fopen(path, "rb");
  if (!f) { perror(path); exit(1); }
  int32_t cnt; if (fread(&cnt, 4, 1, f) != 1) exit(1);
  item *it = calloc(cnt, sizeof *it);
  for (int i = 0; i < cnt; i++) {
    item *t = &it[i];
    if (fread(t->id, 1, 32, f) != 32 || fread(&t->L, 4, 4, f) != 4) exit(1);
    t->ids = malloc(t->L * 4); t->pos = malloc(t->L * 4); t->seg = malloc(t->L * 4);
    t->os = malloc(t->K * 4); t->oe = malloc(t->K * 4); t->ref = malloc(t->K * 4);
    if (fread(t->ids, 4, t->L, f) != (size_t)t->L || fread(t->pos, 4, t->L, f) != (size_t)t->L ||
        fread(t->seg, 4, t->L, f) != (size_t)t->L || fread(t->os, 4, t->K, f) != (size_t)t->K ||
        fread(t->oe, 4, t->K, f) != (size_t)t->K || fread(t->ref, 4, t->K, f) != (size_t)t->K) exit(1);
  }
  fclose(f);
  *n = cnt;
  return it;
}

static double run(mayaz_model *m, item *t, float *z) {
  double t0 = now_us();
  long r = gpu ? ilk_decide_agx(m, gpu, t->ids, t->pos, t->seg, t->os, t->oe, z, t->L, t->qs, t->qe, t->K)
              : ilk_decide(m, t->ids, t->pos, t->seg, t->os, t->oe, z, t->L, t->qs, t->qe, t->K);
  double dt = now_us() - t0;
  if (r) { fprintf(stderr, "decide refused %s (code %ld)\n", t->id, r); exit(1); }
  return dt;
}

#define HW "/sys/class/hwmon/hwmon0/"
/* duo: CPU decisions on core 4 and GPU decisions from core 5 at the same time, each on its own handle */
typedef struct { mayaz_model *m; void *ag; item *t; int core; double secs; long calls; } lane;
static void *lane_run(void *arg) {
  lane *ln = arg;
  cpu_set_t cs; CPU_ZERO(&cs); CPU_SET(ln->core, &cs); pthread_setaffinity_np(pthread_self(), sizeof cs, &cs);
  float z[64]; double end = now_us() + ln->secs * 1e6;
  while (now_us() < end) {
    long r = ln->ag ? ilk_decide_agx(ln->m, ln->ag, ln->t->ids, ln->t->pos, ln->t->seg, ln->t->os, ln->t->oe, z, ln->t->L, ln->t->qs, ln->t->qe, ln->t->K)
                    : ilk_decide(ln->m, ln->t->ids, ln->t->pos, ln->t->seg, ln->t->os, ln->t->oe, z, ln->t->L, ln->t->qs, ln->t->qe, ln->t->K);
    if (r) exit(1);
    ln->calls++;
  }
  return NULL;
}
int main(int argc, char **argv) {
  const char *mode = argc > 1 ? argv[1] : "latency";
  int n; item *items = load_items("../golden/items.bin", &n);
  double t0 = now_us();
  mayaz_model *m = mayaz_open("../golden/weights.f32");
  if (!m) { fprintf(stderr, "mayaz_open failed\n"); return 1; }
  printf("# mayaz_open: %.1f ms (read 70.7 MB f32, pack panels, tables, arena)\n", (now_us() - t0) / 1e3);
  const char *engine = argc > 1 && !strcmp(argv[argc - 1], "agx") ? "agx" : "cpu";
  if (!strcmp(engine, "agx")) {
    t0 = now_us(); gpu = mayaz_agx_open(m);
    if (!gpu) { fprintf(stderr, "mayaz_agx_open failed\n"); return 1; }
    printf("# engine agx: Apple G13 via the Asahi Vulkan driver; mayaz_agx_open %.1f ms (device, weights into unified memory)\n", (now_us() - t0) / 1e3);
  } else printf("# engine cpu: one P-core, NEON + AMX\n");
  float z[64];
  if (!strcmp(mode, "duo")) {
    int secs = argc > 2 ? atoi(argv[2]) : 10;
    const char *want = argc > 3 ? argv[3] : "synthetic/020";
    item *t = NULL; for (int i = 0; i < n; i++) if (!strcmp(items[i].id, want)) t = &items[i];
    mayaz_model *m2 = mayaz_open("../golden/weights.f32");
    void *ag = mayaz_agx_open(m2);
    lane a = { m, NULL, t, 4, secs, 0 }, b = { m2, ag, t, 5, secs, 0 };
    pthread_t ta, tb;
    pthread_create(&ta, NULL, lane_run, &a); pthread_join(ta, NULL);
    double ca = a.calls / (double)secs; a.calls = 0;
    pthread_create(&tb, NULL, lane_run, &b); pthread_join(tb, NULL);
    double cb = b.calls / (double)secs; b.calls = 0;
    pthread_create(&ta, NULL, lane_run, &a); pthread_create(&tb, NULL, lane_run, &b);
    pthread_join(ta, NULL); pthread_join(tb, NULL);
    printf("# %s (%d tokens), %d s per run\n", t->id, t->L, secs);
    printf("cpu alone %7.1f decisions/s · gpu alone %7.1f · together: cpu %7.1f + gpu %7.1f = %7.1f decisions/s\n",
           ca, cb, a.calls / (double)secs, b.calls / (double)secs, (a.calls + b.calls) / (double)secs);
    return 0;
  }
  if (!strcmp(mode, "latency")) {
    printf("%-14s %5s %3s %10s %10s %10s %12s%s\n", "item", "L", "K", "median µs", "min µs", "p90 µs", "max|dlogit|", gpu ? "   gpu µs" : "");
    double worst = 0;
    for (int i = 0; i < n; i++) {
      item *t = &items[i];
      double ts[50];
      for (int w = 0; w < 5; w++) run(m, t, z);
      for (int r = 0; r < 50; r++) ts[r] = run(m, t, z);
      qsort(ts, 50, sizeof(double), cmpd);
      double d = 0; for (int k = 0; k < t->K; k++) d = fmax(d, fabs(z[k] - t->ref[k]));
      worst = fmax(worst, d);
      printf("%-14s %5d %3d %10.1f %10.1f %10.1f %12.2e", t->id, t->L, t->K, ts[25], ts[0], ts[45], d);
      if (gpu) printf("   %7.1f", agx_last_gpu_us);
      printf("\n");
    }
    printf("# worst |dlogit| over all items: %.2e\n", worst);
  } else if (!strcmp(mode, "sustain") || !strcmp(mode, "energy")) {
    int secs = argc > 2 ? atoi(argv[2]) : 60;
    const char *want = argc > 3 && strcmp(argv[3], "agx") && strcmp(argv[3], "cpu") ? argv[3] : "synthetic/012";
    item *t = NULL; for (int i = 0; i < n; i++) if (!strcmp(items[i].id, want)) t = &items[i];
    if (!t) { fprintf(stderr, "no item %s\n", want); return 1; }
    if (!strcmp(mode, "energy")) {
      double idle = 0; int k = 0; double end = now_us() + secs * 1e6;
      while (now_us() < end) { struct timespec s = {0, 200000000}; nanosleep(&s, NULL); idle += readl(HW "power1_input"); k++; }
      idle /= k;
      double load = 0; long calls = 0; k = 0; end = now_us() + secs * 1e6; double next = now_us() + 2e5;
      double start = now_us();
      while (now_us() < end) { run(m, t, z); calls++; if (now_us() >= next) { load += readl(HW "power1_input"); k++; next += 2e5; } }
      double el = (now_us() - start) / 1e6;
      load /= k;
      printf("# %s (%d tokens): idle system power %.2f W, loaded %.2f W, %ld decisions in %.1f s\n",
             t->id, t->L, idle / 1e6, load / 1e6, calls, el);
      printf("# energy above idle: %.1f mJ per decision (%.1f decisions per joule above idle)\n",
             (load - idle) / 1e6 * el / calls * 1e3, calls / ((load - idle) / 1e6 * el));
      return 0;
    }
    printf("%4s %10s %10s %8s %9s %9s %9s\n", "s", "decisions", "median µs", "P MHz", "system W", "pipe W", "NAND °C");
    double *ts = malloc(sizeof(double) * 200000);
    for (int s = 0; s < secs; s++) {
      double end = now_us() + 1e6; int c = 0;
      while (now_us() < end && c < 200000) ts[c++] = run(m, t, z);
      qsort(ts, c, sizeof(double), cmpd);
      printf("%4d %10d %10.1f %8ld %9.2f %9.2f %9.1f\n", s + 1, c, ts[c / 2],
             readl("/sys/devices/system/cpu/cpu4/cpufreq/scaling_cur_freq") / 1000,
             readl(HW "power1_input") / 1e6, readl(HW "power3_input") / 1e6, readl(HW "temp1_input") / 1e3);
      fflush(stdout);
    }
  }
  mayaz_close(m);
  return 0;
}
