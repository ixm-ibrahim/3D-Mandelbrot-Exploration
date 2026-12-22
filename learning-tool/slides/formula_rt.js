// formula_rt.js : formula.py's formula worked out on the graphics card, ray by ray (WebGL 2). formula_page.py puts
// this file into its page. Nothing of a fractal is stored but what the formula itself takes from c: c, the three
// measures L, A, q, the spine's places, the four lines that part the middle bulb from what hangs on its ends, and
// by how much the page across is opened. So the picture has no grid: it is worked out anew for every view, as fine
// as the view is.
//
// HOW A PICTURE IS MADE. A ray is followed from the eye through each point of the picture until it comes to a point
// the formula keeps (kept(), the same step as formula.kept, _kept_piece and _kept_bent). The formula says "kept" or "not
// kept" and nothing of how far the kept points are, so a ray can only be walked: one step is as long as one point
// of the picture is wide there. To walk it only where something is:
//   1. THE BOXES. The view is cut into boxes: TX by TY across the picture, GD deep, each as deep as the one before
//      times a fixed number (the far ones are as much larger as they look smaller). In each the formula is asked at
//      4 * ND places. A box is "on" if it or a box next to it holds a kept place.
//   2. THE WALK. A ray jumps over the boxes that are not on and walks the others. Where it meets a kept point, the
//      place between its last two steps is halved seven times.
//   3. THE PICTURE. The surface is lit by the direction it faces, taken from the depths of the neighbouring points.
// First a coarse picture (a quarter of the points each way) is made, at once; then the fine one, a part each frame.
// A part of the shape thinner than a box's samples lie apart (about 3 points of the picture) AND further than one
// box from anything else can be missed.
//
// THE NUMBERS ARE SINGLE PRECISION (7 digits): the view cannot be made smaller than about 1/2000 of the whole.
//
//     RT.init(canvas, onState) -> true if the browser can do it
//     RT.show(key, data)       the fractal: data as formula_page.rt() makes it, or as formula_c.js makes it for a c typed into the page
//     RT.forget(key)           what was made for a fractal is given back
//     RT.start(), RT.stop()    the picture is kept up to date / left alone
//     RT.turn(on)              step 1 lays a point down by a quarter turn (the rule), or by a mirror (formula.FOLD)
//     RT.version(v)            2: version 1 with the point's twin below the flat page followed too, a point kept only if both are (the version 2 candidate); 21 to 24: one square of space for every c, c a point of space (RT.height: its height): the quaternion's, four pages, both angles doubled, two flat squares; 8: the unswirl warp (unswirl.kept; a fractal with no twist: version 6; a twist and no table: version 7); 7: the rule; 6: formula.version(6); 5: step 2 part B's at the length of a square, no quarter for one bulb alone; 4: step 2 as part B has it; 1: as version 1 had it
//     RT.colour(n)             what a point is coloured by: 0 nothing, 1 its bulb, 2 the page it is laid down beside, 3 how near its path comes to 0
//     RT.axes(on)              the three lines through 0 and the grid of the flat page are drawn
//     RT.cut(plane, lim, n, frame)   -> n*n bytes, a cut through 0 as formula.cut makes it (formula_page.py --check)
//     RT.dump(every)           how far each ray of the fine picture came and how it ended (the same check)
const RT = (function () {
"use strict";
const VS = `#version 300 es
void main(){vec2 p=vec2(float((gl_VertexID<<1)&2),float(gl_VertexID&2));gl_Position=vec4(p*2.0-1.0,0.0,1.0);}`;
const HEAD = `#version 300 es
precision highp float;precision highp int;precision highp sampler2D;
`;
// ---------------------------------------------------------------- the formula (formula.py: fold, lay, opened, far, kept, _kept_piece, _kept_bent, Chart, Piece)
const FORMULA = `
uniform vec2 uC,uE;                 // c; the direction of a straight spine
uniform float uL,uA,uCo,uSi;        // the spine's length from 0 to the root, the arm's reach, cos and sin of 180/q degrees
uniform float uReach,uHalf,uLong,uDs,uM;   // the bent spine: where it is looked up, its half and whole length, how far its places lie apart, the side of the table of nearest places
uniform int uN;                     // how many places the bent spine has
uniform bool uHasL,uHasA,uBent,uLine;      // uLine: a quarter is made beyond an end too (a straight spine, q even)
uniform sampler2D uSpine,uIdx;      // the bent spine's places; for a place of the plane, the number of the spine's nearest place
uniform sampler2D uPiece;           // the plane cut by the partings (formula.Piece): red beyond an end of the spine, green beyond an end of the arm
uniform bool uPieceOn;              // a quarter ends at the partings (formula._kept_piece)
uniform float uPLim,uSame;          // how far uPiece reaches from 0; how near a place must be measured back (formula.SAME)
uniform vec2 uArm0,uArmN,uOpen;     // the spine's place at 0 and the direction to its left there; by how many degrees the page across is opened (formula.opening)
uniform float uOpenA[65],uOpenB[65],uOpenK;    // the same for every distance from 0 (formula.Opening.a, .b), and how many of its parts a distance of 1 is

vec2 spineAt(float s){float f=clamp(s,0.0,uLong)/uDs;int i=min(int(floor(f)),uN-2);
  return mix(texelFetch(uSpine,ivec2(i,0),0).xy,texelFetch(uSpine,ivec2(i+1,0),0).xy,f-float(i));}
// Chart.of: how far along the spine from 0 (towards the root +), how far to its left, and whether not beyond an end
void chartOf(vec2 p,out float x,out float y,out bool ok){
  ivec2 ij=clamp(ivec2(floor((p+uReach)/(2.0*uReach)*uM)),ivec2(0),ivec2(int(uM)-1));vec4 q=texelFetch(uIdx,ij,0);
  int i0=int(q.r*255.0+0.5)+256*int(q.g*255.0+0.5);int a0=clamp(i0-3,0,uN-7);
  vec2 v0=texelFetch(uSpine,ivec2(a0,0),0).xy;float best=1e30,bt=0.0,bd=0.0;int bk=a0;
  for(int k=0;k<6;k++){vec2 v1=texelFetch(uSpine,ivec2(a0+k+1,0),0).xy;vec2 e=v1-v0;float t=clamp(dot(p-v0,e)/dot(e,e),0.0,1.0);
    vec2 off=p-v0-t*e;float d=length(off);if(d<best){best=d;bk=a0+k;bt=t;bd=(e.x*off.y-e.y*off.x>=0.0)?d:-d;}v0=v1;}
  x=(float(bk)+bt)*uDs-uHalf;y=bd;ok=!(bk==0&&bt<=0.0)&&!(bk==uN-2&&bt>=1.0);}
// Chart.at: the spine's place x along it, and the direction to its left there
void chartAt(float x,out vec2 at,out vec2 left){float s=clamp(x+uHalf,0.0,uLong),g=3.0*uDs;at=spineAt(s);
  vec2 d=spineAt(min(s+g,uLong))-spineAt(max(s-g,0.0));left=vec2(-d.y,d.x)/max(length(d),1e-30);}
// formula.opened: a point laid down from beside the page across, with the quarter opened. The angle and the turn are
// worked out by series that are right to the last digit of a single-precision number: a graphics card's own atan,
// sin and cos need not be, and at 60 times as large a ten-thousandth of a degree is a point of the picture.
vec2 opened(vec3 p){float a=abs(p.x),b=abs(p.y),hi=max(a,b);if(hi==0.0)return p.xy;
  float u=min(a,b)/hi;bool big=u>0.41421356;float v=big?(1.0-u)/(1.0+u):u,s=v*v;
  float th=v*(1.0+s*(-1.0/3.0+s*(0.2+s*(-1.0/7.0+s*(1.0/9.0+s*(-1.0/11.0+s*(1.0/13.0-s/15.0)))))));if(big)th=0.78539816-th;
  float t=((a<=b)?th:1.57079633-th)/0.78539816,f=clamp(1.0-abs(p.z)/max(a,1e-30),0.0,1.0);            // t: the angle from the arm, in eighths of a turn
  float w=clamp(sqrt(a*a+b*b)*uOpenK,0.0,64.0);int i=int(min(w,63.0));w-=float(i);
  float dl=radians((p.x*p.y>0.0)?mix(uOpenA[i],uOpenA[i+1],w):mix(uOpenB[i],uOpenB[i+1],w))*f*t*t*(3.0-2.0*t),q=dl*dl;
  float sn=dl*(1.0+q*(-1.0/6.0+q*(1.0/120.0+q*(-1.0/5040.0+q/362880.0)))),cs=1.0+q*(-0.5+q*(1.0/24.0+q*(-1.0/720.0+q/40320.0)));
  return vec2(sign(p.x)*(a*cs-b*sn),sign(p.y)*(b*cs+a*sn));}
uniform bool uTurn;                 // step 1 lays a point down by a quarter turn (the rule before); else by the mirror in the plane its cell shares with the next
uniform bool uAbsH;                 // formula.SIZE: after step 2 the height is a size, never negative (the rule); false: it keeps its sign (version 1)
uniform float uSide;                // formula.SIDE: -1 (a point near the upright is laid onto the same side of the arm as a point near the arm), 1 (version 1)
uniform bool uRound;                // formula.ROUND: step 2's point is given the length |p|*|p| (version 5)
uniform bool uSphere;               // formula.sphere: step 2 is the square of the sphere (version 6)
uniform bool uTop;                  // formula.TOP: beside the page across, nearer the upright than the arm, only the point's own place must lie beyond no end (version 6)
uniform bool uFam;                  // formula.FAMILY: c has a twist. uC is its partner, whose lines these are, and step 2 adds the c of its family at the point's weight (version 7)
uniform vec2 uCw[33];               // formula.family: the c's of the family, the weight from -1 to 1 in equal parts
uniform bool uLone;                 // formula.LONE: one bulb alone, or no cycle: no quarter is made
uniform sampler2D uWarp;            // unswirl.table: for a place of c's own plane, how far off the place of its partner's plane lies that the warp carries onto it
uniform bool uWarpOn;               // the rule "unswirl warp": a point's flat place is carried to the partner's plane, at every height alike, and the partner's own rule (version 6) is asked there
uniform vec4 uWBox;                 // the table's first place; how many of its places a distance of 1 is, along x and along y
uniform ivec2 uWSize;               // how many places the table has along x and along y
uniform vec2 uWc;                   // c itself (uC is its partner)
// unswirl.Warp: the table read between its places by straight lines (outside the table a place stays); its nearest place's shift; is a place on the table
bool wIn(vec2 z){vec2 g=(z-uWBox.xy)*uWBox.zw,top=vec2(uWSize)-1.0;return g.x>=0.0&&g.y>=0.0&&g.x<=top.x&&g.y<=top.y;}
vec2 wRead(vec2 z){if(!wIn(z))return z;vec2 g=(z-uWBox.xy)*uWBox.zw,top=vec2(uWSize)-1.0;ivec2 i=ivec2(min(g,top-1.0));vec2 f=g-vec2(i);
  vec2 a=texelFetch(uWarp,i,0).xy,b=texelFetch(uWarp,i+ivec2(1,0),0).xy,c=texelFetch(uWarp,i+ivec2(0,1),0).xy,d=texelFetch(uWarp,i+ivec2(1,1),0).xy;
  return z+mix(mix(a,b,f.x),mix(c,d,f.x),f.y);}
vec2 wFar(vec2 z){vec2 d=uWc-uC;float n=max(dot(z,z),1e-30);return z+0.5*vec2(d.x*z.x+d.y*z.y,d.y*z.x-d.x*z.y)/n;}          // the shift far out: (c - c0) / 2z
vec2 wBeside(vec2 z){if(!wIn(z))return wFar(z);vec2 g=(z-uWBox.xy)*uWBox.zw;return z+texelFetch(uWarp,ivec2(floor(g+0.5)),0).xy;}
vec2 root(vec2 a){float r=length(a);vec2 s=vec2(sqrt(max(0.5*(r+a.x),0.0)),sqrt(max(0.5*(r-a.x),0.0)));return a.y<0.0?vec2(s.x,-s.y):s;}
// unswirl.Warp called: the place is followed forward under c to where the table reads true, read there, and taken back under the partner
vec2 unswirl(vec2 z0){vec2 zs[49];zs[0]=z0;vec2 z=z0;float lg=0.0,best=wIn(z0)?0.0:-1e30;int at=0;bool left=false;
  for(int k=0;k<48;k++){lg+=log(max(2.0*length(z),1e-30));z=vec2(z.x*z.x-z.y*z.y,2.0*z.x*z.y)+uWc;zs[k+1]=z;
    if(dot(z,z)>16.0){left=true;at=k+1;break;}
    if(wIn(z)&&lg>best){best=lg;at=k+1;}}
  vec2 w=left?wFar(zs[at]):wRead(zs[at]);
  for(int k=at-1;k>=0;k--){vec2 r=root(w-uC);w=dot(r,wBeside(zs[k]))>=0.0?r:-r;}
  return w;}
uniform int uSq3;uniform bool uSym;uniform float uCh;  // one square of space for every c, and c a point of space (uC and its height uCh): 1 quaternion, 2 four pages, 3 both angles doubled, 4 two flat squares
uniform bool uMand;                 // the point of space is c itself, and 0 is followed (the Mandelbrot solid: step 2 alone, the height with its sign)
uniform int uTint;                  // what a point is coloured by (tint): 0 nothing, 1 its bulb, 2 the page it is laid down beside, 3 how near its path comes to 0
uint gHash;int gFirst;float gTrap;int gPer;
float sg(float v){return v<0.0?-1.0:1.0;}
// formula.far: step 2 without c
vec3 sq(vec2 w,float h,bool size){
  if(uSphere){float r2=dot(w,w),h2=h*h,p2=r2+h2,den=p2+h2;if(den==0.0)return vec3(0.0);float k=p2/den;return vec3((w.x*w.x-w.y*w.y)*k,2.0*w.x*w.y*k,2.0*(size?abs(h):h)*sqrt(p2)*k);}
  float r=length(w),d=(size?abs(h):h)*(2.0*r+abs(h));vec3 s=vec3(w.x*w.x-w.y*w.y,2.0*w.x*w.y,d);
  if(uRound&&h!=0.0){float n=sqrt(r*r*r*r+d*d);if(n>0.0)s*=(r*r+h*h)/n;}return s;}
// formula._laid: the point laid down from beside the upright page (xz), or the page across (near the arm; else near the upright)
vec3 laid(vec3 p,bool xz,bool arm){float x=p.x,y=p.y,h=p.z,a=abs(x),b=abs(y),d=abs(h);
  if(uTurn)return xz?vec3(x,-h,y):(arm?vec3(h,y,-x):vec3(uSide*y,-h,-uSide*x));
  return xz?vec3(x,sg(y)*d,sg(h)*b):(arm?vec3(sg(x)*d,y,sg(h)*a):vec3(sg(x)*b,sg(y)*d,sg(h)*a));}
// formula.lay: step 1 without its ends -> 0: the flat page (the point stays), 1: the upright page, 2: the page across
int lay(inout vec3 p){float a=abs(p.x),b=abs(p.y),d=abs(p.z);
  if((d<=a)&&(d<=b))return 0;if(b<=a){p=laid(p,true,false);return 1;}
  p=laid(p,false,b>=d);if(uOpen!=vec2(0.0))p.xy=opened(p);return 2;}
// formula.Piece.beyond: the place lies beyond an end of the spine (arm: beyond any of the four ends)
bool beyond(vec2 p,bool arm){vec4 t=textureLod(uPiece,vec2(p.x+uPLim,uPLim-p.y)/(2.0*uPLim),0.0);return t.r>0.5||(arm&&t.g>0.5);}
// step 1 (fold) -> 0: the point stays, 1: it is laid down, 2: laid down beyond a line's end, to stand up again after step 2
int fold(inout vec3 p){
  float x=p.x,y=p.y,h=p.z,a=abs(x),b=abs(y),d=abs(h);
  bool fl=(d<=a)&&(d<=b);bool xz=!fl&&(b<=a);bool yz=!fl&&!xz;bool arm=yz&&(b>=d);bool upr=yz&&!arm;bool on=false;
  if(uHasL){float rr=sqrt(y*y+h*h);bool far=uLine&&(a>=uL)&&(rr*uCo<=(a-uL)*uSi);on=xz&&far;xz=xz&&(((a<uL)&&(rr*uCo<=(uL-a)*uSi))||far);}
  if(uHasA){float rr=sqrt(x*x+h*h);bool far=uLine&&(b>=uA)&&(rr*uCo<=(b-uA)*uSi);on=on||(arm&&far);arm=arm&&(((b<uA)&&(rr*uCo<=(uA-b)*uSi))||far);
    rr=sqrt(x*x+y*y);upr=upr&&(((d<uA)&&(rr*uCo<=(uA-d)*uSi))||(uLine&&(d>=uA)&&(rr*uCo<=(d-uA)*uSi)));}
  if(!(xz||arm||upr))return 0;
  p=laid(p,xz,arm);if((arm||upr)&&uOpen!=vec2(0.0))p.xy=opened(p);return on?2:1;}
// which piece of the plane a flat place lies in: 0 the middle bulb's, 1 2 beyond the spine's two ends, 3 4 beyond the arm's
int piece(vec2 z){
  if(uPieceOn){if(dot(z,z)>=uPLim*uPLim)return 5;vec4 t=textureLod(uPiece,vec2(z.x+uPLim,uPLim-z.y)/(2.0*uPLim),0.0);vec2 dir=vec2(uArmN.y,-uArmN.x);
    if(t.r>0.5)return dot(z-uArm0,dir)>=0.0?1:2;if(t.g>0.5)return dot(z-uArm0,uArmN)>=0.0?3:4;return 0;}
  vec2 w=vec2(z.x*uE.x+z.y*uE.y,z.y*uE.x-z.x*uE.y);
  if(uHasL&&abs(w.x)>uL)return w.x>0.0?1:2;if(uHasA&&abs(w.y)>uA)return w.y>0.0?3:4;return 0;}
// the page a point stands beside: 0 the flat page, 1 the upright page, 2 the page across
int pageOf(vec3 w){float a=abs(w.x),b=abs(w.y),d=abs(w.z);return (d<=a&&d<=b)?0:(b<=a?1:2);}
void note(int i,vec2 z,float h){if(uTint>0){if(i<14)gHash=(gHash^uint(piece(z)))*16777619u;gTrap=min(gTrap,dot(z,z)+h*h);}}
// formula.weigh: by how much a point's weight is multiplied where it is laid down (r: how far off its page it stands, over its height)
float weigh(float r){r=clamp(r,-1.0,1.0);return r*(3.0-r*r)*0.5;}
// the c that step 2 adds for a point of weight w (formula.family)
vec2 cOf(float w){if(!uFam)return uC;float f=clamp((w+1.0)*16.0,0.0,32.0);int i=int(min(f,31.0));return mix(uCw[i],uCw[i+1],f-float(i));}
// a point of space (the fractal's own plane, height) -> kept after so many steps
// ---- squares of space: |p| is squared by each, and on the flat page each is z z
vec2 cm(vec2 a,vec2 b){return vec2(a.x*b.x-a.y*b.y,a.x*b.y+a.y*b.x);}
// the quaternion's square, kept to (1, i, j): the angle from the real line is doubled, the place round the real line stays
vec3 sqQ(vec3 p){return vec3(p.x*p.x-p.y*p.y-p.z*p.z,2.0*p.x*p.y,2.0*p.x*p.z);}
// both angles of the ball doubled: round the line straight up, and up from the flat page
vec3 sqB(vec3 p){float ro2=dot(p.xy,p.xy);if(ro2==0.0)return vec3(-p.z*p.z,0.0,0.0);float k=(ro2-p.z*p.z)/ro2;
  return vec3(k*(p.x*p.x-p.y*p.y),k*2.0*p.x*p.y,2.0*sqrt(ro2)*p.z);}
// four pages through the real line (flat, upright and the two between): on the flat and the upright page z z, between them without a tear.
// A direction is the number zeta = tan(half the angle from the real line) e^(i place round it); it goes to 2 zeta / (1 - zeta^4), once its
// length s is set so that the pages come out as z z:  2 s / (1 - s^4) = tan(the angle).
vec3 sqF(vec3 p){float r2=dot(p,p),ro=length(p.yz);if(r2==0.0)return vec3(0.0);float r=sqrt(r2);if(ro<1e-7*r)return vec3(r2,0.0,0.0);
  vec2 e=p.yz/ro,e2=cm(e,e),e4=cm(e2,e2),N,D;float t=ro/(r+abs(p.x)),k=1.0-t*t,s,ka;
  if(p.x>=0.0){s=t;for(int i=0;i<6;i++){float s3=s*s*s;s-=(s*k-t*(1.0-s3*s))/(k+4.0*t*s3);}
    float s4=s*s*s*s;ka=t*((1.0-s4)*(1.0-s4)+4.0*s*s)/((1.0+3.0*s4)*s*(1.0+t*t));}
  else{s=pow(t,1.0/3.0);for(int i=0;i<6;i++){float s2=s*s;s-=(s2*s*k-t*(1.0-s2*s2))/(3.0*s2*k+4.0*t*s2*s);}
    float s4=s*s*s*s;ka=t*((1.0-s4)*(1.0-s4)+4.0*s4*s*s)/(s*s*s*(s4+3.0)*(1.0+t*t));}
  // beside a page the place round the real line is drawn towards the page or away from it (ka), so that the square stretches as much across the page as along it
  float dl=(ka-1.0)*e4.y*0.25;e=cm(e,vec2(cos(dl),sin(dl)));e2=cm(e,e);e4=cm(e2,e2);
  if(p.x>=0.0){N=2.0*s*e;D=vec2(1.0,0.0)-s*s*s*s*e4;}
  else{vec2 e3=cm(e2,e);N=2.0*s*s*s*vec2(e3.x,-e3.y);D=s*s*s*s*vec2(e4.x,-e4.y)-vec2(1.0,0.0);}
  float a=dot(N,N),b=dot(D,D);return r2*vec3(b-a,2.0*cm(N,vec2(D.x,-D.y)))/(a+b);}
vec3 sq3(vec3 p){if(uSq3==5){vec3 s=sqF(vec3(p.x*uE.x+p.y*uE.y,p.y*uE.x-p.x*uE.y,p.z));vec2 e2=cm(uE,uE);return vec3(cm(s.xy,e2),s.z);}          // (5: the four pages stand on the spine, not on the real line)
  return uSq3==1?sqQ(p):(uSq3==3?sqB(p):sqF(p));}
bool kept1(vec3 q,int rounds){
  if(uSq3==4){vec3 c=uMand?q:vec3(uC,uCh);vec2 a=uMand?vec2(0.0):vec2(q.x,q.y-q.z),b=uMand?vec2(0.0):vec2(q.x,q.y+q.z),ca=vec2(c.x,c.y-c.z),cb=vec2(c.x,c.y+c.z);
    for(int i=0;i<rounds;i++){a=cm(a,a)+ca;b=cm(b,b)+cb;float d=max(dot(a,a),dot(b,b));if(uTint>0)gTrap=min(gTrap,d);if(!(d<16.0))return false;}return true;}
  if(uSq3>0){vec3 p=uMand?vec3(0.0):q,c=uMand?q:vec3(uC,uCh);
    for(int i=0;i<rounds;i++){p=sq3(p)+c;float d=dot(p,p);if(uTint>0)gTrap=min(gTrap,d);if(!(d<16.0))return false;}return true;}
  vec2 z=q.xy;float h=q.z;float u=1.0;vec2 e2=vec2(uE.x*uE.x-uE.y*uE.y,2.0*uE.x*uE.y);
  if(uMand){z=vec2(0.0);h=0.0;
    for(int i=0;i<rounds;i++){vec3 s=sq(z,h,false);z=s.xy+q.xy;h=s.z+q.z;if(uTint>0)gTrap=min(gTrap,dot(z,z)+h*h);if(!(dot(z,z)+h*h<16.0))return false;}
    if(uTint==1){vec3 a=vec3(z,h);for(int i=1;i<=24;i++){vec3 s=sq(z,h,false);z=s.xy+q.xy;h=s.z+q.z;vec3 d=vec3(z,h)-a;if(dot(d,d)<1e-6){gPer=i;break;}}}
    return true;}
  if(uWarpOn)z=unswirl(z);
  for(int i=0;i<rounds;i++){
    if(uPieceOn){
      if(h!=0.0&&dot(z,z)<uPLim*uPLim){float x,y;bool ok;chartOf(z,x,y,ok);vec3 w=vec3(x,y,h);int m=lay(w);int was=gFirst;
        if(ok&&m>0&&abs(w.x)<uL){vec2 at,left;chartAt(w.x,at,left);bool arm=(m==2);vec2 to=at+w.y*left,fr=arm?uArm0+w.y*uArmN:at;
          float x3,y3;bool o3;chartOf(to,x3,y3,o3);
          if(dot(to,to)<uPLim*uPLim&&abs(x3-w.x)<uSame&&abs(y3-w.y)<uSame&&!(beyond(z,arm)||beyond(fr+(to-fr)/3.0,false)||beyond(fr+(to-fr)*(2.0/3.0),false)||beyond(to,false)||(arm&&(!uTop||abs(y)>=abs(h))&&(beyond(fr+(to-fr)/3.0,true)||beyond(fr+(to-fr)*(2.0/3.0),true)||beyond(to,true))))){if(uFam)u*=weigh(m==1?-y/h:x/h);z=to;h=w.z;if(was==0)gFirst=m;}}}
      note(i,z,h);vec3 s=sq(z,h,uAbsH);z=s.xy+cOf(u);h=s.z;
    }else if(uBent){
      if(dot(z,z)<uReach*uReach){float x,y;bool ok;chartOf(z,x,y,ok);vec3 w=vec3(x,y,h);int pg=pageOf(w);int m=fold(w);
        if(ok&&m>0&&abs(w.x)<uL){vec2 at,left;chartAt(w.x,at,left);if(uFam)u*=weigh(pg==1?-y/h:x/h);z=at+w.y*left;h=w.z;if(gFirst==0)gFirst=pg;}}
      note(i,z,h);vec3 s=sq(z,h,uAbsH);z=s.xy+cOf(u);h=s.z;
    }else{
      vec3 w=vec3(z.x*uE.x+z.y*uE.y,z.y*uE.x-z.x*uE.y,h);vec3 w0=w;int pg=pageOf(w);int m=uLone?0:fold(w);if(m>0&&gFirst==0)gFirst=pg;if(uFam&&m==1)u*=weigh(pg==1?-w0.y/w0.z:w0.x/w0.z);
      note(i,vec2(w.x*uE.x-w.y*uE.y,w.x*uE.y+w.y*uE.x),w.z);
      vec3 s=sq(w.xy,w.z,uAbsH);if(m==2)s=uTurn?vec3(s.x,s.z,-s.y):vec3(s.x,sg(s.y)*abs(s.z),sg(s.z)*abs(s.y));
      z=vec2(s.x*e2.x-s.y*e2.y,s.x*e2.y+s.y*e2.x)+cOf(u);h=s.z;}
    if(!(dot(z,z)+h*h<16.0))return false;}
  return true;}
// uSym (the version 2 candidate): the point's twin below the flat page, (x, y, -h), is followed by the same rule, and the point is kept only if both
// are. Step 1 lays a point above the page onto one side of the spine and its twin onto the other: the two flat points the Mandelbulb squares together.
bool kept(vec3 q,int rounds){int n=(uSym&&!uMand&&q.z!=0.0)?2:1;          // (one call of kept1, in a loop: a second call would be a second copy of the whole rule in every program)
  for(int k=0;k<n;k++){vec3 p=q;if(k+1<n)p.z=-p.z;gHash=2166136261u;gFirst=0;gTrap=1e30;gPer=0;if(!kept1(p,rounds))return false;}          // the twin first: what the point itself is coloured by stays
  return true;}
// what a kept point is coloured by -> its colour before the light
vec3 hue(float t){return 0.55+0.45*cos(6.2831853*(t+vec3(0.0,0.33,0.67)));}
vec3 tint(vec3 q,int rounds){gHash=2166136261u;gFirst=0;gTrap=1e30;gPer=0;kept(q,rounds);
  if(uTint==1){if(uMand)return gPer==0?vec3(0.62):hue(float(gPer)*0.381966);gHash^=gHash>>15;gHash*=2246822519u;gHash^=gHash>>13;return hue(float(gHash>>8)/16777216.0);}
  if(uTint==2)return gFirst==0?vec3(0.80,0.77,0.70):(gFirst==1?vec3(0.36,0.58,0.86):vec3(0.90,0.56,0.30));
  return hue(0.62*sqrt(gTrap));}
`;
// ---------------------------------------------------------------- the eye, and the boxes the view is cut into
const EYE = `
uniform vec3 uCam,uRight,uUp,uFwd,uBoxMin,uBoxMax;uniform float uTanX,uTanY,uTn,uTf,uLog;
uniform ivec4 uG;                   // boxes across, boxes up, boxes deep, and how many layers lie side by side in the table
vec3 rayDir(vec2 uv){return normalize(uFwd+uRight*(uv.x*uTanX)+uUp*(uv.y*uTanY));}
vec2 span(vec3 rd){vec3 r=mix(rd,vec3(1e-9),lessThan(abs(rd),vec3(1e-9)));vec3 a=(uBoxMin-uCam)/r,b=(uBoxMax-uCam)/r;vec3 lo=min(a,b),hi=max(a,b);
  return vec2(max(max(max(lo.x,lo.y),lo.z),uTn),min(min(min(hi.x,hi.y),hi.z),uTf));}
`;
const FS = {
  // the number of the spine's nearest place, for every place of the square the spine is looked up in
  idx: HEAD + `uniform sampler2D uSpine;uniform int uN;uniform float uReach,uM;out vec4 o;
void main(){vec2 p=(gl_FragCoord.xy/uM*2.0-1.0)*uReach;float best=1e30;int bi=0;
  for(int i=0;i<uN;i++){vec2 v=texelFetch(uSpine,ivec2(i,0),0).xy-p;float d=dot(v,v);if(d<best){best=d;bi=i;}}
  o=vec4(float(bi%256)/255.0,float(bi/256)/255.0,0.0,1.0);}`,
  // a box holds a kept place
  occ: HEAD + FORMULA + EYE + `uniform int uRounds,uND;out vec4 o;
const vec2 OFF[4]=vec2[4](vec2(.125,.625),vec2(.375,.125),vec2(.625,.875),vec2(.875,.375));
void main(){ivec2 fc=ivec2(gl_FragCoord.xy);ivec2 tile=fc/uG.xy;ivec2 cell=fc-tile*uG.xy;int k=tile.x+tile.y*uG.w;float hit=0.0;
  if(k<uG.z){for(int m=0;m<uND&&hit==0.0;m++){float t=uTn*exp((float(k)+(float(m)+0.5)/float(uND))*uLog);
    for(int s=0;s<4;s++){vec2 q=OFF[s];if((m&1)==1)q.x=1.0-q.x;vec3 rd=rayDir((vec2(cell)+q)/vec2(uG.xy)*2.0-1.0);vec2 sp=span(rd);
      if(t<sp.x||t>sp.y)continue;if(kept(uCam+rd*t,uRounds)){hit=1.0;break;}}}}
  o=vec4(hit,0.0,0.0,1.0);}`,
  // ... or a box next to it does
  dil: HEAD + `uniform sampler2D uOcc;uniform ivec4 uG;out vec4 o;
float occ(ivec3 c){if(any(lessThan(c,ivec3(0)))||any(greaterThanEqual(c,uG.xyz)))return 0.0;return texelFetch(uOcc,ivec2(c.x+(c.z%uG.w)*uG.x,c.y+(c.z/uG.w)*uG.y),0).r;}
void main(){ivec2 fc=ivec2(gl_FragCoord.xy);ivec2 tile=fc/uG.xy;ivec3 c=ivec3(fc-tile*uG.xy,tile.x+tile.y*uG.w);float a=0.0;
  if(c.z<uG.z)for(int dz=-1;dz<=1;dz++)for(int dy=-1;dy<=1;dy++)for(int dx=-1;dx<=1;dx++)a=max(a,occ(c+ivec3(dx,dy,dz)));
  o=vec4(a,0.0,0.0,1.0);}`,
  // the walk. A point of the picture holds: how far its ray has come, 0 walking / 1 met / 2 through, its last place not kept, whether it has one
  march: HEAD + FORMULA + EYE + `uniform sampler2D uState,uGrid;uniform vec2 uRes;uniform float uPix,uMin;uniform int uRounds,uSteps;uniform bool uInit;out vec4 o;
bool on(ivec2 ij,int k){return texelFetch(uGrid,ivec2(ij.x+(k%uG.w)*uG.x,ij.y+(k/uG.w)*uG.y),0).r>0.5;}
void main(){ivec2 fc=ivec2(gl_FragCoord.xy);vec3 rd=rayDir(gl_FragCoord.xy/uRes*2.0-1.0);vec2 sp=span(rd);vec4 s;
  if(uInit){if(sp.y<=sp.x){o=vec4(0.0,2.0,0.0,0.0);return;}s=vec4(sp.x,0.0,sp.x,0.0);}
  else{s=texelFetch(uState,fc,0);if(s.y!=0.0){o=s;return;}}
  ivec2 ij=clamp(ivec2(gl_FragCoord.xy/uRes*vec2(uG.xy)),ivec2(0),uG.xy-1);float t=s.x,tp=s.z,seen=s.w,stat=0.0;bool force=false;
  for(int i=0;i<uSteps;i++){
    if(t>=sp.y){stat=2.0;break;}
    float fine=max(t*uPix,uMin);
    if(!force){int k=clamp(int(floor(log(t/uTn)/uLog)),0,uG.z-1);
      if(!on(ij,k)){int k2=k+1;for(int j=0;j<48;j++){if(k2>=uG.z||on(ij,k2))break;k2++;}
        t=max(t+fine,uTn*exp(float(k2)*uLog));tp=t;seen=1.0;force=true;continue;}}
    force=false;
    if(kept(uCam+rd*t,uRounds)){stat=1.0;break;}
    tp=t;seen=1.0;t+=fine;}
  if(stat==1.0&&seen>0.5){float lo=tp,hi=t;for(int i=0;i<7;i++){float m=0.5*(lo+hi);if(kept(uCam+rd*m,uRounds))hi=m;else lo=m;}t=hi;}
  o=vec4(t,stat,tp,seen);}`,
  // the picture: the fine one where a ray has come to its end, the coarse one elsewhere
  // what each point of a picture that has met the shape is coloured by
  // (asked a little behind the skin, uIn points of the picture deep: the skin itself is the edge of the bulb, where the smallest bulbs sit)
  tint: HEAD + FORMULA + EYE + `uniform sampler2D uState;uniform vec2 uRes;uniform int uRounds;uniform float uPix,uIn;out vec4 o;
void main(){vec4 s=texelFetch(uState,ivec2(gl_FragCoord.xy),0);if(s.y!=1.0){o=vec4(0.0);return;}
  vec3 rd=rayDir(gl_FragCoord.xy/uRes*2.0-1.0);vec3 q=uCam+rd*(s.x+uIn*max(s.x*uPix,3e-7));if(!kept(q,uRounds))q=uCam+rd*s.x;
  o=vec4(tint(q,uRounds),1.0);}`,
  show: HEAD + EYE + `uniform sampler2D uHi,uLo,uTintHi,uTintLo;uniform vec2 uResHi,uResLo;uniform bool uHiOn,uTintOn;uniform int uAxes;uniform float uGridStep;out vec4 o;
vec4 get(bool hi,ivec2 ij){return hi?texelFetch(uHi,clamp(ij,ivec2(0),ivec2(uResHi)-1),0):texelFetch(uLo,clamp(ij,ivec2(0),ivec2(uResLo)-1),0);}
vec3 pos(bool hi,ivec2 ij,float t){return uCam+rayDir((vec2(ij)+0.5)/(hi?uResHi:uResLo)*2.0-1.0)*t;}
vec3 side(bool hi,ivec2 ij,ivec2 d,vec4 s,vec3 P){vec4 a=get(hi,ij+d),b=get(hi,ij-d);bool ha=a.y==1.0,hb=b.y==1.0;
  if(ha&&(!hb||abs(a.x-s.x)<=abs(b.x-s.x)))return pos(hi,ij+d,a.x)-P;if(hb)return P-pos(hi,ij-d,b.x);return vec3(0.0);}
vec3 shade(bool hi,ivec2 ij,vec4 s){vec3 P=pos(hi,ij,s.x),v=normalize(uCam-P);
  vec3 n=vec3(0.0);
  for(int w=1;w<=2;w++){vec3 dx=side(hi,ij,ivec2(w,0),s,P),dy=side(hi,ij,ivec2(0,w),s,P);vec3 c=cross(dx,dy);float l=length(c);if(l>0.0)n+=c/l*(w==1?1.0:0.6);}
  n=length(n)>0.0?normalize(n):v;if(dot(n,v)<0.0)n=-n;
  float lit=0.26+0.58*max(0.0,dot(vec3(dot(n,uRight),dot(n,uUp),-dot(n,uFwd)),normalize(vec3(-0.35,0.80,0.50))))+0.16*dot(n,v);   // (the points' light, and a little from the eye: a side turned from the light keeps its relief)
  float dark=0.0,r=hi?3.0:1.5,unit=s.x*uTanY*2.0/(hi?uResHi.y:uResLo.y);                    // a hollow is darker: the points round it lie nearer the eye
  for(int a=0;a<8;a++){float an=float(a)*0.7853982;vec4 q=get(hi,ij+ivec2(round(vec2(cos(an),sin(an))*r*(1.0+float(a&1)))));
    if(q.y==1.0)dark+=clamp((s.x-q.x)/(unit*r*3.0),0.0,1.0);}
  vec3 base=vec3(0.80,0.77,0.70);if(uTintOn){vec4 tc=hi?texelFetch(uTintHi,clamp(ij,ivec2(0),ivec2(uResHi)-1),0):texelFetch(uTintLo,clamp(ij,ivec2(0),ivec2(uResLo)-1),0);if(tc.a>0.5)base=tc.rgb;}
  vec3 col=base*lit*(1.0-0.45*dark/8.0);
  return s.w<0.5?mix(col,vec3(0.55,0.60,0.68),0.6):col;}                                       // (the eye is inside the shape: where the view begins)
// the three lines through 0 (the real line red, the line of i green, straight up blue) and the grid of the flat page: in front of
// the shape as they are, behind it faint
vec3 lines(vec3 col,float ts){vec3 rd=rayDir(gl_FragCoord.xy/uResHi*2.0-1.0);float px=uTanY*2.0/uResHi.y;
  if(abs(rd.z)>1e-6){float tp=-uCam.z/rd.z;if(tp>0.0){vec2 g=(uCam+rd*tp).xy;vec2 lim=uBoxMax.xy+0.3;
    if(abs(g.x)<lim.x&&abs(g.y)<lim.y){vec2 f=abs(fract(g/uGridStep+0.5)-0.5)*uGridStep;float w=tp*px*0.75/max(abs(rd.z),0.06);
      float a=1.0-smoothstep(0.6*w,1.4*w,min(f.x,f.y));col=mix(col,vec3(0.45,0.47,0.52),a*(tp<ts?0.42:0.07));}}}
  for(int k=0;k<3;k++){vec3 ax=k==0?vec3(1.0,0.0,0.0):(k==1?vec3(0.0,1.0,0.0):vec3(0.0,0.0,1.0));float len=(k==0?uBoxMax.x:(k==1?uBoxMax.y:uBoxMax.z))+0.3;
    float b=dot(rd,ax),d=dot(rd,uCam),e=dot(ax,uCam),den=1.0-b*b;if(den<1e-6)continue;float tr=(b*e-d)/den,sl=(e-b*d)/den;if(tr<=0.0||abs(sl)>len)continue;
    float dist=length(uCam+rd*tr-ax*sl),w=tr*px*1.5,a=1.0-smoothstep(0.7*w,1.3*w,dist);
    vec3 c=k==0?vec3(0.83,0.24,0.16):(k==1?vec3(0.16,0.58,0.26):vec3(0.20,0.42,0.86));col=mix(col,c,a*(tr<ts?0.95:0.30));}
  return col;}
void main(){ivec2 ih=ivec2(gl_FragCoord.xy);vec3 bg=vec3(0.98);vec4 s=uHiOn?get(true,ih):vec4(0.0);vec3 col;float ts=1e30;
  if(uHiOn&&s.y==1.0){col=shade(true,ih,s);ts=s.x;}else if(uHiOn&&s.y==2.0)col=bg;
  else{ivec2 il=ivec2(gl_FragCoord.xy*uResLo/uResHi);vec4 q=get(false,il);if(q.y==1.0){col=shade(false,il,q);ts=q.x;}else col=bg;}
  if(uAxes>0)col=lines(col,ts);
  o=vec4(col,1.0);}`,
  // how many rays are still walking
  count: HEAD + `uniform sampler2D uS;uniform ivec2 uBlock;out vec4 o;
void main(){ivec2 b=ivec2(gl_FragCoord.xy)*uBlock,sz=textureSize(uS,0);float n=0.0;
  for(int y=0;y<uBlock.y;y++)for(int x=0;x<uBlock.x;x++){ivec2 q=b+ivec2(x,y);if(q.x<sz.x&&q.y<sz.y&&texelFetch(uS,q,0).y==0.0)n+=1.0;}
  o=vec4(min(n,255.0)/255.0,0.0,0.0,1.0);}`,
  // formula_page.reach: 85 by 85 places of the plane at 69 heights, side by side, each kept or not after uRounds steps
  reach: HEAD + FORMULA + `uniform int uRounds;out vec4 o;
void main(){ivec2 fc=ivec2(gl_FragCoord.xy);ivec2 tile=fc/85;ivec2 cell=fc-tile*85;int k=tile.x+tile.y*9;float hit=0.0;
  if(k<69&&kept(vec3(-2.1+4.2*vec2(cell)/84.0,-1.7+3.4*float(k)/68.0),uRounds))hit=1.0;
  o=vec4(hit,0.0,0.0,1.0);}`,
  // a cut through 0, as formula.cut makes it (and one that leans)
  cut: HEAD + FORMULA + `uniform int uPlane,uRounds;uniform float uLim,uSize;uniform vec2 uFrame;out vec4 o;
void main(){vec2 ab=-uLim+2.0*uLim*(gl_FragCoord.xy-0.5)/(uSize-1.0);vec3 p=uPlane==0?vec3(ab,0.0):(uPlane==1?vec3(ab.x,0.0,ab.y):(uPlane==2?vec3(0.0,ab):
  ab.x*vec3(0.8,0.6,0.0)+ab.y*vec3(-0.36,0.48,0.8)+0.07*vec3(0.48,-0.64,0.6)));          // (3: a page that leans, beside 0)
  vec2 z=vec2(p.x*uFrame.x-p.y*uFrame.y,p.x*uFrame.y+p.y*uFrame.x);o=vec4(kept(vec3(z,p.z),uRounds)?1.0:0.0,0.0,0.0,1.0);}`
};
const FOVY = 30 * Math.PI / 180, LEAST = 2e-3, LO = 4, GRIDS = [[64, 40, 128, 16], [128, 80, 256, 16]], MAXSTEPS = 9000, PN = 2048;
let gl = null, cv = null, P = {}, F = null, made = {}, cam = { T: [0, 0, 0], az: 0, el: 0.66, dist: 5 }, rounds = 80, turn = true, ver = 7, ch = 0, twin = false, colour = 0, shown = null, axes = false, gone = null, onState = null;
let hi = null, lo = null, tintHi = null, tintLo = null, grid = [null, null], gtmp = [null, null], cnt = null, dummy = null, W = 0, H = 0, scale = 1;
let on = false, raf = 0, dirty = true, phase = 0, nlo = 0, nhi = 0, steps = 0, K = 48, last = 0, initLo = true, initHi = true, busyUntil = 0, held = 0, leftNow = -1;
let seen = null, seenHi = false, own = true, slow = 0;                // the eye the picture on the screen was made for, and whether it is the fine one

function prog(name) {
  const p = gl.createProgram();
  for (const [t, src] of [[gl.VERTEX_SHADER, VS], [gl.FRAGMENT_SHADER, FS[name]]]) {
    const s = gl.createShader(t); gl.shaderSource(s, src); gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(name + ": " + gl.getShaderInfoLog(s));
    gl.attachShader(p, s);
  }
  gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(name + ": " + gl.getProgramInfoLog(p));
  const u = {}, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS);
  for (let i = 0; i < n; i++) { const a = gl.getActiveUniform(p, i).name.replace(/\[0\]$/, ""); u[a] = gl.getUniformLocation(p, a); }
  return { p: p, u: u };
}
function tex(w, h, internal, format, type, data) {
  const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, internal, w, h, 0, format, type, data || null);
  for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.NEAREST], [gl.TEXTURE_MAG_FILTER, gl.NEAREST], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v);
  return t;
}
function target(w, h, float) {
  const t = float ? tex(w, h, gl.RGBA32F, gl.RGBA, gl.FLOAT) : tex(w, h, gl.RGBA8, gl.RGBA, gl.UNSIGNED_BYTE), f = gl.createFramebuffer();
  gl.bindFramebuffer(gl.FRAMEBUFFER, f); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, t, 0);
  if (gl.checkFramebufferStatus(gl.FRAMEBUFFER) !== gl.FRAMEBUFFER_COMPLETE) throw new Error("no picture can be drawn into");
  return { t: t, f: f, w: w, h: h };
}
function free(o) { if (o) { gl.deleteTexture(o.t); gl.deleteFramebuffer(o.f); } }
function pair(w, h) { return { a: target(w, h, true), b: target(w, h, true), w: w, h: h }; }
function bind(unit, t) { gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, t); }
function draw(p, to, w, h) { gl.bindFramebuffer(gl.FRAMEBUFFER, to); gl.viewport(0, 0, w, h); gl.drawArrays(gl.TRIANGLES, 0, 3); }

function init(canvas, state) {
  cv = canvas; onState = state;
  try {
    gl = cv.getContext("webgl2", { antialias: false, alpha: false, depth: false, preserveDrawingBuffer: true });
    if (!gl || !gl.getExtension("EXT_color_buffer_float")) { gl = null; return false; }
    for (const n in FS) P[n] = prog(n);
    dummy = tex(1, 1, gl.RGBA8, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array(4));
    for (let i = 0; i < 2; i++) { const g = GRIDS[i], w = g[0] * g[3], h = g[1] * Math.ceil(g[2] / g[3]); grid[i] = target(w, h, false); gtmp[i] = target(w, h, false); }
    cnt = target(16, 16, false);
  } catch (e) { console.error(e); gl = null; return false; }
  events(); return true;
}
// ---------------------------------------------------------------- a fractal
function sector(a, b, R) {                    // formula.sector: the piece of the plane between two lines that leave one place
  const n = a.length, m = b.length, ta = Math.atan2(a[n - 1], a[n - 2]), out = Array.from(a); let tb = Math.atan2(b[m - 1], b[m - 2]); if (tb <= ta) tb += 2 * Math.PI;
  for (let i = 0; i < 64; i++) { const t = ta + (tb - ta) * i / 63; out.push(R * Math.cos(t), R * Math.sin(t)); }
  for (let i = m - 2; i >= 0; i -= 2) out.push(b[i], b[i + 1]); return out;
}
function pieceMap(d) {                        // formula.Piece: PN * PN places over -lim .. lim, the first row the highest; two bytes a place: beyond a spine's end, beyond an arm's end
  const out = new Uint8Array(PN * PN * 2), cvs = document.createElement("canvas"); cvs.width = cvs.height = PN; const g = cvs.getContext("2d", { willReadFrequently: true }), k = PN / (2 * d.lim);
  for (let e = 0; e < 2; e++) {
    const S = sector(d.part[2 * e], d.part[2 * e + 1], 3.2); g.globalCompositeOperation = "source-over"; g.clearRect(0, 0, PN, PN); g.fillStyle = "#fff";
    for (const sg of [1, -1]) {                // (the same at the far end: the lines through 0)
      g.beginPath(); for (let i = 0; i < S.length; i += 2) { const x = (sg * S[i] + d.lim) * k, y = (d.lim - sg * S[i + 1]) * k; if (i) g.lineTo(x, y); else g.moveTo(x, y); }
      g.closePath(); g.fill(); g.globalCompositeOperation = "destination-in";
    }
    const px = g.getImageData(0, 0, PN, PN).data; for (let i = 0, n = PN * PN; i < n; i++) out[2 * i + e] = 255 - px[4 * i + 3];
  }
  return out;
}
function make(key, d) {
  const f = { key: key, d: d, spine: dummy, idx: dummy, piece: dummy, warp: dummy, M: d.piece ? 2048 : 1024 }, op = d.open || [0, 0];
  f.openA = new Float32Array(65); f.openB = new Float32Array(65);        // the opening for every distance from 0 (a fractal that has no table: the one number)
  for (let i = 0; i < 65; i++) { f.openA[i] = d.openA ? d.openA[i] : op[0]; f.openB[i] = d.openB ? d.openB[i] : op[1]; }
  if (d.bent) {
    let pl = d.spine;
    if (typeof pl === "string") { const bin = atob(pl), u = new Uint8Array(bin.length); for (let i = 0; i < bin.length; i++) u[i] = bin.charCodeAt(i); pl = new Float32Array(u.buffer); }
    f.spine = tex(d.n, 1, gl.RG32F, gl.RG, gl.FLOAT, pl);
    const t = target(f.M, f.M, false), p = P.idx; gl.useProgram(p.p); bind(0, f.spine);
    gl.uniform1i(p.u.uSpine, 0); gl.uniform1i(p.u.uN, d.n); gl.uniform1f(p.u.uReach, d.reach); gl.uniform1f(p.u.uM, f.M); draw(p, t.f, f.M, f.M); f.idx = t.t; gl.deleteFramebuffer(t.f);
  }
  if (d.piece) {
    f.piece = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, f.piece); gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RG8, PN, PN, 0, gl.RG, gl.UNSIGNED_BYTE, pieceMap(d)); gl.pixelStorei(gl.UNPACK_ALIGNMENT, 4);
    for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v);
  }
  if (d.warp) {                                // unswirl.table as whole numbers (formula_page.warp): how far off the partner's place lies, in parts of d.warp.unit
    const w = d.warp, bin = atob(w.data), b8 = new Uint8Array(bin.length); for (let i = 0; i < bin.length; i++) b8[i] = bin.charCodeAt(i);
    const q = new Int16Array(b8.buffer), fl = new Float32Array(q.length); for (let i = 0; i < q.length; i++) fl[i] = q[i] * w.unit;
    f.warp = tex(w.n[0], w.n[1], gl.RG32F, gl.RG, gl.FLOAT, fl);
  }
  f.rr = d.box ? 20 : 0; f.ver = 5; fits(f);                             // (a c typed into the page: formula_c.js does not say how far the solid reaches)
  f.dist0 = d.far;                             // how far off the eye of the first view stands (formula_page.reach)
  return f;
}
// The box a ray is walked in holds what the rule keeps after 20 steps. Fewer steps than 20, or another rule (RT.version), keep more:
// the box is measured anew and only grows.
function fits(f) {
  const r = Math.min(20, rounds); if (f.rr && f.rr <= r && f.ver === ver) return false;
  const g = reach(f, r), b = f.d.box; f.d.box = b ? [0, 1, 2].map(i => Math.max(b[i], g.box[i])) : g.box; if (!f.d.far) f.d.far = g.far; if (ver > 20) f.far = Math.max(f.far || 0, g.far);          // (a square of space reaches farther than version 1: the first view stands off as far as it needs)
  f.rr = f.rr ? Math.min(f.rr, r) : r; f.ver = ver; return true;
}
function reach(f, r) {                        // formula_page.reach on the graphics card: how far the solid reaches along x, y and up, and how far off the first view's eye stands
  const w = 85 * 9, h = 85 * 8, t = target(w, h, false), p = P.reach; gl.useProgram(p.p); formula(p, f); gl.uniform1i(p.u.uRounds, r); draw(p, t.f, w, h);
  const px = new Uint8Array(w * h * 4); gl.readPixels(0, 0, w, h, gl.RGBA, gl.UNSIGNED_BYTE, px); free(t);
  const cs = Math.cos(f.d.turn), sn = Math.sin(f.d.turn), ce = Math.cos(0.66), se = Math.sin(0.66), ty = Math.tan(FOVY / 2); let mx = -1, my = 0, mh = 0, far = 0;
  for (let k = 0; k < 69; k++) for (let j = 0; j < 85; j++) for (let i = 0; i < 85; i++) {
    if (px[4 * ((Math.floor(k / 9) * 85 + j) * w + (k % 9) * 85 + i)] < 128) continue;
    const x = -2.1 + 4.2 * i / 84, y = -2.1 + 4.2 * j / 84, hh = -1.7 + 3.4 * k / 68, back = -sn * ce * x - cs * ce * y + se * hh;
    mx = Math.max(mx, Math.abs(x)); my = Math.max(my, Math.abs(y)); mh = Math.max(mh, Math.abs(hh));
    far = Math.max(far, Math.abs(cs * x - sn * y) / (1.6 * ty) + back, Math.abs(sn * se * x + cs * se * y + ce * hh) / ty + back);
  }
  if (mx < 0) return { box: [2.2, 2.2, 1.8], far: 6 };                    // (nothing is kept on this grid)
  return { box: [Math.min(2.2, mx + 0.12), Math.min(2.2, my + 0.12), Math.min(1.8, mh + 0.12)], far: 1.04 * far };
}
function unmake(key) { for (const k of [key, key + "|own"]) { const f = made[k]; if (!f) continue; for (const t of [f.spine, f.idx, f.piece, f.warp]) if (t !== dummy) gl.deleteTexture(t); delete made[k]; if (F === f) { F = null; gone = key; } } }
// Version 7 folds about the lines of c's partner (d: the partner's numbers; d.cw: the c's of c's family; d.ct: c itself). The rules before fold about c's own lines: d.own.
// The unswirl warp (8) asks the partner's version 6 at the place d.warp carries a point to. A c that has a twist and no such table is shown by version 7.
function linesOf(key, d) { const o = (ver < 7 || ver > 20) && d.own; return o ? [key + "|own", d.own] : [key, d]; }
function warped(f) { return ver === 8 && f.warp !== dummy; }
function formula(p, f) {                      // the fractal's numbers and tables, for a program that asks the formula
  const d = f.d, u = p.u, h = Math.PI / d.q;
  gl.uniform2f(u.uC, d.c[0], d.c[1]); gl.uniform2f(u.uE, d.e[0], d.e[1]); gl.uniform1f(u.uL, d.hasL ? d.L : 1e30); gl.uniform1f(u.uA, d.hasA ? d.A : 1e30);
  gl.uniform1f(u.uCo, Math.cos(h)); gl.uniform1f(u.uSi, Math.sin(h)); gl.uniform1i(u.uHasL, d.hasL ? 1 : 0); gl.uniform1i(u.uHasA, d.hasA ? 1 : 0);
  gl.uniform1i(u.uBent, d.bent ? 1 : 0); gl.uniform1i(u.uLine, !d.bent && d.q % 2 === 0 ? 1 : 0);
  gl.uniform1f(u.uReach, d.bent ? d.reach : 1); gl.uniform1f(u.uHalf, d.bent ? d.half : 0); gl.uniform1f(u.uLong, d.bent ? d.long : 1);
  gl.uniform1f(u.uDs, d.bent ? d.long / (d.n - 1) : 1); gl.uniform1f(u.uM, f.M); gl.uniform1i(u.uN, d.bent ? d.n : 8);
  bind(2, f.spine); gl.uniform1i(u.uSpine, 2); bind(3, f.idx); gl.uniform1i(u.uIdx, 3); bind(4, f.piece); gl.uniform1i(u.uPiece, 4);
  gl.uniform1i(u.uSq3, ver > 20 ? ver - 20 : 0); gl.uniform1f(u.uCh, ch); gl.uniform1i(u.uSym, twin ? 1 : 0);
  const one = ver === 1, op = d.open || [0, 0], a0 = d.arm0 || [0, 0, 0, 1];                       // (version 1: the other side, and the height keeps its sign; the opening is the same)
  gl.uniform1i(u.uRound, ver === 5 ? 1 : 0); gl.uniform1i(u.uSphere, ver >= 6 ? 1 : 0); gl.uniform1i(u.uTop, ver >= 6 ? 1 : 0);
  const wp = warped(f), wb = d.warp; bind(7, f.warp); gl.uniform1i(u.uWarp, 7); gl.uniform1i(u.uWarpOn, wp ? 1 : 0);
  if (wp) { gl.uniform2f(u.uWc, d.ct[0], d.ct[1]); gl.uniform4f(u.uWBox, wb.box[0], wb.box[1], (wb.n[0] - 1) / (wb.box[2] - wb.box[0]), (wb.n[1] - 1) / (wb.box[3] - wb.box[1])); gl.uniform2i(u.uWSize, wb.n[0], wb.n[1]); }
  gl.uniform1i(u.uFam, ver >= 7 && !wp && d.cw ? 1 : 0); if (d.cw && u.uCw) gl.uniform2fv(u.uCw, d.cw); gl.uniform1i(u.uLone, ver === 5 && d.lone ? 1 : 0); gl.uniform1i(u.uMand, d.mand ? 1 : 0); gl.uniform1i(u.uTint, p === P.tint ? colour : 0);
  gl.uniform1fv(u.uOpenA, f.openA); gl.uniform1fv(u.uOpenB, f.openB); gl.uniform1f(u.uOpenK, d.openK || 40);
  gl.uniform1f(u.uSide, one ? 1 : -1); gl.uniform1i(u.uAbsH, one ? 0 : 1);
  gl.uniform1i(u.uTurn, turn ? 1 : 0); gl.uniform1i(u.uPieceOn, d.piece ? 1 : 0); gl.uniform1f(u.uPLim, d.lim || 1); gl.uniform1f(u.uSame, d.same || 1e30); gl.uniform2f(u.uOpen, op[0], op[1]); gl.uniform2f(u.uArm0, a0[0], a0[1]); gl.uniform2f(u.uArmN, a0[2], a0[3]);
}
// ---------------------------------------------------------------- the eye
function eye() {
  const ph = cam.az + F.d.turn, c = Math.cos(ph), s = Math.sin(ph), ce = Math.cos(cam.el), se = Math.sin(cam.el);
  const right = [c, -s, 0], up = [s * se, c * se, ce], back = [-s * ce, -c * ce, se], C = [0, 1, 2].map(i => cam.T[i] + cam.dist * back[i]);
  const b = F.d.box, tanY = Math.tan(FOVY / 2), tanX = tanY * W / H; let near = 0, far = 0;
  for (let i = 0; i < 3; i++) { const o = Math.max(Math.abs(C[i]) - b[i], 0); near += o * o; const g = Math.abs(C[i]) + b[i]; far += g * g; }
  near = Math.max(Math.sqrt(near) * 0.98, cam.dist * 0.08, 1e-5); far = Math.max(Math.sqrt(far), near * 1.5);
  return { right: right, up: up, fwd: back.map(v => -v), C: C, tanX: tanX, tanY: tanY, near: near, far: far, dist: cam.dist };
}
function ray(E, px, py) {                     // through the point px, py of the picture (counted from its lower left)
  const u = px / W * 2 - 1, v = py / H * 2 - 1, d = [0, 1, 2].map(i => E.fwd[i] + E.right[i] * u * E.tanX + E.up[i] * v * E.tanY), l = Math.hypot(d[0], d[1], d[2]);
  return d.map(x => x / l);
}
function eyeTo(p, E, g) {
  const u = p.u, b = F.d.box;
  gl.uniform3fv(u.uCam, E.C); gl.uniform3fv(u.uRight, E.right); gl.uniform3fv(u.uUp, E.up); gl.uniform3fv(u.uFwd, E.fwd);
  gl.uniform1f(u.uTanX, E.tanX); gl.uniform1f(u.uTanY, E.tanY); gl.uniform3f(u.uBoxMin, -b[0], -b[1], -b[2]); gl.uniform3f(u.uBoxMax, b[0], b[1], b[2]);
  gl.uniform1f(u.uTn, E.near); gl.uniform1f(u.uTf, E.far); if (g) { gl.uniform1f(u.uLog, Math.log(E.far / E.near) / g[2]); gl.uniform4i(u.uG, g[0], g[1], g[2], g[3]); }
}
// ---------------------------------------------------------------- one picture
function size() {
  const r = cv.getBoundingClientRect(), d = Math.min(2, window.devicePixelRatio || 1), w = Math.max(160, Math.min(1280, Math.round(r.width * d * scale))), h = Math.round(w * 0.625);
  if (w === W && h === H && hi) return;
  W = w; H = h; cv.width = w; cv.height = h; seen = null; if (hi) { free(hi.a); free(hi.b); free(lo.a); free(lo.b); free(tintHi); free(tintLo); }
  hi = pair(w, h); lo = pair(Math.ceil(w / LO), Math.ceil(h / LO)); tintHi = target(w, h, false); tintLo = target(lo.w, lo.h, false); dirty = true;
}
function boxes(i, E, res) {                   // which boxes of the view are on
  const g = GRIDS[i], w = grid[i].w, h = grid[i].h, logr = Math.log(E.far / E.near) / g[2], wide = 2 * E.tanX / g[0];
  let p = P.occ; gl.useProgram(p.p); formula(p, F); eyeTo(p, E, g);
  gl.uniform1i(p.u.uRounds, Math.max(8, Math.round(rounds * 0.8))); gl.uniform1i(p.u.uND, Math.max(2, Math.min(10, Math.ceil(2 * logr / wide)))); draw(p, gtmp[i].f, w, h);
  p = P.dil; gl.useProgram(p.p); bind(0, gtmp[i].t); gl.uniform1i(p.u.uOcc, 0); gl.uniform4i(p.u.uG, g[0], g[1], g[2], g[3]); draw(p, grid[i].f, w, h);
}
function march(S, i, E, first, n) {
  const p = P.march; gl.useProgram(p.p); formula(p, F); eyeTo(p, E, GRIDS[i]);
  bind(0, S.a.t); gl.uniform1i(p.u.uState, 0); bind(1, grid[i].t); gl.uniform1i(p.u.uGrid, 1);
  gl.uniform2f(p.u.uRes, S.w, S.h); gl.uniform1f(p.u.uPix, 2 * E.tanY / S.h * 0.85); gl.uniform1f(p.u.uMin, 3e-7);
  gl.uniform1i(p.u.uRounds, rounds); gl.uniform1i(p.u.uSteps, n); gl.uniform1i(p.u.uInit, first ? 1 : 0);
  draw(p, S.b.f, S.w, S.h); const t = S.a; S.a = S.b; S.b = t;
}
function left(S) {                            // how many rays are still walking (counted to 255 a block)
  const p = P.count, bx = Math.ceil(S.w / 16), by = Math.ceil(S.h / 16); gl.useProgram(p.p); bind(0, S.a.t); gl.uniform1i(p.u.uS, 0); gl.uniform2i(p.u.uBlock, bx, by);
  draw(p, cnt.f, 16, 16); const px = new Uint8Array(16 * 16 * 4); gl.readPixels(0, 0, 16, 16, gl.RGBA, gl.UNSIGNED_BYTE, px); let n = 0; for (let i = 0; i < px.length; i += 4) n += px[i]; return n;
}
function tints(S, to, E) {                    // what each point of the picture S is coloured by
  const p = P.tint; gl.useProgram(p.p); formula(p, F); eyeTo(p, E, null); bind(0, S.a.t); gl.uniform1i(p.u.uState, 0);
  gl.uniform2f(p.u.uRes, S.w, S.h); gl.uniform1i(p.u.uRounds, rounds); gl.uniform1f(p.u.uPix, 2 * E.tanY / H); gl.uniform1f(p.u.uIn, 3); draw(p, to.f, S.w, S.h);
}
function paint(E) {
  seen = E; seenHi = phase >= 1 && !initHi;
  if (colour) { tints(lo, tintLo, E); if (seenHi) tints(hi, tintHi, E); }
  const p = P.show; gl.useProgram(p.p); eyeTo(p, E, null); bind(0, hi.a.t); gl.uniform1i(p.u.uHi, 0); bind(1, lo.a.t); gl.uniform1i(p.u.uLo, 1);
  bind(5, tintHi.t); gl.uniform1i(p.u.uTintHi, 5); bind(6, tintLo.t); gl.uniform1i(p.u.uTintLo, 6); gl.uniform1i(p.u.uTintOn, colour ? 1 : 0);
  gl.uniform1i(p.u.uAxes, axes ? 1 : 0); gl.uniform1f(p.u.uGridStep, Math.pow(2, Math.round(Math.log2(Math.max(cam.dist, 1e-6) / 10))));
  gl.uniform2f(p.u.uResHi, W, H); gl.uniform2f(p.u.uResLo, lo.w, lo.h); gl.uniform1i(p.u.uHiOn, seenHi ? 1 : 0); draw(p, null, W, H);
}
function wait(S) { const b = new Float32Array(4); gl.bindFramebuffer(gl.FRAMEBUFFER, S.a.f); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.FLOAT, b); }   // until the card has made it: no more is asked of it than it does
function busy() { return held > 0 || performance.now() < busyUntil; }
function ask() { if (on && !raf) raf = requestAnimationFrame(frame); }
function touch() { dirty = true; if (onState && F) onState(state()); ask(); }
function frame(now) {
  raf = 0; if (!on || !F) return; size();
  if (dirty) { dirty = false; phase = 0; nlo = 0; nhi = 0; steps = 0; initLo = initHi = true; leftNow = -1; }
  const E = eye(); let more = true;
  if (phase === 0) {
    if (nlo < 2) { if (initLo) boxes(0, E); march(lo, 0, E, initLo, 160); initLo = false; nlo++; wait(lo); }
    if (nlo >= 2) { if (busy()) more = false; else phase = 1; }
    if (!more && busy()) setTimeout(ask, 120);
  } else if (phase === 1) {
    if (initHi) { boxes(1, E); last = performance.now(); }
    march(hi, 1, E, initHi, K); initHi = false; nhi++; steps += K;
    if (nhi % 3 === 0 || steps >= MAXSTEPS) {
      leftNow = left(hi);                     // (reading it waits for the card: the time since the last reading is what three frames took it)
      const t = performance.now(), dt = (t - last) / 3; last = t;
      if (nhi > 3 && nhi % 3 === 0) { if (dt > 60) K = Math.max(6, Math.round(K / 1.5)); else if (dt < 26) K = Math.min(240, Math.round(K * 1.25) + 1);
        slow = dt > 250 && K === 6 ? slow + 1 : 0; if (own && slow >= 3 && scale > 0.45) { scale *= 0.7; slow = 0; dirty = true; } }     // (a slow card: a smaller picture)
      if (leftNow === 0 || steps >= MAXSTEPS) phase = 2;
    }
  }
  paint(E); if (onState) onState(state());
  if (phase < 2 && more) ask();
}
function state() { return { done: phase === 2 && !dirty, coarse: phase === 0 || dirty, end: cam.dist <= LEAST * 1.001, zoom: F ? F.dist0 / cam.dist : 1, left: leftNow, steps: steps, w: W, h: H, k: K }; }
// ---------------------------------------------------------------- the hand
function pick(px, py) {                       // the point of the shape under a point of the picture as it stands on the screen (null: none)
  const buf = new Float32Array(4), E = seen; if (!E) return null;
  for (const S of [hi, lo]) {
    if (S === hi && !seenHi) continue;
    const x = Math.min(S.w - 1, Math.floor(px / W * S.w)), y = Math.min(S.h - 1, Math.floor(py / H * S.h));
    gl.bindFramebuffer(gl.FRAMEBUFFER, S.a.f); gl.readPixels(x, y, 1, 1, gl.RGBA, gl.FLOAT, buf);
    if (buf[1] === 1) { const d = ray(E, (x + 0.5) / S.w * W, (y + 0.5) / S.h * H); return [0, 1, 2].map(i => E.C[i] + d[i] * buf[0]); }
  }
  return null;
}
function at(e) { const r = cv.getBoundingClientRect(); return [(e.clientX - r.left) / r.width * W, (1 - (e.clientY - r.top) / r.height) * H]; }
function under(px, py) {                      // the point of the shape under px, py (where there is none: the point of that ray as deep as the middle)
  const E = eye(); let Pt = pick(px, py);
  if (!Pt) { const d = ray(E, px, py), t = cam.dist / (d[0] * E.fwd[0] + d[1] * E.fwd[1] + d[2] * E.fwd[2]); Pt = [0, 1, 2].map(i => E.C[i] + d[i] * t); }
  return Pt;
}
function grow(Pt, k) {                        // the view grows about the point Pt: 1/k times as large
  const most = F.dist0 * 3; k = Math.max(LEAST / cam.dist, Math.min(most / cam.dist, k));
  cam.T = [0, 1, 2].map(i => Pt[i] + k * (cam.T[i] - Pt[i])); cam.dist *= k; busyUntil = performance.now() + 220; touch();
}
function zoomAt(px, py, k) { if (!F || !hi) return; grow(under(px, py), k); }
// A double-click, a double tap: the view grows about the place under it (GLIDE_K: 2.5 times as large; with shift, as
// much smaller), in GLIDE_N steps, so the eye sees where it goes. The place is found once, before the first step: the
// pictures under way are coarse.
const GLIDE_K = 0.4, GLIDE_N = 8;
let glided = 0;
function glide(px, py, out) {
  const now = performance.now(); if (!F || !hi || now - glided < 350) return; glided = now;
  const f = F, Pt = under(px, py), k = Math.pow(out ? 1 / GLIDE_K : GLIDE_K, 1 / GLIDE_N); let i = 0;
  const step = () => { if (F !== f || !on) return; grow(Pt, k); if (++i < GLIDE_N) requestAnimationFrame(step); };
  step();
}
function events() {
  const pts = new Map(); let pinch = null, panning = false;
  cv.addEventListener("contextmenu", e => e.preventDefault());
  cv.addEventListener("pointerdown", e => {
    if (!F || !hi) return; cv.setPointerCapture(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]); held = pts.size; panning = e.button === 2 || e.button === 1 || e.shiftKey;
    down = { id: e.pointerId, t: performance.now(), x: e.clientX, y: e.clientY };
    pinch = pts.size === 2 ? { d: dist2(), m: mid2() } : null;
  });
  cv.addEventListener("pointermove", e => {
    if (!pts.has(e.pointerId) || !F) return; const q = pts.get(e.pointerId), dx = e.clientX - q[0], dy = e.clientY - q[1]; pts.set(e.pointerId, [e.clientX, e.clientY]);
    const r = cv.getBoundingClientRect();
    if (pts.size === 1 && !panning) { cam.az += dx * 0.008; cam.el = Math.max(-1.55, Math.min(1.55, cam.el + dy * 0.008)); touch(); }
    else if (pts.size === 1) move(dx, dy, r);
    else if (pinch) { const d = dist2(), m = mid2(); move(m[0] - pinch.m[0], m[1] - pinch.m[1], r); zoomAt((m[0] - r.left) / r.width * W, (1 - (m[1] - r.top) / r.height) * H, pinch.d / d); pinch = { d: d, m: m }; }
  });
  // (a double tap of a finger: not every browser tells it as a double-click)
  let down = null, tap = null;
  const up = e => {
    if (e.type === "pointerup" && e.pointerType === "touch" && down && down.id === e.pointerId && pts.size === 1 && performance.now() - down.t < 300 && Math.hypot(e.clientX - down.x, e.clientY - down.y) < 10) {
      const t = performance.now(); if (tap && t - tap.t < 400 && Math.hypot(e.clientX - tap.x, e.clientY - tap.y) < 40) { tap = null; const q = at(e); glide(q[0], q[1], false); } else tap = { t: t, x: e.clientX, y: e.clientY };
    }
    pts.delete(e.pointerId); held = pts.size; pinch = null; ask();
  };
  cv.addEventListener("pointerup", up); cv.addEventListener("pointercancel", up);
  function dist2() { const a = [...pts.values()]; return Math.hypot(a[0][0] - a[1][0], a[0][1] - a[1][1]) || 1; }
  function mid2() { const a = [...pts.values()]; return [(a[0][0] + a[1][0]) / 2, (a[0][1] + a[1][1]) / 2]; }
  function move(dx, dy, r) { const E = eye(), u = cam.dist * 2 * E.tanY / r.height; cam.T = [0, 1, 2].map(i => cam.T[i] - E.right[i] * dx * u + E.up[i] * dy * u); touch(); }
  cv.addEventListener("wheel", e => { e.preventDefault(); const q = at(e); zoomAt(q[0], q[1], Math.exp(e.deltaY * 0.0015)); }, { passive: false });
  cv.addEventListener("dblclick", e => { e.preventDefault(); const q = at(e); glide(q[0], q[1], e.shiftKey); });
  window.addEventListener("resize", () => { if (on) ask(); });
}
// ---------------------------------------------------------------- what the page asks
function show(key, d) {                      // (a fractal made anew under the same key, a c of the row that moves: the eye stays where it is)
  if (!gl) return; shown = [key, d]; const [k, dd] = linesOf(key, d), again = gone === key && !made[k]; if (!made[k]) made[k] = make(k, dd); const was = F; F = made[k]; gone = null; fits(F);
  if (was !== F && !again) { seen = null; reset(); } else touch();
}
function reset() { if (!F) return; cam = { T: [0, 0, 0], az: 0, el: 0.66, dist: ver > 20 && F.far ? Math.max(F.dist0 || 0, F.far) : F.dist0 }; touch(); }
function look(az, el) { cam.az = az; cam.el = el; touch(); }
function middle() { if (!F) return; const d = F.d; cam.T = [0, 0, 0]; cam.dist = Math.min(F.dist0, 5.5 * (d.hasL ? d.L : 1)); touch(); }
function zoom(k) { if (hi) zoomAt(W / 2, H / 2, k); }
function cut(plane, lim, n, frame, r) {       // a cut through 0: n*n bytes, the first row the lowest (formula_page.py --check)
  const t = target(n, n, false), p = P.cut; gl.useProgram(p.p); formula(p, F);
  gl.uniform1i(p.u.uPlane, plane); gl.uniform1i(p.u.uRounds, r || 80); gl.uniform1f(p.u.uLim, lim); gl.uniform1f(p.u.uSize, n); gl.uniform2f(p.u.uFrame, frame[0], frame[1]);
  draw(p, t.f, n, n); const px = new Uint8Array(n * n * 4); gl.readPixels(0, 0, n, n, gl.RGBA, gl.UNSIGNED_BYTE, px); free(t);
  const out = new Uint8Array(n * n); for (let i = 0; i < n * n; i++) out[i] = px[4 * i] > 127 ? 1 : 0; return out;
}
function dump(every) {                        // what the fine picture holds, every so many points: for formula_page.py --check
  const E = eye(), buf = new Float32Array(W * H * 4), out = []; gl.bindFramebuffer(gl.FRAMEBUFFER, hi.a.f); gl.readPixels(0, 0, W, H, gl.RGBA, gl.FLOAT, buf);
  for (let y = Math.floor(every / 2); y < H; y += every) for (let x = Math.floor(every / 2); x < W; x += every) { const o = 4 * (y * W + x); out.push(x, y, buf[o], buf[o + 1], buf[o + 3]); }
  return { w: W, h: H, eye: E, box: F.d.box, pix: 2 * E.tanY / H * 0.85, rays: out };
}
return {
  dump: dump, init: init, show: show, forget: unmake, reset: reset, look: look, middle: middle, zoom: zoom, cut: cut, state: state,
  start: function () { on = true; touch(); }, stop: function () { on = false; },
  rounds: function (n) { rounds = Math.max(1, Math.min(5000, Math.round(n))); if (F) fits(F); touch(); }, turn: function (on) { turn = !!on; touch(); },
  height: function (v) { ch = v; for (const k in made) made[k].rr = 0; if (F) fits(F); touch(); },          // c's height, for the squares of space (rules 21 to 24)
  version: function (v) { twin = v === 2; if (twin) v = 1; ver = v > 20 && v < 26 ? v : v === 1 ? 1 : v === 4 ? 4 : v === 5 ? 5 : v === 6 ? 6 : v === 8 ? 8 : 7; if (gl && shown && F) { const [k, dd] = linesOf(shown[0], shown[1]); if (!made[k]) made[k] = make(k, dd); F = made[k]; } if (F) fits(F); touch(); },
  colour: function (n) { colour = n | 0; touch(); }, axes: function (on) { axes = !!on; touch(); }, scale: function (s) { scale = s; own = false; touch(); },
  view: function (v) { if (v) { cam = v; touch(); } return cam; }, able: function () { return !!gl; }
};
})();
