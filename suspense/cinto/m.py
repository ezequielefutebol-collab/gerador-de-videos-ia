import numpy as np,wave
from scipy.signal import butter,sosfilt,fftconvolve
R=44100;D=75.0;N=int(R*D);rg=np.random.default_rng(6)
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

sec=[(0,12.5,73.42,2.4),(12.3,18.6,77.78,2.4),(18.4,26.2,69.3,2.38),(26,32.9,61.74,2.378),(32.6,38.8,65.41,2.4),(38.6,44.1,73.42,2.4),(52,57.7,58.27,2.378),(57.5,67.2,55,2.378),(67,70.7,51.91,2.378),(72.3,75,51.91,2.378)]
for a,b,f,q in sec:
    add(mu,strs(f,b-a),a,.30);add(mu,strs(f*1.5,b-a),a,.12,.3);add(mu,strs(f*q,b-a),a,.09,-.3)
P1=[293.66,349.23,440,415.3,349.23,440,554.37,440];P2=[233.08,277.18,349.23,329.63,277.18,349.23,466.16,349.23]
def ost(a,b,st,P,g=.16):
    i=0;t=a
    while t<b:
        add(mu,note(P[i%8]),t,g,.35*(-1)**i)
        if i%8==0:add(mu,note(P[0]/4,3.5),t,.28)
        t+=st;i+=1
ost(0,12,.56,P1);ost(12.5,20.5,.5,P1,.13);ost(20.9,26,.4,P1,.17);ost(28.6,32.3,.5,P2,.15);ost(32.8,35.7,.3,P1,.17);ost(36,43.6,.56,P1,.1);ost(52.1,57.4,.6,P2,.14);ost(58.4,67,.5,P2,.16)
# alivio: acordes maiores
for t0,ch in[(43.95,(174.61,220,261.63,349.23)),(45.3,(196,246.94,293.66,392)),(47.3,(174.61,220,261.63,349.23)),(50.6,(196,246.94,293.66,392)),(51.3,(220,277.18,329.63,440))]:
    for k,f in enumerate(ch):add(mu,note(f,2.4),t0+k*.07,.15)
def beat(t,g):add(mu,boom(48,.35),t,g);add(mu,boom(44,.35),t+.17,g*.7)
for a,b,st,g in[(16.1,26,1.0,.35),(28.6,32.4,.8,.45),(32.8,36,.6,.5),(57.6,67,.8,.5),(68.6,69.7,.55,.5)]:
    for t in np.arange(a,b,st):beat(t,g)
def rise(d):
    t=T(d);u=t/d;return (fl(nz(d),[500,5000],'band')*.5+np.sin(2*np.pi*np.cumsum(180*4**u)/R)*.35)*u**2.4
for t0,d,g in[(11.6,1.8,.2),(24.2,1.9,.25),(30.2,2.0,.42),(53.4,1.2,.28),(64.4,2.6,.3),(72.0,1.35,.5)]:add(mu,rise(d),t0,g)
for a,d in[(28.6,4.0),(57.6,9.5)]:add(mu,strs(587.3,d,9),a,.07,.3);add(mu,strs(622.25,d,11),a,.06,-.3)
def sting(t0,g=1):
    for f in(73.42,110,155.56,293.66,311.13,415.3):add(mu,note(f,3.2),t0,.24*g)
    add(fx,boom(38,2.0),t0,.8*g)
sting(17.45,.4);sting(32.2,.95);sting(35.85,.5);sting(57.62,.8);sting(73.38,1.15)
# efeitos
def toc(g,t):
    n=T(.16);x=fl(nz(.16),[120,900],'band')*np.exp(-n*42)*2.2+np.sin(2*np.pi*150*n)*np.exp(-n*38);add(fx,x,t,g)
def bip(t,g=.2):
    n=T(.3);x=(np.sin(2*np.pi*1046*n)+.35*np.sin(2*np.pi*2093*n))*adsr(len(n),.006,.12);add(fx,x,t,g)
def bips(a,b,p,g):
    for t in np.arange(a,b,p):bip(t,g)
bips(.05,2.0,.8,.17);bips(13.52,16.0,.8,.24);bips(20.86,22.2,.5,.22);bips(22.5,26,.8,.1);bips(54.63,57.5,.8,.26);bips(57.7,70.3,.8,.07)
def range_(t0,d,g):
    t=T(d);f=170+90*np.sin(np.pi*t/d)+25*np.sin(2*np.pi*3.1*t);x=((np.cumsum(f)/R)%1)*2-1;x=fl(x*(.5+.5*(np.sin(2*np.pi*31*t)>0)),[400,2600],'band');add(fx,x*adsr(len(t),.05,.1),t0,g)
range_(22.5,.9,.20);range_(23.6,.8,.2);range_(24.7,1.1,.24);range_(34.55,.5,.12)
def sw(t0,d,g,lo=800,hi=6000):add(fx,fl(nz(d),[lo,hi],'band')*np.sin(np.pi*T(d)/d)**2,t0,g)
sw(6.1,1.0,.12);sw(18.4,.3,.12);sw(36.5,.4,.14);sw(45.8,.4,.16);sw(46.2,.4,.2);sw(67.0,.8,.10)
# motor/estrada dentro do carro
def motor(a,b,g=.05):
    d=b-a;n=T(d);x=fl(nz(d),180)*1.6+.35*np.sin(2*np.pi*58*n)+.2*np.sin(2*np.pi*87*n);add(fx,x*adsr(len(n),.15,.15),a,g)
motor(0,32.8,.07);motor(47.2,74.7,.07)
# radio: musiquinha que sobe e corta
for i,t in enumerate(np.arange(26.15,27.35,.15)):
    n=T(.14);f=[392,523.25,659.25,523.25][i%4];x=fl(np.sign(np.sin(2*np.pi*f*n)),[500,3000],'band')*adsr(len(n),.005,.05);add(fx,x,t,.05+.13*(t-26.15))
add(fx,fl(nz(.16),[1500,8000],'band')*np.exp(-T(.16)*18),27.4,.4);toc(.6,27.4)
# mao no vidro, freada, porta, porta-malas
toc(.7,30.95);sw(30.9,.7,.10,2500,8000)
n=T(.7);add(fx,fl(np.sin(2*np.pi*np.cumsum(900-260*n)/R)+.6*nz(.7),[700,2200],'band')*adsr(len(n),.05,.3),32.8,.16)
for t in np.arange(33.75,34.4,.2):toc(.35,t)
toc(.8,34.5);toc(1.0,46.95);add(fx,boom(60,.5),46.95,.5)
# canto alegre
for i,f in enumerate((392,440,493.88,587.33,493.88)):add(fx,note(f,.7),50.9+i*.2,.12)
# clique do cinto
def clique(t,g):
    n=T(.05);x=fl(nz(.05),[1800,9000],'band')*np.exp(-n*110)*1.6+np.sin(2*np.pi*2600*n)*np.exp(-n*90);add(fx,x,t,g);add(fx,x,t+.055,g*1.2);toc(.7*g,t+.055)
sw(69.8,.45,.12,1500,7000);clique(70.27,1.0)
add(fx,boom(46,1.0),71.12,.5);add(fx,boom(34,1.2),74.65,.8)
# reverb
L=int(1.9*R);ir=np.stack([fl(rg.standard_normal(L),3500)*np.exp(-np.arange(L)/R*3.4)for _ in'ab'],1);ir/=np.sqrt((ir**2).sum(0))
for b,w in((mu,.45),(fx,.25)):
    wet=np.stack([fftconvolve(b[:,c],ir[:,c])[:N]for c in(0,1)],1);b+=wet*w
x=np.tanh((mu*.9+fx)*1.1);x[-int(.35*R):]*=np.linspace(1,0,int(.35*R))[:,None];x/=abs(x).max()/.85
w=wave.open('bed.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes())
