"""O LIMITE DO CARTÃO — narrado. Salário 2.000; compras 1.500 + 500 + 1.000 = 3.000; faltam 1.000. Tempos em segundos da narração original."""
from naos import *
from gratis import cartao, folha
from aumento import rich
from ordem import nota, GREEN
import tempo
R = .88; DUR = 41.3; WORDS = tempo.palavras('limite', R); old, inv = tempo.mapa([(0, 0), (60, 60)], R)
B, C, E, F, I, J = 6.74, 13.92, 16.82, 25.46, 31.34, 33.14
SHAKES = [(.72, 14), (2.24, 16), (6, 24), (8.56, 18), (10.64, 18), (13.44, 24), (14.88, 18), (17.52, 30), (18.24, 30), (21.76, 26), (23.52, 12), (24.28, 12), (24.8, 12), (28.08, 24), (29.28, 20), (30.48, 30), (32, 20)]; FLASHES = [(2.24, .3), (6, .5), (B, .2), (13.44, .4), (17.52, .6), (F, .3), (28.08, .4), (30.48, .6)]
SHAKES = [(inv(q), a) for q, a in SHAKES]; FLASHES = [(inv(q), a) for q, a in FLASHES]
BL = blocks([(None, x) for x in ('Ele ganha | +dois +mil +reais.', 'E o cartão tem | *três *mil | *de *limite.', 'Na cabeça dele, | ele tem | +cinco +mil.', 'Então, comprou | um +celular.', '*Mil *e | *quinhentos.', 'Uma | +jaqueta.', '*Quinhentos.', 'E um +jantar | pra turma toda.', '*Mil.', 'Ele se sentiu | +rico.', 'Por | *trinta *dias.', 'Aí chegou | *a *fatura.', '*Três *mil | *reais.', 'E o | salário?', '+Dois +mil.', 'Ficou faltando | *mil.', 'E ainda tinha | aluguel, luz | e comida.', 'O limite nunca foi | *dinheiro *dele.', 'Era do | *banco.', 'E o banco | quer *de *volta.', 'Com | *juros.', 'Limite não é | +salário.', 'O seu cartão | é +ajuda ou | *armadilha?')], WORDS)
BL[0][0] = -1.; BL[0][2] = [[(w, ts - 3, q) for w, ts, q in r] for r in BL[0][2]]
def s1(c, t):
    floor(c, G); k = seg(t, 2.24, 2.5); z = ease(seg(t, 5.7, 6.0)); halo(c, 700, 1120, 480, mix(GREEN, BLUE, k), .22)
    [nota(c, 640 + 130 * (i % 2), 1390 - 34 * (i // 2) + 2, 1.15, GREEN, 1, 0, 'R$') for i in range(6)]; text(c, 'SALÁRIO: R$ 2.000', 700, 1478, 52, GREEN)
    if k > 0: cartao(c, 700, 1030 + 7 * math.sin(t * 3), 2.1 * max(.01, back(k)), -.06); text(c, 'LIMITE: R$ 3.000', 700, 1205, 52, RED, seg(t, 3.04, 3.3))
    fig(c, 220, G, 480, blend(dict(STAND, a1=88, e1=14, lean=3), UP, z), lift=26 * abs(math.sin(t * 7)) * (t > 6)); balloon(c, 'TENHO|R$ 5.000!', 320, 800, GOLD, seg(t, 6.0, 6.25), 70, -1)
CP = [('R$ 1.500', 7.84, 8.56, 1500), ('R$ 500', 9.84, 10.64, 500), ('R$ 1.000', 11.72, 13.44, 1000)]
def item(c, i, x, y, k):
    if k <= 0: return
    c.save(); c.translate(x, y); z = max(.01, back(k)); c.scale(z, z); halo(c, 0, 0, 190, GOLD, .25)
    if i == 0: rr(c, -68, -125, 136, 250, 24, (.07, .09, .14), WHITE, 8); rr(c, -20, -112, 40, 9, 4, GREY); circle(c, -36, -78, 14, BLUE); circle(c, 0, 18, 34, BLUE, 1, 9)
    elif i == 1:
        c.new_path(); [c.line_to(*q) for q in ((-50, -110), (50, -110), (112, -60), (128, 70), (84, 78), (70, -8), (70, 112), (-70, 112), (-70, -8), (-84, 78), (-128, 70), (-112, -60))]; c.close_path(); col(c, (.42, .14, .2)); c.fill_preserve(); col(c, WHITE); c.set_line_width(8); c.set_line_join(1); c.stroke(); line(c, [(0, -104), (0, 108)], GOLD, 8); line(c, [(-48, -108), (0, -50), (48, -108)], WHITE, 7)
    else: circle(c, 0, 5, 92, (.9, .9, .94)); circle(c, 0, 5, 62, (.75, .76, .82), 1, 5); circle(c, -14, 0, 34, (.72, .35, .15)); circle(c, 24, 18, 20, (.35, .75, .35)); line(c, [(-122, -70), (-122, 92)], WHITE, 10); [line(c, [(-122 + d, -84), (-122 + d, -40)], WHITE, 6) for d in (-14, 0, 14)]; line(c, [(122, -84), (122, 92)], WHITE, 13)
    c.restore()
def s2(c, t):
    floor(c, G); v = sum(q[3] * ease(seg(t, q[2], q[2] + .4)) for q in CP)
    for i, (s, a, b, _) in enumerate(CP): x = 200 + 340 * i; item(c, i, x, 800, seg(t, a, a + .25)); tag(c, s, x, 1000, RED, seg(t, b, b + .22), 56)
    sw = max([math.sin(3.14 * seg(t, q[2] - .25, q[2] + .25)) for q in CP]); r = fig(c, 400, G, 330, dict(STAND, a1=120 - 50 * sw, e1=10, lean=2), lift=18 * abs(math.sin(t * 7)) * (t > 13.5)); cartao(c, r['h1'][0] + 36, r['h1'][1] - 12, .85, -.2 + .5 * sw)
    rr(c, 110, 1570, 860, 64, 32, (.07, .07, .09), WHITE, 5); w = 848 * v / 3000; (rr(c, 116, 1576, max(52, w), 52, 26, mix(GOLD, RED, v / 3000)) if v > 1 else None); text(c, f'LIMITE USADO: R$ {int(v) // 1000}.{int(v) % 1000:03d}' if v >= 1000 else f'LIMITE USADO: R$ {int(v)}', 540, 1700, 50, WHITE)
def s3(c, t):
    floor(c, G); halo(c, 400, 1150, 560, GOLD, .32); r = fig(c, 330, G, 520, blend(dict(STAND, a1=48, e1=-96, a2=-48, e2=96, lean=-7, head=-8), UP, .0), mix(WHITE, GOLD, .25)); rich(c, r, 520, seg(t, 14.0, 14.4), seg(t, 14.5, 14.9)); n = int(lerp(1, 30, seg(t, 15.3, 16.4))); folha(c, 800, 1130, 1.05, 'DIA', str(n), mix(GOLD, RED, seg(t, 15.3, 16.4)) if n > 1 else GOLD, seg(t, 14.2, 14.45))
    [coin(c, 90 + 130 * i, 700 + ((t * 380 + 170 * rnd(i, 4) * 4) % 760), 26, t * 6 + i, .55) for i in range(8) if not 560 < 90 + 130 * i < 1000]
def s4(c, t):
    floor(c, G); q = seg(t, 17.1, 17.52); c.save(); c.translate(lerp(1450, 690, eout(q)), 1010); c.rotate(.03 * math.sin(t * 2.2)); rr(c, -270, -330, 540, 660, 16, (.74, .72, .66), WHITE, 6); text(c, 'FATURA', 0, -232, 100, (.75, .05, .12)); line(c, [(-225, -195), (225, -195)], BLACK, 6)
    for i, (a, b) in enumerate((('CELULAR', '1.500'), ('JAQUETA', '500'), ('JANTAR', '1.000'))): text(c, a, -225, -125 + 66 * i, 46, BLACK, 1, 'ExtraBold', 0); text(c, b, 225, -125 + 66 * i, 46, BLACK, 1, 'ExtraBold', 1)
    line(c, [(-225, 50), (225, 50)], BLACK, 5); text(c, 'R$ 3.000', 0, 142, 104, (.75, .05, .12), seg(t, 18.24, 18.45)); text(c, 'SALÁRIO: – R$ 2.000', 0, 215, 46, (.05, .4, .2), seg(t, 20.64, 20.9)); text(c, 'FALTAM R$ 1.000', 0, 288, 51, (.75, .05, .12), seg(t, 21.76, 22.0)); c.restore()
    s = ease(seg(t, 17.5, 17.8)); h = ease(seg(t, 21.8, 22.2)); fig(c, 190, G, 470, blend(blend(STAND, dict(STAND, a1=150, e1=30, a2=165, e2=-30, lean=-8), s), SAD, h), eyes='sad' if s > .5 else 'ok'); [tag(c, n, x, 1625, RED, seg(t, a, a + .22), 54) for n, x, a in (('ALUGUEL', 220, 23.52), ('LUZ', 530, 24.28), ('COMIDA', 820, 24.8))]
def banco(c, x, s, k):
    if k <= 0: return
    c.save(); c.translate(x, G); z = s * max(.01, back(k)); c.scale(z, z); halo(c, 0, -240, 400, RED, .25); c.new_path(); c.move_to(-250, -400); c.line_to(0, -540); c.line_to(250, -400); c.close_path(); col(c, (.14, .05, .07)); c.fill_preserve(); col(c, RED); c.set_line_width(10); c.set_line_join(1); c.stroke(); rr(c, -240, -400, 480, 84, 6, (.14, .05, .07), RED, 8); text(c, 'BANCO', 0, -336, 70, WHITE); [rr(c, -210 + 115 * i, -312, 72, 262, 8, (.1, .05, .06), RED, 7) for i in range(4)]; rr(c, -260, -46, 520, 46, 6, (.14, .05, .07), RED, 8); c.restore()
def s5(c, t):
    floor(c, G); k = seg(t, 27.72, 28.0); pu = ease(seg(t, 29.2, 30.1)); j = seg(t, 30.48, 30.7); x = 250 + 190 * pu; banco(c, 800, .95, k); r = fig(c, x, G, 470, dict(STAND, a1=92, e1=8, lean=lerp(0, -16, seg(t, 29.1, 29.4)) if t < 30.2 else 12), eyes='ok' if t < 27.7 else 'sad'); X, Y = r['h1']
    if k > 0: line(c, [(X + 70, Y - 6), (800, G - 300)] if t > 29.1 else [(X + 70, Y - 6), ((X + 870) / 2, Y + 170 * (1 - seg(t, 28.6, 29.1))), (800, G - 300)], GOLD, 9)
    cartao(c, X + 56, Y - 6, 1.15, .1 * math.sin(t * 24) * (29.1 < t < 30.2)); balloon(c, 'É MEU!', 270, 800, WHITE, seg(t, 25.6, 25.85) * (1 - seg(t, 27.6, 27.8)), 64, 0); balloon(c, 'DEVOLVE!', 740, 760, RED, seg(t, 28.88, 29.1) * (1 - seg(t, 30.2, 30.35)), 66, 1)
    tag(c, 'R$ 3.000', 540, 1625, WHITE, seg(t, 28.9, 29.1) * (1 - seg(t, 30.3, 30.42)), 84); tag(c, 'R$ 3.000 + JUROS', 540, 1625, RED, j, 84)
def s6(c, t):
    floor(c, G); line(c, [(540, 700), (540, G)], DIM, 6); k = seg(t, 32.35, 32.6); halo(c, 270, 1030, 330, RED, .25); cartao(c, 270, 1000, 2.2, -.08); text(c, 'LIMITE', 270, 1210, 74, RED); text(c, 'DO BANCO', 270, 1282, 50, WHITE); cross(c, 270, 1390, 52, seg(t, 32.0, 32.25), RED, 20); halo(c, 810, 1030, 330, GREEN, .25 * k)
    [nota(c, 810 + 8 * (i % 3) - 8, 1070 - 34 * i, 1.9, GREEN, k, 0, 'R$') for i in range(4)]; text(c, 'SALÁRIO', 810, 1210, 74, GREEN, k); text(c, 'SEU', 810, 1282, 50, WHITE, k); check(c, 810, 1390, 52, seg(t, 32.5, 32.8), GREEN, 20)
def s7(c, t):
    floor(c, G); halo(c, 540, 1250, 520, BLUE, .22); r = fig(c, 540, G, 470, dict(STAND, a1=70, e1=50, head=4)); cartao(c, r['h1'][0] + 45, r['h1'][1] - 20, 1.1, -.1); balloon(c, 'AJUDA?', 260, 860 + 7 * math.sin(t * 3), GREEN, seg(t, 34.2, 34.42), 68, 1); balloon(c, 'ARMADILHA?', 790, 860 + 7 * math.sin(t * 3 + 2), RED, seg(t, 34.96, 35.18), 62, -1); text(c, 'CONTA NOS COMENTÁRIOS', W/2, 1645, 46, WHITE, seg(t, 35.2, 35.5), 'ExtraBold')
def draw(c, T):
    t = old(T); bgfill(c, mid=mix((.05, .055, .07), (.115, .03, .045), max(seg(t, 17.4, 17.8) * (t < F), seg(t, 28, 28.4) * (t < I)))); (s1 if t < B else s2 if t < C else s3 if t < E else s4 if t < F else s5 if t < I else s6 if t < J else s7)(c, t); dust(c, T, 36); draw_blocks(c, BL, T, 290, 84)
def audio(path):
    m = tempo.M(DUR, inv); m.kick(.72, .5); m.boom(2.24, .5); m.bell(6, 988, .13); m.kick(6, .6); [(m.kick(a, .4), m.boom(b, .6), m.bell(b + .03, 784, .08)) for _, a, b, _ in CP]; m.bell(14.9, 1175, .12); [m.tick(15.3 + i * .045, .14) for i in range(24)]; m.whoosh(17.35, .5, .16); m.boom(17.52, .9); m.boom(18.24, .6); m.kick(20.64, .4); m.boom(21.76, .8); [m.kick(q, .5) for q in (23.52, 24.28, 24.8)]
    m.boom(28.0, .7); m.whoosh(29.6, .8, .16); m.boom(30.48, .9); m.kick(32, .6); m.bell(32.5, 988, .12); m.kick(34.2, .5); m.boom(34.96, .6); m.save(path, D + '/audio/limite.mp3', 1.)
