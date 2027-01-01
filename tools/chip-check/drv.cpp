// The driver, always compiled strictly: runs a formula over a grid of places and counts the paths that stay, that
// leave, and that break (a number that is not a number). The hash tells two runs apart place by place.
//   t <julia 0|1> <cx> <cy> <cz> <places a side> <iterations> <flush 0|1> <file of slider numbers>
// flush 1: numbers too small for 32 bits become 0, as on most graphics chips.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <xmmintrin.h>
struct vec3{float x,y,z;};
float uNZ; int uJulia; vec3 uC; float uP[64];
extern "C" { void f_run(float,float,float,int,float*); }
static bool bad(float x){uint32_t u;memcpy(&u,&x,4);return (u&0x7fffffffu)>0x7f800000u;}
int main(int n,char**v){
  if(n<9){fprintf(stderr,"see the top of drv.cpp\n");return 2;}
  uJulia=atoi(v[1]); uC.x=atof(v[2]); uC.y=atof(v[3]); uC.z=atof(v[4]); int N=atoi(v[5]), IT=atoi(v[6]), flush=atoi(v[7]);
  uNZ=-0.0f*(float)n;                     // -0, which the formula's compiler cannot know
  {FILE*f=fopen(v[8],"r");if(f){for(int i=0;i<64;i++)if(fscanf(f,"%f",&uP[i])!=1)break;fclose(f);}}
  if(flush)_mm_setcsr(_mm_getcsr()|0x8040);
  long stay=0,leave=0,broke=0; unsigned long long hash=1469598103934665603ULL;
  float lo=-1.9f,hi=1.9f; static float zs[4*512]; if(IT>512)IT=512;
  for(int a=0;a<N;a++)for(int b=0;b<N;b++)for(int c=0;c<N;c++){
    float x=lo+(hi-lo)*(a+0.37f)/N,y=lo+(hi-lo)*(b+0.41f)/N,z=lo+(hi-lo)*(c+0.43f)/N;
    f_run(x,y,z,IT,zs); int st=0;
    for(int i=0;i<IT;i++){float*o=zs+4*i;float d=o[0]*o[0]+o[1]*o[1]+o[2]*o[2]+o[3]*o[3];
      if(bad(d)){st=2;break;} if(!(d<=64.0f)){st=1;break;}}
    if(st==0)stay++;else if(st==1)leave++;else broke++;
    hash=(hash^(unsigned)st)*1099511628211ULL;
  }
  printf("%ld/%ld/%04llx",stay,broke,hash>>48);
}
