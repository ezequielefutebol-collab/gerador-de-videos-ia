"""O BALDE FURADO — narrado. Correr mais não enche; tampar um furo, sim."""
import json, os
from engine import *
D = os.path.dirname(os.path.abspath(__file__)); WORDS = json.load(open(D + '/audio/balde.json'))
DUR = 22.; G = 1500; WATER = (.25, .62, 1)
CUTS = [5.76]; POUR = [.55, 2.24, 3.2, 4.0]; HOLE = [8.48, 9.6, 11.2]; PLUG = 16.08
SHAKES = [(4.88, 18), (7.6, 34), (PLUG, 30)] + [(q, 14) for q in HOLE]
FLASHES = [(5.76, .22), (7.6, .8), (PLUG, .9)] + [(q, .22) for q in HOLE]
BL = blocks([(None, 'Esse balde | *nunca *enche.'), (None, 'Ele corre | mais rápido.'), (None, 'Traz mais água.'), (5.6, 'E *nada.'), (None, 'Aí ele olha | embaixo.'),
    (None, '*Três *furos.'), (None, 'Dormir | *tarde.'), (None, 'Dizer sim | *pra *tudo.'), (13.05, 'Se comparar com | *todo *mundo.'),
    (None, 'Você não precisa | de mais *esforço.'), (None, 'Precisa tampar | +um +furo.'), (None, '+Um +só. | Hoje.'), (None, 'Qual furo você | vai tampar | +primeiro?')], WORDS)
BL[0][0] = -1.; BL[0][2] = [[(w, ts-2, q) for w, ts, q in r] for r in BL[0][2]]

def bucket(c, x, y, w, h, lv, t, rgb=WHITE):
    b = .74; path = lambda: (c.new_path(), c.move_to(x-w/2, y-h), c.line_to(x-w/2*b, y), c.line_to(x+w/2*b, y), c.line_to(x+w/2, y-h), c.close_path())
    path(); col(c, (.05, .055, .075)); c.fill(); c.save(); path(); c.clip(); yy = y-h*lv
    c.new_path(); c.move_to(x-w, y+9)
    for i in range(41): q = i/40; c.line_to(x-w/2+w*q, yy+8*math.sin(q*9+t*7))
    c.line_to(x+w, y+9); c.close_path(); col(c, WATER, .85); c.fill(); c.restore()
    path(); c.set_line_join(1); c.set_line_width(12); col(c, rgb); c.stroke(); line(c, [(x-w/2-14, y-h), (x+w/2+14, y-h)], rgb, 20)
    c.new_path(); c.save(); c.translate(x, y-h); c.scale(1, .5); c.arc(0, 0, w/2, math.pi, 2*math.pi); c.restore(); col(c, rgb, .55); c.set_line_width(9); c.stroke()

def pail(c, x, y, s, full):
    c.save(); c.translate(x, y); c.scale(s, s); line(c, [(-26, 0), (-19, 46), (19, 46), (26, 0)], WHITE, 7, close=True)
    if full: c.new_path(); c.move_to(-23, 12); c.line_to(-18, 44); c.line_to(18, 44); c.line_to(23, 12); col(c, WATER); c.fill()
    c.restore()

def s1(c, t):
    floor(c, G); n = sum(t >= q for q in POUR); lv = .3 + .1*sum(math.exp(-(t-q)*2.2)*min(1, (t-q)*8) for q in POUR if t >= q)
    halo(c, 700, 1300, 560, WATER, .16); bucket(c, 700, G, 430, 420, lv, t)
    pts = [(-.5, 60)] + [p for q in POUR for p in ((q-.22, 380), (q+.28, 380), (q+.28+.33, 150))] + [(5.0, 330), (9, 330)]
    x = float(np.interp(t, [p[0] for p in pts], [p[1] for p in pts])); v = float(np.interp(t+.03, [p[0] for p in pts], [p[1] for p in pts]))-x
    pr = max([1-abs(t-q-.03)/.28 for q in POUR]+[0]); stop = t > 5
    p = blend(run(t, 3.4) if abs(v) > .5 else STAND, dict(STAND, a1=128, e1=4, lean=8), ease(pr*1.6)); p = blend(p, SAD, seg(t, 4.95, 5.3))
    r = fig(c, x, G, 480, p, dir=-1 if v < -.5 else 1, eyes='sad' if stop else 'ok'); hx, hy = r['h1']; pail(c, hx, hy, 1.25, v >= -.5 and not stop and pr < .5)
    if pr > .3:
        for i in range(16): k = (t*3+rnd(i)) % 1; circle(c, lerp(hx+30, 590, k)+rnd(i, 2)*30, lerp(hy+10, G-420*lv, k*k), 11*(1-k*.4), WATER, .9)
    rr(c, 560, 925, 280, 84, 22, (.05, .05, .07), WATER, 4); text(c, f'BALDE {int([12, 13, 48, 97, 180][n])}', 700, 983, 46, WHITE, 1)

HX = [(-120, 105), (10, 165), (128, 95)]
def s2(c, t):
    gold = ease(seg(t, PLUG, PLUG+.8)); z = lerp(1.0, 1.1, ease(seg(t, 6.4, 7.6)))*(1-.09*gold); c.save(); c.translate(W/2, 1250); c.scale(z, z); c.translate(-W/2, -1250)
    x, w, h = 680, 480, 470; lv = lerp(.32, .3, seg(t, 6, 16)) + .4*ease(seg(t, PLUG+.2, 20.6)); by = G-50
    floor(c, G, rgb=mix(WHITE, GOLD, gold)); halo(c, x, 1300, 640, mix(WATER, GOLD, gold), .16+.2*gold)
    rr(c, x-150, by+4, 300, 46, 8, (.1, .1, .13), GREY, 5); bucket(c, x, by, w, h, lv, t, mix(WHITE, GOLD, gold))
    for i, (dx, dy) in enumerate(HX):
        on = seg(t, 7.2+i*.12, 7.3+i*.12); off = seg(t, PLUG, PLUG+.15) if i == 0 else 0; hx, hy = x+dx, by-dy
        if on:
            hot = math.exp(-(t-HOLE[i])*1.6) if t >= HOLE[i] else 0
            if off < 1:
                line(c, [(hx+4*math.sin(t*20+i), hy+(G-hy)*q/8+6) for q in range(9)], WATER, 20*(1-off)+4*math.sin(t*31+i), .95)
                for k in range(8): q = (t*2+rnd(k, i)) % 1; circle(c, hx+(rnd(k, 3)-.5)*170*q, G-60*math.sin(q*3.14), 8*(1-q), WATER, .9)
            seen = t >= HOLE[i]; circle(c, hx, hy, 24, BLACK); circle(c, hx, hy, 26+10*hot, RED if not off else GOLD, 1, 8)
            if hot > .03: circle(c, hx, hy, 40+110*(1-hot), RED, hot, 7)
            if seen: text(c, str(i+1), hx, hy-48, 50, GOLD if off else RED, seg(t, HOLE[i], HOLE[i]+.15), edge=12)
        if off: circle(c, hx, hy, 27*back(off), GOLD); check(c, hx-1, hy, 13, seg(t, PLUG+.1, PLUG+.4), BLACK, 8)
    burst(c, x+HX[0][0], by-HX[0][1], seg(t, PLUG, PLUG+.8), GOLD, 40, 420, 12)
    kn = ease(seg(t, 6.1, 6.6)); up = ease(seg(t, 13.2, 13.6)); reach = ease(seg(t, 15.3, PLUG)); win = ease(seg(t, 17.5, 17.9))
    p = blend(blend(blend(STAND, KNEEL, kn), dict(STAND, head=14, a1=20), up), dict(KNEEL, a1=50, e1=6, head=6, lean=20), reach); p = blend(p, dict(STAND, a1=112, e1=62, a2=-112, e2=-62), win)
    j = abs(math.sin((t-17.9)*7))*36 if t > 17.9 else 0
    r = fig(c, lerp(270, 350, reach)-60*win, G, 470, p, mix(WHITE, GOLD, gold*.5), eyes='ok' if gold > .3 or t < 6.6 else 'mad' if t > 13.2 else 'sad', lift=j)
    if t < 14.6: k = seg(t, 13.9, 14.5); pail(c, 130-40*k, G-60, 1.25, False)
    c.restore()
    if t > 20.2: text(c, 'CONTA NOS COMENTÁRIOS', W/2, 1605, 46, WHITE, seg(t, 20.2, 20.5), 'ExtraBold')

def draw(c, t):
    g = seg(t, PLUG, PLUG+.8); bgfill(c, mid=mix((.045, .055, .08), (.13, .085, .02), g)); (s1 if t < 5.76 else s2)(c, t)
    dust(c, t, 36, mix(WHITE, GOLD, g)); draw_blocks(c, BL, t, 320, 96)

def audio(path):  # só efeitos + voz; a música entra em mixar.sh
    m = Mix(DUR)
    for q in POUR: m.whoosh(q+.1, .5, .12)
    for q in (4.88, 7.6): m.boom(q, .7)
    for q in HOLE: m.kick(q, .5); m.add(m.tone(170, .3, .1), q, .1)
    n = int(8.6*SR); m.add(m.noise(n/SR, 10)*np.minimum(1, np.arange(n)/SR*4), 7.2, .012)
    m.boom(PLUG, .8); m.bell(PLUG+.05, 784, .14); m.save(path, D + '/audio/balde.mp3', 1.)
