// SPRAY: snow thrown by the tyres, as separate grains. Every grain leaves a real tyre at a real moment, flies, falls, and is drawn as a short streak
// along its own movement on screen. No smoke, no sprites of clouds.
import*as T from'three';import{V,mix,ss}from'./util.js';
export function spray({sc,cam,ground,RF,sun,W},{N=440000,life=1.25,lx=1.55,lw=.93}={}){
 const q=new T.PlaneGeometry(1,1),g=new T.InstancedBufferGeometry();g.index=q.index;g.setAttribute('position',q.attributes.position);
 const P=new Float32Array(N*4),U=new Float32Array(N*4),ap=new T.InstancedBufferAttribute(P,4),au=new T.InstancedBufferAttribute(U,4);ap.setUsage(T.DynamicDrawUsage);au.setUsage(T.DynamicDrawUsage);g.setAttribute('a',ap);g.setAttribute('b',au);g.instanceCount=N;
 const un={S:{value:sun.clone()},cv:{value:V()},car:{value:new T.Matrix4()},asp:{value:9/16},sh:{value:.0062}};
 const m=new T.Mesh(g,new T.ShaderMaterial({uniforms:un,transparent:true,depthWrite:false,vertexShader:`attribute vec4 a,b;uniform vec3 S,cv;uniform mat4 car;uniform float asp,sh;varying vec2 u;varying vec3 col;varying float al,ro;
 void main(){vec3 w=a.xyz;float sz=a.w;u=position.xy*2.;if(sz<=0.){gl_Position=vec4(2.,2.,2.,1.);return;}
  mat4 vp=projectionMatrix*viewMatrix;vec4 c=vp*vec4(w,1.),e=vp*vec4(w-(b.xyz-cv)*sh,1.);if(c.w<.6||e.w<.4){gl_Position=vec4(2.,2.,2.,1.);return;}
  vec2 p=c.xy/c.w,o=e.xy/e.w,k=vec2(asp,1.),d=(p-o)*k;float L=length(d),r=sz*projectionMatrix[1][1]/c.w;r=min(r,.0075);float rr=max(r,.0011);vec2 x=L>1e-5?d/L:vec2(1.,0.),y=vec2(-x.y,x.x);
  vec2 f=x*(position.x*(L+rr))+y*(position.y*rr);gl_Position=vec4(((p+o)*.5+f/k)*c.w,c.z,c.w);
  // the truck really shades the snow behind it: a ray to the sun against its body
  vec3 q=(car*vec4(w,1.)).xyz,sd=normalize(mat3(car)*S),t0=(vec3(-1.05,.45,-2.4)-q)/sd,t1=(vec3(1.05,1.75,2.3)-q)/sd,n=min(t0,t1),mx=max(t0,t1);float A=max(max(n.x,n.y),n.z),B=min(mx.x,min(mx.y,mx.z)),lit=(B>max(A,0.))?.10:1.;
  float bk=pow(max(dot(normalize(w-cameraPosition),S),0.),6.);
  ro=b.w;col=mix(vec3(.15,.27,.50),vec3(.36,.50,.70),b.w)+vec3(1.42,1.06,.70)*lit*(.10+.85*b.w*b.w+.9*bk);col+=vec3(2.4,2.1,1.7)*lit*step(.985,fract(b.w*91.7));
  al=clamp(r/rr,0.,1.)*mix(1.,rr/(L*.35+rr),.25)*smoothstep(2.2,6.,c.w);}`,fragmentShader:`varying vec2 u;varying vec3 col;varying float al,ro;void main(){float r=length(u*vec2(1.,1.));float a=1.-smoothstep(.55,1.,r);gl_FragColor=vec4(col*mix(.78,1.08,smoothstep(-.7,.7,u.y)),a*al);}`}));
 m.frustumCulled=false;m.renderOrder=7;sc.add(m);RF.hide.push(m);RF.spray=m;
 const vh=(x,z)=>{const s=Math.sin(x*127.1+z*311.7)*43758.5453;return s-Math.floor(s);},vN=(x,z)=>{const i=Math.floor(x),k=Math.floor(z);let f=x-i,g=z-k;f=f*f*(3-2*f);g=g*g*(3-2*g);return mix(mix(vh(i,k),vh(i+1,k),f),mix(vh(i,k+1),vh(i+1,k+1),f),g);},h=(i,k)=>{const s=Math.sin((i%99991)*12.9898+k*78.233)*43758.5453;return s-Math.floor(s);},rate=N/life,cp=V(),cq=V();
 return(t,cam0)=>{const D=RF.drive,n0=Math.floor(t*rate),bodyAt=new Map();
  // camera speed, so streaks are what this camera would really see
  un.cv.value.set(0,0,-W.speed);const bt=te=>{const k=Math.round(te*240);let b=bodyAt.get(k);if(!b){b=D.body(k/240);b.cy=Math.cos(b.yaw);b.sy=Math.sin(b.yaw);b.as=Math.abs(b.s);bodyAt.set(k,b);}return b;};
  for(let i=0;i<N;i++){const k=n0-i,te=k/rate,a=t-te,o=i*4;P[o+3]=0;const b=bt(te);const wh=(k&3),rear=(wh<3);let sd=wh===3?((k>>2)&1?1:-1):(wh&1?1:-1);
   // clumps: grains that leave together fly together, which makes ropes and fingers instead of fog
   const G=Math.floor(k/520)*8+(wh*2+((k>>2)&1)),g1=h(G,1),g2=h(G,2),g3=h(G,3),r1=h(k,1),r2=h(k,2),r3=h(k,3),r4=h(k,4),r5=h(k,5);
   let pw=b.c*(.34+.80*b.as)+b.imp*1.0;if(!b.c||(wh===3&&b.as<.55&&b.imp<.3&&h(k,11)>.2))continue;if(b.as>.3&&b.imp<.35&&h(k,9)>.06)sd=-Math.sign(b.s);pw*=1+.35*ss(Math.abs(b.f),1.3,2.2);if(r4>Math.min(1,.12+pw*.85))continue;
   const z=rear?lx+.25:-lx+.1,x=sd*lw+(r1-.5)*.34,X=b.x+x*b.cy+z*b.sy,Z=b.z-x*b.sy+z*b.cy,gy=ground(X,Z),out=-Math.sign(b.s||1);
   let vx,vy,vz;const j=(q,w)=>(q-.5)*w,sp=.55+.45*g1+.25*r2;
   // a curtain: throw speed and angle change smoothly along it, most grains ride its outer edge, noise tears the edge into fingers
   const loose=h(k,10)>.86,u=Math.pow(r1,.8),ny=vN(te*17+wh*31,u*5+wh*7),nf=vN(te*46+wh*13,u*13),M=loose?.25+.75*r2:(.55+.42*ny+.42*nf*nf)*(1-.30*r2*r2),sw=Math.max(ss(b.as,.25,.8),b.imp),lat=mix(sd*.75,out,ss(b.as,.25,.8)),el=mix(.10,1.2,u)*mix(.32,1,sw)+j(r3,.05);
   if(rear){const IM=Math.min(1,Math.max(0,b.imp-.25)*2.2),v=(2.8+12.2*pw)*(1-.22*IM)*mix(.72,1,sw)*M,ch=Math.cos(el)*v;let hx=b.sy*.75+lat*(.35+.55*b.as)*(1-IM)+sd*1.5*IM,hz=b.cy*.75;const L=Math.hypot(hx,hz);vx=hx/L*ch+j(r5,.5);vz=hz/L*ch-W.speed*.60;vy=Math.sin(el)*v;}
   else{const v=(1.6+7.4*pw)*M,ch=Math.cos(el)*v;vx=(out*b.as+sd*b.imp)*ch+j(r5,.5);vz=-W.speed*.72-ch*.25;vy=Math.sin(el)*v*.85;}
   if(b.imp>.25){const uu=b.imp;vx+=sd*(2+5*ny)*uu;vy+=(.6+2.5*nf)*uu;}
   const fine=r5*r5,kd=.35+1.5*(1-fine),e=(1-Math.exp(-kd*a))/kd,y=gy+.04+vy*e-(a-e)/kd*9.8*.92;const px=X+vx*e+j(h(k,6),.06+.35*a),pz=Z+vz*e+j(h(k,7),.06+.35*a);if(y<ground(px,pz)-.02)continue;
   const d=Math.exp(-kd*a);P[o]=px;P[o+1]=y;P[o+2]=pz;P[o+3]=mix(.0072,.024,Math.pow(fine,2.4))*(1-ss(a,life*.75,life)*.9)*(1-ss(y-gy,2.6,4.4));if(P[o+3]<.0012){P[o+3]=0;continue;}U[o]=vx*d;U[o+1]=vy*d-(1-d)/kd*9.8;U[o+2]=vz*d;U[o+3]=.999*Math.min(1,Math.max(0,ss(u,.30,1)*.45+nf*nf*.75-r2*.35+j(h(k,8),.25)));}
  ap.needsUpdate=au.needsUpdate=true;};
}
