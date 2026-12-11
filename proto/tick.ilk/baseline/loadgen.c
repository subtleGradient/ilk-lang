/* loadgen: hold N streaming `tick` clients on one epoll thread and measure update lateness.
 * Protocol knowledge is only in protocol.h. Build: cc -O2 -o loadgen loadgen.c   (libc only, no other deps)
 *
 *   loadgen -p PORT -n N [-H HOST] [-r CONN_PER_S] [-d WINDOW_S] [-w SETTLE_S] [-P SERVERPID] [-c CPU]
 *           [-i PER_SRC_IP] [-l P99_LIMIT_MS] [-S SRC_BASE,COUNT] [-O CLOCK_OFFSET_US]
 * Remote server: -H 10.42.0.184 -p 18080,18081,... (one (source address, dest port) pair holds ~17000 connects, so more
 * ports and/or -S addresses). -O = server clock minus generator clock, measured by clockoff.py; lateness and the window are then on the server's clock.
 *
 * Phases: ramp (open N clients at CONN_PER_S) -> settle (SETTLE_S, default 3) -> window (WINDOW_S ticks).
 * The window opens and closes half a tick period after a tick boundary, so a healthy client sees exactly
 * WINDOW_S updates inside it. Lateness = receive time - the tick's own timestamp, taken per read().
 * Clients bind to 127.1.0.k source addresses (PER_SRC_IP each, default 5000; at 20000 on one address ~1500 of 20000 connects hung (2026-12-11, tosh)) so source ports never run out:
 * every 127.0.0.0/8 address is local on Linux loopback. It connects to HOST (default 127.0.0.1).
 * Own cost: -c pins the thread; user+sys CPU of the generator is reported as gen_cpu_pct over the window,
 * and gen_busy_max_us is its longest event-loop turn (a loop that is slow makes lateness look worse than it is).
 * Verdict "HELD" needs (INTACT = the same without the lateness test): all N connected, none dropped, no client short of updates, p99 lateness <= -l (default 100 ms).
 * Last stdout line: RESULT {json}. Everything else goes to stderr. Exit 0 = HELD, 1 = intact but p99 over the limit, 2 = a client lost / dropped / short of updates.
 */
#define _GNU_SOURCE
#include <arpa/inet.h>
#include <errno.h>
#include <fcntl.h>
#include <netinet/in.h>
#include <netinet/tcp.h>
#include <sched.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/epoll.h>
#include <sys/resource.h>
#include <sys/socket.h>
#include <time.h>
#include <unistd.h>
#include "protocol.h"

enum { S_FREE, S_CONNECTING, S_HEADERS, S_STREAM, S_DEAD };
enum { C_SIZE, C_SIZE_LF, C_DATA, C_DATA_CR, C_DATA_LF, C_END };

typedef struct {
    int fd;
    uint8_t state, cstate, hmatch, bad;
    uint16_t hpos, got;       /* header bytes seen; bytes captured of current chunk */
    uint32_t want;            /* chunk bytes left */
    uint32_t size;            /* chunk size being parsed / total */
    uint32_t upd;             /* updates received inside the window */
    uint32_t t0;              /* connect start, ms since gen start */
    char buf[TICK_MAX_CHUNK];
} Client;

#define HBUCKETS 600000       /* 0.1 ms buckets, 60 s */
static uint32_t *hist;
static uint64_t hist_n, early_n, over_n;
static int64_t late_max = INT64_MIN, late_min = INT64_MAX;
static Client *cl;
static int ep;
static int64_t g_off;   /* -O: (server clock - generator clock) in us; now_us() is on the SERVER's clock */
static int64_t now_us(void) { struct timespec t; clock_gettime(CLOCK_REALTIME, &t); return t.tv_sec * 1000000LL + t.tv_nsec / 1000 + g_off; }
static int64_t mono_ms(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1000LL + t.tv_nsec / 1000000; }

static long n_target, n_open, n_streaming, n_failed, n_dropped, n_badstatus;
static long to_conn, to_hdr;
static long err_refused, err_timeout, err_addr, err_emfile, err_other, rd_err;
static int window_on;
static long long srv_clients_max;
static uint64_t ticks_seen;

static void kill_client(Client *c, int dropped) {
    if (c->state == S_FREE || c->state == S_DEAD) return;
    if (dropped && c->state == S_STREAM) n_dropped++;
    if (c->state == S_STREAM) n_streaming--;
    close(c->fd); c->state = S_DEAD; n_open--;
}
static void fail_connect(Client *c, int e) {
    n_failed++;
    if (e == ECONNREFUSED) err_refused++; else if (e == ETIMEDOUT) err_timeout++;
    else if (e == EADDRNOTAVAIL) err_addr++; else if (e == EMFILE || e == ENFILE) err_emfile++; else err_other++;
    if (c->state != S_FREE && c->state != S_DEAD) { close(c->fd); n_open--; }
    c->state = S_DEAD;
}

static void on_update(Client *c, int64_t rt, long long ms, long cnt) {
    ticks_seen++;
    if (!window_on) return;
    c->upd++;
    int64_t late = rt - ms * 1000;
    if (late < late_min) late_min = late;
    if (late > late_max) late_max = late;
    if (cnt > srv_clients_max) srv_clients_max = cnt;
    if (late < 0) { early_n++; late = 0; }
    int64_t b = late / 100;
    if (b >= HBUCKETS) { over_n++; b = HBUCKETS - 1; }
    hist[b]++; hist_n++;
}

/* Feed bytes through header skipping and chunk framing. Returns -1 if the stream ended or is malformed. */
static int feed(Client *c, const char *p, size_t n, int64_t rt) {
    size_t i = 0;
    while (i < n) {
        if (c->state == S_HEADERS) {
            for (; i < n; i++) {
                char ch = p[i];
                if (c->hpos >= 9 && c->hpos < 12 && ch != TICK_STATUS[c->hpos - 9]) c->bad = 1;
                if (c->hpos < 65535) c->hpos++;
                c->hmatch = (ch == "\r\n\r\n"[c->hmatch]) ? c->hmatch + 1 : (ch == '\r');
                if (c->hmatch == 4) { i++; c->state = S_STREAM; n_streaming++; c->cstate = C_SIZE; c->size = 0; c->hmatch = 0; break; }
            }
            if (c->state == S_STREAM && c->bad) { n_badstatus++; return -1; }
            continue;
        }
        switch (c->cstate) {
        case C_SIZE: {
            char ch = p[i++];
            if (ch == '\r') c->cstate = C_SIZE_LF;
            else if (ch >= '0' && ch <= '9') c->size = c->size * 16 + (ch - '0');
            else if (ch >= 'a' && ch <= 'f') c->size = c->size * 16 + (ch - 'a' + 10);
            else if (ch >= 'A' && ch <= 'F') c->size = c->size * 16 + (ch - 'A' + 10);
            else return -1;
            break; }
        case C_SIZE_LF:
            if (p[i++] != '\n') return -1;
            if (c->size == 0) { c->cstate = C_END; return -1; }
            c->want = c->size; c->got = 0; c->cstate = C_DATA; break;
        case C_DATA: {
            size_t take = n - i < c->want ? n - i : c->want;
            if (c->size <= TICK_MAX_CHUNK) { memcpy(c->buf + c->got, p + i, take); c->got += take; }
            i += take; c->want -= take;
            if (!c->want) c->cstate = C_DATA_CR;
            break; }
        case C_DATA_CR:
            if (p[i++] != '\r') return -1;
            c->cstate = C_DATA_LF; break;
        case C_DATA_LF:
            if (p[i++] != '\n') return -1;
            if (c->size <= TICK_MAX_CHUNK) {
                long long ms; long cnt;
                if (tick_parse(c->buf, c->got, &ms, &cnt)) on_update(c, rt, ms, cnt);
            }
            c->cstate = C_SIZE; c->size = 0; break;
        default: return -1;
        }
    }
    return 0;
}

static struct sockaddr_in dst;
static int ports[16] = {8080}, nports = 1;   /* -p 8080,8081: clients go round-robin over several ports (only for generator-ceiling tests) */
static uint32_t src_base; static int src_count, src_mode;   /* -S BASE,COUNT: explicit source addresses (BASE, BASE+1, ...), clients round-robin; no -S and non-loopback -H: kernel picks */
static int per_ip = 5000;   /* measured on tosh: one source address held only ~17-18k connects (the shared ephemeral range), so 5000 is safe */
static int64_t t_start_ms;

static void open_client(long i) {
    Client *c = &cl[i];
    memset(c, 0, sizeof *c);
    int fd = socket(AF_INET, SOCK_STREAM | SOCK_NONBLOCK, 0);
    if (fd < 0) { c->state = S_FREE; fail_connect(c, errno); return; }
    int one = 1;
    setsockopt(fd, IPPROTO_TCP, TCP_NODELAY, &one, sizeof one);
    setsockopt(fd, IPPROTO_IP, IP_BIND_ADDRESS_NO_PORT, &one, sizeof one);
    struct sockaddr_in src = {.sin_family = AF_INET};
    uint32_t k = i / per_ip;
    if (src_mode == 1) src.sin_addr.s_addr = htonl((127u << 24) | (1u << 16) | ((k / 250) << 8) | (k % 250 + 1));   /* 127.1.(k/250).(k%250+1) */
    else if (src_mode == 2) src.sin_addr.s_addr = htonl(src_base + i % src_count)   /* round-robin over the given addresses */;
    if (src_mode && bind(fd, (void *)&src, sizeof src)) { c->state = S_FREE; close(fd); fail_connect(c, errno); return; }
    c->fd = fd; c->t0 = mono_ms() - t_start_ms; n_open++;
    c->state = S_CONNECTING;
    dst.sin_port = htons(ports[i % nports]);
    int r = connect(fd, (void *)&dst, sizeof dst);
    if (r && errno != EINPROGRESS) { fail_connect(c, errno); return; }
    struct epoll_event ev = {.events = EPOLLOUT, .data.u32 = i};
    epoll_ctl(ep, EPOLL_CTL_ADD, fd, &ev);
}

static long rd_proc(int pid, long *rss, long *hwm, long long *cpu_ticks) {
    char f[64], b[4096]; FILE *fp;
    snprintf(f, sizeof f, "/proc/%d/stat", pid);
    if ((fp = fopen(f, "r"))) {
        size_t n = fread(b, 1, sizeof b - 1, fp); b[n] = 0; fclose(fp);
        char *q = strrchr(b, ')'); long long ut = 0, st = 0;
        if (q) { int fld = 3; q += 2; /* now at field 3 */
            for (; *q && fld < 14; q++) if (*q == ' ') fld++;
            sscanf(q, "%lld %lld", &ut, &st); }
        *cpu_ticks = ut + st;
    } else return -1;
    snprintf(f, sizeof f, "/proc/%d/status", pid);
    if ((fp = fopen(f, "r"))) {
        while (fgets(b, sizeof b, fp)) { sscanf(b, "VmRSS: %ld", rss); sscanf(b, "VmHWM: %ld", hwm); }
        fclose(fp);
    }
    return 0;
}
static double cpu_self(void) { struct rusage u; getrusage(RUSAGE_SELF, &u);
    return u.ru_utime.tv_sec + u.ru_utime.tv_usec / 1e6 + u.ru_stime.tv_sec + u.ru_stime.tv_usec / 1e6; }

static int64_t pct_us(double q) {
    uint64_t need = (uint64_t)(q * hist_n + 0.999999), acc = 0;
    if (!hist_n) return -1;
    for (long b = 0; b < HBUCKETS; b++) { acc += hist[b]; if (acc >= need) return b * 100 + 50; }
    return HBUCKETS * 100;
}

int main(int argc, char **argv) {
    const char *host = "127.0.0.1"; int window_s = 10, settle_s = 3, cpu = -1, spid = 0; double rate = 2000, p99lim = 100;
    for (int o; (o = getopt(argc, argv, "H:p:n:r:d:w:P:c:i:l:S:O:")) != -1;) switch (o) {
        case 'H': host = optarg; break; case 'p': nports = 0; for (char *t = strtok(optarg, ","); t && nports < 16; t = strtok(0, ",")) ports[nports++] = atoi(t); break; case 'n': n_target = atol(optarg); break;
        case 'r': rate = atof(optarg); break; case 'd': window_s = atoi(optarg); break; case 'w': settle_s = atoi(optarg); break;
        case 'P': spid = atoi(optarg); break; case 'c': cpu = atoi(optarg); break; case 'i': per_ip = atoi(optarg); break;
        case 'l': p99lim = atof(optarg); break;
        case 'O': g_off = atoll(optarg); break;
        case 'S': { char *cm = strchr(optarg, ','); struct in_addr a; if (cm) *cm = 0; if (!inet_pton(AF_INET, optarg, &a)) return 64; src_base = ntohl(a.s_addr); src_count = cm ? atoi(cm + 1) : 1; if (src_count < 1) src_count = 1; src_mode = 2; break; }
        default: fprintf(stderr, "usage: see top of loadgen.c\n"); return 64; }
    if (n_target <= 0) { fprintf(stderr, "need -n N\n"); return 64; }
    if (cpu >= 0) { cpu_set_t s; CPU_ZERO(&s); CPU_SET(cpu, &s); sched_setaffinity(0, sizeof s, &s); }
    struct rlimit rl; getrlimit(RLIMIT_NOFILE, &rl);
    if (rl.rlim_cur < rl.rlim_max) { rl.rlim_cur = rl.rlim_max; setrlimit(RLIMIT_NOFILE, &rl); getrlimit(RLIMIT_NOFILE, &rl); }
    if ((long)rl.rlim_cur < n_target + 64) fprintf(stderr, "warning: RLIMIT_NOFILE=%ld < N+64; expect EMFILE (raise with ulimit -n / prlimit)\n", (long)rl.rlim_cur);
    if (!nports) { fprintf(stderr, "bad -p\n"); return 64; }
    if (!src_mode && !strncmp(host, "127.", 4)) src_mode = 1;   /* loopback target: spread sources over 127.1.x.y */
    { double cap = (double)nports * (src_mode == 1 ? (n_target + per_ip - 1) / per_ip : src_mode == 2 ? src_count : 1) * 17000;
      if (n_target > cap) fprintf(stderr, "warning: N=%ld exceeds ~17000 per (source address, dest port) pair x pairs = %.0f; add -p ports or -S addresses\n", n_target, cap); }
    dst.sin_family = AF_INET; inet_pton(AF_INET, host, &dst.sin_addr);
    cl = calloc(n_target, sizeof *cl); hist = calloc(HBUCKETS, 4);
    ep = epoll_create1(0);
    static char rb[65536]; struct epoll_event evs[1024];
    t_start_ms = mono_ms();
    long next_open = 0; int64_t t_ramp0 = mono_ms(), t_ramp_done = 0, win_open = 0, win_close = 0, last_sweep = 0;
    int phase = 0; /* 0 ramp, 1 settle, 2 window armed, 3 window, 4 done */
    int64_t busy_max = 0; double cpu0 = 0; int64_t wall0 = 0; long long srv_t0 = 0, srv_t1 = 0; long srv_rss0 = 0, srv_hwm0 = 0, srv_rss1 = 0, srv_hwm1 = 0, srv_rss_peak = 0, rss_idle = 0;
    long clk = sysconf(_SC_CLK_TCK); long late_lt = 0; (void)late_lt;
    long long hdr_wait_max = 0;
    for (;;) {
        int64_t nowm = mono_ms();
        if (next_open < n_target) {
            long due = (long)((nowm - t_ramp0) * rate / 1000.0) + 1; if (due > n_target) due = n_target;
            int burst = 0; while (next_open < due && burst++ < 512) open_client(next_open++);
            if (next_open == n_target) t_ramp_done = nowm;
        } else if (phase == 0 && nowm - t_ramp_done > 500 && n_open - n_streaming == 0) { phase = 1; t_ramp_done = nowm; }
        if (phase == 0 && next_open == n_target && nowm - t_ramp_done > 15000) phase = 1; /* some never answered: go on, count them */
        if (phase == 1 && nowm - t_ramp_done >= settle_s * 1000) {
            int64_t t = now_us(); int64_t sec = t / 1000000;
            win_open = (sec + 1) * 1000000 + 500000; if (win_open - t < 300000) win_open += 1000000;
            win_close = win_open + (int64_t)window_s * 1000000; phase = 2;
            if (spid) { long r, h; long long ct; if (!rd_proc(spid, &r, &h, &ct)) rss_idle = r; }
            fprintf(stderr, "ramp done: %ld open, %ld streaming, %ld failed; window opens in %.2fs\n", n_open, n_streaming, n_failed, (win_open - t) / 1e6);
        }
        int64_t tu = now_us();
        if (phase == 2 && tu >= win_open) {
            window_on = 1; phase = 3; cpu0 = cpu_self(); wall0 = tu;
            for (long i = 0; i < n_target; i++) cl[i].upd = 0;
            if (spid) rd_proc(spid, &srv_rss0, &srv_hwm0, &srv_t0);
        }
        if (phase == 3 && spid && tu - last_sweep > 1000000) { long r = 0, h = 0; long long ct; last_sweep = tu; if (!rd_proc(spid, &r, &h, &ct) && r > srv_rss_peak) srv_rss_peak = r; }
        if (phase == 3 && tu >= win_close) { window_on = 0; phase = 4; break; }
        { /* connect/header timeout sweep, once a second */
            static int64_t sw; if (nowm - sw > 1000) { sw = nowm;
                for (long i = 0; i < next_open; i++) { Client *c = &cl[i];
                    if ((c->state == S_CONNECTING || c->state == S_HEADERS) && (uint32_t)(nowm - t_start_ms) - c->t0 > 20000) {
                        if (c->state == S_CONNECTING) to_conn++; else to_hdr++; fail_connect(c, ETIMEDOUT); } } } }
        int64_t busy0 = now_us();
        int to = (next_open < n_target) ? 1 : 20;
        if (phase >= 2) { int64_t left = (phase == 2 ? win_open : win_close) - busy0; int64_t ms = left / 1000; if (ms < to) to = ms < 0 ? 0 : (int)ms; }
        int k = epoll_wait(ep, evs, 1024, to);
        busy0 = now_us();
        for (int e = 0; e < k; e++) {
            long i = evs[e].data.u32; Client *c = &cl[i];
            if (c->state == S_CONNECTING) {
                int err = 0; socklen_t l = sizeof err; getsockopt(c->fd, SOL_SOCKET, SO_ERROR, &err, &l);
                if (err) { epoll_ctl(ep, EPOLL_CTL_DEL, c->fd, 0); fail_connect(c, err); continue; }
                const char *rq = TICK_REQUEST; size_t rl2 = strlen(rq);
                if (send(c->fd, rq, rl2, MSG_NOSIGNAL) != (ssize_t)rl2) { epoll_ctl(ep, EPOLL_CTL_DEL, c->fd, 0); fail_connect(c, errno ? errno : EIO); continue; }
                struct epoll_event ev = {.events = EPOLLIN, .data.u32 = i};
                epoll_ctl(ep, EPOLL_CTL_MOD, c->fd, &ev);
                c->state = S_HEADERS; c->hmatch = 0;
                long long w = (long long)((uint32_t)(mono_ms() - t_start_ms) - c->t0); if (w > hdr_wait_max) hdr_wait_max = w;
                continue;
            }
            if (c->state != S_HEADERS && c->state != S_STREAM) continue;
            ssize_t r = read(c->fd, rb, sizeof rb);
            int64_t rt = now_us();
            if (r > 0) { if (feed(c, rb, r, rt) < 0) kill_client(c, 1); }
            else if (r == 0 || errno != EAGAIN) { if (r < 0) rd_err++; if (c->state == S_HEADERS) fail_connect(c, ECONNRESET); else kill_client(c, 1); }
        }
        int64_t busy = now_us() - busy0; if (k && phase == 3 && busy > busy_max) busy_max = busy;
    }
    int64_t wall1 = now_us(); double cpu1 = cpu_self();
    if (spid) { rd_proc(spid, &srv_rss1, &srv_hwm1, &srv_t1); if (srv_rss1 > srv_rss_peak) srv_rss_peak = srv_rss1; }
    long short_clients = 0, min_upd = 1 << 30, max_upd = 0; double sum_upd = 0; long cnt_s = 0;
    for (long i = 0; i < n_target; i++) if (cl[i].state == S_STREAM) {
        cnt_s++; sum_upd += cl[i].upd; if (cl[i].upd < (uint32_t)window_s) short_clients++;
        if ((long)cl[i].upd < min_upd) min_upd = cl[i].upd;
        if ((long)cl[i].upd > max_upd) max_upd = cl[i].upd; }
    double wall = (wall1 - wall0) / 1e6;
    double gen_cpu = (cpu1 - cpu0) / wall * 100, srv_cpu = spid ? (srv_t1 - srv_t0) / (double)clk / wall * 100 : -1;
    int64_t p50 = pct_us(.5), p90 = pct_us(.9), p99 = pct_us(.99), p999 = pct_us(.999);
    long lost = n_target - n_streaming;
    int intact = (lost == 0 && n_dropped == 0 && short_clients == 0 && hist_n);   /* nobody lost, every update delivered */
    int held = (intact && p99 <= p99lim * 1000);                                    /* ... and on time */
    fprintf(stderr, "N=%ld streaming=%ld failed=%ld (refused %ld timeout %ld [in connect %ld, awaiting headers %ld] addr %ld emfile %ld other %ld) dropped=%ld short=%ld\n"
        "updates/client min %ld avg %.2f max %ld (want %d); lateness ms p50 %.2f p90 %.2f p99 %.2f p99.9 %.2f max %.2f (min %.2f)\n"
        "server cpu %.1f%% rss %ld kB (idle %ld, peak %ld, hwm %ld); gen cpu %.1f%% busy_max %.1f ms; verdict %s\n",
        n_target, n_streaming, n_failed, err_refused, err_timeout, to_conn, to_hdr, err_addr, err_emfile, err_other, n_dropped, short_clients,
        cnt_s ? min_upd : 0, cnt_s ? sum_upd / cnt_s : 0, max_upd, window_s, p50 / 1e3, p90 / 1e3, p99 / 1e3, p999 / 1e3,
        late_max == INT64_MIN ? -1 : late_max / 1e3, late_min == INT64_MAX ? -1 : late_min / 1e3,
        srv_cpu, srv_rss1, rss_idle, srv_rss_peak, srv_hwm1, gen_cpu, busy_max / 1e3, held ? "HELD" : intact ? "INTACT-BUT-LATE" : "BROKEN");
    printf("RESULT {\"n\":%ld,\"streaming\":%ld,\"failed\":%ld,\"refused\":%ld,\"timeout\":%ld,\"timeout_connecting\":%ld,\"timeout_headers\":%ld,\"addr\":%ld,\"emfile\":%ld,\"other_err\":%ld,"
        "\"dropped\":%ld,\"short_clients\":%ld,\"badstatus\":%ld,\"window_s\":%d,\"upd_min\":%ld,\"upd_avg\":%.3f,\"upd_max\":%ld,"
        "\"late_p50_ms\":%.3f,\"late_p90_ms\":%.3f,\"late_p99_ms\":%.3f,\"late_p999_ms\":%.3f,\"late_max_ms\":%.3f,\"late_min_ms\":%.3f,\"updates\":%llu,\"upd_per_s\":%.0f,"
        "\"win_open_us\":%lld,\"win_close_us\":%lld,\"clock_offset_us\":%lld,\"srv_clients_max\":%lld,\"srv_cpu_pct\":%.2f,\"srv_rss_kb\":%ld,\"srv_rss_idle_kb\":%ld,\"srv_rss_peak_kb\":%ld,\"srv_hwm_kb\":%ld,"
        "\"gen_cpu_pct\":%.2f,\"gen_busy_max_ms\":%.3f,\"connect_to_headers_max_ms\":%lld,\"intact\":%s,\"held\":%s}\n",
        n_target, n_streaming, n_failed, err_refused, err_timeout, to_conn, to_hdr, err_addr, err_emfile, err_other, n_dropped, short_clients, n_badstatus,
        window_s, cnt_s ? min_upd : 0, cnt_s ? sum_upd / cnt_s : 0, max_upd, p50 / 1e3, p90 / 1e3, p99 / 1e3, p999 / 1e3,
        late_max == INT64_MIN ? -1 : late_max / 1e3, late_min == INT64_MAX ? -1 : late_min / 1e3, (unsigned long long)hist_n, hist_n / wall,
        (long long)win_open, (long long)win_close, (long long)g_off, srv_clients_max, srv_cpu, srv_rss1, rss_idle, srv_rss_peak, srv_hwm1, gen_cpu, busy_max / 1e3, hdr_wait_max, intact ? "true" : "false", held ? "true" : "false");
    return held ? 0 : intact ? 1 : 2;
}
