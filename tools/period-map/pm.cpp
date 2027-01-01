// tools/period-map/pm.cpp: which cycle does the run of 0 settle on, place by place, in a formula's Mandelbrot solid.
// Linked with the formula's own shader text, translated by tools/chip-check/tr.py (see map.sh).
// Colours: black = the path leaves (beyond 8 from 0, every hidden number counted); dark grey = it stays and settles
// on nothing up to period 32; blue 1, yellow-green 2, pink 3, teal 4, orange 5, violet 6, green 7, red 8; white = 9 to 32.
// pm <IT> <upfile> round <x> <r0> <r1> <t0> <t1> <W> <H> out.ppm
//      unrolled at one place x along the x axis: across = the angle round the x axis, t0..t1 degrees (0: the flat
//      page, 45: the diagonal, 90: the upright page); up = the distance from the x axis, r0 (bottom) .. r1 (top)
// pm <IT> <upfile> page <tilt> <x0> <x1> <r1> <W> <H> out.ppm
//      the half plane through the x axis at that tilt: across = x0..x1, up = the distance from the x axis, 0..r1
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <cmath>
struct vec3{float x,y,z;};
float uNZ; int uJulia; vec3 uC; float uP[64];
extern "C" { void f_run(float,float,float,int,float*); }
static int IT; static float zs[4*4096];
static bool bad(float x){uint32_t u;memcpy(&u,&x,4);return (u&0x7fffffffu)>0x7f800000u;}
static int per(double x,double y,double z){
  f_run((float)x,(float)y,(float)z,IT,zs);
  for(int i=0;i<IT;i++){float*o=zs+4*i;float d=o[0]*o[0]+o[1]*o[1]+o[2]*o[2]+o[3]*o[3]; if(bad(d))return -1; if(!(d<=64.0f))return -1;}
  float*L=zs+4*(IT-1);
  for(int p=1;p<=32;p++){float*o=zs+4*(IT-1-p);float d=0;for(int k=0;k<4;k++)d+=(o[k]-L[k])*(o[k]-L[k]); if(d<1e-7f)return p;}
  return 0;
}
static const unsigned char COL[][3]={{60,60,60},{100,150,235},{200,230,80},{235,80,200},{70,210,190},{240,170,60},{150,110,230},{120,220,120},{230,120,120},{255,255,255}};
int main(int n,char**v){
  if(n<4){fprintf(stderr,"see the head of pm.cpp\n");return 1;}
  IT=atoi(v[1]); if(IT>4096)IT=4096; uJulia=0; uC.x=uC.y=uC.z=0; uNZ=-0.0f*(float)n;
  {FILE*f=fopen(v[2],"r");if(f){for(int i=0;i<64;i++)if(fscanf(f,"%f",&uP[i])!=1)break;fclose(f);}}
  bool round=!strcmp(v[3],"round"); if(n!=(round?12:11)){fprintf(stderr,"see the head of pm.cpp\n");return 1;}
  double a4=atof(v[4]),a5=atof(v[5]),a6=atof(v[6]),a7=atof(v[7]); double a8=round?atof(v[8]):0;
  int W=atoi(v[round?9:8]),H=atoi(v[round?10:9]); const char*out=v[round?11:10];
  FILE*f=fopen(out,"wb"); fprintf(f,"P6\n%d %d\n255\n",W,H);
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){
    double px,py,pz;
    if(round){double t=(a7+(a8-a7)*(i+0.5)/W)*M_PI/180, r=a6+(a5-a6)*(j+0.5)/H; px=a4;py=r*cos(t);pz=r*sin(t);}
    else {double t=a4*M_PI/180, r=a7*(1-(j+0.5)/H); px=a5+(a6-a5)*(i+0.5)/W; py=r*cos(t); pz=r*sin(t);}
    int p=per(px,py,pz); const unsigned char*c; unsigned char bl[3]={0,0,0};
    if(p<0)c=bl; else if(p==0)c=COL[0]; else if(p<=8)c=COL[p]; else c=COL[9];
    fwrite(c,1,3,f);}
  fclose(f); return 0;
}
