"""Som de MEDO em 6 camadas independentes, sincronizadas pelos contatos reais dos pés. uso: python3 som_medo.py <pasta_snd> <pasta_saida>"""
import sys, json, subprocess, wave, os, numpy as np
from scipy.signal import butter, sosfiltfilt, fftconvolve
D, O = sys.argv[1:3]; SR = 48000; DUR = 38.; N = int(DUR*SR); os.makedirs(O, exist_ok=True); rng = np.random.default_rng(3)
d = json.loads(subprocess.run(['/tmp/bl/bin/python', os.path.dirname(os.path.abspath(__file__))+'/medo.py', 'dados'], capture_output=True, text=True).stdout)
def load(n):
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{D}/{n}.mp3', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(float); return a
nz = lambda a: a/abs(a).max(); T = lambda s: np.arange(int(s*SR))/SR; st = lambda m: np.stack([m, m], 1)
def filt(a, f, k): return sosfiltfilt(butter(2, f, k, fs=SR, output='sos'), a, axis=0)
def env(pts): x = np.arange(N)/SR; return np.interp(x, [p[0] for p in pts], [10**(p[1]/20) if p[1] > -90 else 0 for p in pts])[:, None]
class L:
    def __init__(s): s.b = np.zeros((N+SR*8, 2))
    def add(s, a, t, db=0., pan=0., rate=1.):
        if rate != 1: x = np.arange(0, len(a)-1, rate); a = np.stack([np.interp(x, np.arange(len(a)), a[:, c]) for c in (0, 1)], 1)
        i = int(t*SR)
        if i < 0: a = a[-i:]; i = 0
        g = 10**(db/20); a = a[:len(s.b)-i]; s.b[i:i+len(a)] += a*g*np.array([min(1, 1-pan), min(1, 1+pan)])
q = T(2.8); ir = rng.standard_normal((len(q), 2))*np.exp(-q*2.4)[:, None]; ir = filt(ir, 3500, 'low'); ir /= np.sqrt((ir**2).sum(0))
rev = lambda a, w: a+w*fftconvolve(a, ir, axes=0)[:len(a)]
def boom(f=36, s=2.2, k=2.6): x = T(s); return st(nz(np.sin(2*np.pi*np.cumsum(f+60*np.exp(-x*20))/SR)*np.exp(-x*k)))
def whoosh(s, lo, hi):
    x = T(s); a = rng.standard_normal((len(x), 2)); return nz(filt(a, [lo, hi], 'band')*(np.sin(np.pi*x/s)**2)[:, None])
def bell(f): x = T(4); return st(nz(sum(np.sin(2*np.pi*f*m*x)*np.exp(-x*r)*g for m, r, g in ((1, 1.1, 1), (2, 2, .4), (3.01, 3.2, .18), (.5, .9, .4)))*np.minimum(1, x/.006)))
def heart(): x = T(.35); return st(nz(np.sin(2*np.pi*np.cumsum(42+26*np.exp(-x*30))/SR)*np.exp(-x*15)*np.minimum(1, x/.004)))
C, Y = d['contatos'], d['y']; TOUCH = 31.35
# 1 ambiência
am = L(); v = nz(load('vento')); f = int(2*SR); v = v[int(1.5*SR):int(20*SR)]; w = np.linspace(0, 1, f)[:, None]
for i in range(3): z = v.copy(); z[:f] *= w**.5; z[-f:] *= (1-w)**.5; am.add(z, -1+i*(len(v)-f)/SR)
am.b[:N] *= env([(0, -14), (9.2, -12), (9.6, -6), (17, -6), (19, -15), (26.9, -17), (30, -20), (38, -26)])
# 2 música: tensão -> vazio -> clímax aos 20 s (a faixa original vira aos 16 e aos 36 s)
mu = L(); m = nz(load('musica')); A = m[int(6.75*SR):int(23*SR)].copy(); A[:int(.04*SR)] *= np.linspace(0, 1, int(.04*SR))[:, None]; mu.add(A, 0)
Z = m[int(33.9*SR):].copy(); Z[:SR//2] *= np.linspace(0, 1, SR//2)[:, None]; mu.add(Z, 17.95-.05+.0); b = mu.b[:N]
lo = filt(b, 420, 'low'); x = np.arange(N)/SR; k = np.interp(x, [0, 26.6, 27.3, 31.2, 31.6, 38], [0, 0, .92, .92, 0, 0])[:, None]; mu.b[:N] = b*(1-k)+lo*k
mu.b[:N] *= env([(0, -2), (4, -1), (9.2, 0), (10.5, -8), (16, -9), (18, -7), (19.9, -3), (20., 0), (26.4, 0), (27.4, -4), (31.2, -4), (31.5, 0), (33.5, 3), (35.5, 10), (37, 10), (38, -60)])
# 3 foley: passos no contato exato, respiração, pedras, coração
fo = L(); p1, p2 = nz(load('passo1'))[int(.27*SR):], nz(load('passo2'))[int(.77*SR):]
for i, (t, y) in enumerate(zip(C, Y)):
    if t > DUR: continue
    db = -3 if t < 9 else -6 if t < 11 else (1 if i == 12 else 0 if i == 13 else -2 if t < 25 else -7)
    if t < 9 or t < 27 or t > 33: fo.add(rev(p1 if i % 2 else p2, .25 if t > 9 else .12), t-.012, db, (-.18, .18)[i % 2], .94+.12*rng.random())
    if t > 33: fo.add(p1, t+.05+.03*rng.random(), -19, .3, 1.35)   # passinhos do pequeno
fo.add(rev(nz(load('pedras')), .5), 10.0-.33, -5, .1)
r_ = nz(filt(load('respira'), 180, 'high')); fo.add(r_[:int(5.6*SR)], 11.1, -11); fo.add(r_[int(5.6*SR):int(8*SR)], 16.7-2.4+2.35, -16)
t = 9.7
while t < 17.4: g = -9+4*min(1, (t-9.7)/6); fo.add(heart(), t, g); fo.add(heart(), t+.2, g-4); t += .92 if t < 14 else .8
t = 27.2
while t < 31: fo.add(heart(), t, -14, .15, 1.35); fo.add(heart(), t+.16, -18, .15, 1.35); t += .72   # coração pequeno e rápido: o do medo
# 4 transições e o crescimento do gigante (grave desce conforme a altura)
tr = L(); g = nz(load('gigante')); prev = 1.8
for t, h in ((.95, 3.2), (1.95, 5), (2.85, 7), (3.65, 9), (5.1, 13), (7.9, 16), (8.7, 18), (10., 20)): tr.add(rev(g, .4), t-.12, -12+min(7, h*.4), 0, 1.5-h*.04); tr.add(boom(56-h, 1.6, 3.2), t+.05, -10+min(5, h*.25))
for t, h in ((18.03, 20), (19.4, 16), (20.25, 12), (20.9, 9)): tr.add(g[::-1]*.9, t-1.6 if t > 19 else t+.1, -15, 0, 1.2+(20-h)*.04)
for t, s, a, b_ in ((7.2, .5, 200, 1400), (9.25, .35, 300, 2400), (21.1, .5, 250, 2600), (24.3, .6, 250, 2200)): tr.add(whoosh(s, a, b_), t-s*.6, -19)
x = T(2.); tr.add(nz(filt(rng.standard_normal((len(x), 2)), [300, 5000], 'band')*((x/2)**3)[:, None]), 18., -15)
# 5 clímax
cx = L(); cx.add(rev(boom(34, 3, 1.7), .3), 18., -1); cx.add(bell(293.66), 18.02, -17); cx.add(rev(boom(38, 2.4, 2), .2), 19.72, -5); cx.add(boom(40, 2.4, 2), 20., -5)
for i, t in enumerate(C[14:22]): cx.add(bell([293.66, 349.23, 440, 523.25, 587.33, 698.46, 880, 1046.5][i]), t+.03, -25, (-.4, .4)[i % 2])  # lampadas acendendo
# 6 resolução
re = L()
for f_, dt, db in ((293.66, 0, -10), (369.99, .06, -14), (440, .12, -14), (587.33, .2, -15)): re.add(rev(bell(f_), .5), TOUCH+dt, db)
re.add(rev(boom(40, 2.4, 1.8), .3), TOUCH, -9); re.add(rev(bell(587.33), .6), 34.55, -17); re.add(rev(bell(880), .6), 34.75, -21)
x = T(DUR-TOUCH-.2); e = np.minimum(1, x/1.6)*np.minimum(1, (x[-1]-x)/1.2)
pad = np.stack([sum(g*np.sin(2*np.pi*f*(1+c*.0018)*x+f)*(1+.12*np.sin(x*1.3+f)) for f, g in ((73.42, .8), (146.83, 1), (220, .7), (293.66, .6), (369.99, .5), (587.33, .16))) for c in (-1, 1)], 1); re.add(rev(nz(pad*e[:, None]), .5), TOUCH+.1, -11)
mix = np.zeros((N, 2)); G = dict(ambiencia=-3, musica=-3, foley=-1, transicoes=-8, climax=-3, resolucao=-3)
def save(n, a):
    with wave.open(f'{O}/{n}.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a, -1, 1)*32767).astype('<i2').tobytes())
lay = dict(ambiencia=am, musica=mu, foley=fo, transicoes=tr, climax=cx, resolucao=re)
imp = np.ones(N)
for t in (18., 31.35): x = np.arange(N)/SR-t; imp *= 1-.45*np.where(x > 0, np.exp(-x*3), 0)     # a música abre espaço para o impacto
for n, l in lay.items():
    a = l.b[:N]*10**(G[n]/20)
    if n in ('musica', 'ambiencia'): a = a*imp[:, None]
    save(n, a*.7); mix += a
    print(n, [int(20*np.log10(np.sqrt((a[i*SR:(i+1)*SR]**2).mean())+1e-5)) for i in range(38)])
mix *= env([(0, -2), (9, -3), (16.8, -2), (17.25, -34), (17.975, -34), (17.985, 0), (38, 0)])   # silêncio antes do passo que muda tudo
fade = np.ones(N); fade[-SR//2:] = np.linspace(1, 0, SR//2); mix = np.tanh(mix*.85)/.85*fade[:, None]; save('mix_bruta', mix/abs(mix).max()*.9)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{O}/mix_bruta.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=14:linear=true,alimiter=limit=0.84:level=0', '-ar', '48000', f'{O}/mix.wav'], check=True)
