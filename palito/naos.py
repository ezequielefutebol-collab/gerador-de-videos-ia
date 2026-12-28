"""VINTE NÃOS — narrado. Não insistiu mais: insistiu melhor."""
from moeda import *
import tempo
R = 0.96; DUR = 41.2; WORDS = tempo.palavras('naos', R)
MAP = [(0, 0), (3.38, 1.09), (3.44, 1.28), (4, 1.66), (4.9, 2.4), (5.2, 3.2), (5.36, 3.44), (5.95, 4.1), (6, 4.14), (8.3, 5.9), (8.88, 6), (9.68, 6.78), (9.74, 6.82), (10.8, 7.2), (11.88, 7.6), (12.24, 8), (12.9, 8.76), (13, 8.84), (13.8, 9.4), (14.5, 9.75), (18.7, 11.3), (18.8, 11.52), (20.64, 11.65), (21.44, 11.9), (22.96, 12.02), (23.5, 12.4), (23.64, 12.5), (25.1, 13.5), (25.3, 13.62), (26.65, 14.8), (26.75, 14.9), (28, 15.85), (32.2, 16.2), (32.32, 16.32), (33, 17.2), (34.4, 18.4), (36.1, 19.6), (36.24, 19.9), (38.6, 21.6), (39.6, 23)]
old, inv = tempo.mapa(MAP, R)
YES = 16.32; B, C, E, F = 4.12, 6.8, 8.8, 14.86
SHAKES = [(1.28, 22), (3.44, 22), (6.0, 30), (12.0, 16), (YES, 34)] + [(4.3 + i * .16, 7) for i in range(10)]; FLASHES = [(1.28, .3), (3.44, .3), (6.0, .5), (13.6, .25), (YES, .9)]
BL = blocks([
    (None, 'Ele vendia de | +porta +em +porta.'),
    (None, 'Na primeira, | levou um *não.'),
    (None, 'Na segunda, | outro *não.'),
    (None, 'Bateu em | vinte portas.'),
    (None, 'E ouviu | *vinte *nãos.'),
    (None, 'A família mandou | ele *desistir.'),
    (None, 'Os amigos | *também.'),
    (None, 'Mas ele parou | e +pensou:'),
    (None, 'e se o problema | não for o *produto?'),
    (None, 'E se for a | +minha +pergunta?'),
    (None, 'Em toda porta, | ele dizia:'),
    (None, '*quer *comprar?'),
    (None, 'E todo mundo | respondia *não.'),
    (None, 'Então ele mudou | +a +pergunta:'),
    (None, 'o que tá te | +faltando?'),
    (None, 'Na porta vinte e um, | ele primeiro +ouviu.'),
    (None, 'E só depois | +ofereceu.'),
    (None, 'A resposta?'),
    (None, '+Sim!'),
    (None, 'Ele não | insistiu *mais.'),
    (None, 'Ele insistiu | +melhor.'),
    (None, 'E você?'),
    (None, 'Em qual *não | você parou?')], WORDS)
BL[0][0] = -1.; BL[0][2] = [[(w, ts - 3, q) for w, ts, q in r] for r in BL[0][2]]
SHAKES = [(inv(q), a) for q, a in SHAKES]; FLASHES = [(inv(q), a) for q, a in FLASHES]
def door(c, x, n, no=0., op=0., s=1.):
    c.save(); c.translate(x, G); c.scale(s, s); w, h = 290, 560
    if op > 0:
        halo(c, 0, -h/2, 620, GOLD, .6 * op); rr(c, -w/2, -h, w, h, 6, mix(GOLD, WHITE, .35)); c.new_path(); c.move_to(-w/2, 0); c.line_to(w/2, 0); c.line_to(w/2 + 120, 330); c.line_to(-w/2 - 260, 330); c.close_path(); col(c, GOLD, .28 * op); c.fill()
    q = 1 - .72 * op; x0, x1 = w/2 - w * q, w/2; d = 46 * op
    c.new_path(); c.move_to(x1, -h); c.line_to(x0, -h - d); c.line_to(x0, d); c.line_to(x1, 0); c.close_path(); col(c, (.1, .105, .14)); c.fill_preserve(); col(c, mix(GREY, GOLD, op)); c.set_line_width(8); c.stroke()
    rr(c, -w/2 - 7, -h - 7, w + 14, h + 7, 6, None, WHITE, 9); circle(c, x0 + 36 * q, -h * .47, 14, GOLD); rr(c, -58, -h - 108, 116, 78, 16, (.05, .05, .07), GOLD if op else WHITE, 5); text(c, str(n), 0, -h - 50, 54, GOLD if op else WHITE)
    if no > 0: c.translate(0, -h * .62); c.rotate(-.2); z = lerp(2.2, 1, eout(no)); c.scale(z, z); rr(c, -132, -62, 264, 124, 16, (.13, .02, .04), RED, 10, eout(no)); text(c, 'NÃO', 0, 36, 98, RED, eout(no))
    c.restore()
def balloon(c, s, x, y, rgb, k, size=54, tip=-1):
    if k <= 0: return
    font(c, size); L = s.split('|'); w = max(c.text_extents(q).x_advance for q in L) + 70; h = 66 * len(L) + 46; c.save(); c.translate(x, y); z = max(.01, back(k)); c.scale(z, z)
    c.new_path(); c.move_to(tip * 60 - 26, h/2 - 6); c.line_to(tip * 110, h/2 + 52); c.line_to(tip * 60 + 26, h/2 - 6); col(c, rgb); c.fill(); rr(c, -w/2, -h/2, w, h, 30, (.05, .05, .07), rgb, 7)
    for i, q in enumerate(L): text(c, q, 0, -h/2 + 76 + 66 * i, size, rgb)
    c.restore()
KNOCK = lambda t: dict(STAND, a1=88 + 14 * math.sin(t * 26), e1=22, lean=5)
def s1(c, t):
    floor(c, G); mv = ease(seg(t, 1.7, 2.35)); off = -760 * mv; door(c, 740 + off, 1, seg(t, 1.28, 1.42)); door(c, 1500 + off, 2, seg(t, 3.44, 3.58)); w = 0 < mv < 1
    p = walk(t, 2.2) if w else KNOCK(t) if t < 1.1 or 2.4 < t < 3.3 else SAD
    fig(c, 340, G, 480, p, eyes='sad' if (1.28 < t < 1.8 or t > 3.44) else 'ok')
def s2(c, t):
    floor(c, G); k = seg(t, 4.2, 5.95); u = 2 + 18 * k * k * (3 - 2 * k); n = min(20, int(u + .5))
    for i in range(1, 22):
        x = 740 + (i - u) * 420
        if -300 < x < W + 300: door(c, x, i, 1 if i < u + .25 or t > 6 else 0, 0, .92)
    r = fig(c, 330, G, 480, run(t, 3.6) if k < 1 else SAD, eyes='mad' if k < 1 else 'sad'); tag(c, f'{n} NÃOS', 540, 1625, RED, 1, 60)
def s3(c, t):
    floor(c, G, rgb=RED); halo(c, 540, 1300, 600, RED, .15); door(c, 860, 20, 1, 0, .8); rr(c, 330, G - 120, 170, 120, 14, (.08, .08, .1), GREY, 6); fig(c, 415, G, 480, SIT, eyes='sad', lift=0)
    for i, (s, x, y, q, tp) in enumerate([('DESISTE', 250, 830, 7.0, 1), ('NÃO DÁ', 690, 790, 7.4, -1), ('ESQUECE ISSO', 330, 1010, 7.9, 1)]): balloon(c, s, x + 5 * math.sin(t * 30 + i), y, RED, seg(t, q, q + .2), 50, tp)
def s4(c, t):
    g = ease(seg(t, 13.5, 13.9)); floor(c, G, rgb=mix(WHITE, GOLD, g)); halo(c, 480, 1250, 620, GOLD, .08 + .2 * g); up = ease(seg(t, 8.9, 9.4))
    p = blend(SIT, STAND, up); p = blend(p, dict(STAND, a1=60, e1=84, head=-4), ease(seg(t, 9.5, 9.8)) * (1 - seg(t, 11.4, 11.6))); p = blend(p, dict(STAND, a1=88, e1=18, lean=4), ease(seg(t, 13.4, 13.7)))
    fig(c, 330, G, 520, p, mix(WHITE, GOLD, g * .4), eyes='ok'); door(c, 840, 20, 1, 0, .8)
    if t < 13.45:
        balloon(c, 'QUER COMPRAR?', 600, 830, mix(WHITE, RED, seg(t, 11.9, 12.1)), seg(t, 11.62, 11.82) * (1 - seg(t, 13.25, 13.45)))
        if t < 13.25: cross(c, 600, 830, 90, seg(t, 12.0, 12.3))
    if t < 11.5: [circle(c, 400 + i * 58, 960 - i * 40, 13 + 7 * i, GOLD, seg(t, 9.5 + i * .15, 9.7 + i * .15) * (.6 + .4 * math.sin(t * 5 + i))) for i in range(3)]
    balloon(c, 'O QUE TÁ TE|FALTANDO?', 640, 850, GOLD, seg(t, 13.6, 13.85), 60)
def s5(c, t):
    o = ease(seg(t, YES, YES + .4)); floor(c, G, rgb=mix(WHITE, GOLD, o)); door(c, 750, 21, 0, o, 1.05)
    p = KNOCK(t) if t < 15.9 else STAND; p = blend(p, dict(STAND, a1=122, e1=14, a2=-122, e2=-14, lean=-4), ease(seg(t, YES, YES + .2)) * (1 - seg(t, 19.6, 19.9)))
    j = abs(math.sin((t - YES) * 7)) * 46 if YES < t < 18.4 else 0; fig(c, 330, G, 490, p, mix(WHITE, GOLD, o * .5), lift=j); burst(c, 750, 1190, seg(t, YES, YES + .9), GOLD, 44, 480, 12)
    if YES < t: tag(c, 'SIM', 750, 1240, GOLD, seg(t, YES + .05, YES + .3), 92)
    for i in range(20): tx = 540 + (i % 10 - 4.5) * 88; ty = 1610 + 0 * (i // 10); (cross(c, tx, 1600 + 58 * (i // 10), 15, seg(t, 17.0 + i * .03, 17.2 + i * .03), RED, 8))
    text(c, 'CONTA NOS COMENTÁRIOS', W/2, 1745, 46, WHITE, seg(t, 21.2, 21.5), 'ExtraBold')
def cena(c, t):
    g = seg(t, YES, YES + .4); m = (.1, .03, .045) if C <= t < E else (.05, .052, .068); bgfill(c, mid=mix(m, (.13, .085, .02), g))
    (s1 if t < B else s2 if t < C else s3 if t < E else s4 if t < F else s5)(c, t); dust(c, t, 36, mix(WHITE, GOLD, g))
def extra(c, q, T):  # q = segundo da narração original
    if 14.9 < q < 16.82: balloon(c, 'O PRODUTO?', 620, 800, RED, seg(q, 15, 15.3) * (1 - seg(q, 16.65, 16.8)), 58)
    if 16.9 < q < 18.7: balloon(c, 'A PERGUNTA?', 620, 800, GOLD, seg(q, 17.4, 17.65) * (1 - seg(q, 18.55, 18.7)), 58)
    if 27.9 < q < 29.6: balloon(c, 'EU PRECISO DE...', 640, 735, WHITE, seg(q, 28.1, 28.35) * (1 - seg(q, 29.35, 29.5)), 52, 1)
    if 29.6 < q < 32.3: balloon(c, 'TENHO ISSO AQUI!', 480, 735, GOLD, seg(q, 30.2, 30.45) * (1 - seg(q, 32.1, 32.3)), 52)
def draw(c, T):
    cena(c, old(T)); extra(c, T * R, T); draw_blocks(c, BL, T, 320, 88)
def audio(path):
    m = tempo.M(DUR, inv)
    for a in (.1, 2.45, 15.0): [m.kick(a + i * .22, .5) for i in range(4)]
    for q in (1.28, 3.44, 6.0): m.boom(q, .8)
    for i in range(10): m.kick(4.3 + i * .16, .35); m.whoosh(4.35 + i * .16, .2, .06)
    for q in (7.0, 7.4, 7.9): m.add(m.tone(150, .3, .1), q, .15)
    m.whoosh(12.05, .35, .12); m.bell(13.6, 988, .11); m.riser(YES, 1.0, .12); m.boom(YES, .85); m.bell(YES + .03, 784, .15); m.save(path, D + '/audio/naos.mp3', 1.)
