import numpy as np,wave
from scipy.signal import butter,sosfilt,fftconvolve
R=44100;D=71.0;N=int(R*D);rg=np.random.default_rng(13)
mu=np.zeros((N,2));fx=np.zeros((N,2))
def add(b,s,t,g=1,p=0):
    i=int(t*R);s=s[:N-i];b[i:i+len(s),0]+=s*g*(1-max(p,0));b[i:i+len(s),1]+=s*g*(1+min(p,0))
T=lambda d:np.arange(int(d*R))/R
def fl(x,f,k='low'):return sosfilt(butter(2,f,k,fs=R,output='sos'),x)
nz=lambda d:rg.standard_normal(int(d*R))
def adsr(n,a,r):
    e=np.ones(n);a=int(a*R);r=int(r*R);e[:a]=np.linspace(0,1,a);e[-r:]*=np.linspace(1,0,r);return e
def note(f,d=2.6):
    t=T(d);return sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(1.3+.9*k))/k**1.25 for k in range(1,8))*np.minimum(1,t/.004)
def strs(f,d,trem=0):
    t=T(d);x=sum(((f*q*t+rg.random())%1)*2-1 for q in(.996,1,1.0045));x=fl(x,1100)/3
    if trem:x*=.6+.4*np.sin(2*np.pi*trem*t)
    return x*adsr(len(t),min(.8,d/3),min(.7,d/3))
def boom(f=42,d=1.6):
    t=T(d);return np.sin(2*np.pi*np.cumsum(f+60*np.exp(-t*22))/R)*np.exp(-t*3.2)

sec=[(0,11.6,65.41,2.4),(11.5,17.6,69.3,2.4),(17.4,22.6,58.27,2.378),(22.5,27.4,65.41,2.4),(27.3,33.9,61.74,2.378),(33.7,37.1,69.3,2.4),(52,57.3,58.27,2.378),(57.2,64.3,55,2.378),(64.2,67.4,51.91,2.378),(67.3,71,48.99,2.378)]
for a,b,f,q in sec:
    add(mu,strs(f,b-a),a,.30);add(mu,strs(f*1.5,b-a),a,.12,.3);add(mu,strs(f*q,b-a),a,.09,-.3)
P1=[261.63,311.13,392,369.99,311.13,392,493.88,392];P2=[220,261.63,329.63,311.13,261.63,329.63,440,329.63]
def ost(a,b,st,P,g=.16):
    i=0;t=a
    while t<b:
        add(mu,note(P[i%8]),t,g,.35*(-1)**i)
        if i%8==0:add(mu,note(P[0]/4,3.5),t,.28)
        t+=st;i+=1
ost(0,11.2,.5,P1);ost(11.6,16.6,.56,P1,.12);ost(17.9,22.4,.62,P2,.14);ost(22.6,27.2,.5,P2,.12);ost(28.8,31,.4,P1,.16);ost(33.9,36.9,.3,P1,.17);ost(53.3,57.1,.3,P1,.17);ost(57.3,61,.62,P2,.14);ost(62.1,66.2,.7,P2,.13)
# alivio: acordes maiores
for t0,ch in[(37.1,(174.61,220,261.63,349.23)),(39.4,(196,246.94,293.66,392)),(41.1,(174.61,220,261.63,349.23)),(42.8,(196,246.94,293.66,392)),(44.9,(174.61,220,261.63,349.23)),(46.5,(196,246.94,293.66,392)),(48.3,(220,261.63,329.63,440))]:
    for k,f in enumerate(ch):add(mu,note(f,2.4),t0+k*.07,.15)
def beat(t,g):add(mu,boom(48,.35),t,g);add(mu,boom(44,.35),t+.17,g*.7)
for a,b,st,g in[(18,27,1.0,.4),(29,33.6,.8,.45),(33.9,36.8,.55,.45),(53.4,57,.6,.45),(57.4,64,.9,.45),(64.3,67.1,.6,.55)]:
    for t in np.arange(a,b,st):beat(t,g)
def rise(d):
    t=T(d);u=t/d;return (fl(nz(d),[500,5000],'band')*.5+np.sin(2*np.pi*np.cumsum(180*4**u)/R)*.35)*u**2.4
for t0,d,g in[(12.4,1.3,.22),(25.6,2.2,.28),(31.1,1.2,.3),(51.0,1.05,.3),(60,1.2,.2),(65.0,2.3,.5)]:add(mu,rise(d),t0,g)
for a,d in[(17.6,4.9),(28.7,5),(62.1,5.2)]:add(mu,strs(587.3,d,9),a,.06,.3);add(mu,strs(622.25,d,11),a,.05,-.3)
def sting(t0,g=1):
    for f in(73.42,110,155.56,293.66,311.13,415.3):add(mu,note(f,3.2),t0,.24*g)
    add(fx,boom(38,2.0),t0,.8*g)
sting(13.72,.6);sting(16.72,.5);sting(28.65,.6);sting(32.0,.9);sting(52.1,.8);sting(61.2,.4);sting(67.36,1.2)
# efeitos
def toc(g,t):
    n=T(.16);x=fl(nz(.16),[120,900],'band')*np.exp(-n*42)*2.2+np.sin(2*np.pi*150*n)*np.exp(-n*38);add(fx,x,t,g)
def sw(t0,d,g,lo=800,hi=6000):add(fx,fl(nz(d),[lo,hi],'band')*np.sin(np.pi*T(d)/d)**2,t0,g)
def click(t,g):
    n=T(.05);x=fl(nz(.05),[1800,9000],'band')*np.exp(-n*110)*1.6+np.sin(2*np.pi*2600*n)*np.exp(-n*90);add(fx,x,t,g);toc(.6*g,t)
for t in(6.65,6.83,7.0):click(t,.6)
click(7.85,.4);click(8.15,.8);toc(.6,8.2)
def tick(t,f,g=.12):
    n=T(.18);add(fx,np.sin(2*np.pi*f*n)*np.exp(-n*26),t,g)
for i in range(12):tick(8.72+i*.129,620+i*28);tick(59.52+i*.121,620+i*28)
def ding(t,f=880):add(fx,note(f,1.2),t,.2)
ding(10.56);ding(61.2)
sw(13.7,.3,.14,2000,8000);sw(14.0,.35,.14,2000,8000)
# salas: zumbido dos monitores e estatica
n=T(11.2);add(fx,(np.sin(2*np.pi*120*n)+.4*np.sin(2*np.pi*240*n))*adsr(len(n),.2,.2),22.55,.03)
for a,d in((27.53,.1),(27.88,.72),(31.07,.42),(31.62,.36)):add(fx,fl(nz(d),[900,9000],'band')*adsr(len(T(d)),.01,.02),a,.2)
# telefone
for t in np.arange(33.9,35.7,.07):toc(.10,t)
click(35.85,.5)
for t in(35.95,36.5):
    n=T(.32);add(fx,(np.sin(2*np.pi*440*n)+np.sin(2*np.pi*480*n))*adsr(len(n),.02,.05),t,.08)
# motorzinho
def bzz(a,d,g):
    n=T(d);x=((np.cumsum(150+25*np.sin(2*np.pi*6*n))/R)%1)*2-1;add(fx,fl(x,[300,2200],'band')*adsr(len(n),.05,.1),a,g)
bzz(40.95,1.5,.09);bzz(42.8,1.3,.15);bzz(46.6,1.5,.07)
for i in range(4):toc(.4,42.9+i*.32)
toc(1.0,44.9);add(fx,boom(60,.5),44.9,.5);ding(45.7,1046)
# corrida, caixa, passos lentos
for t in np.arange(53.32,54.3,.15):toc(.7,t)
sw(54.34,.35,.16);sw(55.3,1.3,.06)
for t in np.arange(57.5,59.4,.62):toc(.55,t)
sw(62.0,.5,.18,300,2500);toc(.5,62.35)
# passo atras e respiracao
toc(.6,65.3);toc(.7,65.95);sw(66.3,.9,.12,400,3000);sw(68.4,1.2,.14,300,2500);add(fx,boom(34,1.2),70.62,.8)
# reverb
L=int(1.9*R);ir=np.stack([fl(rg.standard_normal(L),3500)*np.exp(-np.arange(L)/R*3.4)for _ in'ab'],1);ir/=np.sqrt((ir**2).sum(0))
for b,w in((mu,.45),(fx,.25)):
    wet=np.stack([fftconvolve(b[:,c],ir[:,c])[:N]for c in(0,1)],1);b+=wet*w
x=np.tanh((mu*.9+fx)*1.1);x[-int(.35*R):]*=np.linspace(1,0,int(.35*R))[:,None];x/=abs(x).max()/.85
w=wave.open('bed.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes())
