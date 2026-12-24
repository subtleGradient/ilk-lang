/* page_gpu: run the page's own GPU program (web/src/dusk.frag, a file named on the command line) on this machine's GPU,
   through EGL and OpenGL ES 3 as a browser does, and hold it to the law on every input: the picture's first row has all 256
   values in all four bytes, and 255 more rows have them at random.
     cc -O1 -o page_gpu page_gpu.c -lEGL -lGLESv2 -lm && ./page_gpu ../web/src/dusk.frag
   On an Apple GPU under Mesa, AGX_MESA_DEBUG=shaders (and MESA_SHADER_CACHE_DISABLE=true) also prints the chip's own code. */
#include <EGL/egl.h>
#include <EGL/eglext.h>
#include <GLES3/gl3.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

enum { W = 256, H = 256 };
static const char *VERT = "#version 300 es\nvoid main() { gl_Position = vec4(gl_VertexID == 1 ? 3.0 : -1.0, gl_VertexID == 2 ? 3.0 : -1.0, 0.0, 1.0); }";

static GLuint shader(GLenum kind, const char *text)
{
  GLuint s = glCreateShader(kind); GLint ok; char log[2000];
  glShaderSource(s, 1, &text, 0); glCompileShader(s); glGetShaderiv(s, GL_COMPILE_STATUS, &ok);
  if (!ok) { glGetShaderInfoLog(s, sizeof log, 0, log); fprintf(stderr, "%s\n", log); exit(1); }
  return s;
}
static GLuint texture(const void *px)
{
  GLuint t; glGenTextures(1, &t); glBindTexture(GL_TEXTURE_2D, t); glTexStorage2D(GL_TEXTURE_2D, 1, GL_RGBA8, W, H);
  if (px) glTexSubImage2D(GL_TEXTURE_2D, 0, 0, 0, W, H, GL_RGBA, GL_UNSIGNED_BYTE, px);
  return t;
}

int main(int argc, char **argv)
{
  static char text[1 << 16]; static unsigned char in[W * H * 4], out[W * H * 4]; static char seen[4][256];
  const double by[4] = { 1.6 * 0.8, 1.6 * 0.49, 1.6 * 0.45, 1 };
  FILE *f = argc > 1 ? fopen(argv[1], "r") : 0;
  if (!f || !fread(text, 1, sizeof text - 1, f)) { fprintf(stderr, "usage: page_gpu SHADER.frag\n"); return 2; }

  PFNEGLGETPLATFORMDISPLAYEXTPROC display = (void *)eglGetProcAddress("eglGetPlatformDisplayEXT");
  EGLDisplay d = display(EGL_PLATFORM_SURFACELESS_MESA, EGL_DEFAULT_DISPLAY, 0);
  const EGLint version[] = { EGL_CONTEXT_CLIENT_VERSION, 3, EGL_NONE };
  if (!eglInitialize(d, 0, 0) || !eglBindAPI(EGL_OPENGL_ES_API)) { fprintf(stderr, "no EGL\n"); return 2; }
  if (!eglMakeCurrent(d, EGL_NO_SURFACE, EGL_NO_SURFACE, eglCreateContext(d, EGL_NO_CONFIG_KHR, EGL_NO_CONTEXT, version))) { fprintf(stderr, "no context\n"); return 2; }

  srand(1);
  for (int i = 0; i < W * H * 4; i++) seen[i % 4][in[i] = i < W * 4 ? i / 4 : rand() >> 7 & 255] = 1;
  GLuint p = glCreateProgram(), fb, vao;
  glAttachShader(p, shader(GL_VERTEX_SHADER, VERT)); glAttachShader(p, shader(GL_FRAGMENT_SHADER, text)); glLinkProgram(p); glUseProgram(p);
  GLuint target = texture(0); texture(in);
  glGenFramebuffers(1, &fb); glBindFramebuffer(GL_FRAMEBUFFER, fb);
  glFramebufferTexture2D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, GL_TEXTURE_2D, target, 0);
  glGenVertexArrays(1, &vao); glBindVertexArray(vao); glViewport(0, 0, W, H); glDrawArrays(GL_TRIANGLES, 0, 3);
  glReadPixels(0, 0, W, H, GL_RGBA, GL_UNSIGNED_BYTE, out);

  int wrong = 0, inputs = 0;
  for (int i = 0; i < W * H * 4; i++) {
    const int want = (int)fmin(rint(in[i] * by[i % 4]), 255);
    if (out[i] != want && wrong++ < 5) fprintf(stderr, "byte %d of a pixel, %d: got %d, the law says %d\n", i % 4, in[i], out[i], want);
  }
  for (int i = 0; i < 1024; i++) inputs += seen[i / 256][i % 256];
  printf("{\"gpu\": \"%s\", \"driver\": \"%s\", \"inputs\": %d, \"bytes\": %d, \"wrong\": %d, \"gl_error\": %d}\n",
         glGetString(GL_RENDERER), glGetString(GL_VERSION), inputs, W * H * 4, wrong, glGetError());
  return wrong || inputs != 1024;
}
