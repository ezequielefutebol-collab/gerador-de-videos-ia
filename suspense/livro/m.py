import numpy as np,wave
from scipy.signal import butter,sosfilt,fftconvolve
R=44100;D=69.6;N=int(R*D);rg=np.random.default_rng(74)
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

sec=[(0,6,55,2.378),(5.9,12.4,58.27,2.4),(12.3,18.9,61.74,2.4),(18.8,24.7,55,2.378),(24.6,30.1,51.91,2.378),(30,38.9,58.27,2.378),(49.5,54.4,55,2.378),(54.3,60.1,51.91,2.378),(60,64.7,49,2.378),(64.6,69.6,46.25,2.4)]
for a,b,f,q in sec:
    add(mu,strs(f,b-a),a,.30);add(mu,strs(f*1.5,b-a),a,.12,.3);add(mu,strs(f*q,b-a),a,.09,-.3)
P1=[220,277.18,329.63,311.13,277.18,329.63,415.3,329.63];P2=[246.94,293.66,349.23,329.63,293.66,349.23,440,349.23]
def ost(a,b,st,P,g=.16):
    i=0;t=a
    while t<b:
        add(mu,note(P[i%8]),t,g,.35*(-1)**i)
        if i%8==0:add(mu,note(P[0]/4,3.5),t,.28)
        t+=st;i+=1
ost(0,5.8,.5,P1);ost(6,12.2,.6,P2,.14);ost(12.4,18.6,.5,P1,.14);ost(18.9,22.6,.5,P2,.13);ost(23.5,29.9,.45,P1,.14);ost(32.6,38.7,.5,P2,.12);ost(50.6,56.8,.45,P1,.15);ost(58.9,63,.38,P2,.15)
for t0,ch in[(35.86,(174.61,220,261.63,349.23)),(37.5,(196,246.94,293.66,392)),(38.85,(174.61,220,261.63,349.23,523.25)),(39.9,(196,246.94,293.66,392)),(41.1,(220,261.63,329.63,440)),(42.4,(174.61,220,261.63,349.23)),(43.6,(196,246.94,293.66,392)),(45.5,(220,261.63,329.63,440)),(46.6,(174.61,220,261.63,349.23)),(48.0,(196,246.94,293.66,370))]:
    for k,f in enumerate(ch):add(mu,note(f,2.4),t0+k*.07,.15)
def beat(t,g):add(mu,boom(48,.35),t,g);add(mu,boom(44,.35),t+.17,g*.7)
for a,b,st,g in[(22.7,26,.85,.4),(27.4,30,.75,.4),(49.7,54,.7,.45),(54.4,58.1,.6,.45),(58.8,63,.5,.5),(63.1,66.8,.42,.5),(67.1,69.2,.5,.5)]:
    for t in np.arange(a,b,st):beat(t,g)
def rise(d):
    t=T(d);u=t/d;return (fl(nz(d),[500,5000],'band')*.5+np.sin(2*np.pi*np.cumsum(180*4**u)/R)*.35)*u**2.4
for t0,d,g in[(4.6,1.3,.2),(28.8,1.2,.25),(51.3,1.2,.28),(56.7,1.3,.3),(61.8,1.25,.35),(64.3,1.2,.33)]:add(mu,rise(d),t0,g)
for a,d in[(26.1,3.9),(50.6,3.8),(54.4,4.4),(58.9,4.1),(63.1,6.4)]:add(mu,strs(587.3,d,9),a,.06,.3);add(mu,strs(622.25,d,11),a,.05,-.3)
def sting(t0,g=1):
    for f in(73.42,110,155.56,293.66,311.13,415.3):add(mu,note(f,3.2),t0,.24*g)
    add(fx,boom(38,2.0),t0,.8*g)
sting(3.44,.4);sting(14.65,.4);sting(20.02,.45);sting(22.7,.6);sting(27.42,.5);sting(30.65,.9);sting(49.7,.75);sting(54.4,.75);sting(58.16,.8);sting(63.1,1.05);sting(65.58,1.25);sting(68.3,.9)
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
add(fx,fl(nz(D),[700,6500],'band')*adsr(N,.6,.6),0,.010);add(fx,fl(nz(8.4),[500,7500],'band')*adsr(int(8.4*R),.2,.7),5.9,.035)
for t in(6.35,24.8,31.0,50.05,57.0,65.55):trovao(t,.45)
for t in(3.85,18.9,26.15,48.1,48.6,60.15):pagv(t)
toc(1.5,7.3);toc(2,9.65);toc(1.1,12.45);pagv(12.5,.12)
for a,b in((14.7,16.8),(20.0,22.4),(27.4,29.7),(50.7,52.2),(54.4,56.7),(63.1,64.5),(67.15,68.25)):pena(a,b)
sw(30.5,.5,.15);toc(1.5,31.0)
n=T(.3);add(fx,np.sin(2*np.pi*np.cumsum(520+300*np.sin(np.pi*n/.3))/R)*np.sin(np.pi*n/.3),30.5,.06)
toc(4,32.1);add(fx,boom(55,.6),32.1,.9)
bip((32.75,33.05),440,.2,.06);sw(35.86,.4,.14);pena(37.6,38.7,.04);sw(39.86,.35,.12);toc(.8,41.2);toc(.8,41.55)
for i,t in enumerate((42.45,42.7,42.95)):bip((t,),660+i*110,.1,.05)
for t in(46.7,46.98,47.26):toc(.9,t);sw(t-.1,.2,.08)
for t in(52.8,53.3,53.9):bip((t,),900,.05,.03)
bip((58.2,58.5,58.8),400,.2,.1)
for t in np.arange(58.95,60,.07):toc(.22,t)
# reverb
L=int(1.9*R);ir=np.stack([fl(rg.standard_normal(L),3500)*np.exp(-np.arange(L)/R*3.4)for _ in'ab'],1);ir/=np.sqrt((ir**2).sum(0))
for b,w in((mu,.45),(fx,.25)):
    wet=np.stack([fftconvolve(b[:,c],ir[:,c])[:N]for c in(0,1)],1);b+=wet*w
x=np.tanh((mu*.9+fx)*1.1);x[-int(.35*R):]*=np.linspace(1,0,int(.35*R))[:,None];x/=abs(x).max()/.85
w=wave.open('bed.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes())
