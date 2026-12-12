"""Build the SR variant in scratch from the pinned MEMVOID force/checkpoint code."""
from pathlib import Path
import runpy

runpy.run_path("memvoid_check_build.py")
source = Path("memvoid_check.c").read_text()
prefix = source[:source.index("        for(int i=0;i<size;i++){\n            Point *p=a+i;\n            if(step)")]
prefix = prefix.replace(".137:",".093:").replace(".219:",".171:")
prefix = prefix.replace("int main(", '#include "srvoid.h"\nint main(')
prefix = prefix.replace("launch(nx,ny,mode,U,shift);", """launch(nx,ny,mode,U,shift);
    for(int i=0;i<size;i++){
        double v2=a[i].u*a[i].u+a[i].v*a[i].v;
        if(!(v2<1)) stop("launch speed squared",i,v2);
        double invgamma=sqrt(1-v2);
        a[i].u/=invgamma; a[i].v/=invgamma;
    }""")
Path("srvoid.c").write_text(prefix+Path("srvoid_step.inc").read_text())
