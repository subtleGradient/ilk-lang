/* Batch leave-fold-out local linear estimates on the Asahi GPU. */
#include <EGL/egl.h>
#include <EGL/eglext.h>
#include <GLES3/gl31.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

static const char *shader =
    "#version 310 es\n"
    "layout(local_size_x=32) in;\n"
    "layout(std430,binding=0) readonly buffer Rows {vec4 x[];};\n"
    "layout(std430,binding=1) writeonly buffer Results {float y[];};\n"
    "uniform uint count, trainCount, offset;\n"
    "void main(){\n"
    " uint i=gl_GlobalInvocationID.x, m=gl_GlobalInvocationID.y;\n"
    " if(i>=count)return;\n"
    " vec4 q=x[offset+i]; float hz=2.+2.*float(m%4u), hn=3.+3.*float(m/4u);\n"
    " float sw=0., sz=0., sn=0., sr=0., zz=0., zn=0., nn=0., zr=0., nr=0.;\n"
    " for(uint j=0u;j<trainCount;j++){\n"
    "  vec4 t=x[j]; if(t.w<0. || t.w==q.w)continue;\n"
    "  float z=(t.x-q.x)/hz, n=(t.y-q.y)/hn;\n"
    "  float w=1./pow(1.+z*z+n*n,3.);\n"
    "  sw+=w;sz+=w*z;sn+=w*n;sr+=w*t.z;\n"
    "  zz+=w*z*z;zn+=w*z*n;nn+=w*n*n;zr+=w*z*t.z;nr+=w*n*t.z;\n"
    " }\n"
    " float a=zz-sz*sz/sw+.01*sw,b=zn-sz*sn/sw,c=nn-sn*sn/sw+.01*sw;\n"
    " float u=zr-sz*sr/sw,v=nr-sn*sr/sw,d=a*c-b*b;\n"
    " y[m*count+i]=(sr-(sz*(c*u-b*v)+sn*(a*v-b*u))/d)/sw;\n"
    "}\n";

static void require(int ok, const char *why) {
    if (!ok) { fprintf(stderr,"%s\n",why); exit(1); }
}

static double now(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC,&ts);
    return ts.tv_sec+1e-9*ts.tv_nsec;
}

int main(void) {
    unsigned n, train, offset;
    require(scanf("%u %u %u",&n,&train,&offset)==3 && n>=2 && n<=8192 &&
            train>0 && train<=2048 && train<=n && offset<n,"invalid row count");
    unsigned queries=n-offset;
    float *rows=calloc(n*4,sizeof(float));
    require(rows!=NULL,"allocation");
    for(unsigned i=0;i<n*4;i++) require(scanf("%f",rows+i)==1,"missing input");
    EGLDisplay dp=eglGetPlatformDisplay(EGL_PLATFORM_SURFACELESS_MESA,NULL,NULL);
    require(eglInitialize(dp,NULL,NULL),"EGL initialization");
    const EGLint cfg[]={EGL_SURFACE_TYPE,EGL_PBUFFER_BIT,EGL_RENDERABLE_TYPE,EGL_OPENGL_ES3_BIT,EGL_NONE};
    EGLConfig config;
    EGLint count;
    require(eglChooseConfig(dp,cfg,&config,1,&count)&&count,"EGL config");
    const EGLint attr[]={EGL_CONTEXT_CLIENT_VERSION,3,EGL_NONE};
    EGLContext ctx=eglCreateContext(dp,config,EGL_NO_CONTEXT,attr);
    require(eglMakeCurrent(dp,EGL_NO_SURFACE,EGL_NO_SURFACE,ctx),"EGL context");
    const char *renderer=(const char*)glGetString(GL_RENDERER);
    require(renderer && strstr(renderer,"Apple"),"expected Apple GPU renderer");
    fprintf(stderr,"renderer=%s\n",renderer);
    GLuint s=glCreateShader(GL_COMPUTE_SHADER),p=glCreateProgram();
    glShaderSource(s,1,&shader,NULL);
    glCompileShader(s);
    glAttachShader(p,s);
    glLinkProgram(p);
    GLint ok;
    glGetProgramiv(p,GL_LINK_STATUS,&ok);
    if (!ok) {
        char log[2048]={0};
        glGetShaderInfoLog(s,sizeof(log),NULL,log);
        fprintf(stderr,"%s\n",log);
        return 1;
    }
    glUseProgram(p);
    glUniform1ui(glGetUniformLocation(p,"count"),queries);
    glUniform1ui(glGetUniformLocation(p,"trainCount"),train);
    glUniform1ui(glGetUniformLocation(p,"offset"),offset);
    GLuint buf[2];
    glGenBuffers(2,buf);
    for (int k=0;k<2;k++) {
        glBindBufferBase(GL_SHADER_STORAGE_BUFFER,k,buf[k]);
        glBufferData(GL_SHADER_STORAGE_BUFFER,n*(k?12:4)*sizeof(float),k?NULL:rows,GL_DYNAMIC_COPY);
    }
    glFinish();
    double start=now();
    glDispatchCompute((queries+31)/32,12,1);
    glMemoryBarrier(GL_BUFFER_UPDATE_BARRIER_BIT);
    glFinish();
    require(glGetError()==GL_NO_ERROR,"GPU dispatch");
    fprintf(stderr,"dispatch_finish_seconds=%.9f\n",now()-start);
    float *values=glMapBufferRange(GL_SHADER_STORAGE_BUFFER,0,queries*12*sizeof(float),GL_MAP_READ_BIT);
    require(values!=NULL,"readback");
    for(unsigned m=0;m<12;m++)
        for(unsigned i=0;i<queries;i++) printf("%.9g\n",values[m*queries+i]);
    require(glUnmapBuffer(GL_SHADER_STORAGE_BUFFER),"invalid readback");
    return 0;
}
