/* The thread pool of common.ilk (_par.h) outside what a column can express: fork, concurrent and nested callers,
 * and unloading the library that holds it. From the repository root:
 *
 *   cc -O2 -Iproto/common.ilk/impl/c99 -o pooltest nuclear/theory/results/ilk-shared-pool-work/pooltest.c -pthread -ldl
 *   cc -O2 -shared -fPIC -Iproto/common.ilk/impl/c99 -o parfor.so proto/common.ilk/impl/c99/parfor.c -pthread
 *   ./pooltest ./parfor.so
 */
#include <dirent.h>
#include <dlfcn.h>
#include <stdio.h>
#include <sys/wait.h>

#include "_par.h"

static int fails;
#define CHECK(x, what) do { if (!(x)) { printf("FAIL %s\n", what); fails++; } } while (0)

static void add(void *ctx, long i, void *scratch) {
    (void)scratch;
    ((long *)ctx)[i] += i + 1;
}

static int sweep(long nthreads, int calls) {
    long w[97];
    for (int c = 0; c < calls; c++) {
        for (int i = 0; i < 97; i++) w[i] = 0;
        if (par_run(nthreads, 97, 1, 128, add, w)) return 0;
        for (int i = 0; i < 97; i++)
            if (w[i] != i + 1) return 0;
    }
    return 1;
}

static void *concurrent(void *arg) { return sweep((long)arg, 3000) ? NULL : (void *)1; }

static void nested(void *ctx, long i, void *scratch) {
    (void)scratch;
    ((long *)ctx)[i] = sweep(4, 5);
}

/* threads of this process, or -1 where /proc does not say */
static int nthreads_now(void) {
    DIR *d = opendir("/proc/self/task");
    if (!d) return -1;
    int n = 0;
    for (struct dirent *e; (e = readdir(d));) n += e->d_name[0] != '.';
    closedir(d);
    return n;
}

int main(int argc, char **argv) {
    CHECK(sweep(8, 20000), "repeated calls");
    CHECK(par_pool.workers == 7, "seven workers kept");
    CHECK(sweep(3, 100) && par_pool.workers == 7, "fewer threads than the pool holds");

    for (int k = 0; k < 20; k++) { /* fork with live workers; the child starts its own */
        pid_t pid = fork();
        if (pid == 0) {
            alarm(20);
            _exit(sweep(5, 200) && par_pool.workers == 4 ? 0 : 1); /* _exit: no destructor */
        }
        int st = 0;
        waitpid(pid, &st, 0);
        CHECK(WIFEXITED(st) && WEXITSTATUS(st) == 0, "fork child calls the pool");
    }
    pid_t pid = fork(); /* a child that never calls it and exits normally */
    if (pid == 0) {
        alarm(20);
        exit(0);
    }
    int st = 0;
    waitpid(pid, &st, 0);
    CHECK(WIFEXITED(st) && WEXITSTATUS(st) == 0, "fork child exits through the destructor");
    CHECK(sweep(8, 100), "parent after forks");

    pthread_t t[6];
    for (long i = 0; i < 6; i++) pthread_create(&t[i], NULL, concurrent, (void *)(i + 2));
    for (int i = 0; i < 6; i++) {
        void *r = NULL;
        pthread_join(t[i], &r);
        CHECK(!r, "concurrent callers");
    }

    long ok[16] = {0};
    CHECK(!par_run(4, 16, 1, 0, nested, ok), "nested outer call");
    for (int i = 0; i < 16; i++) CHECK(ok[i] == 1, "nested inner call");

    if (argc > 1) {
        /* this program's own threads: main and its pool's workers. Linux lists a joined thread in /proc for a moment
         * after pthread_join returns, so each count gets a second to settle */
        int want = nthreads_now() < 0 ? -1 : 1 + (int)par_pool.workers;
        int before = nthreads_now();
        for (int k = 0; k < 1000 && before != want; k++) usleep(1000), before = nthreads_now();
        CHECK(before == want, "main and the workers only");
        for (int k = 0; k < 200; k++) {
            void *lib = dlopen(argv[1], RTLD_NOW | RTLD_LOCAL);
            CHECK(lib, "dlopen");
            if (!lib) break;
            void (*f)(int32_t *, long, long, long, long) = (void (*)(int32_t *, long, long, long, long))
                dlsym(lib, "ilk_parfor__c99");
            int32_t w[64];
            f(w, 64, 1, 6, 4);
            CHECK(w[1] == 1 * 40 + 18, "library call");
            dlclose(lib);
        }
        int now = nthreads_now();
        for (int k = 0; k < 1000 && now != before; k++) usleep(1000), now = nthreads_now();
        CHECK(now == before, "no threads left after 200 load/unload cycles");
        printf("threads before and after load/unload: %d %d\n", before, now);
    }
    printf(fails ? "pooltest: %d failures\n" : "pooltest: ok\n", fails);
    return fails != 0;
}
