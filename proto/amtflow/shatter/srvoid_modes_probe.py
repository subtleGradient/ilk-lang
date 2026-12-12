"""Instrument the native SRVOID force at t=0, before any relaxation."""
from pathlib import Path
import runpy

runpy.run_path("srvoid_build.py")
s = Path("srvoid.c").read_text()
s = s.replace("kick=atoi(argv[8])", "kick=0")
s = s.replace("MAX=48*56", "MAX=96*112").replace("MAX*100", "MAX*160")
s = s.replace("nx!=36 && nx!=48", "nx!=36 && nx!=48 && nx!=72 && nx!=96")
s = s.replace("if(!step) a[i].z=l;", "")
before = s.index("    double previous[MAX]")
s = s[:before] + """
    density();
    int axis=atoi(argv[4]);
    double eps=atof(argv[8]), wave=2*3.141592653589793/L;
    double phase[MAX];
    for(int i=0;i<size;i++){
        Point *p=a+i;
        phase[i]=axis==4 ? wave*atoi(argv[5])*p->y : wave*p->x;
        p->z=log(R[i]);
        if(axis==0 || axis==4) p->x+=eps*cos(phase[i]);
        if(axis==1) p->y+=eps*cos(phase[i]);
        if(axis==2) p->z+=eps*sin(phase[i]);
        if(axis==3 && i==0) p->x+=eps;
    }
""" + s[before:]
s = s[:s.rindex("        for(int i=0;i<size;i++){", 0,
                s.index("            if(step){ a[i].u+="))] + """
        // ax,ay are the incoming (unrelaxed) forces per unit mass.
        double x=0,y=0,z=0;
        for(int i=0;i<size;i++){
            x+=ax[i]*cos(phase[i]);
            y+=ay[i]*cos(phase[i]);
            z+=strain[i]*sin(phase[i]);
        }
        printf("%.17g %.17g %.17g %.17g\\n",
               2*x/size,2*y/size,2*z/size,ax[nx/8]);
    }
    return 0;
}
"""
Path("probe.c").write_text(s)
