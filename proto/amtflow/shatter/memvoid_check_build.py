"""Instrument the pinned MEMVOID translation unit in isolated scratch."""
from pathlib import Path

source = Path("memvoid.c").read_text()


def change(old, new):
    global source
    assert source.count(old)==1, old
    source = source.replace(old, new)


change("L=12,", "L=BOX,")
change("p->x-6-", "p->x-L/2.-")
change("p->y-6-", "p->y-L/2.-")
change("rate=nx==36?", "rate=nx==3*L?")
change("if(argc!=8)", "if(argc!=9)")
change("    for(step=0;step<=end*rate;step++){\n        int sample=step%(rate/2)==0;", r"""
    int kick=atoi(argv[8]), branch=96*rate;
    double work=0,impulse=0;
    if(kick){
        FILE *checkpoint=fopen("../zero/branch","rb");
        if(!checkpoint || fread(a,sizeof(Point),size,checkpoint)!=(size_t)size ||
           fread(prior,sizeof(Point),size,checkpoint)!=(size_t)size ||
           fread(&loss,sizeof(double),1,checkpoint)!=1 || fclose(checkpoint)) return 4;
    }
    for(step=kick?branch:0;step<=end*rate;step++){
        int sample=1;
        // State immediately before the incoming kick, including staggered memory.
        if(step==branch && !kick){
            FILE *checkpoint=fopen("branch","wb");
            if(!checkpoint || fwrite(a,sizeof(Point),size,checkpoint)!=(size_t)size ||
               fwrite(prior,sizeof(Point),size,checkpoint)!=(size_t)size ||
               fwrite(&loss,sizeof(double),1,checkpoint)!=1 || fclose(checkpoint)) return 4;
        }""")
start = source.index('            printf("%.8g')
end = source.index("        if(step==end*rate)", start)
source = source[:start]+r"""
            double pre=0;
            if(step==branch){
                FILE *before=fopen("before","wb");
                if(!before || fwrite(a,sizeof(Point),size,before)!=(size_t)size ||
                   fclose(before)) return 4;
                double mean=0, wave[MAX];
                for(int i=0;i<size;i++){
                    wave[i]=sin(2*3.141592653589793*a[i].y/L+.37);
                    mean+=wave[i];
                    pre=fmax(pre,hypot(a[i].u,a[i].v));
                }
                mean/=size;
                if(kick){
                    K=px=py=0;
                    for(int i=0;i<size;i++){
                        double du=kick*.01*(wave[i]-mean);
                        work+=m*(a[i].u*du+.5*du*du);
                        impulse+=m*du;
                        a[i].u+=du;
                        K+=m*.5*(a[i].u*a[i].u+a[i].v*a[i].v);
                        px+=m*a[i].u; py+=m*a[i].v;
                    }
                }
            }
            double peak2=0;
            int id=0, hits=0;
            for(int i=0;i<size;i++){
                double s=a[i].u*a[i].u+a[i].v*a[i].v;
                if(!isfinite(s)) stop("speed2",i,s);
                if(s>peak2){ peak2=s; id=i; }
                hits+=s>=1;
            }
            printf("%d %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %d %d %.17g %.17g %.17g\n",
                   step,K,E,M,loss,px,py,work,impulse,sqrt(peak2),id,hits,pre,a[id].x,a[id].y);
            if(step%(rate/8)==0 && fwrite(a,sizeof(Point),size,f)!=(size_t)size) return 3;
        }
""" + source[end:]
Path("memvoid_check.c").write_text(source)
