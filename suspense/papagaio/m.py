import numpy as np,wave
from scipy.signal import butter,sosfilt,fftconvolve
R=44100;D=75.8;N=int(R*D);rg=np.random.default_rng(61)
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

sec=[(0,5.8,58.27,2.4),(5.7,10.5,65.41,2.378),(10.4,15.6,61.74,2.4),(15.5,19,65.41,2.378),(18.9,23.1,55,2.378),(23,27.2,51.91,2.378),(27.1,30.6,58.27,2.378),(47.4,51.2,61.74,2.4),(51.1,57.5,55,2.378),(57.4,62.7,51.91,2.378),(62.6,68.4,55,2.378),(68.3,75.8,48.99,2.378)]
for a,b,f,q in sec:
    add(mu,strs(f,b-a),a,.30);add(mu,strs(f*1.5,b-a),a,.12,.3);add(mu,strs(f*q,b-a),a,.09,-.3)
P1=[261.63,311.13,392,369.99,311.13,392,493.88,392];P2=[220,261.63,329.63,311.13,261.63,329.63,440,329.63]
def ost(a,b,st,P,g=.16):
    i=0;t=a
    while t<b:
        add(mu,note(P[i%8]),t,g,.35*(-1)**i)
        if i%8==0:add(mu,note(P[0]/4,3.5),t,.28)
        t+=st;i+=1
ost(0,5.6,.5,P1);ost(5.75,10.3,.62,P2,.14);ost(10.5,15.4,.5,P1,.14);ost(15.6,18.8,.5,P2,.13);ost(19,22.9,.45,P1,.14);ost(25.4,30.3,.55,P2,.13);ost(47.6,51,.45,P1,.15);ost(52.1,57.3,.5,P2,.14);ost(57.6,62.5,.4,P1,.15);ost(62.7,67,.5,P2,.13);ost(68.3,71,.35,P1,.15)
for t0,ch in[(30.55,(174.61,220,261.63,349.23)),(32.8,(196,246.94,293.66,392)),(34.35,(220,261.63,329.63,440)),(35.5,(174.61,220,261.63,349.23)),(36.9,(196,246.94,293.66,392)),(38.3,(220,261.63,329.63,440)),(39.5,(174.61,220,261.63,349.23,523.25)),(41.0,(196,246.94,293.66,392)),(42.8,(220,261.63,329.63,440)),(44.4,(174.61,220,261.63,349.23)),(45.6,(196,246.94,293.66,392))]:
    for k,f in enumerate(ch):add(mu,note(f,2.4),t0+k*.07,.15)
def beat(t,g):add(mu,boom(48,.35),t,g);add(mu,boom(44,.35),t+.17,g*.7)
for a,b,st,g in[(13,15.4,.9,.35),(20.2,23,.8,.4),(48.7,51,.7,.45),(51.2,53.8,.6,.45),(57.6,60.5,.65,.45),(60.7,65.2,.6,.45),(65.3,67.2,.5,.5),(68.4,72.2,.45,.5),(73.3,75.4,.5,.5)]:
    for t in np.arange(a,b,st):beat(t,g)
def rise(d):
    t=T(d);u=t/d;return (fl(nz(d),[500,5000],'band')*.5+np.sin(2*np.pi*np.cumsum(180*4**u)/R)*.35)*u**2.4
for t0,d,g in[(13.2,1.2,.2),(21.7,1.35,.28),(48.4,1.3,.28),(56.3,1.2,.3),(65.9,1.35,.35),(69.8,1.2,.33),(71.7,.9,.3)]:add(mu,rise(d),t0,g)
for a,d in[(20.2,2.8),(48.7,3.3),(55.7,1.8),(57.5,5),(62.7,5.6),(68.3,7.5)]:add(mu,strs(587.3,d,9),a,.06,.3);add(mu,strs(622.25,d,11),a,.05,-.3)
def sting(t0,g=1):
    for f in(73.42,110,155.56,293.66,311.13,415.3):add(mu,note(f,3.2),t0,.24*g)
    add(fx,boom(38,2.0),t0,.8*g)
sting(1.4,.35);sting(4.22,.4);sting(14.43,.45);sting(19.02,.45);sting(49.72,.95);sting(51.15,.6);sting(57.5,.75);sting(59.2,.5);sting(67.26,1.05);sting(71.02,.6);sting(72.6,.95);sting(73.15,1.2)
# efeitos
def toc(g,t):
    n=T(.16);x=fl(nz(.16),[120,900],'band')*np.exp(-n*42)*2.2+np.sin(2*np.pi*150*n)*np.exp(-n*38);add(fx,x,t,g)
def sw(t0,d,g,lo=800,hi=6000):add(fx,fl(nz(d),[lo,hi],'band')*np.sin(np.pi*T(d)/d)**2,t0,g)
def click(t,g):
    n=T(.05);x=fl(nz(.05),[1800,9000],'band')*np.exp(-n*110)*1.6+np.sin(2*np.pi*2600*n)*np.exp(-n*90);add(fx,x,t,g);toc(.6*g,t)
def arrasta(a,d,g):add(fx,fl(nz(d),[700,5000],'band')*adsr(int(d*R),.08,.12)*(.6+.4*np.sin(2*np.pi*17*T(d))),a,g)
def bip(ts,f=440,d=.3,g=.09):
    for t in ts:add(fx,np.sin(2*np.pi*f*T(d))*adsr(int(d*R),.01,.05),t,g)
def tic(a,b,st=.5):
    for i,t in enumerate(np.arange(a,b,st)):click(t,.35 if i%2 else .25)
def pio(t,g=.05,f=1500):
    n=T(.16);w=np.sin(2*np.pi*np.cumsum(f+500*np.sin(np.pi*n/.16)+120*np.sin(2*np.pi*38*n))/R);add(fx,(w+.4*np.sign(w))*np.sin(np.pi*n/.16),t,g,.3)
def passo(t,g=1):toc(2.4*g,t);toc(1.2*g,t+.09);add(fx,boom(58,.35),t,.5*g)
tic(1.5,3,.33);tic(10.5,12.5,.4);tic(17.0,18.9,.4);tic(47.6,48.7,.3)
for t in(4.36,4.6,4.84):toc(.8,t)
for t in(9.1,9.35,28.75,41.75,41.95):pio(t)
for t in(23.12,23.8,24.52):passo(t)
sw(25.4,.5,.12);click(26.2,1.2);toc(1.2,26.22)
bip((30.65,30.95),440,.2,.06)
sw(34.4,.35,.12);sw(39.5,.5,.12);click(46.53,1.2);toc(1.0,46.55)
for t in np.arange(60.75,62.6,.45):toc(.55,t)
sw(65.6,1.3,.12,300,2500);arrasta(66.7,.55,.06)
for i,t in enumerate((72.58,72.68,72.78,72.88,72.98)):toc(1.3,t);click(t,.35)
add(fx,boom(50,.7),72.98,.8)
for t in(73.65,74.15):toc(1.6,t);add(fx,boom(60,.3),t,.4)
add(fx,fl(nz(2.0),[500,2500],'band')*adsr(int(2.0*R),.5,.5),73.3,.03)
# reverb
L=int(1.9*R);ir=np.stack([fl(rg.standard_normal(L),3500)*np.exp(-np.arange(L)/R*3.4)for _ in'ab'],1);ir/=np.sqrt((ir**2).sum(0))
for b,w in((mu,.45),(fx,.25)):
    wet=np.stack([fftconvolve(b[:,c],ir[:,c])[:N]for c in(0,1)],1);b+=wet*w
x=np.tanh((mu*.9+fx)*1.1);x[-int(.35*R):]*=np.linspace(1,0,int(.35*R))[:,None];x/=abs(x).max()/.85
w=wave.open('bed.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes())
