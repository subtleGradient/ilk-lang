/* The browser's file: _model.c reads the weights with fopen/fread/fgetc/fclose; in the Wasm build those names are
   bound to these, which pull bytes from the JS-side weights buffer through one import (mayaz_web_read). _model.c is
   compiled unchanged, so the browser runs the same loader as every native build. Included after _prelude.h. */
#ifndef MAYAZ_WEB_IO_H
#define MAYAZ_WEB_IO_H
#include <stdio.h>
#include <stddef.h>

/* JS import: copy up to n bytes of the weights source, from byte offset off, into dst; returns the count */
__attribute__((import_module("env"), import_name("mayaz_web_read")))
extern size_t mayaz_web_read(double off, void *dst, size_t n);

typedef struct { double off; int open; } web_file;
static web_file web_the_file;

static FILE *web_fopen(const char *path, const char *mode) {
  (void)path; (void)mode;
  if (web_the_file.open) return NULL;
  web_the_file.off = 0; web_the_file.open = 1;
  return (FILE *)&web_the_file;
}
static size_t web_fread(void *dst, size_t size, size_t n, FILE *f) {
  web_file *w = (web_file *)f;
  size_t want = size * n, got = want ? mayaz_web_read(w->off, dst, want) : 0;
  w->off += (double)got;
  return size ? got / size : 0;
}
static int web_fgetc(FILE *f) {
  unsigned char c;
  return web_fread(&c, 1, 1, f) == 1 ? c : EOF;
}
static int web_fclose(FILE *f) { ((web_file *)f)->open = 0; return 0; }

#define fopen web_fopen
#define fread web_fread
#define fgetc web_fgetc
#define fclose web_fclose
#endif
