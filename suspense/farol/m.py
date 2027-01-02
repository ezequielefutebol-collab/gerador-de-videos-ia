import numpy as np,wave
from scipy.signal import butter,sosfilt,fftconvolve
R=44100;D=67.6;N=int(R*D);rg=np.random.default_rng(102)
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

sec=[(0,7.1,49,2.378),(7,12.7,58.27,2.52),(12.6,18,46.25,2.378),(17.9,25.1,49,2.378),(25,31.2,51.91,2.378),(43.8,49.3,46.25,2.378),(49.2,56.6,49,2.4),(56.5,61.3,51.91,2.378),(61.2,67.6,43.65,2.378)]
for a,b,f,q in sec:
    add(mu,strs(f,b-a),a,.30);add(mu,strs(f*1.5,b-a),a,.12,.3);add(mu,strs(f*q,b-a),a,.09,-.3)
P1=[196,233.08,293.66,277.18,233.08,293.66,369.99,293.66];P2=[233.08,293.66,349.23,311.13,293.66,349.23,466.16,349.23]
def ost(a,b,st,P,g=.16):
    i=0;t=a
    while t<b:
        add(mu,note(P[i%8]),t,g,.35*(-1)**i)
        if i%8==0:add(mu,note(P[0]/4,3.5),t,.28)
        t+=st;i+=1
ost(0,6.9,.5,P1);ost(7.1,12.5,.55,P2,.14);ost(14.1,21.9,.5,P1,.13);ost(22,31,.38,P2,.15);ost(42.2,45.4,.45,P1,.13);ost(49.3,56.4,.42,P1,.14);ost(56.6,61.1,.38,P2,.15)
for t0,ch in[(31.2,(174.61,220,261.63,349.23,523.25)),(32.4,(196,246.94,293.66,392)),(33.6,(174.61,220,261.63,349.23)),(35.4,(196,246.94,293.66,392)),(36.5,(220,261.63,329.63,440)),(37.6,(174.61,220,261.63,349.23)),(38.8,(196,246.94,293.66,392)),(39.9,(174.61,220,261.63,349.23)),(41.0,(196,246.94,293.66,392))]:
    for k,f in enumerate(ch):add(mu,note(f,2.4),t0+k*.07,.15)
def beat(t,g):add(mu,boom(48,.35),t,g);add(mu,boom(44,.35),t+.17,g*.7)
for a,b,st,g in[(14.1,17.8,.9,.38),(19.9,25,.75,.45),(25.1,31,.5,.5),(45.6,49.1,.7,.45),(51,56.4,.6,.42),(56.6,61,.5,.48),(61.3,66.6,.45,.52)]:
    for t in np.arange(a,b,st):beat(t,g)
def rise(d):
    t=T(d);u=t/d;return (fl(nz(d),[500,5000],'band')*.5+np.sin(2*np.pi*np.cumsum(180*4**u)/R)*.35)*u**2.4
for t0,d,g in[(4.3,1.1,.2),(12.9,1.15,.25),(19.0,1.0,.25),(25.0,.9,.28),(29.6,.8,.3),(44.5,1.05,.25),(58.9,1.2,.32),(63.4,1.25,.38)]:add(mu,rise(d),t0,g)
for a,d in[(15.2,2.7),(25.9,5.2),(51,5.4),(59.9,7.0)]:add(mu,strs(554.37,d,9),a,.06,.3);add(mu,strs(587.33,d,11),a,.05,-.3)
def sting(t0,g=1):
    for f in(73.42,110,155.56,293.66,311.13,415.3):add(mu,note(f,3.2),t0,.24*g)
    add(fx,boom(38,2.0),t0,.8*g)
sting(5.42,.45);sting(5.9,.5);sting(6.35,.7);sting(14.08,1.0);sting(16.1,.5);sting(20.1,.9);sting(23.4,.95);sting(25.92,1.1);sting(45.62,1.0);sting(56.6,.6);sting(60.05,1.2);sting(61.25,.7);sting(64.68,1.3);sting(66.5,.8)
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
# mar o tempo todo, mais forte do lado de fora
add(fx,fl(nz(D),[180,1300],'band')*adsr(N,.6,.6)*(.55+.45*np.sin(2*np.pi*.17*T(D))),0,.055)
for a,d in((0,2.7),(7.0,4.8),(12.6,5.3),(19,3),(36.4,2.4)):add(fx,fl(nz(d),[300,2600],'band')*adsr(int(d*R),.4,.5)*(.5+.5*np.sin(2*np.pi*.4*T(d))),a,.06)
for t in(3.0,4.1,4.9,18.1,18.9,25.2,42.3,43.2):sw(t,.7,.09,200,1600)
for t in(12.7,19.1,23.0,43.9):sw(t,1.0,.12,300,2600)
def sino(t,f=392,g=.16):
    for k,a in((1,1),(2.01,.5),(2.76,.35),(5.4,.15)):add(fx,np.sin(2*np.pi*f*k*T(2.6))*np.exp(-T(2.6)*(1.4+k*.5)),t,g*a)
sino(12.1)
add(fx,np.sin(2*np.pi*110*T(1.3))*adsr(int(1.3*R),.15,.4)+.5*np.sin(2*np.pi*165*T(1.3))*adsr(int(1.3*R),.15,.4),10.0,.10)
click(28.4,.5);toc(.8,27.95)
for t in np.arange(28.8,29.62,.13):passo(t,.5)
click(30.1,.4);toc(3.2,30.38);add(fx,boom(45,1.0),30.38,1.0);sw(30.36,.8,.18,300,4000)
sw(31.15,.35,.15);bip((31.25,),660,.1,.05);bip((31.37,),880,.16,.05)
add(fx,fl(nz(2.4),[300,2200],'band')*np.sin(np.pi*T(2.4)/2.4)**2*(.6+.4*np.sin(2*np.pi*1.3*T(2.4))),36.4,.2);arrasta(36.9,1.6,.05)
click(39.5,.6);toc(1.8,39.72);add(fx,boom(70,.3),39.72,.4)
for t in np.arange(40.3,42.0,.34):passo(t,.32)
def gota(t,g=.3,f=900):
    n=T(.2);add(fx,np.sin(2*np.pi*np.cumsum(f+1100*n/.2)/R)*np.exp(-n*24),t,g,.2);add(fx,fl(nz(.06),[2500,9000],'band')*np.exp(-T(.06)*70),t,g*.3)
for t,f in((47.0,800),(47.9,900),(48.35,700),(48.75,980),(49.1,760),(57.3,800),(58.0,900),(61.6,760),(62.3,900),(62.95,700),(63.9,820),(66.9,760)):gota(t,.34,f)
click(49.45,.55)
def chi(a,d,g):add(fx,fl(nz(d),[900,5200],'band')*adsr(int(d*R),.03,.08)*(.6+.4*np.sign(np.sin(2*np.pi*7*T(d)))),a,g)
chi(49.5,.4,.10);chi(51.0,1.4,.14);chi(52.42,4.05,.025);chi(56.48,.16,.16);click(56.6,.4)
for t in(66.0,66.12,66.32,66.5):click(t,.5)
add(fx,boom(34,1.6),66.5,.9)
# reverb
L=int(1.9*R);ir=np.stack([fl(rg.standard_normal(L),3500)*np.exp(-np.arange(L)/R*3.4)for _ in'ab'],1);ir/=np.sqrt((ir**2).sum(0))
for b,w in((mu,.45),(fx,.25)):
    wet=np.stack([fftconvolve(b[:,c],ir[:,c])[:N]for c in(0,1)],1);b+=wet*w
x=np.tanh((mu*.9+fx)*1.1);x[-int(.35*R):]*=np.linspace(1,0,int(.35*R))[:,None];x/=abs(x).max()/.85
w=wave.open('bed.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes())
