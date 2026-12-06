/* ioctl_trace.c: LD_PRELOAD shim that records what a process does with the
 * ANE accel node, so the proof mark can show its result came from a device
 * submission. strace is not installed on gold; this is the userspace stand-in.
 *
 * Logs one line per event to the file named by ANE_TRACE_FILE (append):
 *   open  PATH fd=N
 *   ioctl fd=N nr=0xNN size=S rc=R ns=T [td_count=C tsk_size=Z]
 * Only fds that came from opening /dev/accel/ are traced. It changes nothing:
 * every call passes straight through to libc.
 *
 * Build: cc -O2 -shared -fPIC -o ioctl_trace.so ioctl_trace.c -ldl
 */
#define _GNU_SOURCE
#include <dlfcn.h>
#include <fcntl.h>
#include <stdarg.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <unistd.h>

#define MAXFD 1024
static unsigned char accel_fd[MAXFD];

static void logf_(const char *fmt, ...)
{
	const char *path = getenv("ANE_TRACE_FILE");
	if (!path)
		return;
	FILE *f = fopen(path, "a");
	if (!f)
		return;
	va_list ap;
	va_start(ap, fmt);
	vfprintf(f, fmt, ap);
	va_end(ap);
	fclose(f);
}

static void note_open(const char *path, int fd)
{
	if (fd >= 0 && fd < MAXFD && path && strncmp(path, "/dev/accel/", 11) == 0) {
		accel_fd[fd] = 1;
		logf_("open %s fd=%d\n", path, fd);
	}
}

int open(const char *path, int flags, ...)
{
	static int (*real)(const char *, int, ...);
	if (!real)
		real = dlsym(RTLD_NEXT, "open");
	mode_t mode = 0;
	if (flags & (O_CREAT | O_TMPFILE)) {
		va_list ap;
		va_start(ap, flags);
		mode = va_arg(ap, mode_t);
		va_end(ap);
	}
	int fd = real(path, flags, mode);
	note_open(path, fd);
	return fd;
}

int openat(int dirfd, const char *path, int flags, ...)
{
	static int (*real)(int, const char *, int, ...);
	if (!real)
		real = dlsym(RTLD_NEXT, "openat");
	mode_t mode = 0;
	if (flags & (O_CREAT | O_TMPFILE)) {
		va_list ap;
		va_start(ap, flags);
		mode = va_arg(ap, mode_t);
		va_end(ap);
	}
	int fd = real(dirfd, path, flags, mode);
	note_open(path, fd);
	return fd;
}

int close(int fd)
{
	static int (*real)(int);
	if (!real)
		real = dlsym(RTLD_NEXT, "close");
	if (fd >= 0 && fd < MAXFD && accel_fd[fd]) {
		accel_fd[fd] = 0;
		logf_("close fd=%d\n", fd);
	}
	return real(fd);
}

static uint64_t now_ns(void)
{
	struct timespec ts;
	clock_gettime(CLOCK_MONOTONIC, &ts);
	return (uint64_t)ts.tv_sec * 1000000000ull + (uint64_t)ts.tv_nsec;
}

int ioctl(int fd, unsigned long req, ...)
{
	static int (*real)(int, unsigned long, ...);
	if (!real)
		real = dlsym(RTLD_NEXT, "ioctl");
	va_list ap;
	va_start(ap, req);
	void *arg = va_arg(ap, void *);
	va_end(ap);
	if (fd < 0 || fd >= MAXFD || !accel_fd[fd])
		return real(fd, req, arg);
	uint64_t t0 = now_ns();
	int rc = real(fd, req, arg);
	uint64_t dt = now_ns() - t0;
	unsigned nr = req & 0xff, size = (req >> 16) & 0x3fff;
	/* DRM_COMMAND_BASE 0x40 + DRM_ANE_SUBMIT 0x3: struct drm_ane_submit
	 * starts with __u64 tsk_size, __u32 td_count. */
	if (nr == 0x43 && arg) {
		const unsigned char *p = arg;
		uint64_t tsk;
		uint32_t td;
		memcpy(&tsk, p, 8);
		memcpy(&td, p + 8, 4);
		logf_("ioctl fd=%d nr=0x%02x size=%u rc=%d ns=%llu td_count=%u tsk_size=%llu\n",
		      fd, nr, size, rc, (unsigned long long)dt, td, (unsigned long long)tsk);
	} else {
		logf_("ioctl fd=%d nr=0x%02x size=%u rc=%d ns=%llu\n", fd, nr, size, rc,
		      (unsigned long long)dt);
	}
	return rc;
}
