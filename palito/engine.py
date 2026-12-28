"""Motor de vídeos 9:16 com bonecos palito em neon (pycairo + OpenCV + ffmpeg).

Um vídeo é um módulo com: DUR (segundos), draw(c, t) -> None, SHAKES, FLASHES e audio(path).
Tudo é função do tempo, por isso os trechos são renderizados em paralelo.
"""
import math, os, subprocess, sys, tempfile, wave
from multiprocessing import Pool
import cairo, cv2, numpy as np

W, H, FPS = 1080, 1920, 30
WHITE, GREY, DIM = (.97, .97, 1), (.5, .52, .58), (.24, .25, .29)
RED, GOLD, BLUE = (1, .13, .27), (1, .64, .1), (.45, .7, 1)
BLACK = (.02, .02, .03)

# ---------- tempo ----------
def cl(x): return max(0., min(1., x))
def seg(t, a, b): return cl((t - a) / (b - a))
def ease(x): x = cl(x); return x * x * (3 - 2 * x)
def eout(x): return 1 - (1 - cl(x)) ** 3
def back(x): x = cl(x); return 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2
def lerp(a, b, k): return a + (b - a) * k
def mix(a, b, k): return tuple(lerp(p, q, cl(k)) for p, q in zip(a, b))
def rnd(i, s=0): return (math.sin(i * 127.1 + s * 311.7) * 43758.5453) % 1

# ---------- desenho ----------
def col(c, rgb, a=1.): c.set_source_rgba(*rgb, cl(a))

def line(c, pts, rgb, w, a=1., close=False):
    c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1); c.new_path()
    for p in pts: c.line_to(*p)
    if close: c.close_path()
    col(c, rgb, a); c.stroke()

def circle(c, x, y, r, rgb, a=1., w=0):
    if r <= 0: return
    c.new_path(); c.arc(x, y, r, 0, 7); col(c, rgb, a)
    if w: c.set_line_width(w); c.stroke()
    else: c.fill()

def rr(c, x, y, w, h, r, fill=None, stroke=None, lw=4, a=1.):
    c.new_path()
    for cx, cy, s in ((x+w-r, y+r, -90), (x+w-r, y+h-r, 0), (x+r, y+h-r, 90), (x+r, y+r, 180)):
        c.arc(cx, cy, r, math.radians(s), math.radians(s + 90))
    c.close_path()
    if fill: col(c, fill, a); c.fill_preserve() if stroke else c.fill()
    if stroke: col(c, stroke, a); c.set_line_width(lw); c.stroke()

def halo(c, x, y, r, rgb, a):
    if a <= 0 or r <= 0: return
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    for k in range(6):
        q = k / 5; g.add_color_stop_rgba(q, *rgb, a * (1 - q) ** 2)
    c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 7); c.fill()

def font(c, size, w='Black'): c.select_font_face('Inter ' + w, 0, 0); c.set_font_size(size)

def text(c, s, x, y, size, rgb=WHITE, a=1., w='Black', align=.5, maxw=None, edge=0):
    font(c, size, w); adv = c.text_extents(s).x_advance
    if maxw and adv > maxw: size *= maxw / adv; font(c, size, w); adv = maxw
    if edge: c.move_to(x - adv * align, y); c.text_path(s); c.set_line_width(edge); c.set_line_join(1); col(c, BLACK, a*.8); c.stroke()
    c.move_to(x - adv * align, y); col(c, rgb, a); c.show_text(s); c.new_path()
    return adv

def cross(c, x, y, s, k, rgb=RED, w=16):
    a, b = cl(k * 2), cl(k * 2 - 1)
    if a: line(c, [(x-s, y-s), (x-s+2*s*a, y-s+2*s*a)], rgb, w)
    if b: line(c, [(x+s, y-s), (x+s-2*s*b, y-s+2*s*b)], rgb, w)

def check(c, x, y, s, k, rgb=GOLD, w=14):
    a, b = cl(k * 3), cl((k - .33) * 1.5)
    if a: line(c, [(x-s, y), (x-s+.7*s*a, y+.7*s*a)], rgb, w)
    if b: line(c, [(x-.3*s, y+.7*s), (x-.3*s+1.4*s*b, y+.7*s-1.6*s*b)], rgb, w)

# ---------- boneco ----------
# ângulos em graus; 0 = para baixo, + = para a frente. 1 = membro da frente, 2 = de trás
STAND = dict(lean=0, head=0, a1=8, e1=8, a2=-8, e2=8, t1=5, k1=2, t2=-5, k2=2)
SAD = dict(STAND, lean=14, head=30, a1=10, e1=4, a2=4, e2=4, k1=8, t1=8)
SIT = dict(lean=16, head=24, a1=48, e1=30, a2=40, e2=34, t1=98, k1=78, t2=82, k2=64)
KNEEL = dict(lean=24, head=34, a1=22, e1=12, a2=10, e2=12, t1=20, k1=112, t2=70, k2=84)
CARRY = dict(lean=26, head=20, a1=158, e1=30, a2=170, e2=26, t1=40, k1=62, t2=-6, k2=40)
UP = dict(STAND, a1=160, e1=12, a2=188, e2=-12, lean=-4)
SHAKE = dict(STAND, a1=66, e1=16, lean=4)

def blend(p, q, k): return {n: lerp(p[n], q[n], cl(k)) for n in p}

def walk(t, f=1.7, amp=1.):
    p = t * f * math.pi; s, q = math.sin(p), math.cos(p)
    return dict(lean=5 * amp, head=2, a1=-26*s*amp, e1=16+8*s, a2=26*s*amp, e2=16-8*s,
                t1=27*s*amp, k1=6+34*max(0, q)*amp, t2=-27*s*amp, k2=6+34*max(0, -q)*amp)

def run(t, f=3.):
    p = t * f * math.pi; s, q = math.sin(p), math.cos(p)
    return dict(lean=17, head=-6, a1=-46*s, e1=78, a2=46*s, e2=78,
                t1=16+46*s, k1=26+62*max(0, q), t2=16-46*s, k2=26+62*max(0, -q))

def fig(c, x, ground, h, pose, rgb=WHITE, dir=1, eyes='ok', a=1., rot=0, glow=.22, lift=0):
    """Desenha o boneco com o pé mais baixo em `ground`. Devolve pontos úteis em coordenadas do mundo."""
    p = pose; v = lambda ang, l: (math.sin(math.radians(ang)) * l * h, math.cos(math.radians(ang)) * l * h)
    add = lambda o, d: (o[0] + d[0], o[1] + d[1])
    J = {}
    for n in '12':
        k = add((0, 0), v(p['t'+n], .235)); f = add(k, v(p['t'+n] - p['k'+n], .235))
        J['k'+n], J['f'+n] = k, f
        J['o'+n] = add(f, v(p['t'+n] - p['k'+n] + 82, .06))
    up = v(180 - p['lean'], .31); sh = (up[0], up[1])
    hd = add(sh, v(180 - p['lean'] - p['head'], .155))
    for n in '12':
        e = add(sh, v(p['a'+n], .165)); J['e'+n] = e; J['h'+n] = add(e, v(p['a'+n] + p['e'+n], .165))
    low = max(J['f1'][1], J['f2'][1], J['k1'][1], J['k2'][1], 0) + .03 * h
    c.save(); c.translate(x, ground - low - lift); c.rotate(math.radians(rot)); c.scale(dir, 1)
    if glow: halo(c, 0, -.1 * h, h * .75, rgb, glow * a)
    lw = .068 * h; shade = mix(rgb, BLACK, .38)
    edge = lambda pts, w: line(c, pts, BLACK, w + .02 * h, a)
    for pts, q in (([sh, J['e2'], J['h2']], .85), ([(0, 0), J['k2'], J['f2'], J['o2']], 1)):
        line(c, pts, shade, lw * q, a)
    leg = [(0, 0), J['k1'], J['f1'], J['o1']]
    edge(leg, lw); line(c, leg, rgb, lw, a)
    line(c, [(0, 0), sh], rgb, lw * 1.75, a)
    circle(c, *hd, .112 * h, rgb, a)
    if eyes:
        tilt = p['head'] + p['lean']
        c.save(); c.translate(*hd); c.rotate(math.radians(tilt * .6)); r = .112 * h
        for ex in (.22, .68):
            if eyes == 'closed': line(c, [(r*(ex-.14), r*.02), (r*(ex+.14), r*.02)], BLACK, r*.1, a)
            else:
                c.save(); c.translate(r*ex, -r*.02); c.scale(.7, 1.15); circle(c, 0, 0, r*.17, BLACK, a); c.restore()
        if eyes in ('mad', 'sad'):
            s = 1 if eyes == 'mad' else -1
            line(c, [(r*.06, -r*(.36+.1*s)), (r*.36, -r*(.36-.06*s))], BLACK, r*.1, a)
            line(c, [(r*.56, -r*(.36-.06*s)), (r*.86, -r*(.36+.1*s))], BLACK, r*.1, a)
        c.restore()
    arm = [sh, J['e1'], J['h1']]
    edge(arm, lw * .85); line(c, arm, rgb, lw * .85, a)
    m = c.get_matrix(); out = {n: m.transform_point(*q) for n, q in dict(J, head=hd, sh=sh, hip=(0, 0)).items()}
    c.restore()
    inv = c.get_matrix(); inv.invert()
    return {n: inv.transform_point(*q) for n, q in out.items()}

# ---------- letreiros ----------
def blocks(script, words):
    """script: [(fim|None, 'LINHA 1 | *DESTAQUE* linha')], casando palavra a palavra com a narração."""
    ws = [w for w in words if not w['text'].startswith('[')]; i = 0; out = []
    for end, txt in script:
        lines = []
        for ln in txt.split('|'):
            row = []
            for tok in ln.split():
                hot = tok[0] if tok[0] in '*+' else ''
                row.append((tok.strip('*+').upper(), ws[i]['start'], {'*': RED, '+': GOLD, '': WHITE}[hot])); i += 1
            lines.append(row)
        out.append([lines[0][0][1], end, lines])
    assert i == len(ws), (i, len(ws))
    for k, b in enumerate(out):
        nxt = out[k+1][0] if k + 1 < len(out) else 1e9
        b[1] = min(nxt, b[1] or 1e9)
    return out

def draw_blocks(c, bl, t, y=400, size=92, maxw=930):
    for t0, t1, lines in bl:
        if not t0 - .03 <= t < t1: continue
        out = 1 - seg(t, t1 - .1, t1) if t1 < 1e8 else 1; yy = y
        for row in lines:
            hot = any(w[2] != WHITE for w in row); sz = size * (1.22 if hot else 1)
            font(c, sz); sp = sz * .25
            adv = [c.text_extents(w[0]).x_advance for w in row]; tot = sum(adv) + sp * (len(row) - 1)
            f = min(1, maxw / tot); sz *= f; x = W/2 - tot * f / 2; yy += sz * .98
            for (s, ts, rgb), ad in zip(row, adv):
                k = seg(t, ts - .04, ts + .16)
                if k > 0:
                    c.save(); c.translate(x + ad*f/2, yy - sz*.35); z = lerp(1.45, 1, back(k)); c.scale(z, z)
                    text(c, s, 0, sz*.35, sz, rgb, eout(k) * out, edge=16); c.restore()
                x += (ad + sp) * f
            yy += sz * .1

# ---------- cenário ----------
def bgfill(c, top=(.012, .012, .018), mid=(.05, .052, .068)):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(.62, *mid); g.add_color_stop_rgb(1, *top)
    c.set_source(g); c.paint()

def floor(c, y, t=0, rgb=WHITE, a=.55, grid=.05):
    line(c, [(-600, y), (W+600, y)], rgb, 4, a)
    for i in range(-14, 15): line(c, [(W/2 + i*70, y), (W/2 + i*330, H+200)], rgb, 2, grid)
    for i in range(1, 7): yy = y + 14 * i ** 2; line(c, [(-600, yy), (W+600, yy)], rgb, 2, grid)

def dust(c, t, n=46, rgb=WHITE, a=.3, vy=-16):
    for i in range(n):
        x = (rnd(i, 1) * W + math.sin(t * .4 + i) * 30) % W; y = (rnd(i, 2) * H + vy * t * (.5 + rnd(i, 3))) % H
        circle(c, x, y, 1.2 + 2.2 * rnd(i, 4), rgb, a * (.3 + .7 * abs(math.sin(t + i * 2))))

def burst(c, x, y, k, rgb, n=26, r=300, s=9):
    if not 0 < k < 1: return
    for i in range(n):
        an = i / n * 6.283 + rnd(i) * .5; d = r * (.35 + .65 * rnd(i, 5)) * eout(k)
        circle(c, x + math.cos(an) * d, y + math.sin(an) * d + 160 * k * k, s * (1 - k), rgb)
    circle(c, x, y, r * .9 * eout(k), rgb, (1 - k) * .6, 5)

_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = (1 - .5 * np.clip((((_xx - W/2) / (W*.85)) ** 2 + ((_yy - H/2) / (H*.68)) ** 2), 0, 1))[..., None].repeat(3, 2).astype(np.float32)
GRAIN = np.random.default_rng(1).normal(0, .8, (H, W, 1)).repeat(3, 2).astype(np.float32)

def frame(mod, t):
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(sf)
    s = sum(a * math.exp(-(t - q) * 9) for q, a in mod.SHAKES if 0 <= t - q < .7)
    c.save(); c.translate(W/2 + s * math.sin(t*91), H/2 + s * math.cos(t*77)); z = 1.015 + s * .0011; c.scale(z, z); c.translate(-W/2, -H/2)
    mod.draw(c, t); c.restore(); sf.flush()
    im = np.ndarray((H, W, 4), np.uint8, sf.get_data())[..., :3].astype(np.float32)
    sm = cv2.resize(im, (W//6, H//6), interpolation=cv2.INTER_AREA)
    gl = cv2.GaussianBlur(sm, (0, 0), 3) * .34 + cv2.GaussianBlur(sm, (0, 0), 12) * .36
    cv2.add(im, cv2.resize(gl, (W, H), interpolation=cv2.INTER_LINEAR), dst=im); cv2.multiply(im, VIG, dst=im)
    fl = sum(a * math.exp(-(t - q) * 14) for q, a in mod.FLASHES if 0 <= t - q < .5)
    fade = min(1, (mod.DUR - t) / .5)
    cv2.add(im, GRAIN, dst=im) # grão fixo e leve: evita faixas no degradê sem pesar o arquivo
    return cv2.convertScaleAbs(np.maximum(im, 0, out=im), alpha=(1 + fl) * fade, beta=90 * fl * fade)

def _chunk(a):
    name, f0, f1, out = a; mod = __import__(name); cv2.setNumThreads(1)
    p = subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 '
                         f'-threads 1 -crf 19 -preset veryfast -pix_fmt yuv420p {out}'.split(), stdin=subprocess.PIPE)
    for f in range(f0, f1): p.stdin.write(frame(mod, f / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
    return out

def sheet(name, times, out, w=360):
    mod = __import__(name); cols = 5
    with Pool() as pool: ims = pool.starmap(_still, [(name, t, w) for t in times])
    while len(ims) % cols: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(out, np.vstack([np.hstack(ims[i:i+cols]) for i in range(0, len(ims), cols)]))

def _still(name, t, w): return cv2.resize(frame(__import__(name), t), (w, w * H // W), interpolation=cv2.INTER_AREA)

def render(name, out):
    mod = __import__(name); n = int(mod.DUR * FPS); step = 75
    with tempfile.TemporaryDirectory() as d:
        jobs = [(name, f, min(n, f + step), f'{d}/{f:06d}.mp4') for f in range(0, n, step)]
        with Pool() as pool: files = pool.map(_chunk, jobs, chunksize=1)
        open(f'{d}/l.txt', 'w').write(''.join(f"file '{f}'\n" for f in files))
        mod.audio(f'{d}/a.wav')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{d}/l.txt', '-i', f'{d}/a.wav',
                        '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-shortest',
                        '-movflags', '+faststart', out], check=True)

# ---------- som ----------
SR = 44100
class Mix:
    def __init__(s, dur): s.n = int(dur * SR); s.b = np.zeros(s.n + SR * 4); s.rng = np.random.default_rng(7)
    def add(s, x, t, g=1.):
        i = int(t * SR)
        if 0 <= i < s.n: x = x[:len(s.b) - i]; s.b[i:i+len(x)] += x * g
    def tone(s, f, d, dec=.3, att=.005):
        t = np.arange(int(d*SR)) / SR; return np.sin(2*np.pi*f*t) * np.minimum(1, t/att) * np.exp(-t/dec)
    def noise(s, d, sm=1):
        x = s.rng.standard_normal(int(d*SR)); return np.convolve(x, np.ones(sm)/sm**.5, 'same') if sm > 1 else x
    def pad(s, fs, t, d, g):
        q = np.arange(int(d*SR)) / SR; e = np.minimum(1, q/1.) * np.minimum(1, (d-q)/1.)
        s.add(sum(np.sin(2*np.pi*f*q) + .5*np.sin(2*np.pi*f*1.004*q) + .25*np.sin(4*np.pi*f*q) for f in fs) * e / len(fs), t, g)
    def boom(s, t, g=.8):
        q = np.arange(int(1.4*SR)) / SR
        s.add(np.sin(2*np.pi*np.cumsum(38 + 70*np.exp(-q*22))/SR) * np.exp(-q*3.4), t, g); s.add(s.noise(.25, 6)*np.exp(-np.arange(int(.25*SR))/SR*22), t, g*.16)
    def kick(s, t, g=.4):
        q = np.arange(int(.3*SR)) / SR; s.add(np.sin(2*np.pi*np.cumsum(46 + 80*np.exp(-q*34))/SR) * np.exp(-q*12), t, g)
    def tick(s, t, g=.06): s.add(s.tone(2300, .05, .009, .001), t, g)
    def whoosh(s, t, d=.4, g=.05): q = np.arange(int(d*SR)) / SR; s.add(s.noise(d, 24) * np.sin(np.pi*q/d)**2, t - d*.6, g)
    def riser(s, t, d, g=.12):
        q = np.arange(int(d*SR)) / SR; s.add((np.sin(2*np.pi*np.cumsum(110*2**(q/d*2))/SR) + s.noise(d, 8)*.4) * (q/d)**2.2, t - d, g)
    def bell(s, t, f=659, g=.12): [s.add(s.tone(f*m, 2.4, .7/m), t, g*a) for m, a in ((1, 1), (2, .4), (3.01, .2))]
    def save(s, path, voice=None, vg=1.):
        b = s.b[:s.n]; b = np.tanh(b * 1.1)
        if voice:
            raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', voice, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
            v = np.zeros(s.n); r = np.frombuffer(raw, np.float32)[:s.n]; v[:len(r)] = r; v /= abs(v).max()
            k = SR // 5; env = np.sqrt(np.convolve(v**2, np.ones(k)/k, 'same')); b = b * (1 - .55*np.clip(env*6, 0, 1)) + v * vg
        b *= .9 / abs(b).max(); b[-SR//2:] *= np.linspace(1, 0, SR//2)
        with wave.open(path, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((b*32767).astype(np.int16).tobytes())

if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    if sys.argv[1] == 'folha': sheet(sys.argv[2], [float(x) for x in sys.argv[4].split(',')], sys.argv[3])
    else: render(sys.argv[1], sys.argv[2])
