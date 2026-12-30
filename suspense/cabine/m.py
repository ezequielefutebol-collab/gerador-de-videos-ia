import numpy as np,wave
from scipy.signal import butter,sosfilt,fftconvolve
R=44100;D=68.5;N=int(R*D);rg=np.random.default_rng(31)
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

sec=[(0,7.4,58.27,2.4),(7.2,12.1,65.41,2.378),(12,17.8,61.74,2.4),(17.7,22.1,65.41,2.378),(22,27.1,55,2.378),(27,30.7,51.91,2.378),(30.6,35.1,61.74,2.4),(46,50.3,65.41,2.378),(50.2,54.1,58.27,2.378),(54,59,55,2.378),(58.9,63.2,51.91,2.378),(63.1,68.5,48.99,2.378)]
for a,b,f,q in sec:
    add(mu,strs(f,b-a),a,.30);add(mu,strs(f*1.5,b-a),a,.12,.3);add(mu,strs(f*q,b-a),a,.09,-.3)
P1=[261.63,311.13,392,369.99,311.13,392,493.88,392];P2=[220,261.63,329.63,311.13,261.63,329.63,440,329.63]
def ost(a,b,st,P,g=.16):
    i=0;t=a
    while t<b:
        add(mu,note(P[i%8]),t,g,.35*(-1)**i)
        if i%8==0:add(mu,note(P[0]/4,3.5),t,.28)
        t+=st;i+=1
ost(0,7.2,.5,P1);ost(7.4,12,.62,P2,.14);ost(12.1,17.6,.5,P1,.14);ost(20.4,24.3,.5,P1,.13);ost(24.4,28.6,.4,P2,.14);ost(29.6,32.5,.3,P1,.16);ost(46.2,50.1,.5,P1,.13);ost(52.7,56.8,.62,P2,.14);ost(57,62,.4,P1,.15)
for t0,ch in[(33.7,(174.61,220,261.63,349.23)),(35.1,(196,246.94,293.66,392)),(36.6,(174.61,220,261.63,349.23)),(38.2,(196,246.94,293.66,392)),(40.2,(220,261.63,329.63,440)),(41.7,(174.61,220,261.63,349.23)),(43.2,(196,246.94,293.66,392)),(44.7,(174.61,220,261.63,349.23))]:
    for k,f in enumerate(ch):add(mu,note(f,2.4),t0+k*.07,.15)
def beat(t,g):add(mu,boom(48,.35),t,g);add(mu,boom(44,.35),t+.17,g*.7)
for a,b,st,g in[(22,25,.9,.4),(25.4,28.8,.7,.45),(29.6,31.7,.5,.45),(50.2,54,.9,.4),(54.1,59,.8,.45),(59,63,.6,.5),(64.6,67.6,.45,.5)]:
    for t in np.arange(a,b,st):beat(t,g)
def rise(d):
    t=T(d);u=t/d;return (fl(nz(d),[500,5000],'band')*.5+np.sin(2*np.pi*np.cumsum(180*4**u)/R)*.35)*u**2.4
for t0,d,g in[(22.1,1.0,.22),(24.3,1.0,.28),(27.2,1.6,.4),(56.9,1.2,.25),(60.9,1.2,.35),(63.2,1.6,.35)]:add(mu,rise(d),t0,g)
for a,d in[(23.1,1.5),(25.3,4.2),(54,4.9),(59,9.4)]:add(mu,strs(587.3,d,9),a,.06,.3);add(mu,strs(622.25,d,11),a,.05,-.3)
def sting(t0,g=1):
    for f in(73.42,110,155.56,293.66,311.13,415.3):add(mu,note(f,3.2),t0,.24*g)
    add(fx,boom(38,2.0),t0,.8*g)
sting(23.12,.5);sting(25.36,.75);sting(28.75,1.0);sting(48.1,.4);sting(55.12,.5);sting(58.24,.4);sting(62.24,.8);sting(63.8,.6);sting(65.2,1.25)
# efeitos
def toc(g,t):
    n=T(.16);x=fl(nz(.16),[120,900],'band')*np.exp(-n*42)*2.2+np.sin(2*np.pi*150*n)*np.exp(-n*38);add(fx,x,t,g)
def sw(t0,d,g,lo=800,hi=6000):add(fx,fl(nz(d),[lo,hi],'band')*np.sin(np.pi*T(d)/d)**2,t0,g)
def click(t,g):
    n=T(.05);x=fl(nz(.05),[1800,9000],'band')*np.exp(-n*110)*1.6+np.sin(2*np.pi*2600*n)*np.exp(-n*90);add(fx,x,t,g);toc(.6*g,t)
# lampada zumbindo na rodoviaria
def zum(a,d,g):
    n=T(d);add(fx,fl(np.sign(np.sin(2*np.pi*120*n)),[200,1500],'band')*adsr(len(n),.05,.05),a,g)
zum(7.3,4.7,.03);zum(12.1,.85,.05)
for t in(13.0,13.35,13.8,14.2):zum(t,.14,.08);click(t,.2)
# flash
def flash(t,g=1):
    n=T(.7);add(fx,fl(nz(.12),[1500,9000],'band')*np.exp(-T(.12)*40)*1.8,t,.45*g);add(fx,np.sin(2*np.pi*np.cumsum(2500+2600*n/.7)/R)*np.exp(-n*5)*np.minimum(1,n/.05),t+.03,.045*g);add(fx,boom(70,.3),t,.4*g)
for t in(.25,.8,1.35):flash(t,.5)
for t in(17.62,17.97,18.32,18.67):flash(t,1)
def arrasta(a,d,g):add(fx,fl(nz(d),[700,5000],'band')*adsr(int(d*R),.08,.12)*(.6+.4*np.sin(2*np.pi*17*T(d))),a,g)
arrasta(4.05,.7,.14);arrasta(15.5,.65,.18)
click(6.64,.9)
for t in(7.4,7.9,8.4):click(t,.35)
for t in(9.32,9.7):add(fx,np.sin(2*np.pi*880*T(.12))*adsr(int(.12*R),.01,.05),t,.1)
sw(10.3,1.7,.07,200,1200)
toc(1.0,14.95)
# moeda
click(17.12,.8)
for i,t in enumerate((17.2,17.32,17.42)):add(fx,np.sin(2*np.pi*(3100+i*240)*T(.4))*np.exp(-T(.4)*12),t,.1)
# tira caindo
for t in np.arange(18.95,19.65,.09):toc(.25,t)
sw(19.6,.2,.16);toc(1.2,19.85)
for t in(22.0,24.36,27.04):sw(t,.35,.13)
# pulo e passos do guarda
sw(29.55,.35,.3);toc(1.4,29.98)
for t in(31.75,32.05,32.35):toc(.8,t)
for t in(36.7,36.95):toc(1.4,t);add(fx,boom(80,.25),t,.4)
sw(38.55,.45,.14);sw(41.35,.2,.14);toc(.9,41.5)
sw(43.0,.6,.13,1500,7000)
for t in(44.0,44.28,44.56,44.84):toc(.6,t)
# motor do onibus
def motor(a,b,g):
    n=T(b-a);x=(((41+1.2*np.sin(2*np.pi*.7*n)).cumsum()/R)%1)*2-1;add(fx,fl(x,260)*(.8+.2*np.sin(2*np.pi*9*n))*adsr(len(n),.4,.6),a,g)
motor(43.9,65.0,.13)
sw(50.3,.3,.1);sw(51.6,.8,.09,200,1500)
for t in(52.07,52.34):zum(t,.1,.09)
arrasta(52.8,.55,.1)
for t in(54.9,55.15,55.45):sw(t,.4,.12)
sw(57.1,1.2,.1);flash(58.98,.6);sw(62.0,.4,.16)
for t in(65.55,66.1):zum(t,.1,.12);click(t,.4)
add(fx,boom(34,1.2),68.0,.7)
# reverb
L=int(1.9*R);ir=np.stack([fl(rg.standard_normal(L),3500)*np.exp(-np.arange(L)/R*3.4)for _ in'ab'],1);ir/=np.sqrt((ir**2).sum(0))
for b,w in((mu,.45),(fx,.25)):
    wet=np.stack([fftconvolve(b[:,c],ir[:,c])[:N]for c in(0,1)],1);b+=wet*w
x=np.tanh((mu*.9+fx)*1.1);x[-int(.35*R):]*=np.linspace(1,0,int(.35*R))[:,None];x/=abs(x).max()/.85
w=wave.open('bed.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes())
