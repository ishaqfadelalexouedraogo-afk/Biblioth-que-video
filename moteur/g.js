import * as THREE from 'three';import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
const cl=x=>Math.max(0,Math.min(1,x)),eo=x=>1-(1-cl(x))**3,bk=x=>{x=cl(x);return 1+2.2*(x-1)**3+1.2*(x-1)**2};
const R=new THREE.WebGLRenderer({alpha:true,antialias:true,preserveDrawingBuffer:true});R.setSize(1920,1080,false);R.setClearColor(0,0);
const cam=new THREE.PerspectiveCamera(26,16/9,.1,100);cam.position.set(0,0,20);
const mat=(c='#efe8da',freq=16,dark=0)=>new THREE.ShaderMaterial({uniforms:{c:{value:new THREE.Color(c).convertLinearToSRGB()},f:{value:freq},k:{value:dark}},vertexShader:`varying vec3 p,n,w;void main(){vec4 q=vec4(position,1.);p=position;n=normal;w=normalize(mat3(modelMatrix)*normal);gl_Position=projectionMatrix*modelViewMatrix*q;}`,
fragmentShader:`varying vec3 p,n,w;uniform vec3 c;uniform float f,k;float ln(float x,float t){float a=abs(fract(x)-.5)*2.;float e=fwidth(x)*2.;return smoothstep(1.-t-e,1.-t+e,a)*(1.-smoothstep(.5,1.2,fwidth(x)));}
void main(){float l=dot(normalize(w),normalize(vec3(-.55,.75,.6)));float d=clamp(.62-l*.62+k,0.,1.);vec3 a=abs(n);float u,v;if(a.y>.7){u=p.x+p.z;v=p.x-p.z;}else{u=p.y;v=p.y+(a.x>a.z?p.z:p.x);}
float i=max(ln(u*f,d*.85),d>.42?ln(v*f*.8,(d-.42)*1.1):0.);gl_FragColor=vec4(mix(c,vec3(.08,.07,.065),i),1.);}`});
const M=mat(),MD=mat('#d8cfbe',16,.3),RED=mat('#e23636',16,-.12),BL=mat('#3a3633',16,.2);
function add(g,geo,m,x=0,y=0,z=0,edge=1){const o=new THREE.Mesh(geo,m);o.position.set(x,y,z);if(edge){o.add(new THREE.LineSegments(new THREE.EdgesGeometry(geo,28),new THREE.LineBasicMaterial({color:'#141312'})))}g.add(o);return o}
const box=(a,b,c)=>new THREE.BoxGeometry(a,b,c),cyl=(r,h,s=56)=>new THREE.CylinderGeometry(r,r,h,s);
await document.fonts.load('800 60px "Inter Tight"','IA');
const S=new THREE.Scene(),G={};const mk=n=>{const g=new THREE.Group();G[n]=g;S.add(g);return g};
{const g=mk('chip');add(g,new RoundedBoxGeometry(3.6,.42,3.6,4,.12),BL,0,0,0,0);add(g,box(2.5,.16,2.5),M,0,.28,0);
 for(let i=0;i<9;i++)for(let s=0;s<4;s++){const h=new THREE.Group();h.rotation.y=s*Math.PI/2;g.add(h);add(h,box(.17,.1,.55),M,-1.44+i*.36,-.02,2.05);add(h,box(.17,.35,.1),M,-1.44+i*.36,-.17,2.3)}
 const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d');x.fillStyle='#e23636';x.font='800 300px "Inter Tight"';x.textAlign='center';x.fillText('IA',256,365);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;const m=new THREE.Mesh(new THREE.PlaneGeometry(2.4,2.4),new THREE.MeshBasicMaterial({map:t,transparent:true}));m.rotation.x=-Math.PI/2;m.position.y=.375;g.add(m)}
{const g=mk('coins');g.userData.c=[];[[-1.7,5],[0,9],[1.75,14]].forEach(([x,n],s)=>{for(let i=0;i<n;i++){const last=s==2&&i==n-1;const o=add(g,cyl(.78,.2),last?RED:M,x+Math.sin(i*2.3+s)*.05,-1.6+i*.225,Math.cos(i*1.7)*.05);g.userData.c.push([o,o.position.y,s*.12+i*.035]);add(o,new THREE.TorusGeometry(.62,.02,6,48).rotateX(Math.PI/2),last?RED:BL,0,.1,0,0)}})}
{const g=mk('tower');const f=(w,h,y)=>{add(g,box(w,h,w),M,0,y,0);for(let r=0;r<h/.36-1;r++)for(let c=0;c<Math.round(w/.36)-1;c++)for(let s=0;s<2;s++){const o=add(g,box(.2,.22,.03),((r*7+c*3+s*5)%11==0)?RED:BL,0,0,0,0);const X=-w/2+.32+c*(w-.64)/Math.max(1,Math.round(w/.36)-2),Y=y-h/2+.32+r*.36;if(s){o.rotation.y=Math.PI/2;o.position.set(-w/2,Y,X)}else o.position.set(X,Y,w/2)}};
 f(2.5,3.2,-1.3);f(1.9,2.1,1.35);f(1.25,1,2.9);add(g,box(3.1,.18,3.1),M,0,-3,0);add(g,cyl(.04,1.1,8),BL,0,3.95,0)}
{const g=mk('safe');add(g,box(3.6,.3,3),MD,0,-1.75,0);add(g,box(3.6,.3,3),M,0,1.75,0);add(g,box(.3,3.2,3),M,-1.65,0,0);add(g,box(.3,3.2,3),M,1.65,0,0);add(g,box(3,3.2,.2),mat('#8d857a',16,.4),0,0,-1.35);add(g,box(3,.12,2.4),M,0,0,-.1);
 for(let s=0;s<3;s++)for(let i=0;i<3+s*2;i++)add(g,cyl(.36,.12,36),i==2+s*2&&s==2?RED:M,-.9+s*.9,-1.5+i*.135,.4);for(let s=0;s<2;s++)for(let i=0;i<4+s*2;i++)add(g,box(1,.12,.6),M,-.65+s*1.3,.15+i*.14,.3);
 const d=new THREE.Group();d.position.set(-1.8,0,1.5);g.add(d);g.userData.d=d;add(d,box(3.6,3.8,.35),M,1.8,0,.18);add(d,box(2.9,3.1,.06),MD,1.8,0,.38);const w=new THREE.Group();w.position.set(1.8,0,.6);d.add(w);g.userData.w=w;add(w,new THREE.TorusGeometry(.62,.09,12,48),RED,0,0,0,0);for(let i=0;i<3;i++){const o=add(w,cyl(.06,1.2,10),RED,0,0,0,0);o.rotation.z=i*Math.PI/3}add(w,cyl(.18,.25,24).rotateX(Math.PI/2),BL)}
{const g=mk('candles');g.userData.c=[];const v=[[0,.9,1],[.8,.6,0],[.5,1.1,1],[1.5,.7,1],[2.1,.55,0],[1.8,1.2,1],[2.9,.5,0],[2.7,1.3,1],[3.8,.9,1]];v.forEach(([y,h,u],i)=>{const o=new THREE.Group();o.position.set(-5.2+i*1.3,-2.3+y,0);g.add(o);add(o,box(.72,h,.72),u?BL:M,0,h/2,0);add(o,cyl(.045,h+.9,8),BL,0,h/2,0,0);g.userData.c.push([o,i])})}
const hid=()=>Object.values(G).forEach(g=>g.visible=false);
const put=(n,x,y,s,rx,ry,rz=0)=>{const g=G[n];g.visible=true;g.position.set(x,y,0);g.scale.setScalar(Math.max(s,.001));g.rotation.set(rx,ry,rz);return g};
export function gl(id,t,ctx){hid();const e=bk((t-.05)/.7);
 if(id=='B'||id=='N')put('chip',3.9,.2+Math.sin(t*1.5)*.08,.95*e,.95,-.75+t*.16+(1-eo(t/.9))*2);
 if(id=='D'){const g=put('coins',-4.7,-2.95,.42,.32,.3+t*.1);const a=t-2.75;g.visible=a>0;g.userData.c.forEach(([o,y,d])=>{const q=eo((a-d)/.3);o.position.y=y+(1-q)*4;o.visible=a>d})}
 if(id=='E')put('tower',4.1,-.45-(1-eo(t/.8))*8,.98,.16,.62+t*.09);
 if(id=='F'){const g=put('safe',4.45,.35,1.02*e,.18,.3-t*.03);g.userData.d.rotation.y=-2.35*eo((t-1.1)/1.2);g.userData.w.rotation.z=-5*eo((t-.4)/.9)}
 if(id=='G'){const g=put('candles',.9,-1.05,.92,.13,-.32+t*.05);g.userData.c.forEach(([o,i])=>{const q=bk((t-.15-i*.13)/.45);o.scale.set(1,Math.max(q,.001),1);o.visible=q>0.02})}
 if(id=='H')put('chip',0,.75+Math.sin(t*1.5)*.06,.62*e,1.0,.4+t*.2);
 if(id=='L'){const g=put('coins',-4.4,.9,.85,.3,.3+t*.12);g.userData.c.forEach(([o,y,d])=>{const q=eo((t-.1-d*.8)/.3);o.position.y=y+(1-q)*4;o.visible=t>.1+d*.8});if(t>.85)put('chip',4.4,1,.88*bk((t-.85)/.45),.95,-.5+(t-.85)*.9)}
 R.render(S,cam);ctx.clearRect(0,0,1920,1080);ctx.drawImage(R.domElement,0,0)}
