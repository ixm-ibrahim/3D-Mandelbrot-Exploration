# python3 tr.py <key>.glsl   ->  <key>.cpp
# The formula's shader text (its start and one iteration) as C++ in 32-bit numbers, so that an ordinary compiler can
# be asked to do to it what a graphics chip's compiler may do. The numbers a path carries are kept local to one
# function, as they are in a shader: a compiler folds two divisions into one only where it sees every use of them.
import re, sys
src = open(sys.argv[1]).read()
st = src[src.index('struct St'):src.index('// b is brought')]
body = src[src.index('void init'):src.index('void finish')]
body = body.replace('void init(vec3 pos,out St s)', 'static void init_(vec3 pos,St& s)').replace('void iterate(inout St s,int i)', 'static void iterate_(St& s,int i)')
code = st + '\n' + body
# every number written in the text is a 32-bit number
code = re.sub(r'(?<![\w.])(\d+\.\d*(?:[eE][-+]?\d+)?|\d+[eE][-+]?\d+|\.\d+(?:[eE][-+]?\d+)?)(?![\w.])', r'\1f', code)
pre = r'''
#include <cmath>
#include <algorithm>
using namespace std;
extern float uNZ; extern int uJulia; extern float uP[64];
struct vec3{float x,y,z;};
struct vec4{float x,y,z,w; vec4(){} vec4(float a):x(a),y(a),z(a),w(a){} vec4(vec3 v,float a):x(v.x),y(v.y),z(v.z),w(a){} vec4(float a,float b,float c,float d):x(a),y(b),z(c),w(d){}};
static inline vec4 operator+(vec4 a,vec4 b){return vec4(a.x+b.x,a.y+b.y,a.z+b.z,a.w+b.w);}
extern vec3 uC;
static inline float atan(float y,float x){return atan2f(y,x);}
static inline float length(vec4 v){return sqrtf(v.x*v.x+v.y*v.y+v.z*v.z+v.w*v.w);}
static inline float pw(float x,float y){float a=fabsf(x),r=a>0.0f?powf(a,y):(y>0.0f?0.0f:1.0f);if(x<0.0f){float n=floorf(y+0.5f);r=fabsf(y-n)<1e-5f?(fmodf(n,2.0f)==0.0f?r:-r):0.0f;}return r;}
static inline float sign(float x){return x>0.0f?1.0f:(x<0.0f?-1.0f:0.0f);}
static inline float clamp(float x,float a,float b){return min(max(x,a),b);}
#ifdef PLAIN
static inline float dv(float a,float b){return a/b;}            // a division as it was written until 1 January 2027
#else
static inline float dv(float a,float b){return a/b+uNZ;}        // as the page writes it: see dv in its shader
#endif
int gRun=0;
'''
post = r'''
extern "C" void f_run(float x,float y,float z,int IT,float*zs){vec3 p;p.x=x;p.y=y;p.z=z;St s;init_(p,s);
  for(int i=0;i<IT;i++){iterate_(s,i);zs[4*i]=s.z.x;zs[4*i+1]=s.z.y;zs[4*i+2]=s.z.z;zs[4*i+3]=s.z.w;}}
'''
open(sys.argv[1].replace('.glsl', '.cpp'), 'w').write(pre + code.replace('int gRun=0;', '') + post)
