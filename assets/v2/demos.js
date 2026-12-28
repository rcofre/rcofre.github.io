// Two illusions drawn live on the Explore page.
{
const fit=c=>{const d=Math.min(devicePixelRatio||1,2),w=c.clientWidth,h=c.clientHeight;if(c.width!=Math.round(w*d)||c.height!=Math.round(h*d)){c.width=Math.round(w*d);c.height=Math.round(h*d)}const x=c.getContext('2d');x.setTransform(d,0,0,d,0,0);return[x,w,h]};
// Motion-induced blindness (Bonneh, Cooperman and Sagi, 2001)
const m=document.getElementById('mib'),b=document.getElementById('mib-b');let run=!matchMedia('(prefers-reduced-motion:reduce)').matches,t=0,last=0;
const mib=now=>{const dt=Math.min(.1,(now-last)/1000);last=now;if(run)t+=dt;const[x,w,h]=fit(m),R=Math.min(w,h);x.fillStyle='#000';x.fillRect(0,0,w,h);x.save();x.translate(w/2,h/2);x.save();x.rotate(t*1.5);x.strokeStyle='#3d6bff';x.lineWidth=Math.max(2,R*.007);const s=R*.125,a=s*.27;x.beginPath();for(let i=-3;i<=3;i++)for(let j=-3;j<=3;j++){if(!i&&!j)continue;x.moveTo(i*s-a,j*s);x.lineTo(i*s+a,j*s);x.moveTo(i*s,j*s-a);x.lineTo(i*s,j*s+a)}x.stroke();x.restore();
 const dot=(p,q,r,c)=>{x.fillStyle=c;x.beginPath();x.arc(p,q,r,0,7);x.fill()};for(const g of[-90,30,150]){const k=g*Math.PI/180;dot(Math.cos(k)*R*.3,Math.sin(k)*R*.3,R*.0125,'#ffe600')}
 dot(0,0,R*.013,Math.floor(t*1.6)%2&&run?'#0b7a2f':'#25e065');x.restore();if(run)requestAnimationFrame(mib)};
const lab=()=>b.textContent=run?'Pause':'Start';b.onclick=()=>{run=!run;lab();if(run){last=performance.now();requestAnimationFrame(mib)}};lab();requestAnimationFrame(n=>{last=n;mib(n)});
// Munker illusion: identical discs, different stripes in front
const c=document.getElementById('munker'),k=document.getElementById('munker-b');let gap=1,goal=1;const COLS=['#ff2f5e','#25c45a','#3b46ff'];
const mk=()=>{gap+=(goal-gap)*.14;if(Math.abs(goal-gap)<.004)gap=goal;const[x,w,h]=fit(c);x.clearRect(0,0,w,h);const S=Math.min(w,h),ox=(w-S)/2,oy=(h-S)/2,st=S/63;x.fillStyle='#fbeee8';x.fillRect(ox,oy,S,S);
 for(let i=0;i<63;i++){x.globalAlpha=gap;x.fillStyle=COLS[i%3];x.fillRect(ox,oy+i*st,S,st+.4)}x.globalAlpha=1;
 for(let r=0;r<3;r++)for(let q=0;q<3;q++){const X=ox+S*(q+.5)/3,Y=oy+S*(r+.5)/3,front=(q+r)%3;x.fillStyle='#f4c9a0';x.beginPath();x.arc(X,Y,S*.125,0,7);x.fill();x.save();x.beginPath();x.arc(X,Y,S*.125+1,0,7);x.clip();x.globalAlpha=gap;x.fillStyle=COLS[front];for(let i=0;i<63;i++)if(i%3==front)x.fillRect(ox,oy+i*st,S,st+.4);x.restore();x.globalAlpha=1}
 if(gap!=goal)requestAnimationFrame(mk)};
k.onclick=()=>{goal=goal?0:1;k.textContent=goal?'Remove the stripes':'Put the stripes back';requestAnimationFrame(mk)};mk();
addEventListener('resize',()=>{mk();if(!run)mib(last)});
}
