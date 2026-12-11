/* THE PROTOCOL FILE. Everything loadgen.c knows about what a `tick` server says lives here.
 * When the final laws (task-tick-laws) differ from this provisional draft, edit THIS FILE ONLY
 * (plus the matching constants at the top of server.js / trivial_server.c, the stand-in servers).
 *
 * Provisional protocol (2026-12-11, from .tasks/task-tick.md; the laws lane had not landed yet):
 *   request : GET / HTTP/1.1                       (TICK_REQUEST, sent once per client)
 *   response: HTTP/1.1 200 ..., Transfer-Encoding: chunked, body never ends.
 *   chunk   : every second, one chunk "<script>t(MS,N)</script>\n"
 *             MS = the SCHEDULED tick time in Unix milliseconds (a whole second), not the moment of writing,
 *                  so server timer lateness shows up as lateness. N = clients the server counts.
 *   lateness = (client receive time, CLOCK_REALTIME) - MS. Same host, same clock.
 *   Other chunks (the first HTML chunk, anything bigger than TICK_MAX_CHUNK) are skipped, not parsed.
 */
#ifndef TICK_PROTOCOL_H
#define TICK_PROTOCOL_H
#include <stddef.h>

#define TICK_REQUEST "GET / HTTP/1.1\r\nHost: tick\r\nAccept: text/html\r\nConnection: keep-alive\r\n\r\n"
#define TICK_STATUS  "200"     /* expected status code, bytes 9..11 of the response */
#define TICK_PERIOD_MS 1000    /* ticks are whole multiples of this */
#define TICK_MAX_CHUNK 96      /* chunks longer than this are skipped */

/* Parse one chunk payload. Return 1 and set *ms, *clients if it is a tick update, else 0. */
static inline int tick_parse(const char *p, size_t n, long long *ms, long *clients) {
    static const char pre[] = "<script>t(", post[] = ")</script>";
    size_t i = 0, k;
    long long a = 0; long b = 0; int d;
    for (k = 0; k < sizeof pre - 1; k++, i++) if (i >= n || p[i] != pre[k]) return 0;
    for (d = 0; i < n && p[i] >= '0' && p[i] <= '9'; i++, d++) a = a * 10 + (p[i] - '0');
    if (!d || i >= n || p[i++] != ',') return 0;
    for (d = 0; i < n && p[i] >= '0' && p[i] <= '9'; i++, d++) b = b * 10 + (p[i] - '0');
    if (!d) return 0;
    for (k = 0; k < sizeof post - 1; k++, i++) if (i >= n || p[i] != post[k]) return 0;
    *ms = a; *clients = b;
    return 1;
}
#endif
