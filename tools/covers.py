import numpy as np,json,base64,sys,matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection,LineCollection
from matplotlib.colors import LinearSegmentedColormap as LC,to_rgb
from matplotlib.patches import Circle,Polygon,FancyArrowPatch
from scipy.ndimage import gaussian_filter as gf
WINE,COB,COR,PNK,CRM,INK='#4a0d27','#1c3fae','#c9362d','#f6cfc7','#fbeee8','#21131a'
SKY,ROSE='#8fb0ff','#ff8d7f'
div=LC.from_list('d',['#1f4fcc','#7fa0ee','#fbeee8','#f28a7d','#d0302a'])
OUT=sys.argv[1] if len(sys.argv)>1 else 'assets/v2/img'
def new(bg):
    f=plt.figure(figsize=(12,9),dpi=100,facecolor=bg);a=f.add_axes([0,0,1,1]);a.set(xlim=(0,1200),ylim=(0,900));a.axis('off');a.set_facecolor(bg);return f,a
def sv(f,k):f.savefig(f'{OUT}/{k}.jpg',facecolor=f.get_facecolor(),pil_kwargs={'quality':88,'optimize':False});plt.close(f)
d=json.loads(open('assets/v2/brain-data.js').read().split('window.BRAIN=')[1].rstrip(';\n'));n=d['n']
b=lambda k,t:np.frombuffer(base64.b64decode(d[k]),t)
P=b('p','<i2').reshape(-1,3)/32000;F=b('f','<u2').reshape(-1,3).astype(int);M=b('m','i1').reshape(d['k'],n)/127*4
Q=np.c_[-P[:,1],P[:,2],-P[:,0]]
def view(yaw,pit):
    c,s=np.cos(yaw),np.sin(yaw);q=np.c_[c*Q[:,0]+s*Q[:,2],Q[:,1],-s*Q[:,0]+c*Q[:,2]];c,s=np.cos(pit),np.sin(pit)
    return np.c_[q[:,0],c*q[:,1]-s*q[:,2],s*q[:,1]+c*q[:,2]]
def brain(a,cx,cy,s,v=None,cmap=div,yaw=.12,pit=.1,vm=2,base=(.95,.90,.88),facecol=None,rim=None):
    q=view(yaw,pit);t=q[F];N=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
    if N[t[:,:,2].mean(1)>.3][:,2].mean()<0:N=-N
    ok=N[:,2]>-.05;o=np.argsort(t[:,:,2].mean(1));o=o[ok[o]]
    L=.6+.46*np.clip(N@(np.array([-.45,.65,.7])/1.05),0,1)
    c=np.tile(base,(len(F),1)) if v is None else cmap(np.clip(v[F].mean(1)/(2*vm)+.5,0,1))[:,:3]
    if facecol is not None:c=facecol
    c=c*L[:,None]+.13*np.clip(N@(np.array([-.3,.5,1])/1.16),0,1)[:,None]**24
    if rim:c=c+np.array(to_rgb(rim))*((1-np.clip(N[:,2],0,1))**3)[:,None]*.55
    c=np.clip(c,0,1);a.add_collection(PolyCollection(t[o][:,:,:2]*s+[cx,cy],facecolors=c[o],edgecolors=c[o],linewidths=.35));return q
def field(kind,seed=0):
    r=np.random.default_rng(seed);k=np.arange(60);w={'awake':1/np.sqrt(k+2),'an':np.exp(-k/3.),'psy':.3+k/45}[kind];c=r.normal(size=60)*w;c/=np.linalg.norm(c);return c@M*1.25
def smooth(x,s):return np.convolve(np.pad(x,s*3,'wrap'),np.exp(-np.linspace(-2.5,2.5,s*6+1)**2/2),'same')[s*3:-s*3]
def noise(r,m,s):
    x=smooth(r.normal(size=m),s);return x/x.std()
if __name__=='__main__':
    R=np.random.default_rng
    # phylogeny: a tree of species whose signals shift to shorter timescales under anaesthesia
    f,a=new(WINE);r=R(3);ys=np.linspace(770,130,6);cols=[ROSE,'#ffb3a6',CRM,'#c6d4ff',SKY,'#5f88f5']
    j=[(330,(ys[0]+ys[1])/2)];nodes=[(ys[0],ys[1],330)];y=(ys[0]+ys[1])/2
    lw=5;a.plot([400,330,330,400],[ys[0],ys[0],ys[1],ys[1]],color=CRM,lw=lw,solid_joinstyle='round')
    for i,x in zip(range(2,6),(270,210,150,90)):a.plot([x+60 if i>2 else 330,x,x,400],[y,y,ys[i],ys[i]],color=CRM,lw=lw,solid_joinstyle='round');y=(y+ys[i])/2
    x=np.linspace(420,1130,900);e=1/(1+np.exp((x-775)/16));com=noise(r,900,11)
    for i,yy in enumerate(ys):a.plot(x,yy+(.75*com+.65*noise(r,900,11))*23*e+noise(r,900,2)*15*(1-e),color=cols[i],lw=3);a.add_patch(Circle((400,yy),13,color=cols[i],zorder=5))
    sv(f,'phylogeny')
    # homeostasis: rates converge on a set point
    f,a=new(COR);r=R(5);x=np.linspace(0,1200,700)
    for i in range(34):
        y0=r.uniform(-400,410);k=r.uniform(130,330);c=CRM if y0>0 else WINE;a.plot(x,450+y0*np.exp(-x/k)+noise(r,700,7)*(5+abs(y0)*.05*np.exp(-x/400)),color=c,lw=2.6,alpha=.85)
    sv(f,'homeostasis')
    # THOI: sets of regions
    f,a=new(COB);r=R(11);m=16;t=np.linspace(0,2*np.pi,m+1)[:-1]+.1;c=np.c_[600+350*np.cos(t),450+350*np.sin(t)]
    for q in range(11):
        s=np.sort(r.choice(m,r.choice([3,4,5]),replace=False));a.add_patch(Polygon(c[s],color=[ROSE,CRM,SKY,'#ff5a4a'][q%4],alpha=.26,lw=0))
        a.add_patch(Polygon(c[s],fill=0,ec=CRM,alpha=.55,lw=1.5))
    a.scatter(*c.T,s=1500,c=[div(i/15) for i in range(m)],edgecolors=COB,linewidths=7,zorder=5);sv(f,'thoi')
    # convergent controllers: state transition over an energy landscape
    f=plt.figure(figsize=(12,9),dpi=100,facecolor=WINE);a=f.add_axes([-.2,-.2,1.4,1.3],projection='3d',facecolor=WINE,computed_zorder=False);g=np.linspace(-3,3,110);X,Y=np.meshgrid(g,g)
    z=lambda x,y:-1.5*np.exp(-((x+1.5)**2+(y+.6)**2)/.75)-1.15*np.exp(-((x-1.45)**2+(y-.7)**2)/.9)+.55*np.exp(-(x**2+(y-1.7)**2)/1.1)+.045*(x**2+y**2)
    a.plot_surface(X,Y,z(X,Y),cmap=div,rcount=110,ccount=110,linewidth=0,antialiased=True,alpha=1,zorder=1);a.plot_wireframe(X,Y,z(X,Y)+.01,rcount=28,ccount=28,color=WINE,lw=.6,alpha=.55,zorder=2)
    s=np.linspace(0,1,90);px=-1.5+2.95*s;py=-.6+1.3*s+.5*np.sin(np.pi*s)*-1;a.plot(px,py,z(px,py)+.09,color=INK,lw=7,zorder=5);a.scatter([px[0],px[-1]],[py[0],py[-1]],[z(px[0],py[0])+.12,z(px[-1],py[-1])+.12],s=[520,520],c=[CRM,ROSE],edgecolors=INK,linewidths=3,zorder=6,depthshade=False)
    a.set_axis_off();a.set_box_aspect((1,1,.62));a.view_init(46,-62);sv(f,'landscape')
    # molecules to whole brain
    f,a=new(COR);r=R(2);v=field('awake',8);brain(a,765,455,425,v)
    for i in range(70):
        th=r.uniform(0,2*np.pi);rr=r.uniform(0,1)**.6;x0,y0=190+145*rr*np.cos(th),450+300*rr*np.sin(th);a.add_patch(Circle((x0,y0),r.uniform(6,21),color=[CRM,WINE,PNK][i%3],alpha=.95))
    for yy in np.linspace(230,670,9):a.add_patch(FancyArrowPatch((300,yy),(430,450+(yy-450)*.35),connectionstyle='arc3,rad=0',arrowstyle='-',color=CRM,lw=2,alpha=.8,zorder=0))
    sv(f,'molecules')
    # macaque genes: two expression matrices, corresponding rows linked
    f,a=new(PNK);r=R(7);cm=LC.from_list('g',[CRM,'#e98b80',COR,WINE]);A=gf(r.normal(size=(30,26)),(1.6,.6));A=(A-A.min())/np.ptp(A);pr=r.permutation(30);
    a.imshow(A,extent=(80,470,110,790),cmap=cm,aspect='auto',zorder=2);a.imshow(np.clip(A[pr]+.13*r.normal(size=A.shape),0,1),extent=(730,1120,110,790),cmap=cm,aspect='auto',zorder=2)
    h=680/30
    for i in range(30):
        j=np.where(pr==i)[0][0];y0,y1=790-h*(i+.5),790-h*(j+.5);s=np.linspace(0,1,50);w=s*s*(3-2*s);a.plot(470+260*s,y0+(y1-y0)*w,color=cm(A[i].mean()*1.5-.2),lw=4,alpha=.85)
    a.set(xlim=(0,1200),ylim=(0,900));sv(f,'genes')
    # entropy across scales: order to disorder
    f,a=new(COB);r=R(1);m,k=36,48;Z=np.add.outer(np.arange(m),np.arange(k))//4%2;pf=np.linspace(0,1,k)**1.6*.5;Z=np.where(r.random((m,k))<pf,1-Z,Z)
    for i in range(m):
        for j in range(k):
            if Z[i,j]:a.add_patch(plt.Rectangle((j*25+2,i*25+2),21,21,color=[CRM,ROSE,SKY][int(r.random()*3)] if r.random()<pf[j]*2 else CRM))
    sv(f,'entropy')
    # FastDMF: coarse and fine parcellations
    f,a=new(COR);r=R(4)
    def parc(m,seed):
        r=R(seed);s=[int(r.integers(n))];dd=np.linalg.norm(P-P[s[0]],axis=1)
        for _ in range(m-1):s.append(int(dd.argmax()));dd=np.minimum(dd,np.linalg.norm(P-P[s[-1]],axis=1))
        lab=np.argmin(((P[:,None]-P[s][None])**2).sum(-1),1);pal=np.array([to_rgb(c) for c in(CRM,PNK,'#e98b80',WINE,'#7d1f3f',SKY,COB,'#ffb3a6')]);c=pal[r.integers(0,8,m)];l=lab[F];e=(l[:,0]!=l[:,1])|(l[:,1]!=l[:,2]);o=c[l[:,0]].copy();o[e]=o[e]*.72;return o
    brain(a,385,610,330,facecol=parc(24,1));brain(a,800,300,365,facecol=parc(420,2));sv(f,'parcels')
    # recurrent coherence patterns approaching anatomy
    f,a=new(WINE);r=R(9);m=44;x=np.arange(m);S=np.exp(-abs(x[:,None]-x)/2.4)+.85*np.exp(-abs(abs(x[:,None]-x)-22)/1.3);S/=S.max();S=S*2-.55
    ph=np.concatenate([r.normal(c,.45,s) for c,s in((0,14),(2.5,13),(4.3,17))]);C=np.cos(ph[:,None]-ph)
    for i,g in enumerate((0,.4,.7,1)):
        cc=np.clip((1-g)*C+g*S+.1*r.normal(size=(m,m)),-1,1);x0=95+i*205;y0=70+i*125
        a.add_patch(plt.Rectangle((x0-7,y0-7),404,404,color=WINE,zorder=9-2*i));a.imshow((cc+cc.T)/2,extent=(x0,x0+390,y0,y0+390),cmap=div,vmin=-1,vmax=1,zorder=10-2*i)
    a.set(xlim=(0,1200),ylim=(0,900));sv(f,'patterns')
    # tDCS: field lines between two electrodes
    f,a=new(PNK);X,Y=np.meshgrid(np.linspace(0,1200,240),np.linspace(0,900,180));p,q=(400,560),(800,340)
    def E(c):dx,dy=X-c[0],Y-c[1];r2=dx**2+dy**2+400;return dx/r2,dy/r2,.5*np.log(r2)
    e1,e2=E(p),E(q);U=e2[2]-e1[2];a.contourf(X,Y,U,levels=np.linspace(-3.2,3.2,17),cmap=div,extend='both');a.streamplot(X,Y,e1[0]-e2[0],e1[1]-e2[1],color=WINE,density=1.5,linewidth=2,arrowsize=1.8)
    for c,co,l in((p,COR,'+'),(q,COB,'–')):a.add_patch(Circle(c,58,fc=co,ec=CRM,lw=8,zorder=6));a.text(*c,l,color=CRM,fontsize=62,ha='center',va='center',zorder=7)
    a.set(xlim=(0,1200),ylim=(0,900));sv(f,'stimulation')
    # thalamic stimulation spreading to cortex
    f,a=new(WINE);r=R(6)
    for i in range(120):
        t=r.uniform(0,2*np.pi);L=r.uniform(270,405);e=(600+L*1.18*np.cos(t),450+L*np.sin(t));u=(e[0]-600)/950+.5;co=div(u);a.add_patch(FancyArrowPatch((600,450),e,connectionstyle=f'arc3,rad={r.uniform(-.22,.22):.2f}',arrowstyle='-',color=co,lw=2.2,alpha=.75));a.add_patch(Circle(e,r.uniform(7,19),color=co,zorder=4))
    for k,al in((92,.18),(66,.35),(42,1)):a.add_patch(Circle((600,450),k,color=CRM,alpha=al,zorder=5))
    sv(f,'thalamus')
    # psychedelics
    f,a=new(PNK);brain(a,600,455,560,field('psy',21),vm=1.5,yaw=.2);sv(f,'psychedelic')
    # one model per patient
    f,a=new(WINE)
    for i,(cx,cy) in enumerate(((300,640),(860,560),(480,240))):brain(a,cx,cy,(265,330,300)[i],field('awake',30+i),cmap=[LC.from_list('a',['#7d1f3f',CRM,ROSE]),div,LC.from_list('c',['#16307f',SKY,CRM])][i],yaw=(-.3,.1,.35)[i])
    sv(f,'patients')
    # irreversible flow of an Ornstein-Uhlenbeck process
    f,a=new(WINE);r=R(8);X=r.normal(size=(150,2))*.62;tr=[X]
    for _ in range(150):X=X+0.013*(X@np.array([[-.45,2.6],[-2.6,-.45]]))+.011*r.normal(size=X.shape);tr.append(X)
    T=np.array(tr).transpose(1,0,2)*[330,330]+[600,450]
    for p in T:
        s=np.stack([p[:-1],p[1:]],1);a.add_collection(LineCollection(s,colors=div(np.linspace(0,1,len(s))),linewidths=np.linspace(.4,4.2,len(s)),alpha=.9))
    sv(f,'flow')
    # context-dependent neuromodulation: gain
    f,a=new(PNK);x=np.linspace(0,1200,400);cm=LC.from_list('q',[COB,'#7d1f3f',COR])
    for i,g in enumerate(np.linspace(.6,7,16)):a.plot(x,90+720/(1+np.exp(-g*(x-600+(i-8)*9)/230)),color=cm(i/15),lw=9,alpha=.92)
    sv(f,'gain')
    # 5-HT2A activation: synchronous volleys give way to denser, asynchronous irregular firing
    f,a=new(COB);r=R(8);rows=46;ys=np.linspace(70,830,rows);seg=[[],[],[]]
    for i,y in enumerate(ys):
        v=np.concatenate([x0+r.normal(0,9,3) for x0 in np.arange(75,640,92)]);v=v[r.random(len(v))<.75*(1-1/(1+np.exp(-(v-560)/38)))]
        u=r.uniform(40,1160,150);u=u[r.random(150)<.5/(1+np.exp(-(u-590)/45))]
        for x in v:seg[0].append([(x,y-6.5),(x,y+6.5)])
        for x in u:seg[1+(r.random()<.42)].append([(x,y-6.5),(x,y+6.5)])
    for s,c in zip(seg,(SKY,CRM,ROSE)):a.add_collection(LineCollection(s,colors=c,linewidths=4.6,capstyle='round'))
    sv(f,'spikes')
    # structure and function: connectome over cortex
    f,a=new(COR);r=R(12);q=brain(a,600,450,545,None);vis=np.where(q[:,2]>.1)[0];s=[int(r.choice(vis))]
    for _ in range(47):dd=np.min([np.hypot(*(q[vis,:2]-q[j,:2]).T) for j in s],0);s.append(int(vis[dd.argmax()]))
    xy=q[s][:,:2]*545+[600,450]
    for i in range(48):
        for j in range(i):
            D=np.hypot(*(xy[i]-xy[j]))
            if r.random()<np.exp(-D/130)*1.05:a.add_patch(FancyArrowPatch(xy[i],xy[j],connectionstyle='arc3,rad=.22',arrowstyle='-',color=WINE,lw=3.4,alpha=.6,zorder=4))
    a.scatter(*xy.T,s=r.uniform(130,680,48),c=r.uniform(0,1,48),cmap=div,edgecolors=WINE,linewidths=3,zorder=6);sv(f,'connectome')
    # ageing: redundancy accumulates as rings
    f,a=new(COB);r=R(15);t=np.linspace(0,2*np.pi,500)
    for i in range(23):
        w=sum(r.normal()*np.cos(k*t+r.uniform(0,6))/k for k in(1,2,3,5));rad=22+i*21+w*(2+i*.55);a.fill(600+rad*1.18*np.cos(t),450+rad*.95*np.sin(t),fc='none',ec=div(i/22),lw=3+5*(i/22)**1.5)
    sv(f,'ageing')
    # identity: logo, social card
    from PIL import Image
    f=plt.figure(figsize=(5.12,4.2),dpi=100);a=f.add_axes([0,0,1,1]);a.set(xlim=(0,512),ylim=(0,420));a.axis('off');brain(a,256,212,268,field('an',5),vm=1.3,yaw=0);f.savefig(f'{OUT}/mark.png',transparent=True);plt.close(f)
    f=plt.figure(figsize=(12,6.3),dpi=100,facecolor='#2c0716');a=f.add_axes([0,0,1,1]);a.set(xlim=(0,1200),ylim=(0,630));a.axis('off');brain(a,905,315,330,field('awake',8));a.text(60,340,'Rodrigo Cofré',color=CRM,fontsize=46,family='Source Serif 4,Georgia,DejaVu Serif'.split(','),va='center');a.text(62,265,'Mathematical models of consciousness',color=PNK,fontsize=18,family='Inter',va='center');f.savefig(f'{OUT}/social.jpg',facecolor=f.get_facecolor());plt.close(f)
