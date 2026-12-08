/* A small persistent thread pool, naming no model: run fn(ctx, i, scratch) for every i in [0, n).
 *
 * Worker threads are started on first need, kept, and woken per call; a call asks for at most nthreads - 1 of them
 * and the caller works too. Which thread runs an item is not specified, so for results independent of the thread
 * count every item must write only its own slot.
 *
 * - A call that finds the pool busy (another thread's call, or a call from inside an item) runs on its caller alone.
 * - After fork() the child has no workers: the owner's pid is compared on every call and the pool starts afresh.
 * - Unloading the library, or exit, stops and joins the workers (a destructor).
 * - Workers block all signals, so signals reach the host program's own threads.
 * One pool per translation unit (here: per shared library). Needs libc and pthreads only.
 * Moved from m05core.ilk (2026-12-07), where it started and joined its threads on every call.
 */
#ifndef ILK_PAR_H
#define ILK_PAR_H

#include <pthread.h>
#include <signal.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

#define PAR_MAX 256 /* threads per call, the caller included */

typedef void (*par_item_fn)(void *ctx, long item, void *scratch);

typedef struct {
    par_item_fn fn;
    void *ctx;
    long n, grain;
    long next;
    size_t scratch_bytes;
    int failed;
} par_job;

static struct {
    pthread_mutex_t lock;
    pthread_cond_t wake, done;
    pthread_t tid[PAR_MAX - 1];
    long workers;     /* started */
    long seats;       /* workers the current job still accepts */
    long active;      /* workers inside the current job */
    par_job *job;
    int stop;
} par_pool;

static long par_owner; /* pid whose pool par_pool is; negated while it is being set up */
static int par_busy;

/* Take chunks of items until none are left. Scratch is allocated only by a thread that got an item. */
static void par_drain(par_job *p) {
    void *scratch = NULL;
    for (;;) {
        long i0 = __atomic_fetch_add(&p->next, p->grain, __ATOMIC_RELAXED);
        if (i0 >= p->n) break;
        if (p->scratch_bytes && !scratch && posix_memalign(&scratch, 64, p->scratch_bytes)) {
            __atomic_store_n(&p->failed, 1, __ATOMIC_RELAXED);
            return;
        }
        long i1 = i0 + p->grain < p->n ? i0 + p->grain : p->n;
        for (long i = i0; i < i1; i++) p->fn(p->ctx, i, scratch);
    }
    free(scratch);
}

static void *par_worker(void *arg) {
    (void)arg;
    pthread_mutex_lock(&par_pool.lock);
    for (;;) {
        while (!par_pool.stop && par_pool.seats <= 0) pthread_cond_wait(&par_pool.wake, &par_pool.lock);
        if (par_pool.stop) break;
        par_pool.seats--;
        par_pool.active++;
        par_job *job = par_pool.job;
        pthread_mutex_unlock(&par_pool.lock);
        par_drain(job);
        pthread_mutex_lock(&par_pool.lock);
        if (--par_pool.active == 0) pthread_cond_signal(&par_pool.done);
    }
    pthread_mutex_unlock(&par_pool.lock);
    return NULL;
}

/* 1 if par_pool belongs to this process (setting it up on the first call and after fork). */
static int par_ready(void) {
    long me = (long)getpid();
    long owner = __atomic_load_n(&par_owner, __ATOMIC_ACQUIRE);
    if (owner == me) return 1;
    if (owner == -me || !__atomic_compare_exchange_n(&par_owner, &owner, -me, 0, __ATOMIC_ACQ_REL, __ATOMIC_ACQUIRE))
        return 0; /* another thread is setting it up */
    memset(&par_pool, 0, sizeof par_pool);
    pthread_mutex_init(&par_pool.lock, NULL);
    pthread_cond_init(&par_pool.wake, NULL);
    pthread_cond_init(&par_pool.done, NULL);
    __atomic_store_n(&par_busy, 0, __ATOMIC_RELAXED);
    __atomic_store_n(&par_owner, me, __ATOMIC_RELEASE);
    return 1;
}

/* Start workers until there are `want`, or as many as the system allows. Only the holder of par_busy calls this. */
static void par_grow(long want) {
    if (par_pool.workers >= want) return;
    sigset_t all, old;
    sigfillset(&all);
    pthread_sigmask(SIG_SETMASK, &all, &old);
    while (par_pool.workers < want && pthread_create(&par_pool.tid[par_pool.workers], NULL, par_worker, NULL) == 0)
        par_pool.workers++;
    pthread_sigmask(SIG_SETMASK, &old, NULL);
}

/* Run fn(ctx, i) for i in [0,n), `grain` items at a time, on up to nthreads threads.
 * Returns 0, or 1 on allocation failure. */
static int par_run(long nthreads, long n, long grain, size_t scratch_bytes, par_item_fn fn, void *ctx) {
    par_job job = {fn, ctx, n, grain, 0, scratch_bytes, 0};
    if (nthreads > PAR_MAX) nthreads = PAR_MAX;
    if (nthreads > (n + grain - 1) / grain) nthreads = (n + grain - 1) / grain;
    if (nthreads <= 1 || !par_ready() || __atomic_exchange_n(&par_busy, 1, __ATOMIC_ACQUIRE)) {
        par_drain(&job);
    } else {
        par_grow(nthreads - 1);
        pthread_mutex_lock(&par_pool.lock);
        par_pool.job = &job;
        par_pool.seats = nthreads - 1 < par_pool.workers ? nthreads - 1 : par_pool.workers;
        for (long t = 0; t < par_pool.seats; t++) pthread_cond_signal(&par_pool.wake);
        pthread_mutex_unlock(&par_pool.lock);
        par_drain(&job);
        pthread_mutex_lock(&par_pool.lock);
        par_pool.seats = 0; /* a worker not yet awake stays out: nothing is left for it */
        while (par_pool.active > 0) pthread_cond_wait(&par_pool.done, &par_pool.lock);
        par_pool.job = NULL;
        pthread_mutex_unlock(&par_pool.lock);
        __atomic_store_n(&par_busy, 0, __ATOMIC_RELEASE);
    }
    return job.failed || (job.next < n);
}

__attribute__((destructor)) static void par_shutdown(void) {
    if (__atomic_load_n(&par_owner, __ATOMIC_ACQUIRE) != (long)getpid()) return; /* never used, or a forked child */
    if (__atomic_exchange_n(&par_busy, 1, __ATOMIC_ACQUIRE)) return;             /* a call is running: leave it */
    pthread_mutex_lock(&par_pool.lock);
    par_pool.stop = 1;
    pthread_cond_broadcast(&par_pool.wake);
    pthread_mutex_unlock(&par_pool.lock);
    for (long t = 0; t < par_pool.workers; t++) pthread_join(par_pool.tid[t], NULL);
    par_pool.workers = 0;
    par_pool.stop = 0;
    __atomic_store_n(&par_busy, 0, __ATOMIC_RELEASE);
}

/* the thread count a request means: <= 0 is one per online CPU */
static long par_threads(long requested) {
    if (requested > 0) return requested > PAR_MAX ? PAR_MAX : requested;
    long n = sysconf(_SC_NPROCESSORS_ONLN);
    return n > 0 ? (n > PAR_MAX ? PAR_MAX : n) : 1;
}

#endif
