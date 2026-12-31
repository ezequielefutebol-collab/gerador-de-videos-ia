import numpy as np,wave
from scipy.signal import butter,sosfilt,fftconvolve
R=44100;D=77.6;N=int(R*D);rg=np.random.default_rng(47)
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

sec=[(0,6.4,58.27,2.4),(6.3,12.2,65.41,2.378),(12.1,17.9,61.74,2.4),(17.8,21.5,65.41,2.378),(21.4,27.2,55,2.378),(27.1,32.2,58.27,2.378),(32.1,36.1,51.91,2.378),(50,54.6,61.74,2.4),(54.5,58.2,55,2.378),(58.1,64.6,51.91,2.378),(64.5,69.4,55,2.378),(69.3,77.6,48.99,2.378)]
for a,b,f,q in sec:
    add(mu,strs(f,b-a),a,.30);add(mu,strs(f*1.5,b-a),a,.12,.3);add(mu,strs(f*q,b-a),a,.09,-.3)
P1=[261.63,311.13,392,369.99,311.13,392,493.88,392];P2=[220,261.63,329.63,311.13,261.63,329.63,440,329.63]
def ost(a,b,st,P,g=.16):
    i=0;t=a
    while t<b:
        add(mu,note(P[i%8]),t,g,.35*(-1)**i)
        if i%8==0:add(mu,note(P[0]/4,3.5),t,.28)
        t+=st;i+=1
ost(0,6.2,.5,P1);ost(6.45,12,.62,P2,.14);ost(12.2,17.7,.5,P1,.14);ost(21.4,26.8,.45,P1,.13);ost(28.3,32,.62,P2,.14);ost(32.1,35.8,.3,P1,.15);ost(50.2,54.3,.55,P2,.14);ost(59.9,65.4,.4,P1,.15);ost(65.6,68.8,.5,P2,.13);ost(69.4,73.1,.35,P1,.15)
for t0,ch in[(38.75,(174.61,220,261.63,349.23)),(40.1,(196,246.94,293.66,392)),(41.7,(220,261.63,329.63,440)),(43.05,(174.61,220,261.63,349.23,523.25)),(44.6,(196,246.94,293.66,392)),(46.1,(220,261.63,329.63,440)),(47.6,(174.61,220,261.63,349.23)),(48.9,(196,246.94,293.66,392))]:
    for k,f in enumerate(ch):add(mu,note(f,2.4),t0+k*.07,.15)
def beat(t,g):add(mu,boom(48,.35),t,g);add(mu,boom(44,.35),t+.17,g*.7)
for a,b,st,g in[(23.5,27,.9,.4),(27.2,32,.8,.4),(32.1,33.7,.45,.45),(51.4,54.4,.9,.4),(56.6,59.8,.7,.45),(59.9,65.4,.65,.45),(65.6,69.2,.55,.45),(69.4,73.1,.45,.5),(74.6,77,.5,.5)]:
    for t in np.arange(a,b,st):beat(t,g)
def rise(d):
    t=T(d);u=t/d;return (fl(nz(d),[500,5000],'band')*.5+np.sin(2*np.pi*np.cumsum(180*4**u)/R)*.35)*u**2.4
for t0,d,g in[(1.9,1.1,.2),(24.9,1.4,.28),(30.9,1.2,.2),(53.0,1.4,.25),(54.6,1.3,.35),(63.4,1.2,.28),(72.1,1.2,.35),(74.0,.95,.25)]:add(mu,rise(d),t0,g)
for a,d in[(24.9,2.2),(28.3,3.6),(52.5,3.3),(56.6,3.2),(64.6,4.6),(69.4,8.1)]:add(mu,strs(587.3,d,9),a,.06,.3);add(mu,strs(622.25,d,11),a,.05,-.3)
def sting(t0,g=1):
    for f in(73.42,110,155.56,293.66,311.13,415.3):add(mu,note(f,3.2),t0,.24*g)
    add(fx,boom(38,2.0),t0,.8*g)
sting(3.1,.4);sting(12.95,.55);sting(26.3,.7);sting(50.75,.4);sting(55.92,1.05);sting(58.5,.7);sting(62.25,.55);sting(64.9,.6);sting(70.85,.7);sting(73.3,1.0);sting(74.95,1.2)
# efeitos
def toc(g,t):
    n=T(.16);x=fl(nz(.16),[120,900],'band')*np.exp(-n*42)*2.2+np.sin(2*np.pi*150*n)*np.exp(-n*38);add(fx,x,t,g)
def sw(t0,d,g,lo=800,hi=6000):add(fx,fl(nz(d),[lo,hi],'band')*np.sin(np.pi*T(d)/d)**2,t0,g)
def click(t,g):
    n=T(.05);x=fl(nz(.05),[1800,9000],'band')*np.exp(-n*110)*1.6+np.sin(2*np.pi*2600*n)*np.exp(-n*90);add(fx,x,t,g);toc(.6*g,t)
def arrasta(a,d,g):add(fx,fl(nz(d),[700,5000],'band')*adsr(int(d*R),.08,.12)*(.6+.4*np.sin(2*np.pi*17*T(d))),a,g)
# toque do celular e vibracao
def toque(a,b,g=1):
    t=a
    while t<b-.1:
        for i,f in enumerate((1046.5,1318.5,1046.5,1568)):
            if t+i*.11<b:add(fx,np.sin(2*np.pi*f*T(.13))*adsr(int(.13*R),.006,.06),t+i*.11,.10*g)
        n=T(min(.42,b-t));add(fx,fl(np.sign(np.sin(2*np.pi*155*n)),900)*adsr(len(n),.02,.04),t,.07*g);t+=.75
toque(0,2.9,.8);toque(10.76,13.95,1);toque(20.3,21.3,1)
def bip(ts,f=440,d=.3,g=.09):
    for t in ts:add(fx,np.sin(2*np.pi*f*T(d))*adsr(int(d*R),.01,.05),t,g)
click(3.0,.6);click(14.17,1);click(18.06,.7);bip((18.3,18.6,18.9),440,.17,.08)
bip((62.0,63.2,64.0),425,.45,.07);click(64.86,.9)
def tic(a,b,st=.5):
    for i,t in enumerate(np.arange(a,b,st)):click(t,.35 if i%2 else .25)
tic(9.65,10.7,.33);tic(19.1,20.2,.3);tic(30.65,32.1,.35)
for a in(16.45,24.95):add(fx,fl(nz(1.4),[900,4000],'band')*adsr(int(1.4*R),.2,.4),a,.03)
# fogos
def fogo(t,g):
    n=T(1.1);add(fx,boom(52,.9),t,.7*g,rg.uniform(-.6,.6));add(fx,fl(nz(1.1),[250,3500],'band')*np.exp(-n*6),t,.5*g,rg.uniform(-.6,.6))
    c=np.zeros(int(.9*R));
    for z in rg.integers(0,len(c)-300,26):c[z:z+260]+=rg.standard_normal(260)*np.linspace(1,0,260)
    add(fx,fl(c,2500,'high'),t+.25,.10*g,rg.uniform(-.6,.6))
def silvo(t,d,g):
    n=T(d);add(fx,np.sin(2*np.pi*np.cumsum(900+1500*n/d)/R)*np.sin(np.pi*n/d),t,g)
for t in(22.0,22.35,22.75,23.2):fogo(t,.22)
for t in(42.0,42.15):fogo(t,.4)
silvo(42.6,.42,.05)
for t in(43.02,43.22,43.4,43.6,43.8,44.0,44.15,44.3):fogo(t,.75)
for t in np.arange(44.7,49.8,.42):fogo(t+rg.uniform(-.1,.1),.3)
for t in np.arange(52.7,73.2,.75):fogo(t+rg.uniform(-.2,.2),.13)
# corrida, chave, porta
for t in(32.18,32.33,32.48,32.6):toc(.9,t)
click(32.95,1);toc(1.6,33.1)
for t in(36.0,37.38):bip((t,t+.09),1174,.1,.1)
bip((34.1,),880,.12,.06);sw(38.7,.5,.12)
click(44.68,.8);toc(1.0,44.8);arrasta(44.95,.65,.12)
for t in(45.7,45.96,46.2):toc(.5,t)
sw(55.6,.35,.35);toc(2.2,55.93);add(fx,boom(60,.6),55.92,1.0)
click(56.8,1);toc(1.8,56.84);click(57.0,.7);toc(1.2,57.05)
for t in(58.5,58.95,59.4):add(fx,boom(62,.3),t,.4)
sw(59.95,.35,.13)
add(fx,fl(nz(3.0),[900,4000],'band')*adsr(int(3.0*R),.4,.6),65.8,.025)
for t in(76.1,76.52):toc(.8,t);click(t,.5)
add(fx,boom(34,1.2),77.1,.7)
# reverb
L=int(1.9*R);ir=np.stack([fl(rg.standard_normal(L),3500)*np.exp(-np.arange(L)/R*3.4)for _ in'ab'],1);ir/=np.sqrt((ir**2).sum(0))
for b,w in((mu,.45),(fx,.25)):
    wet=np.stack([fftconvolve(b[:,c],ir[:,c])[:N]for c in(0,1)],1);b+=wet*w
x=np.tanh((mu*.9+fx)*1.1);x[-int(.35*R):]*=np.linspace(1,0,int(.35*R))[:,None];x/=abs(x).max()/.85
w=wave.open('bed.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes())
