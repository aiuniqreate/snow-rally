import{LAPS,FLAT}from'./laps.js';
// DRIVE: the truck is simulated, not wiggled. Two sprung axles over the real road, so it launches, floats, lands, squats and rebounds.
const mix=(a,b,k)=>a+(b-a)*k,cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ss=(x,a,b)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x);};
// one 9 s lap of driving. s: slide, + = nose right. a: metres ahead of the normal chase distance
const S=[[0,.1],[.35,1.0],[.8,1.25],[1.3,.85],[1.75,1.2],[2.15,.2],[2.4,-1.0],[2.9,-1.35],[3.5,-1.0],[3.9,-.35],[4.25,.22],[4.6,0],[5.9,0],[6.5,-.12],[6.95,.75],[7.4,1.3],[8.1,1.0],[8.6,-.5],[9,-1.0]],
 A=[[0,0],[1,-.5],[2.3,.5],[3.2,-.5],[4.2,.6],[5.4,2.4],[6.3,1.9],[7.2,-.5],[8.2,-.7],[9,0]],LAP=9;
const lapAt=t=>{let n=0;while(n<LAPS.length-2&&LAPS[n+1]<=t)n++;return n;};
export const LIPS=[];for(let i=0;i<LAPS.length-1;i++)if(!FLAT.includes(i))LIPS.push(-20-20*(LAPS[i]+5.35*(LAPS[i+1]-LAPS[i])/LAP)-2.4);           // z of every jump lip
const RUP=12,RH=1.45;
export const road=z=>{let h=0;for(const l of LIPS){const u=l-z;if(u>-RUP&&u<=0)h=RH*Math.pow(1+u/RUP,2);else if(u>0&&u<4.2)h=RH*(1-ss(u,0,4.2));}return h;};
const key=(K,t,sg)=>{const n=lapAt(t),u=(t-LAPS[n])*LAP/(LAPS[n+1]-LAPS[n]);let i=0;while(i<K.length-2&&K[i+1][0]<u)i++;const a=K[i],b=K[i+1],f=cl((u-a[0])/(b[0]-a[0]));return mix(a[1],b[1],f*f*(3-2*f));};
export function makeDrive({place,speed,DR,T1=LAPS.at(-1)+2,lx=1.55,lw=.93}){const dt=1/960,HZ=120,N=Math.ceil((T1+3)*HZ),st=8,R=[],lands=[];
 let s=0,vs=0,f=0,vf=0,y=0,vy=0,th=0,w=0,ro=0,vr=0,a=0,va=0,air=0,imp=0,sm=0,pg=[0,0];const k=30,c0=4.4,I=1.9,rest=9.81/(2*k);
 for(let i=0;i<N*st;i++){const t=-3+i*dt,tt=Math.max(t,0);
  // slide: a quick, slightly loose spring toward the driver's target, so it overshoots and gets caught
  const S0=key(S,tt)+.07*Math.sin(t*7.3)*(Math.abs(s)>.5?1:0),on=1-air;vs+=((S0-s)*62-vs*10.5)*dt*mix(.25,1,on);s+=vs*dt;
  vf+=((4.4*s-2.7*f-1.5*vf)*on)*dt;f+=vf*dt;va+=((key(A,tt)-a)*9-va*5.5)*dt;a+=va*dt;
  const z=-20-speed*t-a,rg=q=>road(q)+.012*Math.sin(q*1.9)+.010*Math.sin(q*3.7+1)+.016*Math.sin(q*.83);
  const g=[rg(z-lx),rg(z+lx)],yy=[y+lx*Math.sin(th),y-lx*Math.sin(th)];let F=0,M=0,ct=[0,0];
  for(const q of[0,1]){const c=rest+g[q]-yy[q],vg=i?(g[q]-pg[q])/dt:0,cv=vg-(vy+(q?-1:1)*lx*w);if(c>0){let e=k*c+c0*cv+(c>.40?(c-.40)*420+Math.max(cv,0)*9:0);e=Math.max(e,0);F+=e;M+=(q?-1:1)*lx*e;ct[q]=1;}}pg=g;
  const was=air;if(!ct[0]&&!ct[1])air=Math.min(1,air+dt/.05);else{if(was>=.999&&vy<-1.5&&(!lands.length||t-lands[lands.length-1].t>1)){lands.push({t,z,v:-vy});imp=1;}air=Math.max(0,air-dt/.04);}
  vy+=(F-9.81)*dt;y+=vy*dt;w+=(M/I)*dt;if(!ct[0]&&!ct[1]){w+=((-.03-th)*3.2-w*2.4)*dt;}th+=w*dt;imp*=Math.exp(-dt*4.2);
  const rt=-.085*s+.02*Math.sin(t*9)*(1-air);vr+=((rt-ro)*70-vr*6)*dt;ro+=vr*dt;
  if(i%st===0)R.push([f,vf,s,y,th,ro,a,1-air,imp,ct[1],vs]);}
 const get=t=>{const u=cl((t+3)*HZ,0,R.length-1.001),i=u|0,k=u-i,A=R[i],B=R[i+1];return A.map((x,j)=>mix(x,B[j],k));};
 return{lands,body(t){const[f,vf,s,y,th,ro,a,c,imp,cr,vs]=get(t),p=place(t+a/speed),v=vf/speed;return{x:p.x+f,z:p.z,s,yaw:p.yaw-v-s*DR,go:p.yaw-v,steer:cl(s*DR*.95+vs*.045,-.62,.62),y,pitch:th,roll:ro,c:cr?c:0,imp,f,drive:1};},
  // put the body on its springs and each wheel on the snow (or hanging, in the air)
  pose(h,ws,b,spin,t,rigid){if(rigid){const f=road(b.z-lx),q=road(b.z+lx);b.y=(f+q)/2;b.pitch=Math.atan2(f-q,2*lx);b.roll=0;}h.position.set(b.x,b.y,b.z);h.rotation.order='YXZ';h.rotation.set(b.pitch,b.yaw,b.roll);const cy=Math.cos(b.yaw),sy=Math.sin(b.yaw);
   for(const w of ws){const u=w.userData;if(u.y0===undefined)u.y0=w.position.y;const x=w.position.x,z=w.position.z,wz=b.z-x*sy+z*cy,yc=b.y-z*Math.sin(b.pitch)+x*Math.sin(b.roll);w.position.y=u.y0+cl(road(wz)-yc,-.24,.17);w.rotation.order='YXZ';w.rotation.x=-spin*t;w.rotation.y=/_f/.test(w.name)?b.steer:0;}},
  camY(z){let h=0;for(let i=-4;i<=4;i++)h+=road(z+i*1.1);return h/9;}};}
