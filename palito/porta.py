"""A PORTA — narrado. Ele passou um ano empurrando uma porta de puxar. O fim volta ao começo (loop)."""
import json, os
from engine import *
D = os.path.dirname(os.path.abspath(__file__)); WORDS = json.load(open(D + '/audio/porta.json'))
DUR = 20.; G = 1500; PULL = 10.12; END = 16.32
SHAKES = [(.5, 8), (1.2, 8), (2.16, 24), (3.04, 34), (9.3, 12), (PULL+.12, 34), (17.36, 12)]
FLASHES = [(3.04, .25), (9.3, .25), (PULL+.12, 1.), (END, .25)]
BL = blocks([(None, 'Por que essa porta | *não *abre?'), (None, 'Ele empurrou.'), (None, '*Chutou.'), (None, 'Esperou alguém | abrir.'), (7.05, '*Um *ano | *inteiro.'),
    (None, 'Até que ele | parou.'), (None, 'Deu um passo | +pra +trás.'), (None, 'E +puxou.'), (12.5, '*Nunca esteve | trancada.'), (None, 'Às vezes não | falta *força.'),
    (None, 'Falta tentar de | +outro +jeito.'), (None, 'O que você | continua | *empurrando?')], WORDS)
BL[0][0] = -1.; BL[0][2] = [[(w, ts-2, q) for w, ts, q in r] for r in BL[0][2]]

def quad(c, p, fill, a=1., stroke=None, w=8):
    c.new_path(); [c.line_to(*q) for q in p]; c.close_path(); col(c, fill, a); c.fill()
    if stroke: line(c, p, stroke, w, close=True)

def door(c, th, sign, gold, jolt=0.):
    fr = [(600, G), (600, 930), (820, 970), (820, G-40)]
    if th > .02:
        halo(c, 710, 1220, 900, GOLD, .75*min(1, th)); quad(c, fr, (1, .86, .5))
        c.new_path(); [c.line_to(*q) for q in ((600, G), (820, G-40), (640, 1920), (-160, 1920))]; g = cairo.LinearGradient(0, G-40, 0, 1900); g.add_color_stop_rgba(0, *GOLD, .5*min(1, th)); g.add_color_stop_rgba(1, *GOLD, 0); c.set_source(g); c.fill()
    else: quad(c, fr, BLACK)
    line(c, [fr[0], fr[1], fr[2], fr[3]], mix(GREY, GOLD, gold), 20)
    s, k = math.sin(th), math.cos(th); fx = 820-220*k+80*s+jolt; b = G-40+40*k+110*s; tp = 970-40*k-90*s
    d = [(fx, b), (fx, tp), (820, 970), (820, G-40)]; quad(c, d, mix((.13, .13, .17), (.3, .2, .08), gold), 1, WHITE, 8)
    P = lambda u, v: (lerp(fx, 820, u), lerp(lerp(tp, 970, u), lerp(b, G-40, u), v))
    for v0, v1 in ((.08, .42), (.56, .92)): line(c, [P(.2, v0), P(.82, v0), P(.82, v1), P(.2, v1)], WHITE, 4, .3, close=True)
    hx, hy = P(.1, .5); circle(c, hx, hy, 17, GOLD)
    rr(c, 600, 822, 220, 78, 16, mix((.05, .05, .065), (.16, .1, .02), sign), mix((.2, .2, .24), GOLD, sign), 5); text(c, 'PUXE', 710, 880, 54, mix((.2, .2, .24), GOLD, sign), 1)
    if sign: halo(c, 710, 860, 260, GOLD, .4*sign)
    return hx, hy

PUSH = dict(STAND, lean=24, head=6, a1=72, e1=10, a2=64, e2=16, t1=24, k1=34, t2=-34, k2=8)
def pushing(c, t, rgb=WHITE):
    f = math.sin(t*9); j = 5*max(0, f); door(c, 0, 0, 0, j); floor(c, G); p = dict(PUSH, lean=24+3*f, k1=34+6*f); fig(c, 440+j, G, 500, p, rgb, eyes='mad')
    for i in range(5): k = (t*1.6+rnd(i)) % 1; circle(c, 500-90*k-rnd(i, 2)*40, 1090-60*k+140*k*k, 7*(1-k), BLUE, 1-k)

def draw(c, t):
    op = ease(seg(t, PULL, PULL+.42)); gold = op if t < END else 0; bgfill(c, mid=mix((.05, .052, .07), (.15, .095, .02), gold))
    z = 1+.06*ease(seg(t, 0, 1.6)) if t < 1.92 else 1+.07*ease(seg(t, 8.4, 9.6))*(1-op); c.save(); c.translate(620, 1200); c.scale(z, z); c.translate(-620, -1200)
    if t < 1.92 or t >= END: pushing(c, t)
    else:
        floor(c, G, rgb=mix(WHITE, GOLD, gold)); kick = max(0, 1-abs(t-3.04)/.16); hit = max(0, 1-abs(t-2.2)/.12); sign = ease(seg(t, 9.25, 9.4))
        door(c, op*1.62, sign, gold, 9*kick+7*hit); sit = ease(seg(t, 3.7, 4.1))*(1-ease(seg(t, 7.3, 7.8)))
        x = lerp(lerp(440, 300, ease(seg(t, 3.45, 3.95))), 470, ease(seg(t, 7.8, 8.4))) if t < 8.4 else lerp(470, 425, ease(seg(t, 8.6, 9.2)))
        x += 14*hit+85*ease(seg(t, 9.5, 9.95))*(1-op)-40*op*(1-seg(t, 12.6, 13)); go = ease(seg(t, 14.5, 16.1)); x = lerp(x, 690, go)
        p = blend(PUSH, STAND, seg(t, 2.6, 2.8)); p = blend(p, dict(STAND, lean=-20, t1=84, k1=4, t2=-8, a1=-30, a2=40), ease(max(0, 1-abs(t-3.04)/.24)))
        p = blend(p, SIT, sit); p = blend(p, dict(STAND, head=-14), seg(t, 9.1, 9.3)*(1-seg(t, 9.7, 9.9)))
        hold = dict(STAND, a1=62, e1=6, lean=-4); p = blend(p, hold, ease(seg(t, 9.6, 9.95))*(1-seg(t, 10.7, 11))); p = blend(p, dict(hold, lean=-26, t1=26, t2=-20), max(0, 1-abs(t-PULL-.25)/.4))
        p = blend(p, dict(STAND, a1=112, e1=62, a2=-112, e2=-62), seg(t, 12.7, 12.95)*(1-seg(t, 14.3, 14.5)))
        if 0 < go < 1: p = walk(t, 1.9)
        fig(c, x, lerp(G, G-20, go), lerp(500, 440, go), p, mix(WHITE, GOLD, gold*.35), eyes='sad' if 3.6 < t < 7.8 else 'mad' if t < 3.6 else 'ok')
        burst(c, 640, 1200, seg(t, PULL+.12, PULL+1), GOLD, 46, 520, 13)
        if 3.9 < t < 7.2:
            n = int(lerp(1, 365, ease(seg(t, 5.0, 6.6)))); a = seg(t, 4., 4.2)*(1-seg(t, 7., 7.2)); rr(c, 150, 1010, 280, 84, 22, (.05, .05, .07), RED if n > 300 else GREY, 4, a); text(c, f'DIA {n}', 290, 1068, 50, WHITE, a)
    c.restore(); dust(c, t, 36, mix(WHITE, GOLD, gold)); draw_blocks(c, BL, t, 320, 96)
    if t > 18: text(c, 'CONTA NOS COMENTÁRIOS', W/2, 1605, 46, WHITE, seg(t, 18, 18.3), 'ExtraBold')

def audio(path):
    m = Mix(DUR)
    for q in (.5, 1.2, 2.16, 17.36): m.kick(q, .5)
    m.boom(3.04, .8); m.add(m.noise(.2, 4)*np.exp(-np.arange(int(.2*SR))/SR*24), 3.04, .12)
    for q in np.arange(5., 6.7, .12): m.tick(q, .08)
    m.bell(9.3, 880, .1); m.boom(PULL+.12, .9); m.whoosh(PULL+.2, .5, .14); m.bell(PULL+.2, 784, .14); m.whoosh(END, .4, .1); m.save(path, D + '/audio/porta.mp3', 1.)
