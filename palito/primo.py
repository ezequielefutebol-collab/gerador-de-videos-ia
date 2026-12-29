"""O PRIMO RICO — narrado. Riqueza é a parte que ninguém vê. Tempos das cenas em segundos da narração original."""
from naos import *
from aumento import rich, HIM
import tempo
R = .96; DUR = 42.2; WORDS = tempo.palavras('primo', R); old, inv = tempo.mapa([(0, 0), (60, 60)], R)
B, C, E, F = 6.24, 13.2, 24.84, 33.26
SHAKES = [(4.1, 14), (16.5, 14), (18.2, 28), (23.1, 18), (26.48, 32), (33.4, 14)]; FLASHES = [(B, .2), (C, .3), (18.2, .4), (23.1, .4), (26.48, .6), (F, .5)]
SHAKES = [(inv(q), a) for q, a in SHAKES]; FLASHES = [(inv(q), a) for q, a in FLASHES]
BL = blocks([(None, x) for x in ('Na festa da família, | todo mundo falava | do +primo +rico.', 'Carro | +novo.', 'Relógio | +caro.', 'No canto, estava | o +outro +primo.', 'Roupa | simples.', 'Chegou | de ônibus.', 'Ninguém perguntou | *nada *pra *ele.', 'Só que ninguém via | *as *contas.', 'O primo rico tinha | +cem +mil em coisas.', 'E cento e vinte mil | em *dívidas.',
    'O outro não tinha | nada pra mostrar.', 'Mas tinha | +sessenta +mil | +guardados.', 'Aí, os dois | *perderam *o *emprego | no mesmo mês.', 'Um teve que vender | o carro *correndo.', 'O outro | +respirou.', 'E escolheu | +com +calma.', 'Riqueza é a parte | que +ninguém +vê.', 'Você prefere | *parecer *rico,', 'ou +dormir | +tranquilo?')], WORDS)
BL[0][0] = -1.; BL[0][2] = [[(w, ts - 3, q) for w, ts, q in r] for r in BL[0][2]]
P1, P2, P3 = (.55, .58, .66), (.45, .6, .8), (.6, .5, .66); HE = (.62, .86, 1)
def festa(c, t, dx=0):
    pts = [(x + dx, 700 + 60 * math.sin(math.pi * ((x + 200) % 500) / 500)) for x in range(-200, 1601, 50)]; line(c, pts, GREY, 4)
    for i, (x, y) in enumerate(pts[::2]): c.new_path(); c.move_to(x - 26, y); c.line_to(x + 26, y); c.line_to(x + 4 * math.sin(t * 3 + i), y + 58); c.close_path(); col(c, (RED, GOLD, BLUE, (.4, .85, .55))[i % 4], .85); c.fill()
def busao(c, x, t):
    c.save(); c.translate(x, G); rr(c, -330, -370, 660, 320, 34, (.1, .2, .34), WHITE, 7); [rr(c, -290 + i * 122, -325, 100, 110, 12, (.55, .75, .95), None, a=.75) for i in range(5)]; line(c, [(-330, -165), (330, -165)], GOLD, 12)
    for wx in (-200, 200): circle(c, wx, -45, 50, BLACK); circle(c, wx, -45, 46, WHITE, .9, 8); a = t * 7; line(c, [(wx, -45), (wx + 28 * math.cos(a), -45 + 28 * math.sin(a))], GREY, 7)
    c.restore()
def s1(c, t):
    floor(c, G); festa(c, t); halo(c, 640, 1250, 520, GOLD, .28); k = eout(seg(t, 3.75, 4.2))
    if t > 3.7: car(c, lerp(1500, 830, k), G + 12, .82, 1, t, RED, roll=-8 * k)
    pose = blend(dict(STAND, a1=48, e1=-96, a2=-48, e2=96, lean=-6, head=-6), dict(STAND, a1=70, e1=88, a2=-48, e2=96, lean=-6), ease(seg(t, 4.8, 5.1))); r = fig(c, 600, G, 520, pose, HIM); rich(c, r, 520, 1, 1)
    if t > 4.9: X, Y = r['h1']; halo(c, X, Y, 170, GOLD, .7); coin_k = max(.01, back(seg(t, 4.9, 5.15))); circle(c, X, Y, 34 * coin_k, GOLD); circle(c, X, Y, 24 * coin_k, BLACK); line(c, [(X, Y), (X, Y - 15)], GOLD, 5); line(c, [(X, Y), (X + 11, Y)], GOLD, 5)
    for i, (x, g) in enumerate(((90, P1), (215, P2), (340, P3))): j = abs(math.sin(t * 5 + i * 1.3)); fig(c, x, G, 380, blend(STAND, dict(STAND, a1=120, e1=20), .5 + .5 * math.sin(t * 5 + i)), g, lift=16 * j)
    balloon(c, 'UAU!', 200, 960, WHITE, seg(t, 1.5, 1.7), 58, 1)
def s2(c, t):
    floor(c, G); dx = -760 * ease(seg(t, 6.24, 6.9)); festa(c, t, dx); bus = seg(t, 9.6, 11.0)
    if 0 < bus < 1: busao(c, lerp(-420, 1500, bus), t)
    for i, (x, g) in enumerate(((90, P1), (215, P2), (340, P3))): fig(c, x, G, 380, STAND, g, -1)
    if dx > -700: rich(c, fig(c, 620 + dx, G, 520, dict(STAND, a1=48, e1=-96, a2=-48, e2=96, lean=-6), HIM), 520, 1, 1)
    sad = ease(seg(t, 11.2, 11.8)); halo(c, 800, 1300, 360, HE, .25); fig(c, 800, G, 480, blend(blend(STAND, dict(STAND, a1=118, e1=30, lean=-2), math.sin(math.pi * seg(t, 7.6, 8.5))), SAD, .6 * sad), HE, -1, 'ok' if sad < .5 else 'sad')
    for i in range(3): circle(c, 750 + i * 50, 940, 12, GREY, seg(t, 11.5 + i * .3, 11.7 + i * .3))
def barra(c, x, v, rgb, nome, k):
    h = 3.7 * v * max(0, back(k)); rr(c, x - 70, G - 444, 140, 444, 20, (.05, .05, .065), DIM, 3)
    if h > 6: halo(c, x, G - h, 190, rgb, .35); rr(c, x - 70, G - h, 140, h, min(20, h / 2), rgb); text(c, f'{int(v * cl(k))} MIL', x, G - h + 52, 36, BLACK)
    text(c, nome, x, G - 466, 28, rgb, 1, 'ExtraBold')
def s3(c, t):
    floor(c, G); line(c, [(540, 700), (540, G)], DIM, 6); d = lambda q: 1 - .6 * q; ri = seg(t, 20.2, 20.5)
    c.push_group(); r = fig(c, 95, G, 350, blend(dict(STAND, a1=48, e1=-96, a2=-48, e2=96), SAD, seg(t, 18.2, 18.6)), HIM, eyes='ok' if t < 18.2 else 'sad'); rich(c, r, 350, 1, 1); barra(c, 295, 100, GOLD, 'COISAS', seg(t, 16.4, 16.8)); barra(c, 455, 120, RED, 'DÍVIDAS', seg(t, 18.08, 18.6)); tag(c, 'FALTA: 20 MIL', 270, 1625, RED, seg(t, 19.44, 19.7), 50); c.pop_group_to_source(); c.paint_with_alpha(1 - .5 * ri * (1 - seg(t, 24.3, 24.6)))
    c.push_group(); fig(c, 640, G, 350, blend(STAND, dict(STAND, a1=48, e1=-96, a2=-48, e2=96, lean=-3), seg(t, 23.1, 23.5)), HE); barra(c, 830, 0, GREY, 'COISAS', 1); text(c, '0', 830, G - 24, 60, WHITE, ri); barra(c, 985, 60, GOLD, 'GUARDADO', seg(t, 23.04, 23.5)); tag(c, 'SOBRA: 60 MIL', 810, 1625, GOLD, seg(t, 24.0, 24.25), 50); burst(c, 980, G - 220, seg(t, 23.1, 23.8), GOLD, 30, 300, 10); c.pop_group_to_source(); c.paint_with_alpha(.4 + .6 * ri)
    text(c, 'PRIMO RICO', 270, 890, 54, HIM); text(c, 'OUTRO PRIMO', 810, 890, 54, HE, .4 + .6 * ri)
def s4(c, t):
    floor(c, G); line(c, [(540, 780), (540, G)], DIM, 6); go = seg(t, 29.3, 30.3); f = ease(seg(t, 26.4, 26.7)); halo(c, 810, 1300, 420, GOLD, .28 * seg(t, 30.9, 31.4)); c.save(); c.rectangle(-60, 0, 597, H); c.clip(); car(c, 330 - 900 * go * go, G + 10, .72, 1, t, RED, roll=-12 * go)
    if t > 28.7: x = 330 - 900 * go * go; c.save(); c.translate(x, 1262); c.rotate(-.06); z = back(seg(t, 28.72, 28.95)) + .01; c.scale(z, z); rr(c, -140, -48, 280, 92, 14, GOLD, WHITE, 6); text(c, 'VENDE-SE', 0, 17, 52, BLACK); c.restore()
    r = fig(c, 150 if t < 29.3 else 150 - 40 * go, G, 430, blend(blend(STAND, SAD, f), dict(STAND, a1=122, e1=34, a2=-122, e2=-34, lean=2, head=14), ease(seg(t, 28.3, 28.6))), HIM, eyes='ok' if f < .5 else 'sad'); rich(c, r, 430, 1, 0); c.restore()
    cm = ease(seg(t, 30.8, 31.3)); ch = ease(seg(t, 31.85, 32.2)); br = math.sin(t * 2.6) * 3 * cm; fig(c, 680, G, 430, blend(blend(STAND, SAD, f * (1 - cm)), dict(STAND, a1=66, e1=8), ch), HE, eyes='ok' if f < .5 or ch > .3 else 'closed' if cm > .4 else 'sad', lift=br)
    for i, x in enumerate((815, 970)): k = seg(t, 31.7 + i * .2, 31.95 + i * .2); a = i == 1 and t > 32.5; rr(c, x - 62, G - 330 * eout(k), 124, 330 * eout(k) + .1, 8, (.1, .105, .14) if not a else GOLD, GOLD if a else WHITE, 7, k) if k > .1 else 0; text(c, 'VAGA', x, G - 355, 38, GOLD if a else WHITE, k)
    tag(c, 'SEM EMPREGO', 270, 850, RED, seg(t, 26.48, 26.7), 50); tag(c, 'SEM EMPREGO', 810, 850, RED, seg(t, 26.56, 26.78) * (1 - seg(t, 30.7, 30.9)), 50); tag(c, 'TEM RESERVA', 810, 850, GOLD, seg(t, 30.9, 31.1), 50); tag(c, 'PRESSA', 270, 1625, RED, seg(t, 29.52, 29.75), 54); tag(c, 'CALMA', 810, 1625, GOLD, seg(t, 32.56, 32.8), 54)
def s5(c, t):  # iceberg
    y0 = 1010 + 5 * math.sin(t * 1.6); k = ease(seg(t, 33.9, 34.9)); halo(c, 540, 1330, 620, GOLD, .32 * k); g = cairo.LinearGradient(0, y0, 0, H); g.add_color_stop_rgba(0, .1, .3, .55, .5); g.add_color_stop_rgba(1, .02, .05, .1, .7); c.set_source(g); c.rectangle(-60, y0, W + 120, H); c.fill()
    top = [(400, y0), (440, y0 - 92), (520, y0 - 118), (600, y0 - 96), (680, y0)]; bot = [(300, y0), (780, y0), (900, y0 + 170), (820, y0 + 420), (600, y0 + 590), (380, y0 + 520), (200, y0 + 300), (210, y0 + 130)]
    for p, q, w in ((bot, mix((.12, .2, .32), mix(GOLD, BLACK, .45), k), mix(BLUE, GOLD, k)), (top, (.75, .85, .95), WHITE)): c.new_path(); [c.line_to(*z) for z in p]; c.close_path(); col(c, q, .95); c.fill_preserve(); col(c, w); c.set_line_width(7); c.set_line_join(1); c.stroke()
    line(c, [(x, y0 + 9 * math.sin(x * .02 + t * 2)) for x in range(-40, W + 60, 30)], BLUE, 7, .9); r = fig(c, 525, y0 - 112, 190, dict(STAND, a1=48, e1=-96, a2=-48, e2=96), HIM, glow=.1); hat(c, r, 190); text(c, 'O QUE MOSTRA', 850, y0 - 50, 42, WHITE, seg(t, 33.4, 33.7), 'ExtraBold')
    for i in range(4): stack(c, 390 + i * 100, y0 + 420, (3 + 2 * (i % 3) + 3) * k, 84)
    text(c, 'O QUE GUARDA', 540, y0 + 130, 66, WHITE, seg(t, 34.4, 34.7), edge=14); text(c, 'CONTA NOS COMENTÁRIOS', W/2, 1715, 46, WHITE, seg(t, 38.6, 38.9), 'ExtraBold')
def draw(c, T):
    t = old(T); bgfill(c, mid=mix((.05, .052, .068), (.1, .035, .045), seg(t, 26.4, 27) * (t < F))); (s1 if t < B else s2 if t < C else s3 if t < E else s4 if t < F else s5)(c, t); dust(c, T, 36); draw_blocks(c, BL, T, 280 if t < F else 300, 84)
def audio(path):
    m = tempo.M(DUR, inv); [m.bell(q, 880, .06) for q in (1.5, 2.2)]; m.whoosh(4.1, .5, .14); m.kick(4.1, .5); m.bell(5.0, 1318, .1); m.whoosh(6.6, .6, .12); m.whoosh(10.4, 1.1, .1); [m.tick(11.5 + .3 * i, .12) for i in range(3)]; m.boom(C, .5); m.bell(16.5, 988, .1); m.boom(18.2, .8); m.riser(23.04, .7, .1); m.bell(23.1, 784, .14); m.kick(23.1, .6)
    m.boom(26.48, .9); m.kick(28.8, .5); m.whoosh(29.9, .8, .15); m.bell(31.0, 659, .1); m.bell(32.5, 988, .08); m.boom(F, .7); m.bell(34.4, 784, .13); m.save(path, D + '/audio/primo.mp3', 1.)
