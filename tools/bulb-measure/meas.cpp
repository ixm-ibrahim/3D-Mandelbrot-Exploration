// tools/bulb-measure/meas.cpp: how wide is a bulb of a formula's Mandelbrot solid, measured three ways through its
// centre. Linked with the formula's own shader text, translated by tools/chip-check/tr.py (see measure.sh).
// A place "stays" when its path stays within 8 of 0 for all rounds, every hidden number counted.
// The bulb's centre is (cx, cy) of the flat picture, turned about the x axis by tiltdeg (0: the flat page,
// 90: the upright page).
// meas <IT> <upfile> ext cx cy tiltdeg         -> half-extents of the stay interval through the bulb centre: axial -,+ ; radial out ; azimuthal -,+
// meas <IT> <upfile> cut cx cy tiltdeg plane half N out.pgm   plane: 0 axial x azimuthal (seen from outside along the radius), 1 radial x azimuthal (seen along x), 2 axial x radial (the page itself)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <cmath>
struct vec3{float x,y,z;};
float uNZ; int uJulia; vec3 uC; float uP[64];
extern "C" { void f_run(float,float,float,int,float*); }
static int IT; static float zs[4*2048];
static bool bad(float x){uint32_t u;memcpy(&u,&x,4);return (u&0x7fffffffu)>0x7f800000u;}
static int stay(double x,double y,double z){
  f_run((float)x,(float)y,(float)z,IT,zs);
  for(int i=0;i<IT;i++){float*o=zs+4*i;float d=o[0]*o[0]+o[1]*o[1]+o[2]*o[2]+o[3]*o[3]; if(bad(d))return 0; if(!(d<=64.0f))return 0;}
  return 1;
}
static double ext(double*C,double*D,double step,double maxd){double t=0;while(t<maxd){t+=step;if(!stay(C[0]+t*D[0],C[1]+t*D[1],C[2]+t*D[2]))return t-step;}return maxd;}
int main(int n,char**v){
  IT=atoi(v[1]); uJulia=0; uC.x=uC.y=uC.z=0; uNZ=-0.0f*(float)n;
  {FILE*f=fopen(v[2],"r");if(f){for(int i=0;i<64;i++)if(fscanf(f,"%f",&uP[i])!=1)break;fclose(f);}}
  double cx=atof(v[4]),cy=atof(v[5]),t=atof(v[6])*M_PI/180;
  double C[3]={cx,cy*cos(t),cy*sin(t)},A[3]={1,0,0},R[3]={0,cos(t),sin(t)},T[3]={0,-sin(t),cos(t)},mA[3]={-1,0,0},mT[3]={0,sin(t),-cos(t)};
  if(!strcmp(v[3],"ext")){
    double st=0.0005;
    printf("in=%d ax-=%.4f ax+=%.4f rad+=%.4f az-=%.4f az+=%.4f\n",stay(C[0],C[1],C[2]),ext(C,mA,st,0.6),ext(C,A,st,0.6),ext(C,R,st,0.6),ext(C,mT,st,0.6),ext(C,T,st,0.6));
  } else {
    int plane=atoi(v[7]); double half=atof(v[8]); int N=atoi(v[9]);
    double *U,*V; if(plane==0){U=A;V=T;} else if(plane==1){U=T;V=R;} else {U=A;V=R;}
    FILE*f=fopen(v[10],"wb"); fprintf(f,"P5\n%d %d\n255\n",N,N);
    for(int j=0;j<N;j++)for(int i=0;i<N;i++){double u=-half+2*half*(i+0.5)/N,w=half-2*half*(j+0.5)/N;
      fputc(stay(C[0]+u*U[0]+w*V[0],C[1]+u*U[1]+w*V[1],C[2]+u*U[2]+w*V[2])?255:0,f);}
    fclose(f);
  }
}
