/* bench: the MayaZ-17M primitive without Python in the way, over the pre-tokenized golden items.
   `ilk build` compiles it against each platform's libraries into bin/<platform>/bench; the runner (bin/mayaz) and
   the demos call it. Every engine (cpu, gpu, auto, npu, or whatever the folder routes) is reached through the
   folder's manifest beside this program, read by the routing resolver below and nowhere else: its library is
   loaded only when that engine is asked for, so the CPU build needs no GPU stack. Linux and macOS.

     bench selftest [ENGINE]           one golden decision against onnxruntime at the engine's tolerance: exit 0 if it
       [--handle-from ENGINE2]         matches; prints tier=<the tier that ran it>. --handle-from passes ENGINE2's
                                       handle instead of ENGINE's own (refused unless they are the same kind)
     bench route ENGINE                the engine's route: tier, library, driver, handle kind (exit 2: none here)
     bench latency [ENGINE]            every golden item: median / min / p90 µs over 50 warm calls, max |dlogit|
     bench engines                     every golden item on the cpu and gpu engines, and what the auto engine picks
     bench duo [SECONDS] [ID]          cpu and gpu decisions at the same time, on separate handles
     bench sustain SECONDS ID [ENGINE] one item in a tight loop: per-second decisions, median µs, P-core MHz, power
     bench energy SECONDS ID [ENGINE]  idle power for SECONDS, then loaded power for SECONDS: joules per decision (Linux)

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
#endif

typedef struct mayaz_model mayaz_model;   /* the model handle (impl/c99/_model.c): not a column */
mayaz_model *mayaz_open(const char *path);
void mayaz_close(mayaz_model *m);

/* every decision driver takes the base driver's arguments, and a handle after the model if its route names one */
typedef long drv_plain(void *m, const int32_t *ids, const int32_t *pos, const int32_t *seg, const int32_t *os,
                       const int32_t *oe, float *z, long L, long qs, long qe, long K);
typedef long drv_handle(void *m, void *h, const int32_t *ids, const int32_t *pos, const int32_t *seg, const int32_t *os,
                        const int32_t *oe, float *z, long L, long qs, long qe, long K);

typedef struct {                          /* one engine's route, as the manifest gives it, and what it reached */
  char name[32], tier[64], lib[256], driver[128], handle[32], open[128], close[128], selftest[32];
  double tol;
  drv_plain *plain;
  drv_handle *with;
  void *(*open_fn)(mayaz_model *);
} route;
typedef struct { const route *r; void *h; } handle;   /* a handle remembers the engine that opened it */

static char dir[PATH_MAX];                /* this program's folder, with a trailing slash */

static int exe_dir(void) {
#ifdef __APPLE__
  uint32_t size = sizeof dir;
  char raw[PATH_MAX];
  if (_NSGetExecutablePath(raw, &size) || !realpath(raw, dir)) return -1;
#else
  ssize_t len = readlink("/proc/self/exe", dir, sizeof dir - 1);
  if (len <= 0) return -1;
  dir[len] = 0;
#endif
  strrchr(dir, '/')[1] = 0;
  return 0;
}

/* ---- ROUTING RESOLVER: the only code here that reads platform.toml or names a library, driver or handle call.
   The manifest is TOML in the subset `ilk build` writes: [table] headers, then one-line `key = value`s. */
static int manifest_get(const char *table, const char *key, char *out, size_t n) {
  char path[PATH_MAX + 32], line[1024], cur[128] = "";
  snprintf(path, sizeof path, "%splatform.toml", dir);
  FILE *f = fopen(path, "r");
  if (!f) return -1;
  int found = 0;
  while (!found && fgets(line, sizeof line, f)) {
    char *s = line + strspn(line, " \t");
    s[strcspn(s, "\r\n")] = 0;
    if (*s == '#' || !*s) continue;
    if (*s == '[') { snprintf(cur, sizeof cur, "%.*s", (int)strcspn(s + 1, "]"), s + 1); continue; }
    char *eq = strchr(s, '=');
    if (!eq || strcmp(cur, table)) continue;
    size_t kl = strcspn(s, " \t=");
    if (kl != strlen(key) || strncmp(s, key, kl)) continue;
    char *v = eq + 1 + strspn(eq + 1, " \t");
    size_t vl = strlen(v);
    if (vl >= 2 && v[0] == '"') { v++; vl -= 2; }
    snprintf(out, n, "%.*s", (int)vl, v);
    found = 1;
  }
  fclose(f);
  return found ? 0 : -1;
}

static int defined_in(void *sym, const char *lib) {  /* is sym defined in lib itself, not a library it links? */
  Dl_info info;
  char a[PATH_MAX], b[PATH_MAX];
  return dladdr(sym, &info) && info.dli_fname && realpath(info.dli_fname, a) && realpath(lib, b) && !strcmp(a, b);
}

/* resolve an engine: refuse (message, exit 2) rather than reach anything the manifest does not name */
static void resolve(const char *engine, route *r) {
  char t[64], path[PATH_MAX + 256], probe[PATH_MAX + 32], v[64];
  memset(r, 0, sizeof *r);
  snprintf(r->name, sizeof r->name, "%s", engine);
  snprintf(probe, sizeof probe, "%splatform.toml", dir);
  if (access(probe, R_OK)) {
    fprintf(stderr, "bench: no platform.toml in %s: a folder from before the manifest. Run "
            "`ilk migrate PKG` (keeps its binaries), or publish it again with `ilk build PKG` (ilk: ilk/ilk.py at the "
            "repository root or `nix run .#ilk --`; PKG: the package, e.g. proto/mayaz.ilk)\n", dir);
    exit(2);
  }
  snprintf(t, sizeof t, "engine.%s", engine);
  if (manifest_get(t, "driver", r->driver, sizeof r->driver) || manifest_get(t, "lib", r->lib, sizeof r->lib)) {
    fprintf(stderr, "bench: no engine %s in %splatform.toml\n", engine, dir);
    exit(2);
  }
  manifest_get(t, "tier", r->tier, sizeof r->tier);
  manifest_get(t, "handle", r->handle, sizeof r->handle);
  manifest_get(t, "open", r->open, sizeof r->open);
  manifest_get(t, "close", r->close, sizeof r->close);
  manifest_get(t, "selftest", r->selftest, sizeof r->selftest);
  r->tol = manifest_get(t, "tol", v, sizeof v) ? 1e-4 : strtod(v, NULL);
  snprintf(path, sizeof path, "%s%s", dir, r->lib);
  void *h = dlopen(path, RTLD_NOW);
  if (!h) { fprintf(stderr, "bench: engine %s: cannot load %s: %s\n", engine, path, dlerror()); exit(2); }
  void *fn = dlsym(h, r->driver);
  if (!fn || !defined_in(fn, path)) {
    fprintf(stderr, "bench: engine %s: %s is not defined in %s\n", engine, r->driver, path);
    exit(2);
  }
  if (r->handle[0]) {
    r->with = (drv_handle *)fn;
    r->open_fn = (void *(*)(mayaz_model *))dlsym(h, r->open);
    if (!r->open_fn || !defined_in((void *)r->open_fn, path)) {
      fprintf(stderr, "bench: engine %s: its handle call %s is not defined in %s\n", engine, r->open, path);
      exit(2);
    }
  } else {
    r->plain = (drv_plain *)fn;
  }
}
/* ---- END ROUTING RESOLVER */

static handle open_handle(const route *r, mayaz_model *m) {   /* NULL h: the engine takes none, or it failed */
  handle hd = { r, r->open_fn ? r->open_fn(m) : NULL };
  return hd;
}

typedef struct { char id[32]; int32_t L, K, qs, qe; int32_t *ids, *pos, *seg, *os, *oe; float *ref; } item;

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

static double run(const route *e, mayaz_model *m, handle hd, item *t, float *z) {
  if (e->handle[0] && (!hd.r || strcmp(hd.r->handle, e->handle))) {
    fprintf(stderr, "bench: engine %s takes a %s handle; this one is engine %s's (%s)\n", e->name, e->handle,
            hd.r ? hd.r->name : "none", hd.r && hd.r->handle[0] ? hd.r->handle : "no handle");
    exit(2);
  }
  if (!e->handle[0] && hd.h) {
    fprintf(stderr, "bench: engine %s takes no handle; this one is engine %s's\n", e->name, hd.r->name);
    exit(2);
  }
  double t0 = now_us();
  long r = e->handle[0] ? e->with(m, hd.h, t->ids, t->pos, t->seg, t->os, t->oe, z, t->L, t->qs, t->qe, t->K)
                        : e->plain(m, t->ids, t->pos, t->seg, t->os, t->oe, z, t->L, t->qs, t->qe, t->K);
  double dt = now_us() - t0;
  if (r) { fprintf(stderr, "decide refused %s (code %ld)\n", t->id, r); exit(1); }
  return dt;
}

static double median(const route *e, mayaz_model *m, handle hd, item *t, float *z, double *lo, double *p90) {
  double ts[50];
  for (int w = 0; w < 5; w++) run(e, m, hd, t, z);
  for (int r = 0; r < 50; r++) ts[r] = run(e, m, hd, t, z);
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
/* duo: cpu decisions on core 4 and gpu decisions from core 5 at the same time, each on its own handle */
typedef struct { const route *e; mayaz_model *m; handle hd; item *t; int core; double secs; long calls; } lane;
static void *lane_run(void *arg) {
  lane *ln = arg;
#ifdef __linux__
  cpu_set_t cs; CPU_ZERO(&cs); CPU_SET(ln->core, &cs); pthread_setaffinity_np(pthread_self(), sizeof cs, &cs);
#endif
  float z[64]; double end = now_us() + ln->secs * 1e6;
  while (now_us() < end) { run(ln->e, ln->m, ln->hd, ln->t, z); ln->calls++; }
  return NULL;
}

static item *find(item *items, int n, const char *id) {
  for (int i = 0; i < n; i++) if (!strcmp(items[i].id, id)) return &items[i];
  fprintf(stderr, "no golden item %s\n", id);
  exit(2);
}

static handle must_open(const route *r, mayaz_model *m, int quiet) {   /* the engine's own handle, timed */
  double t0 = now_us();
  handle hd = open_handle(r, m);
  if (r->handle[0] && !hd.h) {
    if (quiet) { printf("FAIL: engine %s: %s returned NULL (tier=%s)\n", r->name, r->open, r->tier); exit(1); }
    fprintf(stderr, "bench: engine %s: %s failed (%s tier)\n", r->name, r->open, r->tier);
    exit(2);
  }
  if (!quiet && r->handle[0])
    printf("# engine %s: the %s tier (%s); %s %.1f ms\n", r->name, r->tier, r->lib, r->open, (now_us() - t0) / 1e3);
  return hd;
}

int main(int argc, char **argv) {
  const char *mode = argc > 1 ? argv[1] : "latency";
  if (exe_dir()) { fprintf(stderr, "bench: cannot find its own folder\n"); return 2; }
  route e, g, a;                                    /* the engine asked for; gpu and auto for engines and duo */
  if (!strcmp(mode, "route")) {                     /* for the runner and the routing test */
    if (argc < 3) { fprintf(stderr, "bench route ENGINE\n"); return 2; }
    resolve(argv[2], &e);
    printf("%s %s %s %s\n", e.tier, e.lib, e.driver, e.handle[0] ? e.handle : "-");
    return 0;
  }
  const char *data = getenv("MAYAZ_DATA") ? getenv("MAYAZ_DATA") : "../golden";
  char items_path[PATH_MAX], weights[PATH_MAX];
  snprintf(items_path, sizeof items_path, "%s/items.bin", data);
  if (getenv("MAYAZ_WEIGHTS") && *getenv("MAYAZ_WEIGHTS")) snprintf(weights, sizeof weights, "%s", getenv("MAYAZ_WEIGHTS"));
  else snprintf(weights, sizeof weights, "%s/weights.f32", data);
  int sel = !strcmp(mode, "selftest"), sus = !strcmp(mode, "sustain") || !strcmp(mode, "energy");
  const char *want = "cpu", *from = NULL;
  if ((sel || !strcmp(mode, "latency")) && argc > 2 && strncmp(argv[2], "--", 2)) want = argv[2];
  if (sus && argc > 4) want = argv[4];
  for (int i = 2; i + 1 < argc; i++) if (!strcmp(argv[i], "--handle-from")) from = argv[i + 1];
  int pair = !strcmp(mode, "engines") || !strcmp(mode, "duo");
  resolve(want, &e);                                /* refuses an engine the manifest does not route, before any work */
  if (pair) { resolve("gpu", &g); resolve("auto", &a); }
  int n; item *items = load_items(items_path, &n);
  double t0 = now_us();
  mayaz_model *m = mayaz_open(weights);
  if (!m) { fprintf(stderr, "mayaz_open failed for %s (set MAYAZ_WEIGHTS to the packed weights.f32)\n", weights); return 2; }
  float z[64];
  if (sel) {                                        /* the runner's probe: it runs this in a child process */
    route o;
    if (from) resolve(from, &o);
    handle hd = must_open(from ? &o : &e, m, 1);
    double d = (run(&e, m, hd, &items[0], z), dlogit(&items[0], z));
    printf("%s %s on engine %s tier=%s (%s): |dlogit| %.2e (tol %.0e)\n", d <= e.tol ? "ok" : "FAIL", items[0].id,
           e.name, e.tier, e.lib, d, e.tol);
    return d <= e.tol ? 0 : 1;
  }
  printf("# mayaz_open: %.1f ms (read 70.7 MB f32, pack panels, tables, arena) from %s\n", (now_us() - t0) / 1e3, weights);
  handle hd = must_open(pair ? &g : &e, m, 0);
  if (!pair && !e.handle[0]) printf("# engine %s: the %s tier (%s)\n", e.name, e.tier, e.lib);
  if (!strcmp(mode, "latency")) {
    printf("%-14s %5s %3s %10s %10s %10s %12s\n", "item", "L", "K", "median µs", "min µs", "p90 µs", "max|dlogit|");
    double worst = 0;
    for (int i = 0; i < n; i++) {
      item *t = &items[i];
      double lo, p90, med = median(&e, m, hd, t, z, &lo, &p90), d = dlogit(t, z);
      worst = fmax(worst, d);
      printf("%-14s %5d %3d %10.1f %10.1f %10.1f %12.2e\n", t->id, t->L, t->K, med, lo, p90, d);
    }
    printf("# worst |dlogit| over all items: %.2e\n", worst);
  } else if (!strcmp(mode, "engines")) {
    printf("# engines cpu (%s), gpu and auto (%s)\n", e.tier, g.tier);
    printf("%-14s %5s %3s %10s %10s %8s  %s\n", "item", "L", "K", "cpu µs", "gpu µs", "faster", "auto picks");
    for (int i = 0; i < n; i++) {
      item *t = &items[i];
      float zc[64], zg[64];
      handle none = { &e, NULL };
      double c = median(&e, m, none, t, zc, NULL, NULL), gu = median(&g, m, hd, t, zg, NULL, NULL);
      run(&a, m, hd, t, z);                          /* which engine did it use? its logits are that engine's, bit for bit */
      int picks_gpu = memcmp(z, zc, t->K * sizeof(float)) != 0;
      printf("%-14s %5d %3d %10.1f %10.1f %8s  %s%s\n", t->id, t->L, t->K, c, gu, c <= gu ? "cpu" : "gpu",
             picks_gpu ? "gpu" : "cpu", (picks_gpu ? gu < c : c <= gu) ? "" : "  (the slower one)");
    }
  } else if (!strcmp(mode, "duo")) {
    int secs = argc > 2 ? atoi(argv[2]) : 10;
    item *t = find(items, n, argc > 3 ? argv[3] : "synthetic/020");
    mayaz_model *m2 = mayaz_open(weights);
    handle none = { &e, NULL };
    lane la = { &e, m, none, t, 4, secs, 0 }, lb = { &g, m2, must_open(&g, m2, 0), t, 5, secs, 0 };
    pthread_t ta, tb;
    pthread_create(&ta, NULL, lane_run, &la); pthread_join(ta, NULL);
    double ca = la.calls / (double)secs; la.calls = 0;
    pthread_create(&tb, NULL, lane_run, &lb); pthread_join(tb, NULL);
    double cb = lb.calls / (double)secs; lb.calls = 0;
    pthread_create(&ta, NULL, lane_run, &la); pthread_create(&tb, NULL, lane_run, &lb);
    pthread_join(ta, NULL); pthread_join(tb, NULL);
#ifdef __linux__
    printf("# %s (%d tokens), %d s per run; the CPU lane on core 4, the GPU lane's host thread on core 5\n", t->id, t->L, secs);
#else
    printf("# %s (%d tokens), %d s per run; two threads, placed by the OS\n", t->id, t->L, secs);
#endif
    printf("cpu alone %7.1f decisions/s · gpu alone %7.1f · together: cpu %7.1f + gpu %7.1f = %7.1f decisions/s\n",
           ca, cb, la.calls / (double)secs, lb.calls / (double)secs, (la.calls + lb.calls) / (double)secs);
  } else if (!strcmp(mode, "sustain") || !strcmp(mode, "energy")) {
    int secs = argc > 2 ? atoi(argv[2]) : 60;
    item *t = find(items, n, argc > 3 ? argv[3] : "synthetic/012");
    if (!strcmp(mode, "energy")) {
      double idle = 0; int k = 0; double end = now_us() + secs * 1e6;
      while (now_us() < end) { struct timespec s = {0, 200000000}; nanosleep(&s, NULL); idle += readl(HW "power1_input"); k++; }
      idle /= k;
      double load = 0; long calls = 0; k = 0; end = now_us() + secs * 1e6; double next = now_us() + 2e5;
      double start = now_us();
      while (now_us() < end) { run(&e, m, hd, t, z); calls++; if (now_us() >= next) { load += readl(HW "power1_input"); k++; next += 2e5; } }
      double el = (now_us() - start) / 1e6;
      load /= k;
      printf("# %s (%d tokens), engine %s: idle system power %.2f W, loaded %.2f W, %ld decisions in %.1f s\n",
             t->id, t->L, e.name, idle / 1e6, load / 1e6, calls, el);
      printf("# energy above idle: %.1f mJ per decision (%.1f decisions per joule above idle)\n",
             (load - idle) / 1e6 * el / calls * 1e3, calls / ((load - idle) / 1e6 * el));
      return 0;
    }
    printf("%4s %10s %10s %8s %9s %9s %9s\n", "s", "decisions", "median µs", "P MHz", "system W", "pipe W", "NAND °C");
    double *ts = malloc(sizeof(double) * 200000);
    for (int s = 0; s < secs; s++) {
      double end = now_us() + 1e6; int c = 0;
      while (now_us() < end && c < 200000) ts[c++] = run(&e, m, hd, t, z);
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
