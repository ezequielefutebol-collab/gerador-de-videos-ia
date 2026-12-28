"""O AUMENTO — narrado. Ganha mais, gasta mais: não ficou rico, só ficou caro."""
import moeda
from moeda import *
import tempo
R = 0.92; DUR = 41.2; WORDS = tempo.palavras('aumento', R)
MAP = [(0, 0), (3.2, 1.76), (5.6, 2.55), (6.4, 2.9), (7.68, 3.36), (8.6, 4), (9.5, 4.4), (10.3, 5.1), (11.36, 5.7), (12.24, 6.5), (13.3, 7), (14.1, 7.6), (14.6, 8), (15.9, 8.95), (16, 9.12), (17.2, 9.8), (18.1, 10.4), (18.9, 11), (19.9, 11.66), (20.5, 12.2), (24.4, 12.33), (24.48, 12.36), (25.1, 13.1), (25.8, 13.84), (26.48, 14.4), (27.05, 15.1), (27.12, 15.16), (28.4, 16.4), (28.7, 16.61), (29.3, 17.2), (31.2, 17.6), (33.2, 18.84), (33.28, 18.9), (35, 20.5), (37, 22.7), (39, 24.4)]
old, inv = tempo.mapa(MAP, R)
B, C, E = 12.34, 15.14, 18.88
HIM = mix(WHITE, RED, .7)
SHAKES = [(4.4, 14), (7.12, 16), (9.12, 18), (11.68, 24), (14.4, 32), (16.61, 16)]; FLASHES = [(4.4, .2), (9.12, .3), (B, .2), (14.4, .6), (C, .5), (E, .2)]
BL = blocks([
    (None, 'Esse cara ganhava | +dois +mil reais por mês.'),
    (None, 'E gastava | *os *dois *mil.'),
    (None, 'No fim do mês, | não sobrava *nada.'),
    (None, 'Aí ele foi | promovido.'),
    (None, 'Passou a ganhar | +cinco +mil.'),
    (None, 'O que ele fez?'),
    (None, 'Trocou | de carro.'),
    (None, 'E passou a gastar | *cinco *mil.'),
    (None, 'Foi promovido | de novo.'),
    (None, '+Dez +mil | por mês!'),
    (None, 'Comprou uma | casa maior.'),
    (None, 'E gastou | *os *dez.'),
    (None, 'Ele ganha | +cinco +vezes +mais,'),
    (None, 'mas continua | sobrando *zero.'),
    (None, 'Ele não | ficou +rico.'),
    (None, 'Só ficou | *caro.'),
    (None, 'O colega dele teve | o +mesmo +aumento,'),
    (None, 'mas continuou vivendo | com +dois +mil.'),
    (None, 'Todo mês, | +sobram +oito.'),
    (None, 'Se o seu salário | +dobrasse hoje,'),
    (None, 'o que você faria | +primeiro?')], WORDS)
BL[0][0] = -1.; BL[0][2] = [[(w, ts - 3, q) for w, ts, q in r] for r in BL[0][2]]
SHAKES = [(inv(q), a) for q, a in SHAKES]; FLASHES = [(inv(q), a) for q, a in FLASHES]
def lvl(t, ks): v = ks[0][1]; return ks[0][1] + sum((b[1] - a[1]) * back(seg(t, b[0], b[0] + .35)) for a, b in zip(ks, ks[1:]))
def bar(c, x, v, rgb, name, val):
    h = 56 * v; rr(c, x - 70, G - 570, 140, 570, 22, (.05, .05, .065), DIM, 3); halo(c, x, G - h, 190, rgb, .3)
    if h > 8: rr(c, x - 70, G - h, 140, h, min(22, h / 2), rgb)
    text(c, name, x, G - 594, 38, rgb, 1, 'ExtraBold'); text(c, val, x, G - h + 58 if h > 200 else G - h - 20, 40, BLACK if h > 200 else WHITE)
def house(c, x, y, s, k):
    if k <= 0: return
    c.save(); c.translate(x, y); z = s * max(.01, back(k)); c.scale(z, z); rr(c, -190, -300, 380, 300, 8, (.07, .07, .1), WHITE, 7)
    c.new_path(); c.move_to(-235, -295); c.line_to(0, -455); c.line_to(235, -295); c.close_path(); col(c, mix(RED, BLACK, .35)); c.fill_preserve(); col(c, WHITE); c.set_line_width(7); c.stroke()
    for i in (-125, 55): rr(c, i, -245, 72, 72, 6, GOLD, WHITE, 5)
    c.restore()
def rich(c, r, h, k1, k2):
    if k1 > 0: hat(c, r, h, dy=420 * (1 - eout(k1)))
    if k2 > 0:
        X, Y = r['head']; s = h / 540
        for q in (2, 42): rr(c, X + (q - 6) * s, Y - 17 * s, 36 * s, 28 * s, 9 * s, BLACK, GOLD, 5, k2)
        line(c, [(X - 50 * s, Y - 8 * s), (X - 4 * s, Y - 8 * s)], GOLD, 6, k2)
def fmt(v): return f'{int(round(v)):d} MIL'
def s1(c, t):
    floor(c, G); g = lvl(t, [(0, 2), (4.4, 5), (9.12, 10)]); r_ = lvl(t, [(0, 2), (7.12, 5), (11.68, 10)])
    house(c, 270, G, .95, seg(t, 10.4, 10.7)); bar(c, 690, g, GOLD, 'GANHA', fmt(g)); bar(c, 890, r_, RED, 'GASTA', fmt(r_))
    k = eout(seg(t, 5.85, 6.35)); 
    joy = max(math.sin(math.pi * seg(t, a, a + .55)) for a in (3.4, 4.4, 8.0, 9.12)); p = blend(STAND, dict(STAND, a1=128, e1=14, a2=-128, e2=-14, lean=-4), joy * 1.5)
    p = blend(p, dict(STAND, a1=78, e1=6), seg(t, 1.76, 2.1) * (1 - seg(t, 3.0, 3.3)))
    r = fig(c, 280, G, 440, p, mix(WHITE, HIM, seg(t, 5.5, 7.2)), lift=80 * joy); rich(c, r, 440, seg(t, 7.2, 7.5), seg(t, 11.3, 11.5))
    if t > 5.8: car(c, lerp(-400, 215, k), G + 14, .72, 1, t, RED, roll=9 * k)
    tag(c, 'SOBRA: R$ 0', 540, 1625, RED, seg(t, 2.6, 2.85), 50)
def s2(c, t):
    floor(c, G, rgb=RED); halo(c, 540, 1230, 620, RED, .2); house(c, 860, G, .85, 1); car(c, 235, G + 6, .85, 1, t, RED); k = seg(t, 14.4, 14.65)
    p = blend(dict(STAND, a1=48, e1=-96, a2=-48, e2=96, lean=-8, head=-6), SAD, ease(seg(t, 14.3, 14.6))); r = fig(c, 530, G, 560, p, HIM, eyes='ok' if t < 14.3 else 'sad'); rich(c, r, 560, 1, 1)
    if k > 0:
        X, Y = r['sh']; sw = math.exp(-(t - 14.4) * 2.5) * math.sin((t - 14.4) * 12) * .35; c.save(); c.translate(X + 12, Y + 10); c.rotate(sw); line(c, [(0, 0), (40, 90)], WHITE, 6, k)
        c.translate(60, 90); z = max(.01, back(k)); c.scale(z, z); rr(c, -120, 0, 350, 150, 20, GOLD, WHITE, 6); circle(c, -92, 28, 11, BLACK); text(c, 'R$ 10 MIL', 58, 72, 58, BLACK); text(c, 'POR MÊS', 58, 122, 40, BLACK); c.restore()
def s3(c, t):
    floor(c, G, rgb=GOLD); halo(c, 640, 1200, 680, GOLD, .22); g = lvl(t, [(0, 5), (16.55, 10)]); bar(c, 690, g, GOLD, 'GANHA', fmt(g)); bar(c, 890, 2, RED, 'GASTA', '2 MIL')
    r = fig(c, 270, G, 470, blend(STAND, dict(STAND, a1=60, e1=70, a2=-10, lean=-2), ease(seg(t, 17.2, 17.6))), eyes='ok' if t < 17.9 else 'closed')
    if t > 17.2: hx, hy = r['h1']; coin(c, hx + 10, hy - 46, 42 * back(seg(t, 17.2, 17.5)), t * 2.4)
    tag(c, f'SOBRA: R$ {int(round(g - 2))} MIL', 540, 1625, GOLD, seg(t, 15.3, 15.5), 50); burst(c, 690, G - 560, seg(t, 16.6, 17.3), GOLD, 34, 330, 10)
def s4(c, t):
    floor(c, G); halo(c, 280, 1300, 420, RED, .16); halo(c, 800, 1300, 480, GOLD, .26); n = 3 + 12 * ease(seg(t, 19, 22.4))
    r = fig(c, 280, G, 470, SAD, HIM, eyes='sad'); rich(c, r, 470, 1, 0); stack(c, 905, G, n, 104); fig(c, 720, G, 470, dict(STAND, a1=74, e1=14), WHITE); tag(c, 'SOBRA 0', 280, 1590, RED, seg(t, 19.1, 19.3), 42); tag(c, 'SOBRA 8 MIL', 800, 1590, GOLD, seg(t, 19.3, 19.5), 42)
    text(c, 'CONTA NOS COMENTÁRIOS', W/2, 1700, 46, WHITE, seg(t, 22.3, 22.6), 'ExtraBold')
def cena(c, t):
    g = seg(t, C, C + .4) * (1 - seg(t, E, E + .3)); bgfill(c, mid=mix(mix((.05, .052, .068), (.1, .03, .045), seg(t, 5, 12)) if t < C else (.05, .052, .068), (.12, .08, .02), g))
    (s1 if t < B else s2 if t < C else s3 if t < E else s4)(c, t); dust(c, t, 36, mix(WHITE, GOLD, g))
def extra(c, q, T):  # q = segundo da narração original
    if 21.1 < q < 24.4: tag(c, '5X MAIS', 690, 820, GOLD, seg(q, 21.2, 21.45), 50)
    if 23.7 < q < 24.4: tag(c, 'SOBRA: R$ 0', 540, 1625, RED, 1 + .0, 50)
    if 30.5 < q < 33.2: tag(c, 'GASTA IGUAL', 850, 820, WHITE, seg(q, 30.55, 30.8) * (1 - seg(q, 32.0, 32.2)), 42)
def draw(c, T):
    cena(c, old(T)); extra(c, T * R, T); draw_blocks(c, BL, T, 320, 88)
def audio(path):
    m = tempo.M(DUR, inv)
    for q in (4.4, 9.12): m.bell(q, 988, .11); m.whoosh(q, .4, .08)
    for q in (7.12, 11.68): m.boom(q, .5)
    m.whoosh(6.1, .6, .13); m.kick(10.48, .6); m.boom(14.4, .8); m.riser(C, .7, .1); m.bell(16.61, 784, .14); m.bell(17.3, 1318, .06); m.boom(C, .5)
    for i in range(10): m.tick(19.2 + i * .3, .07)
    m.save(path, D + '/audio/aumento.mp3', 1.)
