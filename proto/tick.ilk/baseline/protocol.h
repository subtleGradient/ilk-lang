/* THE PROTOCOL FILE. Everything loadgen.c knows about what a `tick` server says lives here.
 * When the laws change, edit THIS FILE ONLY (plus the matching constants at the top of server.js / trivial_server.c, the
 * stand-in servers).
 *
 * The final protocol (2026-12-11, task-tick-protocol-sync), from the laws in ../laws/_tick.ilk.lean and the wire format in
 * ../README.md ("The wire format, for a load generator"):
 *   request : GET / HTTP/1.1 CRLF, any header lines, CRLF; nothing after (TICK_REQUEST, sent once per client), to any of
 *             the server's ports (the laws: 8080-8087; the scripts here pass the ports with -p).
 *   response: `head` (449 bytes: HTTP/1.1 200 OK ..., Transfer-Encoding: chunked, then the page as one chunk of 0x129
 *             bytes), then one 47-byte chunk per tick, and the body never ends:
 *               29 CRLF <script>t("TTTTTTTTTT","CCCCC")</script> LF CRLF
 *             T = Unix seconds (mod 10^10, 10 digits) that the server's clock_gettime(CLOCK_REALTIME) gave at the tick,
 *             C = the clients the server was serving at that tick (5 digits).
 *   lateness = (client receive time, CLOCK_REALTIME) - T * 1000 ms. This is the tick's lateness only for a server whose
 *             timer fires on whole seconds of the realtime clock (server.js schedules on them; tick and the reference arm
 *             their timerfd to them at setup). A server whose timer has another phase adds that phase, up to 1 s, to every
 *             update: the laws do not fix the phase, so this is a measurement convention, not a law.
 *   Other chunks (the page chunk, anything bigger than TICK_MAX_CHUNK) are skipped, not parsed.
 * Was (provisional, 2026-12-11 before the laws): `<script>t(MS,N)</script>`, MS the scheduled tick in Unix milliseconds.
 * The work per update is the same (one write of one chunk, 47 bytes now, 45 to 49 then).
 */
#ifndef TICK_PROTOCOL_H
#define TICK_PROTOCOL_H
#include <stddef.h>

#define TICK_REQUEST "GET / HTTP/1.1\r\nHost: tick\r\nAccept: text/html\r\nConnection: keep-alive\r\n\r\n"
#define TICK_STATUS  "200"     /* expected status code, bytes 9..11 of the response */
#define TICK_PERIOD_MS 1000    /* ticks are whole multiples of this */
#define TICK_MAX_CHUNK 96      /* chunks longer than this are skipped */

/* Parse one chunk payload. Return 1 and set *ms (T * 1000), *clients if it is a tick update, else 0. */
static inline int tick_parse(const char *p, size_t n, long long *ms, long *clients) {
    static const char pre[] = "<script>t(\"", mid[] = "\",\"", post[] = "\")</script>\n";
    size_t i = 0, k;
    long long a = 0; long b = 0; int d;
    for (k = 0; k < sizeof pre - 1; k++, i++) if (i >= n || p[i] != pre[k]) return 0;
    for (d = 0; i < n && p[i] >= '0' && p[i] <= '9'; i++, d++) a = a * 10 + (p[i] - '0');
    if (d != 10) return 0;
    for (k = 0; k < sizeof mid - 1; k++, i++) if (i >= n || p[i] != mid[k]) return 0;
    for (d = 0; i < n && p[i] >= '0' && p[i] <= '9'; i++, d++) b = b * 10 + (p[i] - '0');
    if (d != 5) return 0;
    for (k = 0; k < sizeof post - 1; k++, i++) if (i >= n || p[i] != post[k]) return 0;
    if (i != n) return 0;
    *ms = a * 1000; *clients = b;
    return 1;
}
#endif
