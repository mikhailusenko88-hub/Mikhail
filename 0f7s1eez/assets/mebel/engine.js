/* «Наш декор» — 3D-движок мебельного конструктора. Свой, без библиотек (WebGL2).
   Свет: 12 карт теней с разных сторон (окно + рассеянный свет комнаты) — мягкие тени и затемнение в углах настоящие.
   Когда картинку не крутят, кадры с новыми направлениями света накапливаются — изображение за 1–2 секунды становится «как на фото».
   Единицы — миллиметры. Ось x — вправо, y — вверх, z — от стены к зрителю. */
(() => {
"use strict";
/* 12 карт теней лежат в одной текстуре плиткой 4×3: слои текстурного массива видеокарты Intel на Маке портят (квадратики на фасадах, 23.12.2026) */
const NL = 12, SM_X = 4, SM_Y = 3, SM_D = matchMedia("(pointer: coarse)").matches ? 1024 : 1280;
const VS = `#version 300 es
precision highp float;
layout(location=0) in vec3 aP; layout(location=1) in vec3 aN; layout(location=2) in vec3 aL; layout(location=3) in float aM;
uniform mat4 uVP; uniform vec2 uJ;
out vec3 vP; out vec3 vN; out vec3 vL; flat out int vM;
void main(){ vP=aP; vN=aN; vL=aL; vM=int(aM+.5); gl_Position=uVP*vec4(aP,1.); gl_Position.xy+=uJ*gl_Position.w; }`;
const SVS = `#version 300 es
precision highp float; layout(location=0) in vec3 aP; uniform mat4 uVP; void main(){ gl_Position=uVP*vec4(aP,1.); }`;
const SFS = `#version 300 es
precision mediump float; void main(){}`;
const FS = `#version 300 es
precision highp float; precision highp int; precision highp sampler2DShadow;
in vec3 vP; in vec3 vN; in vec3 vL; flat in int vM; out vec4 o;
const int NL=${NL};
uniform vec3 uEye; uniform mat4 uSM[NL]; uniform vec3 uLD[NL]; uniform vec3 uLC[NL]; uniform sampler2DShadow uSh;
uniform vec4 uMC[40]; uniform vec4 uMP[40]; uniform vec4 uMQ[40];
uniform vec4 uLed[8]; uniform vec4 uLedB[8]; uniform int uNLed; uniform vec3 uLedC; uniform vec3 uAmb; uniform float uTx; uniform float uSel; uniform float uEnvK; uniform float uKx;
float h1(vec2 p){ p=fract(p*vec2(123.34,345.45)); p+=dot(p,p+34.345); return fract(p.x*p.y); }
float n2(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y); }
float fb(vec2 p){ float a=.5,s=0.; for(int i=0;i<4;i++){ s+=a*n2(p); p=p*2.03+vec2(17.1,9.2); a*=.5; } return s; }
/* древесина: g — вдоль волокон, c — поперёк (мм) */
vec3 wood(vec3 base,float g,float c,float k){
  float bend=fb(vec2(g*.0011,c*.004))*70.;
  float r=c*.034+bend*.030+fb(vec2(g*.0006,c*.016))*3.0;
  float ring=.5+.5*sin(r*6.2831*.55); ring=pow(ring,2.2);
  float fine=n2(vec2(g*.012,c*1.35)); float pore=smoothstep(.62,.95,n2(vec2(g*.03,c*2.6)));
  float tone=fb(vec2(g*.00018+3.,c*.006));
  float v=1.-k*(.15*ring+.13*fine+.10*pore-.15*(tone-.5));
  return base*mix(vec3(v),vec3(v*1.02,v,v*.965),.7);
}
vec3 stone(vec3 base,vec2 p,float k){
  float f=fb(p*.0032); float ve=abs(fb(p*.0021+f*1.6)-.48); float v=smoothstep(.045,.0,ve);
  float sp=h1(floor(p*.55)); return base*(1.-.06*k*sp)*(1.-.32*k*v)*(1.+.08*k*(f-.5));
}
vec3 floorT(vec2 p){
  float w=180.; float row=floor(p.y/w); float off=h1(vec2(row,3.))*1500.; float pl=floor((p.x+off)/1500.);
  float id=h1(vec2(row,pl)); vec3 b=mix(vec3(.50,.37,.255),vec3(.60,.46,.33),id);
  vec3 c=wood(b,p.x+id*9000.,p.y+id*700.,.85);
  float gx=abs(fract((p.x+off)/1500.)-.5)*1500.,gy=abs(fract(p.y/w)-.5)*w;
  float e=max(smoothstep(748.2,749.6,gx),smoothstep(88.4,89.6,gy)); return c*(1.-.5*e);
}
vec3 env(vec3 d,float r){
  /* комната: светлый потолок, окно слева-спереди, тёплый низ */
  float up=d.y; vec3 c=mix(vec3(.42,.38,.34),vec3(.80,.80,.79),smoothstep(-.5,.7,up));
  vec2 w=vec2(d.x-uKx,d.y-.30); float b=mix(.03,.45,r);
  float win=smoothstep(.34+b,.34-b,abs(w.x))*smoothstep(.36+b,.36-b,abs(w.y))*step(0.,d.z+.3);
  float mull=smoothstep(.0,.02+b*.4,abs(w.x)); return (c+vec3(3.0,3.05,3.1)*win*mix(1.,mull,1.-r))*uEnvK;
}
void main(){
  vec3 N=normalize(vN),V=normalize(uEye-vP); if(dot(N,V)<0.) N=-N;
  vec4 mc=uMC[vM],mp=uMP[vM],mq=uMQ[vM]; vec3 al=mc.rgb; float rough=mp.x,metal=mp.y; int ty=int(mp.z+.5); float k=mp.w;
  vec3 aL=vL;
  if(ty==1){ int ax=int(mq.x+.5); float g=ax==0?aL.x:ax==1?aL.y:aL.z; float c=ax==0?aL.y+aL.z:ax==1?aL.x+aL.z:aL.x+aL.y; al=wood(al,g,c,k); rough+=.06*n2(vec2(g*.02,c*.5)); }
  else if(ty==2) al=stone(al,vec2(aL.x+aL.y*.35,aL.z+aL.y),k);
  else if(ty==3) al=floorT(vP.zx);
  else if(ty==4){ vec2 q=vec2(aL.x+aL.z,aL.y)/vec2(k,k*.5); q.x+=.5*mod(floor(q.y),2.); vec2 f=abs(fract(q)-.5)*vec2(k,k*.5); float e=max(smoothstep(k*.5-2.2,k*.5-1.,f.x),smoothstep(k*.25-2.2,k*.25-1.,f.y)); al=mix(al*(.96+.05*h1(floor(q))),al*.80,e); rough=mix(rough,.8,e); }
  else if(ty==5){ al*=.94+.10*fb(aL.xy*.004+aL.zz*.004); float w=n2(aL.xy*1.2+aL.z); al*=.95+.06*w; }
  else if(ty==7){ vec2 q=vP.xz/600.; vec2 f=abs(fract(q)-.5)*600.; float e=smoothstep(297.6,299.,max(f.x,f.y)); al=stone(al*(.97+.05*h1(floor(q))),vP.xz+h1(floor(q))*3000.,.55)*(1.-.28*e); rough=mix(rough,.8,e); }
  if(ty==6){ o=vec4(mc.rgb*mq.y,1.); return; }
  vec3 F0=mix(vec3(.04),al,metal); vec3 dif=al*(1.-metal);
  float a=rough*rough,a2=a*a; float NV=max(dot(N,V),.02);
  vec3 L=vec3(0.),S=vec3(0.);
  for(int i=0;i<NL;i++){
    vec3 l=uLD[i]; float nl=dot(N,l); if(nl<=0.) continue;
    vec3 q=vP+N*(5.+15.*(1.-nl)); vec4 s=uSM[i]*vec4(q,1.); s.xyz=s.xyz*.5+.5;
    float vis;
    if(s.x<.004||s.x>.996||s.y<.004||s.y>.996||s.z>1.) vis=1.;
    else { float z=s.z-.0006; vec2 b=(s.xy+vec2(float(i%4),float(i/4)))/vec2(4.,3.),t=uTx/vec2(4.,3.); vis=.25*(texture(uSh,vec3(b+vec2(-.35,-.9)*t,z))+texture(uSh,vec3(b+vec2(.9,-.35)*t,z))+texture(uSh,vec3(b+vec2(.35,.9)*t,z))+texture(uSh,vec3(b+vec2(-.9,.35)*t,z))); }
    if(vis<=0.) continue;
    vec3 c=uLC[i]*vis*nl; L+=c;
    vec3 H=normalize(l+V); float nh=max(dot(N,H),0.),aa=max(a2,.012); float D=aa/(3.1416*pow(nh*nh*(aa-1.)+1.,2.)); float vh=max(dot(V,H),0.);
    S+=c*(F0+(1.-F0)*pow(1.-vh,5.))*D*.25/max(nl*.5+NV*.5,.15);
  }
  /* отражённый от пола и стен свет */
  vec3 bounce=uAmb*mix(vec3(1.),mix(vec3(.86,.72,.58),vec3(1.06,1.05,1.03),N.y*.5+.5),.75); L+=bounce+uAmb*mq.z;
  /* светодиодная подсветка: отрезок, ближайшая точка + телесность */
  for(int i=0;i<uNLed;i++){ vec3 A=uLed[i].xyz,B=uLedB[i].xyz; vec3 ab=B-A; float len=length(ab); vec3 t=ab/len; vec3 r=vP-A; float x=dot(r,t); vec3 pr=r-t*x; float d=max(length(pr),14.);
    float s1=(len-x)/sqrt((len-x)*(len-x)+d*d),s0=(-x)/sqrt(x*x+d*d); float f=(s1-s0)/d; vec3 dl=normalize(A+t*clamp(x,0.,len)-vP); float nl=max(dot(N,dl)*.92+.08,0.); float cone=smoothstep(-.15,.45,dot(-dl,normalize(vec3(uLed[i].w,uLedB[i].w,.30))));
    L+=uLedC*f*nl*cone*95.; }
  vec3 R=reflect(-V,N); vec3 Fr=F0+(max(vec3(1.-rough),F0)-F0)*pow(1.-NV,5.); float amb=clamp(dot(L,vec3(.4))*1.15,.12,1.);
  vec3 c=dif*L+S+env(R,rough)*Fr*amb*(1.-.45*rough);
  if(ty==6) c+=al;
  c*=1.+uSel*0.;
  o=vec4(c,1.);
}`;
const QVS = `#version 300 es
out vec2 u; void main(){ vec2 p=vec2(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.); u=p*.5+.5; gl_Position=vec4(p,0.,1.); }`;
const QFS = `#version 300 es
precision highp float; in vec2 u; out vec4 o; uniform sampler2D uT; uniform float uA; uniform int uMode; uniform float uExp;
vec3 aces(vec3 x){ return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.); }
void main(){ vec4 c=texture(uT,u); if(uMode==0){ o=vec4(min(c.rgb,vec3(5.)),uA); return; }
  vec3 x=c.rgb*uExp; vec2 q=u-.5; x*=1.-.28*dot(q,q); x=aces(x*.82); x=pow(x,vec3(1./2.2)); x+=(fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5)/255.; o=vec4(x,1.); }`;

/* ---------- матрицы ---------- */
const mul = (a,b) => { const o = new Float32Array(16); for (let i=0;i<4;i++) for (let j=0;j<4;j++){ let s=0; for (let k=0;k<4;k++) s+=a[k*4+j]*b[i*4+k]; o[i*4+j]=s; } return o; };
const sub=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]], dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2], crs=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const nrm=a=>{ const l=Math.hypot(a[0],a[1],a[2])||1; return [a[0]/l,a[1]/l,a[2]/l]; };
const look=(e,t,up=[0,1,0])=>{ const z=nrm(sub(e,t)), x=nrm(crs(up,z)), y=crs(z,x); return new Float32Array([x[0],y[0],z[0],0,x[1],y[1],z[1],0,x[2],y[2],z[2],0,-dot(x,e),-dot(y,e),-dot(z,e),1]); };
const persp=(f,a,n,r)=>{ const t=1/Math.tan(f/2); return new Float32Array([t/a,0,0,0,0,t,0,0,0,0,(r+n)/(n-r),-1,0,0,2*r*n/(n-r),0]); };
const ortho=(l,r,b,t,n,f)=>new Float32Array([2/(r-l),0,0,0,0,2/(t-b),0,0,0,0,-2/(f-n),0,-(r+l)/(r-l),-(t+b)/(t-b),-(f+n)/(f-n),1]);
const lin=h=>{ const n=parseInt(h.slice(1),16); return [n>>16&255,n>>8&255,n&255].map(v=>{ v/=255; return v<=.04045?v/12.92:Math.pow((v+.055)/1.055,2.4); }); };

/* ---------- геометрия ----------
   Деталь: {x,y,z,w,h,d, m:материал, g:группа (-1 — неподвижно), b:фаска, off:сдвиг рисунка}. Координаты — в своей «стене» (run). */
function boxTris(p, out){
  const {x,y,z,w,h,d} = p, b = Math.min(p.b || 0, w/2.01, h/2.01, d/2.01), X=[x,x+w],Y=[y,y+h],Z=[z,z+d];
  const q=(a,bb,c,e,n)=>{ out.push([a,n],[bb,n],[c,n],[a,n],[c,n],[e,n]); };
  const x0=x+b,x1=x+w-b,y0=y+b,y1=y+h-b,z0=z+b,z1=z+d-b;
  q([X[0],y0,z0],[X[0],y0,z1],[X[0],y1,z1],[X[0],y1,z0],[-1,0,0]); q([X[1],y0,z0],[X[1],y1,z0],[X[1],y1,z1],[X[1],y0,z1],[1,0,0]);
  q([x0,Y[0],z0],[x1,Y[0],z0],[x1,Y[0],z1],[x0,Y[0],z1],[0,-1,0]); q([x0,Y[1],z0],[x0,Y[1],z1],[x1,Y[1],z1],[x1,Y[1],z0],[0,1,0]);
  q([x0,y0,Z[0]],[x0,y1,Z[0]],[x1,y1,Z[0]],[x1,y0,Z[0]],[0,0,-1]); q([x0,y0,Z[1]],[x1,y0,Z[1]],[x1,y1,Z[1]],[x0,y1,Z[1]],[0,0,1]);
  if (b > 0) { const s=Math.SQRT1_2;
    for (const i of [0,1]) for (const j of [0,1]) { const a=i?1:-1,c=j?1:-1;
      q([X[i],j?y1:y0,z0],[X[i],j?y1:y0,z1],[i?x1:x0,Y[j],z1],[i?x1:x0,Y[j],z0],[a*s,c*s,0]);
      q([X[i],y0,j?z1:z0],[X[i],y1,j?z1:z0],[i?x1:x0,y1,Z[j]],[i?x1:x0,y0,Z[j]],[a*s,0,c*s]);
      q([x0,Y[i],j?z1:z0],[x1,Y[i],j?z1:z0],[x1,i?y1:y0,Z[j]],[x0,i?y1:y0,Z[j]],[0,a*s,c*s]); } }
}
function lathe(p, out){   // тело вращения: prof [[r,y],…], центр x,z, низ y; ax:'y'|'x'|'z' — ось; sq — сплюснуть по второй оси, se < 1 — квадратнее, sm — сгладить профиль
  const n=p.n||20, pr=p.prof, sq=p.sq||1, se=p.se||1, pw=(t,e)=>Math.sign(t)*Math.pow(Math.abs(t),e), C=a=>pw(Math.cos(a),se), S=a=>pw(Math.sin(a),se), Cn=a=>pw(Math.cos(a),2-se), Sn=a=>pw(Math.sin(a),2-se)/sq;
  const pt=(r,h,a)=>{ const u=r*C(a),v=r*S(a)*sq; return p.ax==="x"?[p.x+h,p.y+u,p.z+v]:p.ax==="z"?[p.x+u,p.y+v,p.z+h]:[p.x+u,p.y+h,p.z+v]; };
  const nn=(r,h,a)=>{ const u=r*Cn(a),v=r*Sn(a); return nrm(p.ax==="x"?[h,u,v]:p.ax==="z"?[u,v,h]:[u,h,v]); };
  const sg=[]; for (let i=0;i<pr.length-1;i++){ const a=pr[i+1][1]-pr[i][1],b=pr[i][0]-pr[i+1][0],l=Math.hypot(a,b)||1; sg.push([a/l,b/l]); }
  const vn=i=>{ const a=sg[Math.max(0,i-1)],b=sg[Math.min(sg.length-1,i)]; return a[0]*b[0]+a[1]*b[1]<.35?null:[a[0]+b[0],a[1]+b[1]]; };   // острые кромки не сглаживаем
  for (let i=0;i<pr.length-1;i++){ const [r0,h0]=pr[i],[r1,h1]=pr[i+1], n0=p.sm&&vn(i)||sg[i], n1=p.sm&&vn(i+1)||sg[i];
    for (let j=0;j<n;j++){ const a=j/n*6.28318,b=(j+1)/n*6.28318; const A=pt(r0,h0,a),B=pt(r0,h0,b),Q=pt(r1,h1,b),D=pt(r1,h1,a),Na=nn(n0[0],n0[1],a),Nb=nn(n0[0],n0[1],b),Nc=nn(n1[0],n1[1],b),Nd=nn(n1[0],n1[1],a);
      out.push([A,Na],[B,Nb],[Q,Nc],[A,Na],[Q,Nc],[D,Nd]); } }
}

class View {
  constructor(cv, opt = {}) {
    this.cv = cv; this.opt = opt;
    const gl = this.gl = cv.getContext("webgl2", { antialias: false, alpha: false, powerPreference: "high-performance", preserveDrawingBuffer: !!opt.keep });
    if (!gl) throw new Error("webgl2");
    this.hdr = !!(gl.getExtension("EXT_color_buffer_float") || gl.getExtension("EXT_color_buffer_half_float"));
    gl.getExtension("OES_texture_float_linear");
    const prog=(v,f)=>{ const p=gl.createProgram(); for (const [t,s] of [[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]]){ const o=gl.createShader(t); gl.shaderSource(o,s); gl.compileShader(o); if(!gl.getShaderParameter(o,gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(o)); gl.attachShader(p,o); } gl.linkProgram(p); if(!gl.getProgramParameter(p,gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p)); const u={}; const n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS); for(let i=0;i<n;i++){ const nm=gl.getActiveUniform(p,i).name.replace(/\[0\]$/,""); u[nm]=gl.getUniformLocation(p,nm); } return {p,u}; };
    this.main=prog(VS,FS); this.shp=prog(SVS,SFS); this.quad=prog(QVS,QFS);
    this.vbo=[0,1,2].map(()=>gl.createBuffer()); this.vao=[0,1,2].map(()=>gl.createVertexArray()); this.nv=[0,0,0];
    for (const i of [0,1,2]) { gl.bindVertexArray(this.vao[i]); gl.bindBuffer(gl.ARRAY_BUFFER,this.vbo[i]); [[0,3,0],[1,3,12],[2,3,24],[3,1,36]].forEach(([l,n,o])=>{ gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l,n,gl.FLOAT,false,40,o); }); }
    this.qvao=gl.createVertexArray();
    this.sm=gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D,this.sm); gl.texStorage2D(gl.TEXTURE_2D,1,gl.DEPTH_COMPONENT16,SM_D*SM_X,SM_D*SM_Y);
    for (const [a,b] of [[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE],[gl.TEXTURE_COMPARE_MODE,gl.COMPARE_REF_TO_TEXTURE],[gl.TEXTURE_COMPARE_FUNC,gl.LEQUAL]]) gl.texParameteri(gl.TEXTURE_2D,a,b);
    this.sfb=gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER,this.sfb); gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,this.sm,0); gl.drawBuffers([gl.NONE]); gl.readBuffer(gl.NONE);
    this.az=.45; this.el=.16; this.dist=5000; this.tgt=[0,1100,300]; this.fov=.62; this.azLim=[-1.05,1.05]; this.mats=[]; this.leds=[]; this.evening=0; this.acc=0; this.need=true; this.groups=[]; this.dynSrc=[]; this.bounds={c:[0,1200,400],r:3000};
    this.maxAcc = opt.maxAcc || 40; this.dead=false;
    this.ctl(); this.resize();
    this.ro = new ResizeObserver(()=>this.resize()); this.ro.observe(cv);
    this.io = new IntersectionObserver(e=>{ this.vis=e[0].isIntersecting; if(this.vis) this.kick(); }); this.io.observe(cv); this.vis=true;
    cv.addEventListener("webglcontextlost",e=>{ e.preventDefault(); this.dead=true; opt.onLost&&opt.onLost(); });
    this.kick();
  }
  kick(){ if(!this.raf && !this.dead && !this.opt.manual) this.raf=requestAnimationFrame(t=>{ this.raf=0; this.tick(t); }); }
  dirty(shadow){ this.acc=0; if(shadow) this.shDirty=true; this.need=true; this.kick(); }
  resize(){ const r=this.cv.getBoundingClientRect(), k=this.opt.dpr||Math.min(devicePixelRatio||1,2); const w=Math.max(2,Math.round((this.opt.w||r.width)*k)),h=Math.max(2,Math.round((this.opt.h||r.height)*k)); if(this.cv.width===w&&this.cv.height===h&&this.fbo) return; this.cv.width=w; this.cv.height=h; this.targets(w,h); if(this.onfit) this.onfit(); this.dirty(true); }
  targets(w,h){ const gl=this.gl; if(this.fbo){ for(const f of [this.fbo,this.rfb,this.afb]) gl.deleteFramebuffer(f); gl.deleteTexture(this.rt); gl.deleteTexture(this.at); gl.deleteRenderbuffer(this.cb); gl.deleteRenderbuffer(this.db); }
    const F=this.hdr?gl.RGBA16F:gl.RGBA8; const ns=Math.min(4,gl.getInternalformatParameter(gl.RENDERBUFFER,F,gl.SAMPLES)[0]||0);
    const tex=()=>{ const t=gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D,t); gl.texStorage2D(gl.TEXTURE_2D,1,F,w,h); for(const a of [gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER]) gl.texParameteri(gl.TEXTURE_2D,a,gl.NEAREST); for(const a of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T]) gl.texParameteri(gl.TEXTURE_2D,a,gl.CLAMP_TO_EDGE); return t; };
    this.cb=gl.createRenderbuffer(); gl.bindRenderbuffer(gl.RENDERBUFFER,this.cb); gl.renderbufferStorageMultisample(gl.RENDERBUFFER,ns,F,w,h);
    this.db=gl.createRenderbuffer(); gl.bindRenderbuffer(gl.RENDERBUFFER,this.db); gl.renderbufferStorageMultisample(gl.RENDERBUFFER,ns,gl.DEPTH_COMPONENT24,w,h);
    this.fbo=gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER,this.fbo); gl.framebufferRenderbuffer(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.RENDERBUFFER,this.cb); gl.framebufferRenderbuffer(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.RENDERBUFFER,this.db);
    this.rt=tex(); this.rfb=gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER,this.rfb); gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,this.rt,0);
    this.at=tex(); this.afb=gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER,this.afb); gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,this.at,0);
    if(gl.checkFramebufferStatus(gl.FRAMEBUFFER)!==gl.FRAMEBUFFER_COMPLETE && this.hdr){ this.hdr=false; return this.targets(w,h); }
  }
  /* ---------- сцена ---------- */
  setScene(sc){ this.sc=sc; this.mats=sc.mats; this.leds=sc.leds||[]; this.groups=sc.groups; const st=[],dy=[],ce=[]; for(const p of sc.parts) (p.ns?ce:p.g>=0?dy:st).push(p); this.stat=st; this.dyn=dy; this.upload(0,st); this.upload(1,dy); this.upload(2,ce); this.dirty(true); }
  vtx(parts){ const n=[]; for(const p of parts){ const t=[]; p.prof?lathe(p,t):boxTris(p,t); n.push([p,t]); } let c=0; for(const [,t] of n) c+=t.length; const a=new Float32Array(c*10); let i=0; const mir=this.sc.mirror;
    for(const [p,t] of n){ const g=p.g>=0?this.groups[p.g]:null, T=g?g.t:0, run=this.sc.runs[p.run||0], off=p.off||0; let co=1,si=0; if(g&&T&&(g.k==="v"||g.k==="h")){ co=Math.cos(g.a*T); si=Math.sin(g.a*T); }
      for(const [P,N] of t){ let x=P[0],y=P[1],z=P[2],nx=N[0],ny=N[1],nz=N[2]; const lx=x,ly=y,lz=z;
        if(g&&T){ if(g.k==="v"){ const dx=x-g.u,dz=z-g.d; x=g.u+dx*co+dz*si; z=g.d-dx*si+dz*co; const q=nx; nx=q*co+nz*si; nz=-q*si+nz*co; }
          else if(g.k==="h"){ const dy=y-g.y,dz=z-g.d; y=g.y+dy*co-dz*si; z=g.d+dy*si+dz*co; const q=ny; ny=q*co-nz*si; nz=q*si+nz*co; }
          else if(g.k==="z") z+=g.a*T; else if(g.k==="x") x+=g.a*T; }
        let wx,wy=y,wz,mx,mz; if(run.side){ wx=run.x+z; wz=run.z+x; mx=nz; mz=nx; } else { wx=run.x+x; wz=run.z+z; mx=nx; mz=nz; }
        if(mir!=null){ wx=mir-wx; mx=-mx; }
        a[i++]=wx;a[i++]=wy;a[i++]=wz;a[i++]=mx;a[i++]=ny;a[i++]=mz;a[i++]=lx+off;a[i++]=ly+off*1.7;a[i++]=lz;a[i++]=p.m; } }
    return a; }
  upload(i,parts){ const gl=this.gl,a=this.vtx(parts); gl.bindBuffer(gl.ARRAY_BUFFER,this.vbo[i]); gl.bufferData(gl.ARRAY_BUFFER,a,i?gl.DYNAMIC_DRAW:gl.STATIC_DRAW); this.nv[i]=a.length/10; }
  open(ids,on){ let ch=false; this.groups.forEach((g,i)=>{ if(ids&&!ids.includes(i)) return; const v=on===undefined?(g.to>.5?0:1):on?1:0; if(g.to!==v){ g.to=v; ch=true; } }); if(ch){ this.anim=true; this.kick(); } }
  /* ---------- свет ---------- */
  lights(fr){ const D=[],C=[],ev=this.evening; const h=(i,b)=>{ let f=1,r=0; while(i>0){ f/=b; r+=f*(i%b); i=Math.floor(i/b); } return r; };
    const nk=5; const key=nrm([this.keyx==null?-.62:this.keyx,.62,.78]); const kx=nrm(crs([0,1,0],key)),ky=crs(key,kx);
    for(let i=0;i<NL;i++){ const s=fr*NL+i+1; if(i<nk){ const a=6.2831*((i+h(fr*nk+i+1,2)*.999)/nk+fr*.381966), r=.44*Math.sqrt((i+.5)/nk+(h(fr+1,3)-.5)/nk*.9); const u=r*Math.cos(a),v=r*Math.sin(a)*.8; D.push(nrm([key[0]+kx[0]*u+ky[0]*v,key[1]+kx[1]*u+ky[1]*v,key[2]+kx[2]*u+ky[2]*v])); const e=(1-.93*ev)*2.25/nk; C.push([e*1.0,e*.975,e*.93]); }
      else { const j=i-nk,m=NL-nk; const u=(j+h(fr*1+1,2)*.999)/m, v=((j*.618034+h(fr+1,3))%1); const ph=-Math.PI*.02+Math.PI*1.04*v, cy=.06+.94*u, sr=Math.sqrt(Math.max(0,1-cy*cy)); D.push(nrm([sr*Math.cos(ph),cy,Math.max(.03,sr*Math.sin(ph))])); const e=(1-.80*ev)*1.25/m; C.push([e*.96,e*.985,e*1.03]); } }
    return {D,C}; }
  shadows(fr){ const gl=this.gl,{D,C}=this.lights(fr),b=this.bounds,M=[]; gl.bindFramebuffer(gl.FRAMEBUFFER,this.sfb); gl.useProgram(this.shp.p); gl.enable(gl.DEPTH_TEST); gl.depthMask(true); gl.disable(gl.BLEND); gl.enable(gl.POLYGON_OFFSET_FILL); gl.polygonOffset(1.2,2); gl.clear(gl.DEPTH_BUFFER_BIT);
    for(let i=0;i<NL;i++){ gl.viewport(i%SM_X*SM_D,(i/SM_X|0)*SM_D,SM_D,SM_D); const d=D[i],r=b.r; const e=[b.c[0]+d[0]*r*2,b.c[1]+d[1]*r*2,b.c[2]+d[2]*r*2]; const m=mul(ortho(-r,r,-r,r,r*.8,r*3.4),look(e,b.c,Math.abs(d[1])>.98?[0,0,1]:[0,1,0])); M.push(m); gl.uniformMatrix4fv(this.shp.u.uVP,false,m); for(const k of [0,1]) if(this.nv[k]){ gl.bindVertexArray(this.vao[k]); gl.drawArrays(gl.TRIANGLES,0,this.nv[k]); } }
    gl.disable(gl.POLYGON_OFFSET_FILL); this.L={D,C,M}; this.lf=fr; }
  eye(){ const c=Math.cos(this.el); return [this.tgt[0]+this.dist*Math.sin(this.az)*c,this.tgt[1]+this.dist*Math.sin(this.el),this.tgt[2]+this.dist*Math.cos(this.az)*c]; }
  vp(){ const a=this.cv.width/this.cv.height; const f=a<1?2*Math.atan(Math.tan(this.fov/2)/Math.min(1,Math.max(.62,a))):this.fov; this.f=f; return mul(persp(f,a,60,60000),look(this.eye(),this.tgt)); }
  project(p){ const m=this.M||this.vp(); let [x,y,z]=p; const w=m[3]*x+m[7]*y+m[11]*z+m[15]; return [(m[0]*x+m[4]*y+m[8]*z+m[12])/w*.5+.5,.5-(m[1]*x+m[5]*y+m[9]*z+m[13])/w*.5,w]; }
  ray(u,v){ const e=this.eye(),f=nrm(sub(this.tgt,e)),x=nrm(crs(f,[0,1,0])),y=crs(x,f),t=Math.tan(this.f/2),a=this.cv.width/this.cv.height; const p=(u*2-1)*t*a,q=(1-v*2)*t; return {o:e,d:nrm([f[0]+x[0]*p+y[0]*q,f[1]+x[1]*p+y[1]*q,f[2]+x[2]*p+y[2]*q])}; }
  scene(jx,jy){ const gl=this.gl,u=this.main.u; gl.bindFramebuffer(gl.FRAMEBUFFER,this.fbo); gl.viewport(0,0,this.cv.width,this.cv.height); gl.clearColor(1.15,1.13,1.09,1); gl.enable(gl.DEPTH_TEST); gl.disable(gl.BLEND); gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT); gl.useProgram(this.main.p);
    this.M=this.vp(); gl.uniformMatrix4fv(u.uVP,false,this.M); gl.uniform2f(u.uJ,jx*2/this.cv.width,jy*2/this.cv.height); gl.uniform3fv(u.uEye,this.eye());
    const c=new Float32Array(160),p=new Float32Array(160),q=new Float32Array(160); this.mats.forEach((m,i)=>{ const l=lin(m.c); c.set([l[0],l[1],l[2],1],i*4); p.set([m.r==null?.5:m.r,m.me||0,m.t||0,m.k==null?1:m.k],i*4); q.set([m.ax==null?1:m.ax,(m.e||0)*(m.day==null?1:this.evening>.5?1:m.day),m.lift||0,0],i*4); }); gl.uniform4fv(u.uMC,c); gl.uniform4fv(u.uMP,p); gl.uniform4fv(u.uMQ,q);
    const f=new Float32Array(NL*16),d=new Float32Array(NL*3),e=new Float32Array(NL*3); for(let i=0;i<NL;i++){ f.set(this.L.M[i],i*16); d.set(this.L.D[i],i*3); e.set(this.L.C[i],i*3); } gl.uniformMatrix4fv(u.uSM,false,f); gl.uniform3fv(u.uLD,d); gl.uniform3fv(u.uLC,e);
    const n=Math.min(8,this.leds.length),A=new Float32Array(32),B=new Float32Array(32); this.leds.slice(0,8).forEach((l,i)=>{ const mir=this.sc.mirror,wr=([x,y,z])=>{ const r=this.sc.runs[l.run||0]; let X=r.side?r.x+z:r.x+x,Z=r.side?r.z+x:r.z+z; if(mir!=null) X=mir-X; return [X,y,Z]; }; A.set([...wr(l.a),l.dx||0],i*4); B.set([...wr(l.b),l.dy==null?-1:l.dy],i*4); }); gl.uniform1i(u.uNLed,n); gl.uniform4fv(u.uLed,A); gl.uniform4fv(u.uLedB,B); const ev=this.evening; const lk=.34+.9*ev; gl.uniform3f(u.uLedC,lk*1.0,lk*.80,lk*.56);
    const am=.25*(1-.80*ev); gl.uniform3f(u.uAmb,am,am*.985,am*.96); gl.uniform1f(u.uEnvK,1-.80*ev); gl.uniform1f(u.uTx,1/SM_D); gl.uniform1f(u.uKx,this.keyx==null?-.62:this.keyx); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D,this.sm); gl.uniform1i(u.uSh,0);
    for(const k of [0,1,2]) if(this.nv[k]){ gl.bindVertexArray(this.vao[k]); gl.drawArrays(gl.TRIANGLES,0,this.nv[k]); }
    const w=this.cv.width,h=this.cv.height; gl.bindFramebuffer(gl.READ_FRAMEBUFFER,this.fbo); gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER,this.rfb); gl.blitFramebuffer(0,0,w,h,0,0,w,h,gl.COLOR_BUFFER_BIT,gl.NEAREST); }
  accum(n){ const gl=this.gl; gl.disable(gl.DEPTH_TEST); gl.useProgram(this.quad.p); gl.bindVertexArray(this.qvao); gl.bindFramebuffer(gl.FRAMEBUFFER,this.afb); gl.viewport(0,0,this.cv.width,this.cv.height); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D,this.rt); gl.uniform1i(this.quad.u.uT,0); gl.uniform1i(this.quad.u.uMode,0); gl.uniform1f(this.quad.u.uA,1/(n+1)); if(n===0) gl.disable(gl.BLEND); else { gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA); } gl.drawArrays(gl.TRIANGLES,0,3); gl.disable(gl.BLEND); }
  present(){ const gl=this.gl; gl.disable(gl.DEPTH_TEST); gl.useProgram(this.quad.p); gl.bindVertexArray(this.qvao); gl.bindFramebuffer(gl.FRAMEBUFFER,null); gl.viewport(0,0,this.cv.width,this.cv.height); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D,this.at); gl.uniform1i(this.quad.u.uMode,1); gl.uniform1f(this.quad.u.uExp,this.evening>.5?1.1:.55); gl.drawArrays(gl.TRIANGLES,0,3); }
  frame(){ if(this.gl.isContextLost()) return; if(this.shDirty||this.lf==null||(this.acc===0&&this.lf!==0)){ this.shadows(0); this.shDirty=false; } else if(this.acc>0) this.shadows(this.acc);
    const n=this.acc,hx=[.5,.25,.75,.125,.625,.375,.875,.0625][n%8]-.5,hy=((n*.754877)%1)-.5; this.scene(n?hx:0,n?hy:0); this.accum(n); this.present(); this.acc++; }
  still(n){ this.dirty(true); for(let i=0;i<n;i++) this.frame(); }
  tick(t){ if(this.dead||!this.vis) return; const dt=Math.min(50,t-(this.pt||t)); this.pt=t; let go=false;
    if(this.anim){ let run=false; for(const g of this.groups){ if(g.t!==g.to){ const s=dt/520; g.p=Math.min(1,(g.p||0)+s); if(g.from==null){ g.from=g.t; g.p=0; } const e=g.p<.5?2*g.p*g.p:1-Math.pow(-2*g.p+2,2)/2; g.t=g.from+(g.to-g.from)*e; if(g.p>=1){ g.t=g.to; g.from=null; g.p=0; } else run=true; } } this.upload(1,this.dyn); this.shDirty=true; this.acc=0; this.need=true; if(!run) this.anim=false; go=true; if(this.oncam) this.oncam(); }
    if(this.vel&&!this.drag){ this.az+=this.vel*dt; this.vel*=Math.pow(.994,dt); this.clamp(); this.acc=0; this.need=true; if(Math.abs(this.vel)<2e-5) this.vel=0; go=true; }
    if(this.fly){ const f=this.fly; f.p=Math.min(1,f.p+dt/f.ms); const e=1-Math.pow(1-f.p,3); for(const k of ["az","el","dist"]) this[k]=f.a[k]+(f.b[k]-f.a[k])*e; this.tgt=f.a.tgt.map((v,i)=>v+(f.b.tgt[i]-v)*e); if(f.p>=1) this.fly=null; this.acc=0; this.need=true; go=true; }
    if(this.need){ this.frame(); this.need=false; if(this.drag||this.anim){ this.sl=(this.sl||16)*.85+dt*.15; if(this.sl>42&&(this.opt.dpr||9)>1){ const c=this.opt.dpr||Math.min(devicePixelRatio||1,2); if(c>1){ this.opt.dpr=Math.max(1,c*.75); this.sl=16; this.resize(); } } } if(this.oncam) this.oncam(); go=true; }
    else if(this.hdr&&this.acc<this.maxAcc&&!this.drag){ this.frame(); go=true; }
    if(go||this.anim||this.vel||this.fly||(this.hdr&&this.acc<this.maxAcc&&!this.drag)) this.kick(); }
  fit(box,m=.9,view){ /* box: [x0,y0,z0,x1,y1,z1]; m — доля кадра */
    const v=Object.assign({az:this.az,el:this.el,tgt:this.tgt.slice(),dist:this.dist},view||{}); const keep={az:this.az,el:this.el,tgt:this.tgt,dist:this.dist}; Object.assign(this,v); const C=[]; for(const x of [box[0],box[3]]) for(const y of [box[1],box[4]]) for(const z of [box[2],box[5]]) C.push([x,y,z]);
    let d=(box[3]-box[0]+box[4])*1.2; for(let it=0;it<14;it++){ this.dist=d; this.M=this.vp(); let x0=9,x1=-9,y0=9,y1=-9,bad=false; for(const c of C){ const [u,w,q]=this.project(c); if(q<200) bad=true; x0=Math.min(x0,u);x1=Math.max(x1,u);y0=Math.min(y0,w);y1=Math.max(y1,w); } if(bad){ d*=1.5; continue; } const k=Math.max((x1-x0)/m,(y1-y0)/(m*(v.my||1))); const a=this.cv.width/this.cv.height,tn=Math.tan(this.f/2); const right=[Math.cos(this.az),0,-Math.sin(this.az)]; const sx=((x0+x1)/2-.5)*2*tn*a*d,sy=(.5-(y0+y1)/2)*2*tn*d; this.tgt=[this.tgt[0]+right[0]*sx,this.tgt[1]+sy,this.tgt[2]+right[2]*sx]; d*=.35+.65*k; }
    const out={az:v.az,el:v.el,dist:d,tgt:this.tgt.slice()}; Object.assign(this,keep); return out; }
  clamp(){ this.az=Math.max(this.azLim[0],Math.min(this.azLim[1],this.az)); this.el=Math.max(-.02,Math.min(.85,this.el)); const m=this.base||this.dist; this.dist=Math.max(m*.38,Math.min(m*1.35,this.dist)); }
  flyTo(b,ms=700){ if(matchMedia("(prefers-reduced-motion: reduce)").matches){ Object.assign(this,b); this.dirty(); return; } this.vel=0; this.fly={p:0,ms,a:{az:this.az,el:this.el,dist:this.dist,tgt:this.tgt.slice()},b:Object.assign({az:this.az,el:this.el,dist:this.dist,tgt:this.tgt.slice()},b)}; this.kick(); }
  ctl(){ const cv=this.cv,P=new Map(); let lx,ly,mv,pd,t0,sx,sy; cv.style.touchAction="pan-y";
    cv.addEventListener("pointerdown",e=>{ P.set(e.pointerId,[e.clientX,e.clientY]); try{ cv.setPointerCapture(e.pointerId); }catch(_){ } lx=sx=e.clientX; ly=sy=e.clientY; mv=0; t0=performance.now(); this.vel=0; this.fly=null; this.drag=true; pd=0; });
    cv.addEventListener("pointermove",e=>{ if(!P.has(e.pointerId)) return; P.set(e.pointerId,[e.clientX,e.clientY]); if(P.size>=2){ const [a,b]=[...P.values()],d=Math.hypot(a[0]-b[0],a[1]-b[1]); if(pd){ this.dist*=pd/d; this.clamp(); this.dirty(); } pd=d; mv=99; return; } const dx=e.clientX-lx,dy=e.clientY-ly; lx=e.clientX; ly=e.clientY; mv+=Math.abs(dx)+Math.abs(dy); if(mv<5) return; const k=2.6/Math.max(320,cv.clientWidth); this.az-=dx*k; if(e.pointerType==="mouse") this.el+=dy*k; const n=performance.now(); this.vel=-dx*k/Math.max(8,n-(this.lt||n-16)); this.lt=n; this.vel=Math.max(-.004,Math.min(.004,this.vel)); this.clamp(); this.dirty(); if(!this.touched){ this.touched=true; this.ontouch&&this.ontouch(); } });
    const up=e=>{ if(!P.has(e.pointerId)) return; P.delete(e.pointerId); pd=0; if(P.size) return; this.drag=false; if(performance.now()-(this.lt||0)>60) this.vel=0; if(e.type==="pointerup"&&mv<8&&performance.now()-t0<500&&this.onpick){ const r=cv.getBoundingClientRect(); this.onpick((e.clientX-r.left)/r.width,(e.clientY-r.top)/r.height); } this.kick(); };
    cv.addEventListener("pointerup",up); cv.addEventListener("pointercancel",up);
    cv.addEventListener("wheel",e=>{ if(!e.ctrlKey&&!this.wheelOn) return; e.preventDefault(); this.dist*=Math.exp(e.deltaY*.0012); this.clamp(); this.dirty(); },{passive:false}); }
}
window.NDView = View; window.NDGeo = { boxTris, lathe, lin };
})();
