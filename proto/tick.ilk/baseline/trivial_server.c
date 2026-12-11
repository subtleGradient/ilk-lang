/* Trivial tick server for finding the load generator's ceiling: epoll, edge of nothing, no parsing beyond
 * "request ends at \r\n\r\n". Not a candidate for anything; it only has to be cheaper than any real tick.
 * Protocol constants mirror protocol.h. Build: cc -O2 -o trivial_server trivial_server.c */
#define _GNU_SOURCE
#include <arpa/inet.h>
#include <errno.h>
#include <fcntl.h>
#include <netinet/in.h>
#include <netinet/tcp.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/epoll.h>
#include <sys/socket.h>
#include <time.h>
#include <unistd.h>

static const char HEAD[] = "HTTP/1.1 200 OK\r\nContent-Type: text/html\r\nTransfer-Encoding: chunked\r\n\r\n"
                           "28\r\n<!doctype html><title>tick</title><body>\r\n";
int main(int argc, char **argv) {
    int port = argc > 1 ? atoi(argv[1]) : 8080;
    int period = argc > 2 ? atoi(argv[2]) : 1000; /* ms; < 1000 only for the generator-ceiling test */
    int ls = socket(AF_INET, SOCK_STREAM | SOCK_NONBLOCK, 0), one = 1;
    setsockopt(ls, SOL_SOCKET, SO_REUSEADDR, &one, sizeof one);
    struct sockaddr_in a = {.sin_family = AF_INET, .sin_port = htons(port)};
    if (bind(ls, (void *)&a, sizeof a) || listen(ls, 4096)) { perror("listen"); return 1; }
    int ep = epoll_create1(0);
    struct epoll_event ev = {.events = EPOLLIN, .data.fd = ls}, evs[512];
    epoll_ctl(ep, EPOLL_CTL_ADD, ls, &ev);
    int cap = 1 << 20, *fds = malloc(cap * sizeof *fds), n = 0;
    char *state = calloc(1 << 22, 1); /* by fd: 1 = streaming */
    struct timespec t; clock_gettime(CLOCK_REALTIME, &t);
    long long next = ((t.tv_sec * 1000LL + t.tv_nsec / 1000000) / period + 1) * period;
    for (;;) {
        clock_gettime(CLOCK_REALTIME, &t);
        long long now = t.tv_sec * 1000LL + t.tv_nsec / 1000000;
        if (now >= next) {
            char body[96], msg[128];
            /* protocol.h: whole seconds; at periods under 1000 ms (the ceiling test) lateness then reads the phase too */
            int bl = snprintf(body, sizeof body, "<script>t(\"%010lld\",\"%05d\")</script>\n", next / 1000 % 10000000000LL, n % 100000);
            int ml = snprintf(msg, sizeof msg, "%x\r\n%s\r\n", bl, body);
            for (int i = 0; i < n; i++) if (write(fds[i], msg, ml) < 0 && errno != EAGAIN) { state[fds[i]] = 0; close(fds[i]); fds[i--] = fds[--n]; }
            next += period;
            continue;
        }
        int k = epoll_wait(ep, evs, 512, (int)(next - now));
        for (int i = 0; i < k; i++) {
            int fd = evs[i].data.fd;
            if (fd == ls) {
                int c;
                while ((c = accept4(ls, 0, 0, SOCK_NONBLOCK)) >= 0) {
                    struct epoll_event e = {.events = EPOLLIN, .data.fd = c};
                    epoll_ctl(ep, EPOLL_CTL_ADD, c, &e);
                }
            } else {
                char buf[1024];
                ssize_t r = read(fd, buf, sizeof buf);
                if (r > 0 && !state[fd]) {          /* assume the whole request arrives at once */
                    state[fd] = 1;
                    write(fd, HEAD, sizeof HEAD - 1);
                    if (n < cap) fds[n++] = fd;
                } else if (r == 0 || (r < 0 && errno != EAGAIN)) {
                    for (int j = 0; j < n; j++) if (fds[j] == fd) { fds[j] = fds[--n]; break; }
                    state[fd] = 0; close(fd);
                }
            }
        }
    }
}
