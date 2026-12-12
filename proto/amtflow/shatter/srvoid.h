// a.u,a.v denote canonical momentum per unit mass; output is physical velocity.
static Point frame[MAX];

static double gamma_q(int i){
    double q2=a[i].u*a[i].u+a[i].v*a[i].v;
    if(!isfinite(q2)) stop("q squared",i,q2);
    return sqrt(1+q2);
}

static double kinetic(int i){
    return m*(a[i].u*a[i].u+a[i].v*a[i].v)/(gamma_q(i)+1);
}

static double velocity(int i,Point *out){
    double gamma=gamma_q(i);
    *out=a[i];
    out->u/=gamma; out->v/=gamma;
    double s=sqrt(out->u*out->u+out->v*out->v);
    if(!(s<1)) stop("speed",i,s);
    return s;
}

static void save(FILE *f){
    if(!f || fwrite(frame,sizeof(Point),size,f)!=(size_t)size) exit(3);
}
