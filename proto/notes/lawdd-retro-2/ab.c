/* gather before and after retro 2's edit, interleaved in one process, against each other only (aarch64; cake).
   cc -O2 ab.c -o ab && ./ab */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
typedef void F(float*,const float*,const int32_t*,long,long,long,long);
extern F mul;
__asm__(".text\n.p2align 4\n.globl _mul\n_mul:\n.long 0xd2800007,0xeb0300ff,0x540002aa,0x9b067ce8,0x8b080809,0x9b057ce8,0x8b08082a,0xd280000b,0xeb04017f,0x540000ca,0xb86b784c,0xb86c794c,0xb82b792c,0x9100056b,0x17fffffa,0xeb06017f,0x5400008a,0xb82b793f,0x9100056b,0x17fffffc,0x910004e7,0xeb0300ff,0x54fffdab,0xd65f03c0\n");
extern F step;
__asm__(".text\n.p2align 4\n.globl _step\n_step:\n.long 0xd2800007,0xeb0300ff,0x5400026a,0xd280000b,0xeb04017f,0x540000ca,0xb86b784c,0xb86c782c,0xb82b780c,0x9100056b,0x17fffffa,0xeb06017f,0x5400008a,0xb82b781f,0x9100056b,0x17fffffc,0x8b060800,0x8b050821,0x910004e7,0xeb0300ff,0x54fffdeb,0xd65f03c0\n");
static double now(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec*1e9+t.tv_nsec;}
static int cmp(const void*a,const void*b){double d=*(double*)a-*(double*)b;return (d>0)-(d<0);}
int main(void){static float x[1024*512],y[1024*64],z[1024*64];static int32_t c[64];static double m[2][1000];
 long S[][3]={{1,512,32},{16,96,32},{33,512,64},{64,96,64},{64,512,64}};F*f[]={mul,step};
 for(int i=0;i<1024*512;i++)x[i]=i+1;
 for(int s=0;s<5;s++){long n=S[s][0],lx=S[s][1],ly=S[s][2];for(int i=0;i<64;i++)c[i]=(i*37+5)%lx;
  mul(y,x,c,1024,n,lx,ly);step(z,x,c,1024,n,lx,ly);if(memcmp(y,z,4096*ly)){puts("DIFFERENT");return 1;}
  for(int r=0;r<1000;r++)for(int q=0;q<2;q++){int k=(q+r)&1;double t=now();for(int j=0;j<10;j++)f[k](y,x,c,1024,n,lx,ly);m[k][r]=(now()-t)/10;}
  for(int k=0;k<2;k++)qsort(m[k],1000,8,cmp);
  printf("n=%ld ldx=%ld ldy=%ld: mul min %.0f median %.0f ns, step min %.0f median %.0f ns, step/mul %.3f (min) %.3f (median)\n",n,lx,ly,m[0][0],m[0][500],m[1][0],m[1][500],m[1][0]/m[0][0],m[1][500]/m[0][500]);}
}
