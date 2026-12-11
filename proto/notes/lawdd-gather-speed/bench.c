/* cycles per row (at 4.4 GHz) and totals, C99 against variants.S. On cake, from the repository root:
   tools/ilk-remote cake -- bash proto/notes/lawdd-gather-speed/run.sh   */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
typedef void F(float*,const float*,const int32_t*,long,long,long,long);
F c99,C_bot_copy2,D_bot2_copy2,F_bot2_copy4,G_D_nomul;
#define K 5
static F*f[]={c99,C_bot_copy2,D_bot2_copy2,F_bot2_copy4,G_D_nomul}; static const char*nm[]={"c99","C","D","F","G"};
static double now(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec*1e9+t.tv_nsec;}
int main(void){
 float*x=malloc(4*1024*512),*y=malloc(4*1024*64),*w=malloc(4*1024*64);int32_t c[64];for(int i=0;i<1024*512;i++)x[i]=i+1;
 for(int pass=0;pass<2;pass++){long lx=pass?512:96;double tot[K]={0},worst[K]={0};int wn[K]={0},slow[K]={0};for(int i=0;i<64;i++)c[i]=(i*37+5)%lx;
 for(long n=1;n<=64;n++){long ly=(n+31)&~31;double m[K];for(int k=0;k<K;k++)m[k]=1e18;
  c99(w,x,c,1024,n,lx,ly);for(int k=1;k<K;k++){memset(y,255,4*1024*64);f[k](y,x,c,1024,n,lx,ly);if(memcmp(y,w,4*1024*ly))printf("%s WRONG\n",nm[k]);}
  for(int r=0;r<250;r++)for(int k=0;k<K;k++){double t=now();for(int q=0;q<20;q++)f[k](y,x,c,1024,n,lx,ly);t=(now()-t)/20;if(t<m[k])m[k]=t;}
  printf("%ld %ld:",lx,n);for(int k=0;k<K;k++)printf(" %.1f",m[k]/1024*4.4);puts("");for(int k=0;k<K;k++){tot[k]+=m[k];double r=m[k]/m[0];if(r>worst[k])worst[k]=r,wn[k]=n;slow[k]+=r>1.03;}}
 for(int k=0;k<K;k++)printf("ldx=%ld %s: sum over n=1..64 %.0f us (%.3fx), worst %.2fx at n=%d, >1.03x at %d of 64\n",lx,nm[k],tot[k]/1e3,tot[k]/tot[0],worst[k],wn[k],slow[k]);}
}
