import numpy as np,wave
from scipy.signal import butter,sosfilt,fftconvolve
R=44100;D=70.0;N=int(R*D);rg=np.random.default_rng(29)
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

sec=[(0,6.3,65.41,2.4),(6.2,11.2,61.74,2.378),(11.1,16.4,69.3,2.4),(16.3,21,58.27,2.378),(20.9,28.2,55,2.378),(28.1,33.4,61.74,2.378),(33.3,35.0,65.41,2.4),(46.7,49.3,65.41,2.378),(49.2,54.1,69.3,2.4),(54,57.6,58.27,2.378),(57.5,60.8,55,2.378),(60.7,66.3,51.91,2.378),(66.2,70,48.99,2.378)]
for a,b,f,q in sec:
    add(mu,strs(f,b-a),a,.30);add(mu,strs(f*1.5,b-a),a,.12,.3);add(mu,strs(f*q,b-a),a,.09,-.3)
P1=[261.63,311.13,392,369.99,311.13,392,493.88,392];P2=[220,261.63,329.63,311.13,261.63,329.63,440,329.63]
def ost(a,b,st,P,g=.16):
    i=0;t=a
    while t<b:
        add(mu,note(P[i%8]),t,g,.35*(-1)**i)
        if i%8==0:add(mu,note(P[0]/4,3.5),t,.28)
        t+=st;i+=1
ost(0,6.1,.5,P1);ost(6.3,11,.62,P2,.14);ost(11.1,14.1,.5,P1,.13);ost(16.4,18.4,.5,P1,.12);ost(23.3,28,.62,P2,.13);ost(28.2,30.6,.4,P1,.15);ost(30.8,34.6,.3,P1,.17);ost(49.3,54,.5,P1,.13);ost(55.3,57.4,.62,P2,.13);ost(57.5,60.5,.4,P1,.15);ost(60.8,65,.7,P2,.14)
for t0,ch in[(35.0,(174.61,220,261.63,349.23)),(36.5,(196,246.94,293.66,392)),(38.0,(174.61,220,261.63,349.23)),(39.7,(196,246.94,293.66,392)),(41.2,(220,261.63,329.63,440)),(42.8,(174.61,220,261.63,349.23)),(44.4,(196,246.94,293.66,392)),(45.7,(174.61,220,261.63,349.23))]:
    for k,f in enumerate(ch):add(mu,note(f,2.4),t0+k*.07,.15)
def beat(t,g):add(mu,boom(48,.35),t,g);add(mu,boom(44,.35),t+.17,g*.7)
for a,b,st,g in[(18.5,20.8,.8,.45),(21.8,28,1.0,.4),(28.2,30.7,.7,.45),(30.9,34.6,.5,.45),(46.8,48.9,.9,.4),(57.5,60.6,.7,.45),(60.8,66,.6,.5)]:
    for t in np.arange(a,b,st):beat(t,g)
def rise(d):
    t=T(d);u=t/d;return (fl(nz(d),[500,5000],'band')*.5+np.sin(2*np.pi*np.cumsum(180*4**u)/R)*.35)*u**2.4
for t0,d,g in[(19.5,1.4,.3),(29,1.7,.25),(47.0,.95,.22),(56.4,1.1,.25),(64.0,2.2,.5)]:add(mu,rise(d),t0,g)
for a,d in[(18.4,2.5),(28.2,4.2),(58.6,7.4)]:add(mu,strs(587.3,d,9),a,.06,.3);add(mu,strs(622.25,d,11),a,.05,-.3)
def sting(t0,g=1):
    for f in(73.42,110,155.56,293.66,311.13,415.3):add(mu,note(f,3.2),t0,.24*g)
    add(fx,boom(38,2.0),t0,.8*g)
sting(20.96,.95);sting(30.75,.6);sting(48.52,.35);sting(53.0,.55);sting(58.68,.7);sting(66.26,1.25)
# efeitos
def toc(g,t):
    n=T(.16);x=fl(nz(.16),[120,900],'band')*np.exp(-n*42)*2.2+np.sin(2*np.pi*150*n)*np.exp(-n*38);add(fx,x,t,g)
def sw(t0,d,g,lo=800,hi=6000):add(fx,fl(nz(d),[lo,hi],'band')*np.sin(np.pi*T(d)/d)**2,t0,g)
def click(t,g):
    n=T(.05);x=fl(nz(.05),[1800,9000],'band')*np.exp(-n*110)*1.6+np.sin(2*np.pi*2600*n)*np.exp(-n*90);add(fx,x,t,g);toc(.6*g,t)
# grilos (noite no sitio)
def grilo(a,b,g):
    for t in np.arange(a,b,.85):
        for k in range(3):
            n=T(.06);add(fx,np.sin(2*np.pi*4300*n)*np.sin(np.pi*n/.06)**2,t+k*.09,g,.5*(-1)**int(t*2))
grilo(6.3,9.1,.05);grilo(11.2,14,.05);grilo(23.3,25,.035);grilo(43.7,45.2,.05);grilo(49.3,57.4,.045)
# eco: tres repeticoes cada vez mais fracas
def eco(t0,f,g):
    for i in range(4):
        n=T(.5);add(fx,np.sin(2*np.pi*f*n)*np.exp(-n*9)*np.minimum(1,n/.02),t0+i*.24,g*.55**i,.6*(-1)**i)
eco(.4,330,.12);eco(2.65,330,.14);eco(3.65,392,.14);eco(13.45,392,.12);eco(15.55,330,.16);eco(17.5,392,.10);eco(45.45,392,.10);eco(48.0,247,.12)
def goteira(t,g=.16):
    n=T(.14);add(fx,np.sin(2*np.pi*(900+1500*n/.14)*n)*np.exp(-n*30),t,g)
for t in(14.6,18.75,19.4,20.1,25.4,26.9,28.5,47.3):goteira(t)
# tampa: arrastar e bater
def arrasta(a,d,g):add(fx,fl(nz(d),[90,700],'band')*adsr(int(d*R),.1,.15)*(.7+.3*np.sin(2*np.pi*13*T(d))),a,g)
arrasta(11.8,1.0,.35);toc(1.0,12.75);arrasta(49.3,.42,.35);toc(1.3,49.75);add(fx,boom(60,.5),49.75,.5)
click(23.35,.7);sw(25.75,.3,.08);sw(26.75,.35,.08)
# corda e roldana
for t in np.arange(29.35,32.3,.16):toc(.28,t)
def range_(a,d,g):
    n=T(d);x=((np.cumsum(330+120*np.sin(2*np.pi*3.1*n))/R)%1)*2-1;add(fx,fl(x,[500,2600],'band')*adsr(len(n),.1,.15),a,g)
range_(30.85,1.4,.07)
# corrida, cozinha, vassoura
for t in np.arange(32.42,33.2,.15):toc(.7,t)
sw(35.95,.35,.14)
for t in np.arange(39.95,41.1,.39):sw(t,.3,.10,1500,7000)
for t in np.arange(43.75,45.2,.29):toc(.4,t)
for t in np.arange(50.0,51.9,.29):toc(.4,t)
toc(.9,54.1)
sw(57.55,.45,.16);sw(58.7,.7,.12,300,2500)
# batidas na porta
for t in(62.44,62.74,63.12,63.42,63.9,64.2,64.5,65.5,65.75):toc(1.5,t);add(fx,boom(70,.3),t,.35)
sw(66.95,1.4,.14,300,2500);add(fx,boom(34,1.2),69.7,.7)
# reverb
L=int(1.9*R);ir=np.stack([fl(rg.standard_normal(L),3500)*np.exp(-np.arange(L)/R*3.4)for _ in'ab'],1);ir/=np.sqrt((ir**2).sum(0))
for b,w in((mu,.45),(fx,.25)):
    wet=np.stack([fftconvolve(b[:,c],ir[:,c])[:N]for c in(0,1)],1);b+=wet*w
x=np.tanh((mu*.9+fx)*1.1);x[-int(.35*R):]*=np.linspace(1,0,int(.35*R))[:,None];x/=abs(x).max()/.85
w=wave.open('bed.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes())
