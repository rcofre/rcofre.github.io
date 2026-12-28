"""Illustrations for the Explore page and the co-author network. Run from the repository root."""
import sys,glob,re,itertools,collections;sys.path.insert(0,'tools')
from covers import *
import networkx as nx
O='assets/v2/img/explore'
import os;os.makedirs(O,exist_ok=True)
def nw(bg):
    f=plt.figure(figsize=(9.6,5.4),dpi=100,facecolor=bg);a=f.add_axes([0,0,1,1]);a.set(xlim=(0,960),ylim=(0,540));a.axis('off');return f,a
def ok(f,k):f.savefig(f'{O}/{k}.jpg',facecolor=f.get_facecolor(),pil_kwargs={'quality':88});plt.close(f)
C=lambda a,x,y,r,c,**k:a.add_patch(Circle((x,y),r,color=c,**k))
def bars(a,x0,y0,c,flip=1,ls=None,w=30):  # a hand made of five rounded bars
    for i,(dx,h) in enumerate(((0,95),(44,175),(88,205),(132,185),(178,140))):
        k=dict(color=c,lw=w,solid_capstyle='round',zorder=3) if not ls else dict(color=c,lw=3,ls=(0,(4,4)),zorder=3)
        if ls:
            t=np.linspace(0,np.pi,30);X=np.r_[x0+flip*dx-18,x0+flip*dx-18*np.cos(t),x0+flip*dx+18];Y=np.r_[y0+60,y0+60+h+18*np.sin(t),y0+60];a.plot(X,Y,**k)
        else:a.plot([x0+flip*dx]*2,[y0+(0 if i else 70),y0+60+h],**k)
    if not ls:a.plot([x0+flip*26,x0+flip*158],[y0+34,y0+34],color=c,lw=w*2.9,solid_capstyle='round',zorder=3)
r=np.random.default_rng(3)
f,a=nw(COB);p=[(150,390),(330,130),(480,430),(640,120),(820,380),(230,250),(735,270)]
for i,(u,v) in enumerate(((0,2),(2,4),(4,0),(1,5),(5,6),(6,3),(3,1))):a.plot(*zip(p[u],p[v]),color=CRM if i<3 else SKY,lw=3,ls=(0,(2,3)))
for i,q in enumerate(p):C(a,*q,44,CRM if i in(0,2,4) else INK,zorder=3)
C(a,480,235,86,'#0c1c57',zorder=4);C(a,480,340,48,'#0c1c57',zorder=4)
for s in(-1,1):a.plot([480+s*82,480+s*118,480+s*98],[262,190,110],color='#0c1c57',lw=30,solid_capstyle='round',solid_joinstyle='round',zorder=4)
ok(f,'gorilla')
f,a=nw(COR);a.add_patch(plt.Rectangle((330,60),300,430,color=WINE));C(a,590,265,13,CRM)
for x,c in((170,CRM),(790,PNK)):C(a,x,350,58,c);a.add_patch(Polygon([(x-85,60),(x-62,275),(x+62,275),(x+85,60)],color=c))
ok(f,'door')
f,a=nw(WINE)
from matplotlib.transforms import Affine2D
for i in range(9):a.add_patch(plt.Rectangle((-75,60),150,230,fc=[COB,COR,CRM][i%3],ec=WINE,lw=4,transform=Affine2D().rotate_deg(56-14*i).translate(480,40)+a.transData))
ok(f,'cards')
f,a=nw(PNK);C(a,270,270,135,'#3d7a3a');C(a,270,270,116,'#cfe3b4')
for t in np.linspace(0,2*np.pi,11)[:-1]:a.add_patch(matplotlib.patches.Ellipse((270+66*np.cos(t),270+66*np.sin(t)),34,14,angle=np.degrees(t),color='#8fb06a'))
for y,xs in((370,(600,675,750,825)),(300,(637,712,787)),(230,(675,750)),(160,(712,))):
    for x in xs:C(a,x,y,43,WINE);C(a,x-13,y+14,9,'#a8557a')
a.plot([712,735],[410,470],color='#3d7a3a',lw=9);ok(f,'fairness')
f,a=nw(COR);bars(a,130,60,CRM);bars(a,620,60,WINE);a.plot([480,480],[40,500],color=PNK,lw=8);ok(f,'rubber')
f,a=nw(COB)
for t,x,c,s in(('ba',215,SKY,92),('ga',745,ROSE,92),('da',480,CRM,150)):a.text(x,275,t,color=c,fontsize=s,ha='center',va='center',family='Inter',weight='bold')
ok(f,'mcgurk')
f,a=nw(COB);brain(a,480,275,340,field('awake',11));ok(f,'reality')
f,a=nw(WINE);bars(a,400,70,CRM,-1);bars(a,560,70,ROSE,1,ls=1);a.plot([480,480],[30,510],color=SKY,lw=9);ok(f,'mirrorbox')
f,a=nw(PNK);q=r.uniform([90,70],[430,470],(17,2))
for s,c in((0,WINE),(1,COR)):
    z=q.copy();z[:,0]=960-z[:,0] if s else z[:,0]
    for i,j in itertools.combinations(range(17),2):
        if np.hypot(*(z[i]-z[j]))<135:a.plot(*zip(z[i],z[j]),color=c,lw=2.5,alpha=.6)
    a.scatter(*z.T,s=330,color=c,zorder=3)
ok(f,'mirrorneurons')
f,a=nw(COB);bars(a,390,70,CRM,ls=1)
for i in range(6):C(a,480,240,70+i*42,ROSE,alpha=.09)
ok(f,'phantom')
f,a=nw(COR);a.add_patch(plt.Rectangle((0,0),960,130,color=WINE))
for x,h in((60,120),(150,175),(250,140),(690,150),(790,190),(880,130)):a.add_patch(plt.Rectangle((x-45,120),90,h,color='#7d1f3f'))
a.add_patch(plt.Rectangle((345,120),270,130,color=PNK));t=np.linspace(0,np.pi,60);a.fill(480+112*np.cos(t),262+128*np.sin(t),color=CRM);a.add_patch(plt.Rectangle((368,245),224,24,color=CRM));a.plot([480,480],[388,432],color=CRM,lw=6)
for x in(385,433,480,527,575):a.fill(x+15*np.cos(t),180+22*np.sin(t),color=WINE);a.add_patch(plt.Rectangle((x-15,120),30,62,color=WINE))
ok(f,'jerusalem')
f,a=nw(PNK);y=np.linspace(40,455,80);w=9+128*np.exp(-(y-40)/118)
a.fill(np.r_[480-w,(480+w)[::-1]],np.r_[y,y[::-1]],color=WINE);a.fill(480+72*np.cos(t),40+78*np.sin(t),color=PNK);a.plot([480,480],[450,505],color=WINE,lw=6)
for yy,ww in((150,78),(262,44),(400,20)):a.add_patch(plt.Rectangle((480-ww,yy),2*ww,13,color=COR))
z=[(300,470),(420,345),(385,300),(560,205),(530,160),(690,60)];a.plot(*zip(*z),color=PNK,lw=13);ok(f,'paris')
f,a=nw(WINE);x=np.linspace(0,1,260);y=np.linspace(0,1,120);X,Y=np.meshgrid(x,y);on=1/(1+np.exp(-(X-.38)*26));S=np.exp(-((Y-.36)/.055)**2)*on*1.1+np.exp(-(Y/.13)**2)*(.35+on)+.32*(1-on)*(Y>.45)
S=S+.16*gf(r.normal(size=S.shape),(1.5,.8))*3;a.imshow(S,extent=(0,960,0,540),origin='lower',aspect='auto',cmap=LC.from_list('s',[WINE,'#1c3fae',CRM,ROSE,COR]));a.set(xlim=(0,960),ylim=(0,540));ok(f,'spectrogram')
f,a=nw(COB);x=np.linspace(0,960,1400);e=1/(1+np.exp(-(x-430)/40))
for i in range(5):a.plot(x,90+i*92+(1-e)*noise(r,1400,5)*9+e*(30*np.sin(x/27+i*.3)+noise(r,1400,8)*4),color=[CRM,SKY,ROSE,CRM,SKY][i],lw=3)
ok(f,'slowwaves')
f,a=nw(COR);brain(a,480,275,340,field('an',5),vm=1.4);ok(f,'asleep')
f,a=nw(WINE)
for k in range(15,0,-1):
    t=np.linspace(0,2*np.pi,400);R=k*27*(1+.13*np.sin(8*t+k*.55));a.fill(480+R*np.cos(t)*1.35,270+R*np.sin(t),color=[COR,PNK,COB,CRM,'#7d1f3f'][k%5])
ok(f,'kaleidoscope')
f,a=nw(COB);brain(a,480,275,340,field('psy',4),vm=1.4,yaw=-.2);ok(f,'trip')
f,a=nw(PNK)
for i in range(9):
    x=60+i*105;a.plot([x,x],[70,470],color=WINE if i in(2,3,5,6) else COR,lw=36,solid_capstyle='round')
for i in range(8):a.plot([60+i*105,165+i*105],[70 if i%2 else 470]*2,color=COR,lw=14)
for x,y in((322,360),(480,250),(640,330)):C(a,x,y,40,COB,zorder=5)
ok(f,'receptor')
# ---- co-author network from the papers in _publications (2022 onwards)
al={'Yonatan S. Perl':'Yonatan Sanz Perl','Yonatan Sanz-Perl':'Yonatan Sanz Perl','Andrea Luppi':'Andrea I. Luppi','Jacobo Diego Sitt':'Jacobo Sitt','Jacobo D. Sitt':'Jacobo Sitt','Bechir Jarraya':'Béchir Jarraya','Camilo Miguel Signorelli':'Camilo M. Signorelli','Rudiger Ilg':'Rüdiger Ilg'}
G=nx.Graph();cnt=collections.Counter()
for p in glob.glob('_publications/202[2-9]*'):
    h=open(p).read().split('\n---')[0];m=re.search(r'^authors:\n((?:  - .*\n)+)',h+'\n',re.M)
    A=[al.get(x,x) for x in re.findall(r'"(.*)"',m.group(1))];A=[x for x in dict.fromkeys(A) if x!='Rodrigo Cofré'];cnt.update(A)
    for u,v in itertools.combinations(A,2):G.add_edge(u,v,weight=G.get_edge_data(u,v,{'weight':0})['weight']+1/len(A)**.5)
print(len(cnt),'co-authors',cnt.most_common(8))
pos=nx.spring_layout(G,k=.62,iterations=900,seed=11,weight='weight');q=np.array([pos[x] for x in G]);q=(q-q.min(0))/np.ptp(q,0);pos={x:(110+1380*u,70+760*v) for x,(u,v) in zip(G,q)}
mx=max(cnt.values());ks=list(G);XY=np.array([pos[k] for k in ks]);XY=np.c_[800+(XY[:,0]-800)*1.02,XY[:,1]]
rad=np.array([np.sqrt((70+190*cnt[k])/np.pi)*1.39 for k in ks]);lab=np.array([cnt[k]>=3 for k in ks])
hw=np.array([max(r_,(len(k)*(5.9+cnt[k]*.42) if l else 0))+7 for k,r_,l in zip(ks,rad,lab)]);dn=rad+np.where(lab,34,3);up=rad+4
for _ in range(1500):  # push nodes and their labels apart
    for i in range(len(ks)):
        for j in range(i):
            dx=XY[i,0]-XY[j,0];ox=hw[i]+hw[j]-abs(dx)
            hi,lo=(i,j) if XY[i,1]>=XY[j,1] else (j,i);oy=dn[hi]+up[lo]-(XY[hi,1]-XY[lo,1])
            if ox>0 and oy>0:
                if ox<oy:s_=np.sign(dx) or 1;XY[i,0]+=s_*ox*.25;XY[j,0]-=s_*ox*.25
                else:XY[hi,1]+=oy*.25;XY[lo,1]-=oy*.25
    XY[:,0]=np.clip(XY[:,0],hw+8,1592-hw);XY[:,1]=np.clip(XY[:,1],dn+8,888-up)
pos=dict(zip(ks,XY))
f=plt.figure(figsize=(16,9),dpi=100,facecolor='#2c0716');a=f.add_axes([0,0,1,1]);a.set(xlim=(0,1600),ylim=(0,900));a.axis('off')
a.add_collection(LineCollection([(pos[u],pos[v]) for u,v in G.edges],colors=['#f6cfc7'],linewidths=[.5+1.6*G[u][v]['weight'] for u,v in G.edges],alpha=.17))
import matplotlib.patheffects as pe
for k,r_,l in zip(ks,rad,lab):
    a.add_patch(Circle(pos[k],r_,fc=div(.12+.85*cnt[k]/mx) if cnt[k]>1 else SKY,ec='#2c0716',lw=2,zorder=4))
    if l:a.text(pos[k][0],pos[k][1]-r_-5,k,color='#fff',fontsize=13+cnt[k]*.85,ha='center',va='top',family='Inter',zorder=6,path_effects=[pe.withStroke(linewidth=4,foreground='#2c0716')])
f.savefig('assets/v2/img/network.jpg',facecolor=f.get_facecolor(),pil_kwargs={'quality':90});plt.close(f)
