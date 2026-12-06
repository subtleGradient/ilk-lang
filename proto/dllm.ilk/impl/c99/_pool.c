/* The handle's worker threads (UNRATIFIED, 2026-12-06: dllm.ilk's \cap for denoise and generate allows them; see
   spec.ilk). dllm_open starts n - 1 workers (DLLM_THREADS, default min(4, online CPUs); 1 = none); the calling
   thread is worker 0. dllm_par(m, n, fn, ctx) runs fn(ctx, i, tid) for i = 0 .. n - 1 on every worker and returns
   when all n are done. Which thread runs which i varies, so a task's result must not depend on tid (tid only picks
   per-thread scratch): every partition in denoise is fixed by the sizes, so the bits never depend on the count.
   - Tasks are claimed from one 64-bit counter packing (dispatch number, n, next i): a worker that wakes late can
     only claim tasks of the dispatch in progress, and the caller waits for completed tasks, not for workers.
   - While a call is active (dllm_pool_active(m, 1), at denoise's entry) idle workers spin; otherwise they sleep on
     a condition variable, so an idle handle costs no CPU. Waking them is one futex call per denoise. */
#include "_prelude.h"
#include <pthread.h>
#include <unistd.h>

static inline void relax(void)
{
#if defined(__aarch64__)
  __asm__ volatile("yield");
#elif defined(__x86_64__)
  __asm__ volatile("pause");
#endif
}

#define GEN(v) ((v) >> 40)
#define CNT(v) (((v) >> 20) & 0xFFFFF)
#define IDX(v) ((v) & 0xFFFFF)

/* claim and run tasks of the dispatch in progress until none is left */
static void work(dllm_pool *p, int tid)
{
  for (;;) {
    uint64_t v = atomic_load_explicit(&p->next, memory_order_acquire);
    if (IDX(v) >= CNT(v)) return;
    if (!atomic_compare_exchange_weak_explicit(&p->next, &v, v + 1, memory_order_acq_rel, memory_order_relaxed))
      continue;
    p->fn(p->ctx, (long)IDX(v), tid);
    atomic_fetch_add_explicit(&p->done, 1, memory_order_release);
  }
}

static void *worker(void *a)
{
  dllm_pool *p = ((dllm_worker *)a)->pool;
  const int tid = ((dllm_worker *)a)->tid;
  for (;;) {
    if (atomic_load_explicit(&p->quit, memory_order_acquire)) return NULL;
    uint64_t v = atomic_load_explicit(&p->next, memory_order_acquire);
    if (IDX(v) < CNT(v)) { work(p, tid); continue; }
    if (atomic_load_explicit(&p->active, memory_order_acquire)) { relax(); continue; }
    pthread_mutex_lock(&p->mu);
    while (!atomic_load(&p->quit) && !atomic_load(&p->active)) pthread_cond_wait(&p->cv, &p->mu);
    pthread_mutex_unlock(&p->mu);
  }
}

int dllm_pool_start(dllm_model *m)
{
  dllm_pool *p = &m->pool;
  long n = 4, cpus = sysconf(_SC_NPROCESSORS_ONLN);
  const char *e = getenv("DLLM_THREADS");
  if (e && *e) n = strtol(e, NULL, 10);
  else if (cpus > 0 && cpus < n) n = cpus;
  if (n < 1) n = 1;
  if (n > DLLM_MAXT) n = DLLM_MAXT;
  p->n = (int)n;
  atomic_store(&p->next, 0);
  atomic_store(&p->done, 0);
  atomic_store(&p->active, 0);
  atomic_store(&p->quit, 0);
  p->gen = 0;
  pthread_mutex_init(&p->mu, NULL);
  pthread_cond_init(&p->cv, NULL);
  p->started = 0;
  for (int t = 1; t < p->n; t++) {
    p->w[t].pool = p;
    p->w[t].tid = t;
    if (pthread_create(&p->th[t], NULL, worker, &p->w[t])) { p->n = t; break; }
    p->started = t;
  }
  return 0;
}

void dllm_pool_stop(dllm_model *m)
{
  dllm_pool *p = &m->pool;
  if (!p->n) return;
  pthread_mutex_lock(&p->mu);
  atomic_store(&p->quit, 1);
  pthread_cond_broadcast(&p->cv);
  pthread_mutex_unlock(&p->mu);
  for (int t = 1; t <= p->started; t++) pthread_join(p->th[t], NULL);
  pthread_cond_destroy(&p->cv);
  pthread_mutex_destroy(&p->mu);
  p->n = 0;
}

void dllm_pool_active(dllm_model *m, int on)
{
  dllm_pool *p = &m->pool;
  if (p->n <= 1) return;
  pthread_mutex_lock(&p->mu);
  atomic_store_explicit(&p->active, on, memory_order_release);
  if (on) pthread_cond_broadcast(&p->cv);
  pthread_mutex_unlock(&p->mu);
}

void dllm_par(dllm_model *m, long n, dllm_task_fn fn, void *ctx)
{
  dllm_pool *p = &m->pool;
  if (p->n <= 1 || n <= 1) {
    for (long i = 0; i < n; i++) fn(ctx, i, 0);
    return;
  }
  if (!atomic_load_explicit(&p->active, memory_order_relaxed)) dllm_pool_active(m, 1);
  p->fn = fn;
  p->ctx = ctx;
  atomic_store_explicit(&p->done, 0, memory_order_relaxed);
  p->gen = (p->gen + 1) & 0xFFFFFF;
  atomic_store_explicit(&p->next, ((uint64_t)p->gen << 40) | ((uint64_t)n << 20), memory_order_release);
  work(p, 0);
  while (atomic_load_explicit(&p->done, memory_order_acquire) < n) relax();
}
