        for(int i=0;i<size;i++){
            if(step){ a[i].u+=dt*.5*ax[i]; a[i].v+=dt*.5*ay[i]; }
            if(!isfinite(a[i].z)) stop("z",i,a[i].z);
        }
        double pre=0;
        if(step==branch){
            double wave[MAX],mean=0;
            for(int i=0;i<size;i++){
                pre=fmax(pre,velocity(i,&frame[i]));
                wave[i]=sin(2*3.141592653589793*a[i].y/L+.37);
                mean+=wave[i];
            }
            FILE *before=fopen("before","wb");
            save(before);
            if(fclose(before)) return 3;
            mean/=size;
            if(kick) for(int i=0;i<size;i++){
                double dq=kick*.01*(wave[i]-mean), old=kinetic(i);
                a[i].u+=dq;
                work+=kinetic(i)-old;
                impulse+=m*dq;
            }
        }
        double peak=0,tangent=0,vs=1/sqrt(137.036);
        int id=0,above=0,tAbove=0,center=0;
        for(int i=0;i<size;i++){
            double s=velocity(i,&frame[i]);
            K+=kinetic(i);
            px+=m*a[i].u; py+=m*a[i].v;
            if(s>peak){ peak=s; id=i; }
            above+=s>=vs;
            double x=wrap(a[i].x-(shift?.093:0))-L/2.;
            double y=wrap(a[i].y-(shift?.171:0))-L/2.;
            double r=sqrt(x*x+y*y);
            if(r==0){ center++; continue; }
            double vt=fabs(x*frame[i].v-y*frame[i].u)/r;
            if(!isfinite(vt)) stop("tangential speed",i,vt);
            tangent=fmax(tangent,vt);
            tAbove+=vt>=vs;
        }
        if(step%(rate/8)==0) save(f);
        // Store the outgoing half-step speed on its originating row.
        double drift=0,endpoint_loss=loss;
        if(step<end*rate){
            memcpy(prior,a,sizeof(Point)*size);
            for(int i=0;i<size;i++){
                Point *p=a+i;
                double mid=log(R[i])-p->z;
                loss+=m*B*.5*lost*mid*mid;
                p->z+=mid*(1-decay);
                p->u+=dt*.5*bx[i]; p->v+=dt*.5*by[i];
                Point v;
                drift=fmax(drift,velocity(i,&v));
                p->x=wrap(p->x+dt*v.u); p->y=wrap(p->y+dt*v.v);
            }
        }
        printf("%d %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %d %d %.17g %.17g %.17g %.17g %.17g %d %d %d %.17g\n",
               step,K,E,M,endpoint_loss,px,py,work,impulse,peak,id,peak>=1,pre,
               frame[id].x,frame[id].y,drift,tangent,above,tAbove,center,
               m*virial/(2*L*L));
    }
    return fclose(f)!=0 || fflush(stdout)!=0;
}
