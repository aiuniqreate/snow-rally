// stage 0 = the toy version of the same shot, 1..10 = one upgrade per word, 10 = the finished look, untouched
import * as T from 'three';import{road}from'./drive.js';
const lam=(c,o={})=>new T.MeshLambertMaterial({color:c,flatShading:true,...o});
const box=(w,h,d,x,y,z,m)=>{const q=new T.Mesh(new T.BoxGeometry(w,h,d),m);q.position.set(x,y,z);return q;};
const rnd=(i,k)=>{const s=Math.sin(i*127.1+k*311.7)*43758.5453;return s-Math.floor(s);};
function toyTruck(ws){const g=new T.Group(),b=lam('#ff3f38'),k=lam('#2b2f3a'),w=lam('#ffffff'),r=lam('#ffd23c'),bl=lam('#bfe6ff');
 g.add(box(1.7,.55,4.3,0,1.05,0,b),box(1.5,.62,1.7,0,1.62,-.35,bl),box(1.56,.12,1.8,0,1.97,-.35,b),box(1.6,.35,1.5,0,1.42,1.35,b),box(1.72,.12,.5,0,1.0,2.1,k),box(.3,.2,.06,-.6,1.15,2.18,r),box(.3,.2,.06,.6,1.15,2.18,r),box(.7,.7,.25,0,1.75,1.2,k));
 for(const x of[-1,1])for(const z of[-1,1]){const p=new T.Group();p.name='wheel_'+(z<0?'f':'r');const q=new T.Mesh(new T.CylinderGeometry(.52,.52,.42,8),k);q.rotation.z=Math.PI/2;p.add(q,box(.44,.5,.13,0,0,0,w));p.position.set(x*.95,.52,z*1.55);g.add(p);ws.push(p);}
 return g;}
export function stages({RF,sc,r,path,ground,W,Mx}){
 const hero=RF.hero||RF.H,real=[...hero.children],toy=toyTruck(RF.wh);hero.add(toy);
 const meshes=[];real.forEach(c=>c.traverse(x=>{if(x.isMesh&&!Array.isArray(x.material))meshes.push([x,x.material,x.material.userData.clean||x.material]);}));
 for(const[,,c]of meshes)if(c.metalness>.25){c.metalness=.1;c.roughness=Math.min(c.roughness,.55);c.color.lerp(new T.Color('#9fb0c6'),.38);}   // no reflections before word 4: metal would be black
 // land: flat white plates and a blue-grey road, with the same ramps
 const land=new T.Group();sc.add(land);{const P=[],C=[],cs=['#f4f8ff','#e6eefb','#ffffff'].map(c=>new T.Color(c)),rd=['#93a2ba','#8a99b2'].map(c=>new T.Color(c));let n=0;
  const strip=(xs,step,col,H)=>{for(let z=40;z>-RF.L_;z-=step)for(let i=0;i<xs.length-1;i++){const at=(d,q)=>[path(q)+d,H(d,q),q],a=at(xs[i],z),b=at(xs[i+1],z),c=at(xs[i],z-step),d=at(xs[i+1],z-step);for(const t of[[a,b,c],[b,d,c]]){for(const v of t)P.push(...v);const k=col(z,n++);for(let j=0;j<3;j++)C.push(k.r,k.g,k.b);}}};
  const slope=(d,q)=>d<0?-d*.32+1.5*rnd(Math.round(q/9),Math.round(d)):-d*.20-.6;
  strip([-3.6,3.6],2,z=>rd[Math.floor(z/8)&1],(d,q)=>road(q));strip([-260,-150,-80,-45,-26,-12,-3.6],9,(z,n)=>cs[(n*7+n%5)%3],(d,q)=>d===-3.6?-.02:slope(d,q));strip([3.6,14,30,60,120,260],9,(z,n)=>cs[(n*7+n%5)%3],(d,q)=>d===3.6?-.02:slope(d,q));
  strip([-3.62,-3.6],2,()=>rd[1],(d,q)=>d===-3.6?road(q):-.1);strip([3.6,3.62],2,()=>rd[1],(d,q)=>d===3.6?road(q):-.1);
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('color',new T.Float32BufferAttribute(C,3));g.computeVertexNormals();land.add(new T.Mesh(g,lam('#ffffff',{vertexColors:true,side:T.DoubleSide})));
  const N=Math.floor(RF.L_/6),dash=new T.InstancedMesh(new T.BoxGeometry(.25,.04,2.2),lam('#ffffff'),N);for(let i=0;i<N;i++){const z=30-i*6;dash.setMatrixAt(i,Mx(path(z),road(z)+.05,z,1,0));}dash.frustumCulled=false;land.add(dash);land.children.forEach(x=>x.frustumCulled=false);}
 // a few toy trees: they stand on whichever ground is showing
 const TN=Math.floor(RF.L_/13),tg=new T.ConeGeometry(1.5,4.4,6),tk=new T.CylinderGeometry(.25,.25,1,6);tg.translate(0,3,0);tk.translate(0,.4,0);const tree=[new T.InstancedMesh(tg,lam('#2fae66'),TN),new T.InstancedMesh(tk,lam('#8a5a3c'),TN)];tree.forEach(x=>{x.frustumCulled=false;sc.add(x);});
 const plant=toyG=>{for(let i=0;i<TN;i++){const z=10-i*13-rnd(i,1)*6,l=rnd(i,2)<.62,d=l?-(9+16*rnd(i,3)):8+16*rnd(i,3),x=path(z)+d,y=toyG?(d<0?-d*.32:-d*.2-.6):ground(x,z);tree.forEach(q=>q.setMatrixAt(i,Mx(x,y-.15,z,.75+.7*rnd(i,4),0)));}tree.forEach(q=>q.instanceMatrix.needsUpdate=true);};let pl=null;
 // toy peaks and clouds sit exactly where the real mountain will be
 const mt=new T.Group();sc.add(mt);{const all=[];for(const[x,z,h,R]of[[-250,-160,700,560],[190,-460,560,520],[720,-330,470,560],[-980,-360,480,620],[1250,-520,430,560]]){const c=new T.Mesh(new T.ConeGeometry(R,h,7),lam('#8fa6d2',{fog:false,emissive:'#3a4a6e'})),k=new T.Mesh(new T.ConeGeometry(R*.36,h*.36,7),lam('#ffffff',{fog:false,emissive:'#5a6478'}));c.position.set(x,h/2-40,z);k.position.set(x,h*.82-38,z+3);all.push(c,k);}
  for(const[x,y,k]of[[-620,900,1.3],[520,1010,1.1],[-40,1180,.8]])for(let j=0;j<3;j++){const s=new T.Mesh(new T.IcosahedronGeometry(90*k*(j===1?1.35:1),0),lam('#ffffff',{fog:false,emissive:'#7f8aa0'}));s.scale.y=.62;s.position.set(x+(j-1)*110*k,y,-500);all.push(s);}
  all.forEach((q,i)=>{q.renderOrder=-50;q.frustumCulled=false;mt.add(q);});const l=all[all.length-1];l.renderOrder=-49;l.onAfterRender=q=>q.clearDepth();}
 const cv=document.createElement('canvas');cv.width=8;cv.height=512;{const c=cv.getContext('2d'),g=c.createLinearGradient(0,0,0,512);for(const[o,k]of[[0,'#3f9cf2'],[.26,'#74bdfa'],[.45,'#bfe2fd'],[.57,'#f4faff'],[1,'#f4faff']])g.addColorStop(o,k);c.fillStyle=g;c.fillRect(0,0,8,512);}const morn=new T.CanvasTexture(cv);morn.colorSpace=T.SRGBColorSpace;const hz=new T.Color('#cfe3f7'),fc=sc.fog.color.clone();
 const hemi=new T.HemisphereLight('#e8f3ff','#b9c6dd',0);sc.add(hemi);
 const sky=new T.Color('#6fc6ff'),L=RF.sunL,S0=L.color.clone(),P0=W.sunPower,F0=RF.fill.map(f=>f.intensity),d0=sc.fog.density,env=sc.environment,bg=sc.background;
 // soft dark patch under the truck for the half-built steps, laid on the ground; word 6 swaps it for the real sun shadow
 const bg_=new T.PlaneGeometry(1,1,28,28),bp=bg_.attributes.position,b0=bp.array.slice(),blob=new T.Mesh(bg_,new T.ShaderMaterial({side:T.DoubleSide,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-4,uniforms:{a:{value:.7}},vertexShader:'varying vec2 u;void main(){u=uv*2.-1.;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}',fragmentShader:'uniform float a;varying vec2 u;void main(){vec2 q=abs(u);float d=length(max(q-vec2(.42,.5),0.))/.5;gl_FragColor=vec4(.10,.17,.34,a*pow(1.-smoothstep(0.,1.,d),1.1));}'}));blob.frustumCulled=false;blob.renderOrder=2;sc.add(blob);const bv=new T.Vector3(),bf=new T.Vector3();
 const lay=()=>{hero.updateWorldMatrix(true,false);bv.setFromMatrixPosition(hero.matrixWorld);bf.set(0,0,1).transformDirection(hero.matrixWorld);const y=Math.atan2(bf.x,bf.z),c=Math.cos(y),n=Math.sin(y);for(let i=0;i<bp.count;i++){const a=b0[i*3]*3.5,b=b0[i*3+1]*6.6,x=bv.x+a*c+b*n,z=bv.z-a*n+b*c;bp.setXYZ(i,x,ground(x,z)+.03,z);}bp.needsUpdate=true;const h=Math.max(0,bv.y-ground(bv.x,bv.z));blob.material.uniforms.a.value=.95/(1+h*.9);};
 return(st,p)=>{const lit=st>=4;
  land.visible=st<1;RF.landMesh.visible=st>=1;for(const x of RF.setd)x.visible=st>=1;
  for(const l of RF.lod){const on=st>=1;if(l.far){if(l.n)l.n.visible=on;continue;}const d=p.z-l.z,full=d>-85&&d<150;l.f.visible=on&&full;l.n.visible=on&&!full&&d>0;}
  toy.visible=st<2;real.forEach(x=>x.visible=st>=2);for(const[x,w,c]of meshes)x.material=lit?w:c;
  mt.visible=st<3;mt.position.set(p.x+290,10,p.z-1500);RF.peak.visible=st>=3;RF.uG.value=lit?1:0;
  RF.sky.visible=lit;sc.background=lit?bg:st<1?sky:morn;sc.fog.color.copy(lit?fc:hz);sc.environment=lit?env:null;sc.fog.density=lit?d0:st<1?1e-7:st<3?.00016:.00003;r.toneMapping=lit?T.ACESFilmicToneMapping:T.NoToneMapping;
  hemi.color.set(st<1?'#e8f3ff':'#bcd9ff');hemi.groundColor.set(st<1?'#b9c6dd':'#a9c4ec');hemi.intensity=lit?0:st<1?2.5:st<3?3.0:1.9;L.color.copy(lit?S0:new T.Color(st<1?'#fff8ee':'#ffe9c8'));L.intensity=lit?P0:st<1?1.5:st<3?5.0:5.9;RF.fill.forEach((f,i)=>f.intensity=lit?F0[i]*(1+1.5*(RF.hk||0)):0);
  const k=st<1;tree.forEach(x=>x.visible=st<5);if(st<5&&pl!==k){pl=k;plant(k);}for(const x of RF.firAll)x.visible=st>=5;if(st<5)for(const f of RF.firs)[...f.a,...f.b].forEach(x=>x.visible=false);
  L.shadow.intensity=st>=6?1:st>=1?.38:0;blob.visible=st>=1&&st<6;if(blob.visible)lay();RF.ao.enabled=st>=6;
  for(const m of RF.marks)m.visible=st>=8;for(const m of[...RF.dirt,RF.clods,RF.spray])m.visible=st>=9;if(st<9){RF.splashM.visible=false;if(RF.boom)RF.boom.visible=false;};RF.chips.visible=false;
  RF.mb.pass.enabled=RF.bloom.enabled=st>=10;RF.grade.enabled=lit;if(lit&&st<10){const g=RF.grade.uniforms;g.uCo.value=.42;g.uSa.value=1.06;g.uVi.value=0;}else RF.grade.uniforms.uCo.value=.72;r.toneMappingExposure=W.expo*(st<10?1.12:1);};}
