"""A MOEDA — narrado. O que um milionário faria começando do zero: levaram o dinheiro, não o que ele sabia."""
import json, os
from engine import *
D = os.path.dirname(os.path.abspath(__file__)); WORDS = json.load(open(D + '/audio/moeda.json'))
DUR = 24.; G = 1500; CLOTH = (.35, .72, 1); WIN = 18.0
C2, C3, C4, C5 = 3.95, 8.02, 12.58, 16.34
SHAKES = [(1.52, 30), (3.2, 12), (7.48, 16), (10.52, 14), (11.84, 22), (15.4, 14), (16.4, 26), (WIN, 34)]
FLASHES = [(1.52, .5), (C2, .2), (C3, .3), (10.52, .3), (11.84, .4), (C4, .2), (16.4, .3), (WIN, .9)]
BL = blocks([(None, 'Esse milionário | *perdeu *tudo.'), (3.9, 'Sobrou | +uma +moeda.'), (None, 'Outro cara tinha | a mesma moeda.'), (7.98, 'Gastou pra | *parecer *rico.'),
    (None, 'Ele?'), (None, 'Comprou | +um +pano.'), (None, 'Lavou | um carro.'), (12.54, 'Depois, | +dez.'), (None, 'Não gastou | +o +lucro.'), (16.3, 'Comprou mais panos | e +chamou +gente.'),
    (None, 'Levaram o | *dinheiro *dele.'), (None, 'Não levaram | o que ele +sabia.'), (None, 'E você? | Começaria | +por +onde?')], WORDS)
BL[0][0] = -1.; BL[0][2] = [[(w, ts - 2, q) for w, ts, q in r] for r in BL[0][2]]

def coin(c, x, y, r, spin=0., a=1., rgb=GOLD):
    k = max(.12, abs(math.cos(spin))); c.save(); c.translate(x, y); c.scale(k, 1)
    circle(c, 0, 0, r, rgb, a); circle(c, 0, 0, r * .74, mix(rgb, BLACK, .45), a, r * .11)
    if k > .5: text(c, '$', 0, r * .36, r * 1.0, mix(rgb, BLACK, .7), a)
    c.restore()

def stack(c, x, y, n, w=92):
    for i in range(int(n)): rr(c, x - w/2, y - 24 * (i + 1), w, 21, 9, GOLD, mix(GOLD, BLACK, .5), 3)

def cloth(c, x, y, s, t=0):
    c.save(); c.translate(x, y); c.scale(s, s); q = math.sin(t * 9) * 5
    c.new_path(); c.move_to(-34, -8); c.line_to(34, -8); c.line_to(30 + q, 52); c.line_to(10, 44 - q); c.line_to(-8, 54 + q); c.line_to(-32, 46); c.close_path()
    col(c, CLOTH); c.fill_preserve(); col(c, WHITE, .75); c.set_line_width(4); c.stroke(); c.restore()

def car(c, x, y, s, clean, t, rgb=(.93, .2, .3), roll=0.):
    body = mix((.3, .25, .2), rgb, clean); c.save(); c.translate(x, y); c.scale(s, s)
    halo(c, 0, -90, 330, rgb, .22 * clean)
    c.new_path(); c.move_to(-130, -128); c.curve_to(-95, -215, -75, -222, -10, -222); c.curve_to(60, -222, 80, -200, 125, -128); c.close_path()
    col(c, body); c.fill_preserve(); col(c, WHITE, .85); c.set_line_width(6); c.stroke()
    for pts in ([(-100, -132), (-68, -196), (-14, -198), (-14, -132)], [(6, -132), (6, -198), (56, -190), (92, -132)]):
        c.new_path(); [c.line_to(*p) for p in pts]; c.close_path(); col(c, mix((.16, .15, .14), (.55, .8, 1), clean * .8)); c.fill()
    rr(c, -230, -134, 460, 92, 38, body, WHITE, 6); circle(c, 208, -100, 13, mix(GREY, (1, .95, .6), clean))
    line(c, [(-10, -118), (-10, -58)], mix(body, BLACK, .4), 5); line(c, [(14, -100), (44, -100)], mix(body, BLACK, .4), 7)
    if clean < 1:
        for i in range(15): circle(c, -200 + 400 * rnd(i, 7), -122 + 66 * rnd(i, 8), 9 + 13 * rnd(i, 9), (.17, .12, .08), 1 - clean)
    for wx in (-135, 135):
        circle(c, wx, -40, 42, (.05, .05, .07)); circle(c, wx, -40, 40, WHITE, .9, 7)
        for j in range(3): an = roll + j * 2.094; line(c, [(wx, -40), (wx + 24*math.cos(an), -40 + 24*math.sin(an))], GREY, 7)
    if clean > .9:
        for i in range(4):
            k = (t * 1.3 + i * .25) % 1; r = 24 * math.sin(k * math.pi); sx, sy = -170 + 115 * i, -205 + 70 * (i % 2)
            line(c, [(sx - r, sy), (sx + r, sy)], WHITE, 5); line(c, [(sx, sy - r), (sx, sy + r)], WHITE, 5)
    c.restore()

def hat(c, r, h, rgb=GOLD, dy=0, rot=0):
    x, y = r['head']; s = h * .112; c.save(); c.translate(x, y - s * .72 - dy); c.rotate(rot)
    rr(c, -s * .72, -s * 1.35, s * 1.44, s * 1.4, 8, (.07, .07, .09), rgb, 6); rr(c, -s * .72, -s * .42, s * 1.44, s * .3, 3, rgb); line(c, [(-s * 1.25, 0), (s * 1.25, 0)], rgb, 13); c.restore()

def bubbles(c, x, y, t, a=1., n=14):
    for i in range(n):
        k = (t * 1.1 + rnd(i, 4)) % 1; circle(c, x + (rnd(i, 1) - .5) * 190 + 20 * math.sin(t * 3 + i), y - 95 * k, 7 + 13 * rnd(i, 2), WHITE, a * .75 * (1 - k), 4)

def tag(c, s, x, y, rgb, k=1., size=44):
    if k <= 0: return
    font(c, size); w = c.text_extents(s).x_advance + 56; c.save(); c.translate(x, y); z = max(.01, back(k)); c.scale(z, z)
    h = max(84, size * 1.5); rr(c, -w/2, -h/2 - 2, w, h, 22, (.05, .05, .07), rgb, 5); text(c, s, 0, size * .34, size, rgb); c.restore()

def s1(c, t):  # perde tudo; sobra uma moeda
    lost = ease(seg(t, 1.45, 1.75)); floor(c, G); halo(c, 540, 1250, 640, GOLD, .34 * (1 - lost))
    for i in range(7):  # pilhas sugadas para cima
        x = [150, 255, 760, 865, 970, 360, 690][i]; n = [9, 14, 15, 11, 7, 5, 6][i]; t0 = .12 + .16 * i
        for j in range(n):
            q = seg(t, t0 + (n - j) * .03, t0 + (n - j) * .03 + .6)
            if q < 1: k = q * q; coin_y = G - 24 * (j + 1) - k * 1700; rr(c, x - 46 + 160 * math.sin(i + j) * k, coin_y, 92, 21, 9, GOLD, mix(GOLD, BLACK, .5), 3, seg(coin_y, 700, 900))
    grab = blend(dict(STAND, a1=104, e1=22, a2=-104, e2=-22, lean=-6), SAD, ease(seg(t, 1.5, 2.0)))
    grab = blend(grab, dict(KNEEL, a1=46, e1=8, head=26), ease(seg(t, 3.0, 3.4)))
    r = fig(c, 500, G, 500, grab, mix(GOLD, WHITE, lost), eyes='sad' if t > .5 else 'ok')
    hk = seg(t, 1.2, 1.9)
    if hk < 1: c.push_group(); hat(c, r, 500, dy=hk * hk * 1100, rot=hk * 1.5); c.pop_group_to_source(); c.paint_with_alpha(1 - seg(hk, .3, .5))
    if t > 2.2:
        q = seg(t, 2.25, 3.2); y = lerp(700, G - 44, 1 - abs(math.cos(q * 4.71)) * (1 - q)) if q < 1 else G - 44
        halo(c, 690, y, 210, GOLD, .5); coin(c, 690, y, 44, t * 9 if q < 1 else 0)

def s2(c, t):  # o outro gasta para parecer rico
    floor(c, G, rgb=RED, a=.5); buy = seg(t, 6.24, 6.5); show = ease(seg(t, 6.9, 7.3)); halo(c, 540, 1250, 560, RED, .16)
    p = blend(dict(STAND, a1=112, e1=30, lean=-2), dict(STAND, a1=48, e1=-96, a2=-48, e2=96, lean=-8, head=-6), show)
    x = 540; r = fig(c, x, G, 540, p, mix(WHITE, RED, .75), eyes='ok')
    hx, hy = r['h1']
    if buy < 1: q = eout(buy); halo(c, hx + 24, hy - 50, 190, GOLD, .5 * (1 - q)); coin(c, hx + 24 + 420 * q, hy - 50 - 260 * q, 44, t * 4, 1 - q)
    if t > 6.75: hat(c, r, 540, dy=500 * (1 - eout(seg(t, 6.75, 7.0))))
    if t > 6.95:
        a = seg(t, 6.95, 7.1); X, Y = r['head']; Y -= 40 * (1 - a)
        for q in (2, 42): rr(c, X + q - 6, Y - 17, 36, 28, 9, BLACK, GOLD, 5, a)
        line(c, [(X - 50, Y - 8), (X - 4, Y - 8)], GOLD, 6, a)
    if t > 7.15:
        a = seg(t, 7.15, 7.3); X, Y = r['sh']; c.save(); c.translate(X, Y + 2); c.new_path(); c.arc(0, 0, 46, .15, 2.9); col(c, GOLD, a); c.set_line_width(12); c.stroke(); c.restore(); coin(c, X + 2, Y + 60, 24, 0, a)
    tag(c, 'SALDO: R$ 1' if t < 6.4 else 'SALDO: R$ 0', 540, 1605, GOLD if t < 6.4 else RED, seg(t, 4.1, 4.35))

def s3(c, t):  # pano, um carro, dez
    floor(c, G); halo(c, 640, 1300, 620, CLOTH, .13); swap = seg(t, 8.95, 9.35); many = t >= 11.04
    slide = eout(seg(t, 9.62, 10.0)); clean = ease(seg(t, 10.0, 10.55))
    if not many:
        if t > 9.6: car(c, lerp(1500, 740, slide), G, 1.15, clean, t, roll=-8 * slide)
    else:
        n = min(10, 1 + int((t - 11.04) / .8 * 9.99)); u = (t - 11.04) * 8.2
        for i in range(-1, 3):
            j = i + int(u); X = 740 + (i - (u % 1)) * -560
            if t > 11.84: X = [740, 1330, 150 - 700, 1900][i + 1]
            car(c, X, G, 1.15, 1 if X > 560 else .0, t, [RED, (.3, .6, 1), (.3, .85, .5), GOLD][j % 4] if t < 11.84 else GOLD, roll=u * 2 if t < 11.84 else 0)
    wipe = t > 9.95 and t < 12.0
    p = dict(STAND, a1=100, e1=20, lean=0)
    if t > 9.8: p = blend(p, dict(STAND, a1=60 + 20 * math.sin(t * 22) * wipe, e1=14, lean=14, t1=14, t2=-14), ease(seg(t, 9.8, 10.0)))
    if t > 11.9: p = blend(p, dict(STAND, a1=122, e1=14, a2=-122, e2=-14, lean=-4), ease(seg(t, 11.9, 12.1)))
    r = fig(c, 300, G, 500, p, eyes='ok' if not wipe else 'mad'); hx, hy = r['h1']
    if swap < 1:
        halo(c, hx + 20, hy - 46, 200, GOLD, .5 * (1 - swap)); coin(c, hx + 20 + 480 * eout(swap), hy - 46 - 60 * math.sin(swap * 3.14), 44, t * 5, 1 - swap)
    if t > 8.95: k = seg(t, 9.05, 9.35); cloth(c, hx + 6 + 480 * (1 - eout(k)), hy, 1.35 * max(.01, k), t); burst(c, hx, hy, seg(t, 9.32, 9.9), CLOTH, 20, 200, 8)
    if wipe: bubbles(c, hx + 60, hy + 20, t)
    if t > 10.5: tag(c, f'{1 if not many else n} CARRO{"S" if many and n > 1 else ""}', 740, 1090, GOLD, seg(t, 10.5, 10.7) if not many else 1, 52)
    burst(c, 740, 1330, seg(t, 11.84, 12.5), GOLD, 40, 430, 12)

TEAM = [(170, 330, WHITE), (450, 330, (.5, .78, 1)), (730, 330, (.55, .95, .65))]
def s4(c, t):  # lucro vira panos, panos viram equipe
    floor(c, G); turn = seg(t, 13.95, 14.7); g = ease(seg(t, 15.3, 15.9)); halo(c, 540, 1300, 640, mix(GOLD, CLOTH, turn), .2)
    if t < 15.25:
        no = math.sin(t * 16) * 14 * seg(t, 12.7, 12.8) * (1 - seg(t, 13.6, 13.8))
        p = blend(dict(STAND, a1=70, e1=-2, head=no), dict(STAND, a1=118, e1=6, lean=6), ease(seg(t, 13.85, 14.05)))
        fig(c, 270, G, 500, p); xs = [560, 700, 840]
        for i, x in enumerate(xs):
            k = seg(t, 14.0 + i * .24, 14.25 + i * .24); n = [8, 11, 7][i]
            if k < 1: c.save(); c.translate(x, G); c.scale(1, max(.01, 1 - k)); stack(c, x * 0, 0, n, 116); c.restore()
            if k > 0: y = G - 180 - 90 * math.sin(k * 3.14); halo(c, x, y, 150, CLOTH, .4 * k); cloth(c, x, y, 1.6 * back(k), t + i); burst(c, x, y, seg(t, 14.05 + i*.24, 14.6 + i*.24), GOLD, 14, 170, 8)
        if t < 13.95: tag(c, 'LUCRO', 700, 1135, GOLD, seg(t, 12.7, 12.9), 50)
        return
    car(c, 640, G - 6, 1.3, ease(seg(t, 15.5, 16.2)), t, GOLD)
    for i, (x, d, rgb) in enumerate([(120, 1, WHITE), (330, 1, (.5, .78, 1)), (985, -1, (.55, .95, .65))]):
        k = back(seg(t, 15.25 + i * .12, 15.5 + i * .12)); w = math.sin(t * 20 + i * 2)
        if k <= 0: continue
        r = fig(c, x, G, 430 * max(.02, k), dict(STAND, a1=78 + 22 * w, e1=12, lean=12, t1=14, t2=-14), rgb, d, 'ok'); cloth(c, *r['h1'], 1.1, t + i); bubbles(c, r['h1'][0] + 40 * d, r['h1'][1], t + i, 1, 8)

def bulb(c, x, y, s, k, t):
    halo(c, x, y, s * 4.6, GOLD, .75 * k); 
    for i in range(9):
        an = math.pi + i * math.pi / 8; r0, r1 = s * 1.45, s * (1.75 + .18 * math.sin(t * 6 + i)); line(c, [(x + r0*math.cos(an), y + r0*math.sin(an)), (x + r1*math.cos(an), y + r1*math.sin(an))], GOLD, 9, k)
    circle(c, x, y, s, mix(GOLD, WHITE, .25), k); rr(c, x - s*.42, y + s*.82, s*.84, s*.55, 8, GREY, None, a=k)
    line(c, [(x - s*.35, y - s*.05), (x - s*.12, y + s*.3), (x + s*.12, y - s*.05), (x + s*.35, y + s*.3)], BLACK, 8, k)

def s5(c, t):  # levaram o dinheiro, não o que ele sabia
    g = ease(seg(t, WIN, WIN + .5)); floor(c, G, rgb=mix(RED, GOLD, g)); halo(c, 540, 1200, 700, mix(RED, GOLD, g), .12 + .2 * g)
    ask = ease(seg(t, 19.9, 20.4))
    for i, x in enumerate((170, 290, 790, 910)):
        for j in range([8, 11, 12, 7][i]):
            q = seg(t, 16.4 + j * .03 + i * .1, 17.0 + j * .03 + i * .1); k = q * q
            if q < 1: rr(c, x - 46 + 200 * k * math.sin(i * 3 + j), G - 24 * (j + 1) - 1600 * k, 92, 21, 9, mix(GOLD, RED, q), mix(GOLD, BLACK, .5), 3, seg(G - 24 * j - 1600 * k, 700, 900))
    p = blend(SAD, dict(STAND, lean=-3, head=-4), ease(seg(t, WIN - .05, WIN + .3)))
    tap = dict(STAND, a1=112, e1=20, a2=-112, e2=-20, lean=-4); p = blend(p, tap, ease(seg(t, 18.6, 18.95))); p = blend(p, dict(STAND, a1=92, e1=10, lean=4), ask)
    r = fig(c, 540 - 110 * ask, G, 500, p, mix(WHITE, GOLD, g * .55), eyes='sad' if t < WIN else 'ok', glow=.22 + .25 * g); X, Y = r['head']
    if t > WIN: bulb(c, X, Y - 175, 62 * max(.01, back(seg(t, WIN, WIN + .35))), 1, t); burst(c, X, Y - 175, seg(t, WIN, WIN + .9), GOLD, 44, 460, 12)
    if t > 20.2:
        hx, hy = r['h1']; k = seg(t, 20.2, 20.5); y = hy - 74 + 10 * math.sin(t * 4); halo(c, hx + 24, y, 200, GOLD, .5 * k); coin(c, hx + 24, y, 50 * max(.01, back(k)), t * 2.4)
        text(c, 'CONTA NOS COMENTÁRIOS', W/2, 1605, 46, WHITE, seg(t, 21.6, 21.9), 'ExtraBold')

def draw(c, t):
    g = seg(t, WIN, WIN + .6); w = seg(t, 1.45, 1.8)
    m = mix((.12, .08, .025), (.045, .05, .07), w)
    if C2 <= t < C3: m = (.085, .03, .045)
    if t >= C5: m = mix((.085, .03, .045), (.13, .085, .02), g)
    bgfill(c, mid=m); (s1 if t < C2 else s2 if t < C3 else s3 if t < C4 else s4 if t < C5 else s5)(c, t)
    dust(c, t, 36, mix(WHITE, GOLD, g)); draw_blocks(c, BL, t, 320, 96)

def audio(path):  # efeitos + voz; a música entra em mixar.sh
    m = Mix(DUR)
    for i in range(7): m.whoosh(.5 + .16 * i, .4, .07)
    m.boom(1.52, .7); m.bell(3.2, 1318, .1); m.bell(2.75, 1318, .05)
    m.whoosh(6.4, .4, .1); [m.tick(q, .12) for q in (6.98, 7.08, 7.28)]; m.boom(7.48, .4)
    m.whoosh(9.2, .4, .1); m.whoosh(9.9, .5, .12)
    for q in np.arange(10.0, 11.9, .285): m.whoosh(q, .22, .06)
    m.bell(10.52, 988, .1); [m.bell(11.1 + i * .088, 780 + 70 * i, .05) for i in range(9)]; m.boom(11.84, .6)
    for i in range(3): m.bell(14.2 + i * .24, 880 + 120 * i, .07); m.kick(15.3 + i * .12, .4)
    for i in range(4): m.whoosh(16.75 + .1 * i, .45, .09)
    m.boom(16.4, .5); m.riser(WIN, .9, .12); m.boom(WIN, .85); m.bell(WIN + .03, 784, .14); m.bell(20.25, 1318, .07); m.save(path, D + '/audio/moeda.mp3', 1.)
