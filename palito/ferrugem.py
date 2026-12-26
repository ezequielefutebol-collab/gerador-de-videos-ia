"""FERRUGEM — sem voz. Cada desculpa é uma gota; o corpo trava aos poucos e destrava do mesmo jeito."""
from engine import *
DUR = 25.
HITS = [(2.9, 'SÓ HOJE'), (4.7, 'DEPOIS EU VEJO'), (6.5, 'SEGUNDA EU COMEÇO')]
LOCK, WAKE = 8.6, 12.4
RUBS = [13.0, 14.3, 15.6]
FREE = 17.0
SHAKES = [(q, 16) for q, _ in HITS] + [(LOCK, 34), (FREE, 24)]
FLASHES = [(q, .25) for q, _ in HITS] + [(LOCK, .8), (FREE, 1.)] + [(q+.5, .2) for q in RUBS]
G, RUST, STEEL = 1420, (.72, .27, .07), (.9, .93, 1)

def T(t0, t1, *rows, step=.1):
    k, out = 0, []
    for r in rows:
        row = []
        for w in r.split():
            row.append((w.strip('*+'), t0 + step*k, {'*': RED, '+': GOLD}.get(w[0], WHITE))); k += 1
        out.append(row)
    return [t0, t1, out]
BL = [T(-.3, 2.6, 'NINGUÉM *QUEBRA', 'DE UMA VEZ.', step=.06), T(2.9, 4.6, 'COMEÇA COM', 'UMA *GOTA.'), T(4.7, 6.4, 'DEPOIS', '*OUTRA.'), T(6.5, 8.45, 'E VOCÊ NEM', '*PERCEBE.'),
      T(8.6, 10.3, 'ATÉ O DIA QUE', '*TRAVA.'), T(10.5, 12.3, 'FERRUGEM', 'NÃO *AVISA.'), T(12.6, 14.9, 'MAS ELA SAI', 'DO MESMO JEITO:'), T(15.1, 19.6, '+UM +POUCO', '+POR +DIA.'),
      T(19.9, 99, 'O QUE TÁ TE', '*ENFERRUJANDO?')]

def level(t):
    r = sum(.31*ease(seg(t, q, q+.9)) for q, _ in HITS) + .07*ease(seg(t, LOCK-.4, LOCK))
    return max(0, r - sum(.3*ease(seg(t, q+.3, q+.9)) for q in RUBS) - .3*ease(seg(t, FREE-.15, FREE+.25)))
def speed(t):
    if t < LOCK: return 3.1 - sum(.88*ease(seg(t, q, q+.5)) for q, _ in HITS) - .46*ease(seg(t, LOCK-.5, LOCK))
    return 3.3*ease(seg(t, FREE, FREE+.6))
_v = np.cumsum([speed(i/200) for i in range(int(DUR*200)+2)]) / 200
def phase(t): return float(np.interp(t*200, np.arange(len(_v)), _v))

def spots(c, r, lv, h):
    """manchas de ferrugem ao longo do corpo, crescendo a partir das juntas"""
    segs = [('hip', 'sh'), ('hip', 'k1'), ('k1', 'f1'), ('sh', 'e1'), ('e1', 'h1'), ('head', 'head')]
    for i in range(64):
        a, b = segs[i % 6]; k = rnd(i, 1); q = cl(lv*1.5 - rnd(i, 2)*.55)
        if q <= 0: continue
        w = .1*h if a == 'head' else .042*h if a == 'hip' and b == 'sh' else .022*h
        x = lerp(r[a][0], r[b][0], k) + (rnd(i, 3)-.5)*2*w; y = lerp(r[a][1], r[b][1], k) + (rnd(i, 4)-.5)*2*w
        circle(c, x, y, h*(.008+.016*rnd(i, 5))*q, mix(RUST, BLACK, .15+.5*rnd(i, 6)), .9)

def draw(c, t):
    free = ease(seg(t, FREE, FREE+.5)); lv = level(t); ph = phase(t); dark = seg(t, 2.6, LOCK)*(1-free)
    bgfill(c, (.012, .012, .018), mix(mix((.05, .055, .075), (.075, .035, .02), dark), (.13, .085, .02), free))
    dx = ph*210
    for i in range(int(dx*.35/210)-3, int(dx*.35/210)+8):  # galpão ao fundo
        x = i*210 - dx*.35; line(c, [(x, 880), (x, G)], WHITE, 5, .05); line(c, [(x, 960), (x+210, 880), (x+210, 960)], WHITE, 4, .05)
    line(c, [(-200, 880), (W+200, 880)], WHITE, 5, .06)
    halo(c, W/2, G-300, 760, mix(RUST, GOLD, free), .1+.22*dark+.3*free); floor(c, G, grid=.0, rgb=mix(WHITE, GOLD, free))
    for i in range(int(dx/150)-6, int(dx/150)+8):
        x = i*150 - dx + W/2; line(c, [(x, G+36), (x+60, G+36)], WHITE, 4, .2); xx = (x-W/2)*1.8+W/2; line(c, [(xx, G+140), (xx+120, G+140)], WHITE, 5, .09)
    z = 1 + .16*ease(seg(t, LOCK-.2, LOCK+1.6))*(1-ease(seg(t, FREE-.2, FREE+.5))); c.save(); c.translate(W/2, G-120); c.scale(z, z); c.translate(-W/2, -G+120)
    p = run(ph/3.0) ; tired = 1 - speed(t)/3.1 if t < LOCK else 1-free
    p = blend(p, dict(p, lean=26, head=22, a1=p['a1']*.5, a2=p['a2']*.5), tired)
    frozen = dict(p)
    for q in RUBS:  # esfrega o braço e a perna; o resto continua travado
        k = ease(seg(t, q-.35, q))*(1-ease(seg(t, q+.75, q+1.0))); s = math.sin((t-q)*22)
        p = blend(p, dict(frozen, a1=36+12*s, e1=74+16*s, head=8), k)
    j = 2.5*math.sin(t*63)*seg(t, 11.6, 12.4)*(1-seg(t, 12.9, 13.1)) + 5*math.sin(t*70)*seg(t, FREE-.8, FREE)*(1-free)
    h = 520; colr = mix(STEEL, RUST, lv*.92)
    r = fig(c, W/2+j, G, h, p, colr, 1, 'closed' if LOCK < t < WAKE else 'sad' if t < FREE-1.4 and lv > .25 else 'mad' if WAKE <= t < FREE else 'ok', glow=.26*(1-lv)+.05)
    spots(c, r, lv, h)
    for q in RUBS:
        for i in range(26):  # lascas caindo
            k = (t-q-.1-rnd(i, 1)*.5)/.8
            if 0 < k < 1: circle(c, r['hip'][0]+(rnd(i, 2)-.5)*130+(rnd(i, 3)-.5)*160*k, lerp(r['sh'][1], G-90, rnd(i, 4))+330*k*k, 8*(1-k)+2, RUST, 1-k*.5)
    burst(c, W/2, G-280, seg(t, FREE, FREE+.9), RUST, 60, 620, 17); burst(c, W/2, G-280, seg(t, FREE+.05, FREE+1.1), GOLD, 40, 500, 11)
    for q, s in HITS:  # a gota com a desculpa
        k = seg(t, q-.62, q); hx, hy = r['head'][0], r['head'][1]-70
        if 0 < k < 1:
            y = lerp(-140, hy-60, k*k); c.new_path(); c.move_to(hx, y-150); c.curve_to(hx+34, y-70, hx+76, y-40, hx+76, y+10); c.curve_to(hx+76, y+96, hx-76, y+96, hx-76, y+10); c.curve_to(hx-76, y-40, hx-34, y-70, hx, y-150)
            col(c, (.5, .17, .04)); c.fill_preserve(); col(c, (1, .5, .2)); c.set_line_width(6); c.stroke(); circle(c, hx-32, y+8, 12, WHITE, .5)
        burst(c, hx, hy, seg(t, q, q+.6), (1, .45, .15), 24, 280, 12)
        a = seg(t, q, q+.12)*(1-seg(t, q+1.45, q+1.7))
        if a > 0: # etiqueta da desculpa ao lado
            font(c, 46); w = c.text_extents('“'+s+'”').x_advance+60; yy = 850-14*(t-q); rr(c, W/2-w/2, yy-54, w, 78, 20, (.09, .035, .015), (1, .45, .15), 5, a); text(c, '“'+s+'”', W/2, yy, 46, (1, .62, .35), a)
    c.restore(); dust(c, t, 40, mix((1, .5, .2), GOLD, free), .35, -26)
    draw_blocks(c, BL, t, 330, 100)
    if t > 21.4: text(c, 'CONTA NOS COMENTÁRIOS', W/2, 1590, 46, WHITE, seg(t, 21.4, 21.8), 'ExtraBold')

def audio(path):
    m = Mix(DUR)
    for t, d, ch, g in ((0, 9.4, (55, 82.4, 110), .2), (8.6, 8.8, (46.2, 69.3, 92.5), .24), (16.8, 8.2, (65.4, 130.8, 196, 261.6), .28)): m.pad(ch, t, d, g)
    last = 0
    for i in range(int(DUR*200)):  # passos: aceleram e travam junto com o corpo
        n = int(_v[i]);
        if n != last: m.kick(i/200, .42); m.tick(i/200+.02, .05); last = n
    for q, _ in HITS: m.whoosh(q, .6, .07); m.boom(q, .7); m.add(m.tone(311, .5, .12), q, .1)
    m.riser(LOCK, 1.6, .12); m.boom(LOCK, 1.)
    x = np.arange(int(1.1*SR))/SR; m.add(np.sin(2*np.pi*np.cumsum(620-240*x+30*np.sin(x*90))/SR)*np.exp(-x*3), LOCK-.25, .06)  # rangido
    for q in np.arange(9.3, 12.3, 1.0): m.kick(q, .3); m.kick(q+.22, .2)
    for i, q in enumerate(RUBS):
        for k in range(5): m.add(m.noise(.12, 3)*np.sin(np.pi*np.arange(int(.12*SR))/int(.12*SR)), q+k*.15, .05)
        m.bell(q+.55, (523, 587, 659)[i], .09); m.kick(q, .4)
    m.riser(FREE, 1.8, .16); m.boom(FREE, 1.); m.bell(FREE, 784, .16)
    for i, q in enumerate(np.arange(FREE+.5, 24, .5)): m.bell(q, (523.3, 659.3, 784, 659.3)[i % 4], .05)
    m.save(path)
