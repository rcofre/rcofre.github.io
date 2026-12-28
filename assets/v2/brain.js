// Cortical surface on the home page: activity is a weighted sum of surface eigenmodes.
{
const B=BRAIN,buf=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0)).buffer;
const n=B.n,pos=new Int16Array(buf(B.p)),idx=new Uint16Array(buf(B.f)),sul=new Int8Array(buf(B.s)),mo=new Int8Array(buf(B.m));
const nor=new Float32Array(n*3);for(let i=0;i<idx.length;i+=3){const[a,b,c]=[idx[i]*3,idx[i+1]*3,idx[i+2]*3],u=[0,1,2].map(k=>(pos[b+k]-pos[a+k])/32000),w=[0,1,2].map(k=>(pos[c+k]-pos[a+k])/32000),x=[u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]];for(const o of[a,b,c])for(let k=0;k<3;k++)nor[o+k]+=x[k]}
const act=new Float32Array(n);
const field=c=>{act.fill(0);for(let k=0;k<K;k++){const g=c[k]*4/127,o=k*n;if(Math.abs(c[k])<.004)continue;for(let i=0;i<n;i++)act[i]+=g*mo[o+i]}};
const cv=document.getElementById('brain'),gl=cv.getContext('webgl',{alpha:true,antialias:true,preserveDrawingBuffer:true,premultipliedAlpha:false});let render=null;
if(gl){const sh=(t,s)=>{const x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);return x},pr=gl.createProgram();
gl.attachShader(pr,sh(gl.VERTEX_SHADER,`attribute vec3 p,m;attribute float a,s;uniform vec2 r;uniform float asp;varying vec3 N;varying float A,S;
vec3 rot(vec3 v){vec3 q=vec3(-v.y,v.z,-v.x);float c=cos(r.x),d=sin(r.x);q=vec3(c*q.x+d*q.z,q.y,-d*q.x+c*q.z);c=cos(r.y);d=sin(r.y);return vec3(q.x,c*q.y-d*q.z,d*q.y+c*q.z);}
void main(){vec3 q=rot(p/32000.*32767.);N=rot(m);A=a;S=s;float w=1.-q.z*.12;gl_Position=vec4(q.x*.93/w,q.y*.93*asp/w,-q.z*.5,1.);}`));
gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,`precision mediump float;varying vec3 N;varying float A,S;void main(){vec3 n=normalize(N);float l=.62+.45*max(dot(n,normalize(vec3(-.45,.65,.7))),0.);float x=clamp(A/2.,-1.,1.);vec3 mid=vec3(.97,.93,.90),hi=vec3(.86,.22,.19),lo=vec3(.12,.31,.80);vec3 c=x>0.?mix(mid,hi,pow(x,.85)):mix(mid,lo,pow(-x,.85));c*=l*(1.-.2*smoothstep(-.1,.5,S));c+=.12*pow(max(dot(n,normalize(vec3(-.3,.5,1.))),0.),24.);gl_FragColor=vec4(c,1.);}`));
gl.linkProgram(pr);gl.useProgram(pr);const at=(nm,d,sz,ty,norm)=>{const b=gl.createBuffer(),l=gl.getAttribLocation(pr,nm);gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,d,gl.DYNAMIC_DRAW);gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,sz,ty,norm,0,0);return b};
// Int16 xyz and Int8 sulcal depth are repacked so every attribute is 4-byte aligned
at('p',Float32Array.from(pos,v=>v/32767),3,gl.FLOAT,false);at('m',nor,3,gl.FLOAT,false);at('s',Float32Array.from(sul,v=>v/12),1,gl.FLOAT,false);const ab=at('a',act,1,gl.FLOAT,false);
const ib=gl.createBuffer();gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ib);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,idx,gl.STATIC_DRAW);gl.enable(gl.DEPTH_TEST);const ur=gl.getUniformLocation(pr,'r'),ua=gl.getUniformLocation(pr,'asp');
render=(c,y,x,w,h)=>{if(cv.width!=w||cv.height!=h){cv.width=w;cv.height=h}gl.viewport(0,0,w,h);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);field(c);gl.bindBuffer(gl.ARRAY_BUFFER,ab);gl.bufferSubData(gl.ARRAY_BUFFER,0,act);gl.uniform2f(ur,y,x);gl.uniform1f(ua,w/h);gl.drawElements(gl.TRIANGLES,idx.length,gl.UNSIGNED_SHORT,0)}}
else document.getElementById('cap').textContent='This browser cannot draw the 3D brain.';
const $=i=>document.getElementById(i),caps=['Patterns of many spatial scales coexist.','Activity settles into coarse patterns that follow the anatomy.','Finer patterns gain weight.'];
let yaw=.15,pit=.12,drag=null;const dots=PTS.p.map((_,j)=>{const i=document.createElement('i');i.style.background=COL[j];$('dots').append(i);return i});
S.paint=()=>{if(!render||!cv.clientWidth||cv.getBoundingClientRect().bottom<0)return;if(!drag&&!CALM)yaw+=(.34*Math.sin(performance.now()/6000)-yaw)*(drag===null?1:.02);const d=Math.min(devicePixelRatio||1,2),w=cv.clientWidth,h=cv.clientHeight;render(S.coef(S.t),yaw,pit,Math.round(w*d),Math.round(h*d));
 PTS.p.forEach((p,j)=>{let x=-p[1],y=p[2],z=-p[0],c=Math.cos(yaw),s=Math.sin(yaw);[x,z]=[c*x+s*z,-s*x+c*z];c=Math.cos(pit);s=Math.sin(pit);[y,z]=[c*y-s*z,s*y+c*z];const q=1-z*.12;dots[j].style.transform=`translate(${(x*.93/q+1)/2*w}px,${(1-y*.93*w/h/q)/2*h}px)`;dots[j].style.opacity=z>.05?1:0})};
for(const i of[0,1,2])$('s'+i).onclick=()=>{S.st=i;$('cap').textContent=caps[i];for(const j of[0,1,2])$('s'+j).setAttribute('aria-pressed',j==i);S.kick()};
cv.onpointerdown=e=>{drag=[e.clientX,e.clientY,yaw,pit];cv.setPointerCapture(e.pointerId)};cv.onpointermove=e=>{if(drag){yaw=drag[2]+(e.clientX-drag[0])/140;pit=Math.max(-1.2,Math.min(1.2,drag[3]+(e.clientY-drag[1])/180));S.kick()}};cv.onpointerup=cv.onpointercancel=()=>{drag=false};S.kick();
}
