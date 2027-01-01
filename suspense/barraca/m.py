import numpy as np,wave
from scipy.signal import butter,sosfilt,fftconvolve
R=44100;D=72;N=int(R*D);rg=np.random.default_rng(91)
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

sec=[(0,7,49,2.378),(6.9,14,58.27,2.52),(13.9,21.8,55,2.378),(21.6,30,46.25,2.378),(29.9,38.1,51.91,2.378),(47.8,53.9,46.25,2.378),(53.8,60.2,49,2.4),(60.1,66.6,51.91,2.378),(66.4,72,43.65,2.378)]
for a,b,f,q in sec:
    add(mu,strs(f,b-a),a,.30);add(mu,strs(f*1.5,b-a),a,.12,.3);add(mu,strs(f*q,b-a),a,.09,-.3)
P1=[196,233.08,293.66,277.18,233.08,293.66,369.99,293.66];P2=[233.08,293.66,349.23,311.13,293.66,349.23,466.16,349.23]
def ost(a,b,st,P,g=.16):
    i=0;t=a
    while t<b:
        add(mu,note(P[i%8]),t,g,.35*(-1)**i)
        if i%8==0:add(mu,note(P[0]/4,3.5),t,.28)
        t+=st;i+=1
ost(0,6.8,.5,P1);ost(7,13.8,.55,P2,.14);ost(15.5,20.6,.5,P1,.13);ost(32.9,38,.42,P1,.14);ost(53.9,60,.45,P1,.14);ost(60.2,66.3,.38,P2,.15)
for t0,ch in[(38.12,(174.61,220,261.63,349.23,523.25)),(39.4,(196,246.94,293.66,392)),(40.7,(174.61,220,261.63,349.23)),(42.05,(196,246.94,293.66,392)),(43.0,(220,261.63,329.63,440)),(44.0,(174.61,220,261.63,349.23)),(45.2,(196,246.94,293.66,392)),(46.3,(174.61,220,261.63,349.23))]:
    for k,f in enumerate(ch):add(mu,note(f,2.4),t0+k*.07,.15)
def beat(t,g):add(mu,boom(48,.35),t,g);add(mu,boom(44,.35),t+.17,g*.7)
for a,b,st,g in[(14,21.5,.9,.38),(21.8,29.9,.75,.45),(33,37.9,.65,.42),(48,53.8,.6,.48),(58,64,.55,.45),(64.1,66.4,.42,.5),(66.6,71.2,.45,.5)]:
    for t in np.arange(a,b,st):beat(t,g)
def rise(d):
    t=T(d);u=t/d;return (fl(nz(d),[500,5000],'band')*.5+np.sin(2*np.pi*np.cumsum(180*4**u)/R)*.35)*u**2.4
for t0,d,g in[(2.5,1.1,.2),(20.6,1.1,.28),(28.0,1.0,.25),(36.9,1.2,.3),(46.9,1.0,.28),(62.7,1.3,.3),(65.3,1.25,.38)]:add(mu,rise(d),t0,g)
for a,d in[(21.8,8.0),(48,5.8),(60.2,6.2),(66.6,5.2)]:add(mu,strs(554.37,d,9),a,.06,.3);add(mu,strs(587.33,d,11),a,.05,-.3)
def sting(t0,g=1):
    for f in(73.42,110,155.56,293.66,311.13,415.3):add(mu,note(f,3.2),t0,.24*g)
    add(fx,boom(38,2.0),t0,.8*g)
sting(3.65,.7);sting(21.75,1.0);sting(28.72,.7);sting(29.95,.6);sting(47.92,1.1);sting(50.64,.5);sting(51.4,.65);sting(53.2,.5);sting(64.05,.7);sting(66.7,1.3);sting(67.95,.9);sting(70.05,.8)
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
def pagv(t,g=.16):sw(t,.55,g,900,7000);sw(t+.35,.3,g*.8,1500,8000)
def pena(a,b,g=.05):
    t=a
    while t<b:
        d=.07+.07*rg.random();add(fx,fl(nz(d),[2200,8000],'band')*np.sin(np.pi*T(d)/d),t,g,.2);t+=d+.03
def trovao(t,g=.5):
    n=T(3.2);add(fx,fl(nz(3.2),170)*np.exp(-n*1.3)*np.minimum(1,n/.06)*(1+.5*np.sin(2*np.pi*5*n))*3,t,g)
def grilo(t,f=4300,g=.022,p=0):
    n=T(.34);add(fx,np.sin(2*np.pi*f*n)*(np.sin(2*np.pi*23*n)>0)*np.sin(np.pi*n/.34),t,g,p)
def crec(t,g=.5):
    for k in range(9):
        d=.03+.03*rg.random();add(fx,fl(nz(d),[1400,8500],'band')*np.exp(-T(d)*50),t+k*.028+rg.random()*.02,g*(.4+.6*rg.random()),rg.random()-.5)
    add(fx,boom(60,.3),t,g*.5)
def zipe(a,d,g=.16):
    n=T(d);add(fx,fl(nz(d),[1500,7500],'band')*(.35+.65*(np.sin(2*np.pi*np.cumsum(38+60*n/d)/R)>0))*adsr(len(n),.05,.08),a,g)
def nhac(t,g=.4):
    crec(t,g*.6);toc(g,t+.05)
add(fx,fl(nz(D),[250,1100],'band')*adsr(N,.6,.6)*(.6+.4*np.sin(2*np.pi*.13*T(D))),0,.035)
for a,b in((.1,3.5),(6.9,13.8),(31.7,38),(38.2,47.5),(53.9,58)):
    for t in np.arange(a,b,.62):grilo(t,4300,.02,.4);grilo(t+.27,3900,.014,-.5)
for a,b in((6.9,9.1),):
    for t in np.arange(a,b,.09):add(fx,fl(nz(.03),[900,6000],'band')*np.exp(-T(.03)*90),t+rg.random()*.05,.25*rg.random())
add(fx,fl(nz(1.3),[2500,9000],'band')*np.exp(-T(1.3)*2.6),9.15,.3);sw(8.95,.4,.16,500,3000)
zipe(11.1,.7);toc(1.2,12.0);click(12.35,.4)
for t in(14.35,14.95):crec(t,.28)
for t in(15.81,16.46,17.11,17.71):crec(t,.75)
for i,t in enumerate(np.arange(18.2,20.5,.33)):crec(t,.34)
sw(27.2,1.2,.05,300,2000);sw(28.8,.3,.12)
for t in(33.45,33.8,34.15,34.5):nhac(t)
zipe(35.58,.9);sw(36.65,.35,.12)
sw(38.1,.35,.15)
for t in np.arange(39.6,41.9,.48):nhac(t,.3)
bip((38.3,),660,.1,.05);bip((38.42,),880,.16,.05);bip((43.3,),880,.1,.04);bip((43.42,),1100,.14,.04)
zipe(44.94,.9);sw(46.6,.5,.08,400,2500)
for t in(50.64,51.4):add(fx,boom(50,.7),t,.7)
sw(60.25,.4,.08);sw(61.7,.35,.1);sw(62.2,.5,.1)
sw(66.9,.7,.13,300,2500)
for t in(69.45,69.8,70.05):click(t,.5)
add(fx,fl(nz(2.0),[300,1400],'band')*np.sin(np.pi*T(2.0)/2.0)**2,70.0,.10)
add(fx,boom(34,2.0),70.05,.9)
# reverb
L=int(1.9*R);ir=np.stack([fl(rg.standard_normal(L),3500)*np.exp(-np.arange(L)/R*3.4)for _ in'ab'],1);ir/=np.sqrt((ir**2).sum(0))
for b,w in((mu,.45),(fx,.25)):
    wet=np.stack([fftconvolve(b[:,c],ir[:,c])[:N]for c in(0,1)],1);b+=wet*w
x=np.tanh((mu*.9+fx)*1.1);x[-int(.35*R):]*=np.linspace(1,0,int(.35*R))[:,None];x/=abs(x).max()/.85
w=wave.open('bed.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes())
