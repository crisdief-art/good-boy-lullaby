import * as T from 'three';
const W=1080,H=1920,L=24;
const R=new T.WebGLRenderer({preserveDrawingBuffer:true,antialias:false});R.setSize(W,H,false);R.outputColorSpace=T.LinearSRGBColorSpace;R.autoClear=false;
let sd=11;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
const N=256,g=new Uint8Array(N*N*4);for(let i=0;i<g.length;i++)g[i]=rnd()*256;const nt=new T.DataTexture(g,N,N);nt.wrapS=nt.wrapT=T.RepeatWrapping;nt.minFilter=nt.magFilter=T.LinearFilter;nt.needsUpdate=true;
const ld=new T.TextureLoader();const [im,mk,fo,tp]=await Promise.all(['cena.jpg','mask.png','luz.png','topo.jpg'].map(f=>ld.loadAsync(f)));for(const x of[im,mk,fo,tp]){x.colorSpace=T.NoColorSpace;x.generateMipmaps=false;x.minFilter=x.magFilter=T.LinearFilter;x.wrapS=x.wrapT=T.MirroredRepeatWrapping}
const U={im:{value:im},mk:{value:mk},fo:{value:fo},tp:{value:tp},nt:{value:nt},p:{value:0}};
const post=new T.ShaderMaterial({uniforms:U,depthTest:false,depthWrite:false,vertexShader:`varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}`,fragmentShader:`
#define TAU 6.2831853
#define L 24.
varying vec2 v;uniform sampler2D im,mk,nt,fo,tp;uniform float p;
float vn(vec2 q){vec2 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);return texture2D(nt,(i+f+.5)/256.).r;}
float fb(vec2 q){float a=.5,s=0.;for(int i=0;i<3;i++){s+=a*vn(q);q=mat2(1.6,-1.2,1.2,1.6)*q+3.7;a*=.5;}return s;}
vec3 I(vec2 q){if(q.y<0.)return texture2D(tp,vec2(q.x,1.+q.y/.46)).rgb;return texture2D(im,vec2(q.x,1.-q.y)).rgb;}
vec3 K(vec2 q){return texture2D(mk,vec2(q.x,1.-q.y)).rgb;}
float w(float k,float h){return sin(TAU*k*p+h);} // k inteiro: ciclos por laco
float dn(vec2 q,vec2 vel,float n){float per=L/n,a=fract(p*n),b=fract(p*n+.5);float A=1.-abs(2.*a-1.);return mix(fb(q-vel*per*(b-.5)+vec2(37.,11.)),fb(q-vel*per*(a-.5)),smoothstep(0.,1.,A));}
float h1(float n){return texture2D(nt,vec2(fract(n*.6180339),fract(n*.7548777))).r;}
void main(){
 vec2 q=vec2(.553+(v.x-.5)*.5350,((1.-v.y)*1920.-500.)/1135.5);float borda=(.50+.50*smoothstep(-.44,-.05,q.y))*smoothstep(1.05,.92,q.y);
 // respiracao: 6 por laco (uma a cada 4 s), sobe rapido e desce devagar
 float u=fract(p*6.);float br=u<.42?smoothstep(0.,.42,u):1.-smoothstep(.42,1.,u);
 vec2 q0=q;vec3 k=K(q);vec3 m=texture2D(fo,vec2(q.x,1.-q.y)).rgb; if(q.y<0.){m=vec3(0.);k=vec3(0.,1.,0.);}
 float cab=exp(-pow((q.x-.39)/.10,2.)-pow((q.y-.17)/.17,2.));
 q.x-=k.b*.0046*br*(q.x-.475)*5.;q.y+=k.b*.0030*br*smoothstep(.85,.35,q.y)+cab*.0018*br;
 // brisa: uma onda lenta que passa da esquerda para a direita
 float vento=.62+.38*w(2.,-q.x*5.)+.20*w(5.,-q.x*9.+1.);
 vec2 vb=vec2(vn(q0*vec2(26.,15.)),vn(q0*vec2(26.,15.)+40.))*6.2831853; // cada folha com sua fase
 vec2 vf=vec2(vn(q0*vec2(60.,34.)+9.),vn(q0*vec2(60.,34.)+77.))*6.2831853;
 // folhas e flores perto: balanco grande no galho + tremor fino em cada folha
 float galho=q0.y<.24?smoothstep(-.10,.24,q0.y)*(.4+1.6*q0.x):smoothstep(.62,.28,q0.y);
 vec2 fo1=vec2(w(3.,q0.y*3.+q0.x*2.)+.35*w(5.,1.),.45*w(3.,1.2+q0.x*4.))*.0052*galho
  +vec2(w(8.,vb.x),w(7.,vb.y))*.0015+vec2(w(15.,vf.x),w(13.,vf.y))*.00075;
 q+=fo1*k.r*vento;
 // jardim ao fundo: mais lento, desfocado
 q+=k.g*vento*(vec2(w(4.,q0.x*14.+vb.x*.5),w(3.,q0.x*9.+vb.y*.5))*.0038+vec2(w(9.,vf.x),w(8.,vf.y))*.0006);
 // pelo ao vento, so na ponta
 q+=m.r*smoothstep(.20,.60,q0.y)*smoothstep(.90,.70,q0.y)*vento*vec2(w(6.,q0.y*26.+vb.x*.4),.3*w(7.,q0.x*30.))*.00055;
 vec3 c=I(q);
 // raios de sol entre as folhas: clareiam e escurecem devagar
 vec2 as=vec2(1.7778,1.);vec2 sol=(q0-vec2(.03,.02))*as;float ang=atan(sol.y,sol.x),dist=length(sol);
 float raio=dn(vec2(ang*9.,1.7),vec2(.16,0.),2.)*.65+dn(vec2(ang*21.,5.),vec2(-.22,0.),3.)*.35;
 float onde=smoothstep(.05,.22,dist)*smoothstep(1.05,.35,dist)*(1.-m.b*.75);
 c+=vec3(1.,.80,.44)*max(raio-.34,0.)*onde*.46;
 // sombra das folhas andando no piso
 float sb=dn(vec2(q0.x*11.+q0.y*9.,q0.y*26.),vec2(.30,.12),4.);c*=1.+m.g*(sb-.44)*.42;
 // luz quente no pelo, muito leve
 c*=1.+m.b*.030*(w(2.,.6)+.5*w(5.,2.));
 // brilho das folhas de cima
 c*=1.+k.r*(1.-smoothstep(.20,.30,q0.y))*.10*w(4.,vb.x+q0.x*6.);
 // mostrador do radio
 float dr=length((q-vec2(.683,.382))*as*vec2(.62,1.));c+=vec3(1.,.60,.14)*(.030+.030*w(3.,0.))*exp(-dr*13.);
 float gr=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5;c+=gr*.008;
 
 c=mix(vec3(.030,.034,.020),c,borda);gl_FragColor=vec4(c,1.);}`});
const PS=new T.Scene();PS.add(new T.Mesh(new T.PlaneGeometry(2,2),post));const oc=new T.OrthographicCamera(-1,1,1,-1,0,1);
// poeira dourada em 3D, bem discreta, no sol da manha
const S=new T.Scene(),cam=new T.PerspectiveCamera(40,W/H,.1,40);const n=90,pos=new Float32Array(n*3),a=new Float32Array(n*4);
for(let i=0;i<n;i++){pos.set([rnd(),rnd(),2.5+rnd()*10],i*3);a.set([rnd(),rnd(),rnd(),rnd()],i*4)}
const ge=new T.BufferGeometry();ge.setAttribute('position',new T.BufferAttribute(pos,3));ge.setAttribute('a',new T.BufferAttribute(a,4));
const po=new T.Points(ge,new T.ShaderMaterial({transparent:true,depthTest:false,depthWrite:false,blending:T.AdditiveBlending,uniforms:U,vertexShader:`
uniform float p;attribute vec4 a;varying float o;void main(){float z=position.z,h=z*.73,w=h*1.78;vec3 P;float f=a.x>.5?1.:0.;
 P.y=(fract(position.y+p*f)-.5)*h;P.x=(position.x-.5)*w+.12*sin(6.28318*(p*(1.+floor(a.y*2.))+a.w));P.z=-z;
 vec4 m=viewMatrix*vec4(P,1.);gl_Position=projectionMatrix*m;gl_PointSize=max(26./z*(.6+a.z),2.);
 o=.30*(.35+.65*a.w)*(.5+.5*sin(6.28318*(p*2.+a.y)))*smoothstep(0.,.12,fract(position.y+p*f))*smoothstep(1.,.88,fract(position.y+p*f))*smoothstep(1.,.3,position.x);}`,
fragmentShader:`varying float o;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(1.,.86,.52,o*smoothstep(1.,.1,d));}`}));po.frustumCulled=false;S.add(po);
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const x=cv.getContext('2d');
window.draw=(t)=>{U.p.value=(t/L)%1;R.clear();R.render(PS,oc);R.render(S,cam);x.drawImage(R.domElement,0,0);return cv.toDataURL('image/jpeg',.94)};window.ready=1;
