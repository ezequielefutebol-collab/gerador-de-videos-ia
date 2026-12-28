import numpy as np,wave
from scipy.signal import butter,sosfilt,fftconvolve
R=44100;D=66.0;N=int(R*D);rg=np.random.default_rng(6)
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

sec=[(0,9.4,73.42,2.4),(9.2,15.6,77.78,2.4),(15.4,24.7,69.3,2.38),(24.5,30.1,65.41,2.4),(29.9,42.5,58.27,2.378),(42.4,45.3,55,2.378),(47.8,57.4,61.74,2.378),(57.2,61.8,55,2.378),(61.6,66,73.42,2.4)]
for a,b,f,q in sec:
    add(mu,strs(f,b-a),a,.30);add(mu,strs(f*1.5,b-a),a,.12,.3);add(mu,strs(f*q,b-a),a,.09,-.3)
P1=[293.66,349.23,440,415.3,349.23,440,554.37,440];P2=[233.08,277.18,349.23,329.63,277.18,349.23,466.16,349.23]
def ost(a,b,st,P,g=.16):
    i=0;t=a
    while t<b:
        add(mu,note(P[i%8]),t,g,.35*(-1)**i)
        if i%8==0:add(mu,note(P[0]/4,3.5),t,.28)
        t+=st;i+=1
ost(0,9,.56,P1);ost(9.5,15,.56,P1,.12);ost(18.4,24,.36,P1,.17);ost(24.7,29.8,.56,P2,.13);ost(30.2,42,.6,P2);ost(48,57,.5,P2,.18);ost(57.3,61.4,.32,P1,.17)
# alivio: acordes maiores
for t0,ch in[(45.2,(174.61,220,261.63,349.23)),(46.4,(196,246.94,293.66,392))]:
    for k,f in enumerate(ch):add(mu,note(f,2.4),t0+k*.07,.16)
def beat(t,g):add(mu,boom(48,.35),t,g);add(mu,boom(44,.35),t+.17,g*.7)
for a,b,st,g in[(3.4,9.2,1.12,.35),(18.4,24.4,.72,.6),(30.2,42.2,1.0,.45),(48,57.2,.8,.5),(57.3,61.6,.6,.6),(63.3,65.7,.5,.7)]:
    for t in np.arange(a,b,st):beat(t,g)
def rise(d):
    t=T(d);u=t/d;return (fl(nz(d),[500,5000],'band')*.5+np.sin(2*np.pi*np.cumsum(180*4**u)/R)*.35)*u**2.4
for t0,d,g in[(16.0,1.2,.25),(40.1,2.3,.42),(50.6,1.3,.3),(60.1,1.6,.42),(63.6,1.9,.5)]:add(mu,rise(d),t0,g)
for a,d in[(34.0,8.3),(51.8,5.4),(59.5,2.2)]:add(mu,strs(587.3,d,9),a,.07,.3);add(mu,strs(622.25,d,11),a,.06,-.3)
def sting(t0,g=1):
    for f in(73.42,110,155.56,293.66,311.13,415.3):add(mu,note(f,3.2),t0,.24*g)
    add(fx,boom(38,2.0),t0,.8*g)
sting(8.02,.55);sting(17.18,.75);sting(42.42,1.0);sting(52.0,.6);sting(61.72,1.1)
# efeitos
def toc(g,t):
    n=T(.16);x=fl(nz(.16),[120,900],'band')*np.exp(-n*42)*2.2+np.sin(2*np.pi*150*n)*np.exp(-n*38);add(fx,x,t,g)
for t in(.05,.35,1.65,1.9,2.15):toc(.8,t)
for t in(14.15,14.4,14.65,14.9):toc(.9,t)
for t in(36.95,37.15,37.35):toc(.6,t)
def range_(t0,d,g):
    t=T(d);f=170+90*np.sin(np.pi*t/d)+25*np.sin(2*np.pi*3.1*t);x=((np.cumsum(f)/R)%1)*2-1;x=fl(x*(.5+.5*(np.sin(2*np.pi*31*t)>0)),[400,2600],'band');add(fx,x*adsr(len(t),.05,.1),t0,g)
range_(3.4,.8,.22);range_(31.05,.7,.16);range_(51.85,1.0,.30);range_(63.9,1.0,.30)
def sw(t0,d,g,lo=800,hi=6000):add(fx,fl(nz(d),[lo,hi],'band')*np.sin(np.pi*T(d)/d)**2,t0,g)
sw(5.6,.3,.16);sw(15.5,.3,.16);sw(21.75,.35,.3);sw(22.6,.3,.2);sw(38.9,.35,.14);sw(54.85,.4,.22);sw(59.4,.25,.18)
for a,b in[(7.95,8.95),(17.15,18.0),(55.8,57.1),(61.8,63.1)]:
    for t in np.arange(a,b,.11):sw(t,.09,.16,1800,7000)
for t in(12.2,12.7,13.2):add(fx,fl(nz(.03),[1500,6000],'band')*np.exp(-T(.03)*90),t,.5)
for f,t in((880,25.2),(1318.5,25.3)):add(fx,note(f,1.0),t,.16)
for t0 in(25.95,30.0,47.85):
    n=T(.12);add(fx,np.sin(2*np.pi*1400*n)*adsr(len(n),.005,.03),t0,.10)
for a,b in((30.0,45.1),(47.85,57.2)):add(fx,fl(nz(b-a),[900,5000],'band')*adsr(int((b-a)*R),.05,.05),a,.012)
for t in np.arange(19.8,21.1,.24):toc(.25,t)
for t in np.arange(58.0,59.3,.22):toc(.35,t)
for t in np.arange(31.5,32.7,.4):toc(.2,t)
toc(.6,57.95);add(fx,boom(34,1.2),65.5,.9)
# reverb
L=int(1.9*R);ir=np.stack([fl(rg.standard_normal(L),3500)*np.exp(-np.arange(L)/R*3.4)for _ in'ab'],1);ir/=np.sqrt((ir**2).sum(0))
for b,w in((mu,.45),(fx,.25)):
    wet=np.stack([fftconvolve(b[:,c],ir[:,c])[:N]for c in(0,1)],1);b+=wet*w
x=np.tanh((mu*.9+fx)*1.1);x[-int(.35*R):]*=np.linspace(1,0,int(.35*R))[:,None];x/=abs(x).max()/.85
w=wave.open('bed.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes())
