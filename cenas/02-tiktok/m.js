import * as T from 'three';
const W=1080,H=1920,L=24;
const R=new T.WebGLRenderer({preserveDrawingBuffer:true,antialias:false});R.setSize(W,H,false);R.outputColorSpace=T.LinearSRGBColorSpace;R.autoClear=false;
let sd=11;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
const N=256,g=new Uint8Array(N*N*4);for(let i=0;i<g.length;i++)g[i]=rnd()*256;const nt=new T.DataTexture(g,N,N);nt.wrapS=nt.wrapT=T.RepeatWrapping;nt.minFilter=nt.magFilter=T.LinearFilter;nt.needsUpdate=true;
const ld=new T.TextureLoader();const [im,mk,fo]=await Promise.all(['cena.jpg','mask.png','fogos.jpg'].map(f=>ld.loadAsync(f)));for(const x of[im,mk,fo]){x.colorSpace=T.NoColorSpace;x.generateMipmaps=false;x.minFilter=x.magFilter=T.LinearFilter;x.wrapS=x.wrapT=T.MirroredRepeatWrapping}
const U={im:{value:im},mk:{value:mk},fo:{value:fo},nt:{value:nt},p:{value:0}};
const post=new T.ShaderMaterial({uniforms:U,depthTest:false,depthWrite:false,vertexShader:`varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}`,fragmentShader:`
#define TAU 6.2831853
#define L 24.
varying vec2 v;uniform sampler2D im,mk,nt,fo;uniform float p;
float vn(vec2 q){vec2 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);return texture2D(nt,(i+f+.5)/256.).r;}
float fb(vec2 q){float a=.5,s=0.;for(int i=0;i<3;i++){s+=a*vn(q);q=mat2(1.6,-1.2,1.2,1.6)*q+3.7;a*=.5;}return s;}
vec3 I(vec2 q){return texture2D(im,vec2(q.x,1.-q.y)).rgb;}
vec3 K(vec2 q){return texture2D(mk,vec2(q.x,1.-q.y)).rgb;}
float w(float k,float h){return sin(TAU*k*p+h);} // k inteiro: ciclos por laco
float dn(vec2 q,vec2 vel,float n){float per=L/n,a=fract(p*n),b=fract(p*n+.5);float A=1.-abs(2.*a-1.);return mix(fb(q-vel*per*(b-.5)+vec2(37.,11.)),fb(q-vel*per*(a-.5)),smoothstep(0.,1.,A));}
float h1(float n){return texture2D(nt,vec2(fract(n*.6180339),fract(n*.7548777))).r;}
// fogos distantes atras da cortina: abrem devagar, caem de leve e somem; nunca clarao
vec3 F(vec2 q,vec2 c,float s,float ini,float dur,float k){float a=fract(p-ini/L)*L/dur;if(a>=1.)return vec3(0.);
 float g=1.-pow(1.-a,3.4);float e=smoothstep(0.,.20,a)*(1.-smoothstep(.38,1.,a));vec2 d=(q-c)*vec2(1.7778,1.);
 vec3 cor=k<.5?vec3(1.,.80,.55):k<1.5?vec3(1.,.36,.40):vec3(.42,.60,1.);vec3 r=cor*exp(-dot(d,d)/(s*s)*2.2)*e*.07;
 d.y-=.020*a*a;vec2 u=d/(s*mix(.10,1.,g));if(max(abs(u.x),abs(u.y))<.98){vec2 t=vec2((k+.5+u.x*.5)/3.,.5-u.y*.5);r+=texture2D(fo,t).rgb*e*.80;}
 return r;}
void main(){
 vec2 q=vec2(.620+(v.x-.5)*.464,((1.-v.y)*1920.-330.)/1310.);float borda=smoothstep(-.24,.10,q.y)*smoothstep(1.21,.96,q.y);
 float z=.985;q=(q-vec2(.54,.60))*z+vec2(.54,.60);
 // respiracao: 6 por laco (uma a cada 4 s), sobe rapido e desce devagar
 float u=fract(p*6.);float br=u<.42?smoothstep(0.,.42,u):1.-smoothstep(.42,1.,u);
 vec3 k=K(q);
 float cab=exp(-pow((q.x-.53)/.075,2.)-pow((q.y-.60)/.10,2.));
 q.y+=k.b*.0072*br*smoothstep(.70,.40,q.y)+cab*.0011*br;q.x+=k.b*.0022*br*(q.x-.42)*4.;
 k=K(q);
 // cortina: balanco minimo
 q.x+=k.r*.0009*(w(2.,q.y*3.)+.5*w(3.,q.x*30.));
 vec3 c=I(q);
 // fogos atras do tecido (a trama da cortina filtra a luz)
 float lu=dot(c,vec3(.3,.6,.1));float tr=k.r*mix(.75,1.15,smoothstep(.10,.40,lu))*smoothstep(.40,.27,q.y);
 vec3 f=F(q,vec2(.466,.115),.080,.5,6.,0.)+F(q,vec2(.640,.130),.092,4.2,6.5,1.)+F(q,vec2(.758,.170),.066,8.4,6.,2.)+F(q,vec2(.452,.165),.062,11.6,6.,1.)+F(q,vec2(.655,.095),.076,15.,6.5,0.)+F(q,vec2(.480,.100),.070,18.6,5.5,2.)+F(q,vec2(.622,.185),.056,21.,5.5,0.);
 c+=f*tr;
 // luzes da arvore e do cordao, cada uma no seu ritmo
 float id=floor(q.x*70.)+floor(q.y*40.)*7.;c*=1.+k.g*.20*w(2.+floor(h1(id)*4.),h1(id+9.)*6.28);
 // abajur, vela e mostrador do radio
 vec2 as=vec2(1.7778,1.);float vl=.6*w(19.,.4)+.4*w(43.,2.);
 float dv=length((q-vec2(.913,.480))*as);c+=vec3(1.,.55,.18)*(.05+.028*vl)*exp(-dv*20.);
 float dl=length((q-vec2(.168,.215))*as);c*=1.+.022*(w(2.,1.)+.5*w(5.,0.))*exp(-dl*3.);
 float dr=length((q-vec2(.728,.562))*as*vec2(.62,1.));c+=vec3(1.,.62,.16)*(.045+.030*w(3.,0.))*exp(-dr*11.);
 float gr=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5;c+=gr*.008;
 c=pow(max(c,0.),vec3(.93));c=mix(vec3(.030,.017,.012),c,borda);
 gl_FragColor=vec4(c,1.);}`});
const PS=new T.Scene();PS.add(new T.Mesh(new T.PlaneGeometry(2,2),post));const oc=new T.OrthographicCamera(-1,1,1,-1,0,1);
// poeira dourada em 3D, bem discreta, iluminada pelo abajur
const S=new T.Scene(),cam=new T.PerspectiveCamera(40,W/H,.1,40);const n=90,pos=new Float32Array(n*3),a=new Float32Array(n*4);
for(let i=0;i<n;i++){pos.set([rnd(),rnd(),2.5+rnd()*10],i*3);a.set([rnd(),rnd(),rnd(),rnd()],i*4)}
const ge=new T.BufferGeometry();ge.setAttribute('position',new T.BufferAttribute(pos,3));ge.setAttribute('a',new T.BufferAttribute(a,4));
const po=new T.Points(ge,new T.ShaderMaterial({transparent:true,depthTest:false,depthWrite:false,blending:T.AdditiveBlending,uniforms:U,vertexShader:`
uniform float p;attribute vec4 a;varying float o;void main(){float z=position.z,h=z*.73,w=h*1.78;vec3 P;float f=a.x>.5?1.:0.;
 P.y=(fract(position.y+p*f)-.5)*h;P.x=(position.x-.5)*w+.12*sin(6.28318*(p*(1.+floor(a.y*2.))+a.w));P.z=-z;
 vec4 m=viewMatrix*vec4(P,1.);gl_Position=projectionMatrix*m;gl_PointSize=max(26./z*(.6+a.z),2.);
 o=.13*(.35+.65*a.w)*(.5+.5*sin(6.28318*(p*2.+a.y)))*smoothstep(0.,.12,fract(position.y+p*f))*smoothstep(1.,.88,fract(position.y+p*f))*smoothstep(.15,.7,position.x);}`,
fragmentShader:`varying float o;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(1.,.66,.30,o*smoothstep(1.,.1,d));}`}));po.frustumCulled=false;S.add(po);
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const x=cv.getContext('2d');
window.draw=(t)=>{U.p.value=(t/L)%1;R.clear();R.render(PS,oc);R.render(S,cam);x.drawImage(R.domElement,0,0);return cv.toDataURL('image/jpeg',.94)};window.ready=1;
