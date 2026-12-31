"""O CAFÉ DE 5 REAIS — narrado. O problema é não saber quanto custa. 5x365=1.825; 3x365=1.095. Tempos em segundos da narração original."""
from naos import *
import tempo
R = .88; DUR = 40.8; WORDS = tempo.palavras('cafe', R); old, inv = tempo.mapa([(0, 0), (60, 60)], R)
B, C, E, F, I = 5.6, 16.64, 24.96, 28.8, 32.72
SHAKES = [(1.92, 14), (9.1, 14), (11.6, 18), (13.92, 34), (20.56, 14), (22.72, 16), (26.88, 34), (32.08, 28)]; FLASHES = [(B, .2), (11.6, .2), (13.92, .7), (C, .3), (E, .2), (26.88, .6), (F, .2), (32.08, .5)]
SHAKES = [(inv(q), a) for q, a in SHAKES]; FLASHES = [(inv(q), a) for q, a in FLASHES]
BL = blocks([(None, x) for x in ('*Cinco *reais | por dia.', 'Um +café | na rua.', 'Parece nada, | né?', 'Ele também | achava.', 'Até que um dia, | ele fez | +a +conta.', 'Em uma semana, | *trinta *e *cinco *reais.', 'Em um mês, | *cento *e *cinquenta.', 'Em um ano: | *mil *oitocentos *e | *vinte *e *cinco *reais.', 'Ele não parou | de tomar café.', 'Só passou a | fazer +em +casa.', 'Gastava | +dois +reais.', 'E os | outros +três?', 'Foram pra | +um +pote.', 'Todo | +dia.',
    'No fim do ano, | o pote tinha', '+mil +e +noventa | +e +cinco +reais.', 'O problema | não é o café.', 'É *não *saber | quanto ele custa.', 'Qual gasto pequeno | você faz | +todo +dia?')], WORDS)
BL[0][0] = -1.; BL[0][2] = [[(w, ts - 3, q) for w, ts, q in r] for r in BL[0][2]]
CAFE = (.42, .24, .13)
def xic(c, x, y, s, t=None, a=1., rgb=WHITE):
    c.save(); c.translate(x, y); c.scale(s, s); circle(c, 78, -8, 34, rgb, a, 15); c.new_path(); c.move_to(-80, -60); c.line_to(80, -60); c.curve_to(80, 30, 55, 68, 30, 72); c.line_to(-30, 72); c.curve_to(-55, 68, -80, 30, -80, -60); c.close_path(); col(c, rgb, a); c.fill()
    c.save(); c.translate(0, -60); c.scale(1, .22); circle(c, 0, 0, 80, rgb, a); circle(c, 0, 0, 68, CAFE, a); c.restore(); rr(c, -95, 78, 190, 14, 7, rgb, a=a)
    if t is not None: [line(c, [(q + 10 * math.sin(j * .9 + t * 5 + q), -92 - j * 13) for j in range(8)], WHITE, 7, .4 * a) for q in (-34, 0, 34)]
    c.restore()
def mini(c, x, y, s, k):  # xícara pequena do calendário
    if k <= 0: return
    z = s * back(k); rr(c, x - 13 * z, y - 11 * z, 26 * z, 23 * z, 7 * z, WHITE); rr(c, x - 10 * z, y - 9 * z, 20 * z, 6 * z, 2 * z, CAFE); circle(c, x + 15 * z, y - 1 * z, 6 * z, WHITE, 1, 3.4 * z)
def pote(c, x, g, s, lv, t):
    c.save(); c.translate(x, g); c.scale(s, s); halo(c, 0, -190, 380, GOLD, .15 + .3 * lv); rr(c, -150, -360, 300, 360, 46, (.07, .08, .11)); c.save(); c.new_path(); rr(c, -142, -352, 284, 344, 40, (.07, .08, .11)); c.rectangle(-142, -352, 284, 344); c.clip(); n = int(lv * 60 + .001)
    for i in range(n): r = i // 6; circle(c, -118 + 47 * (i % 6) + (r % 2) * 4, -32 - 33 * r, 24, GOLD); circle(c, -118 + 47 * (i % 6) + (r % 2) * 4, -32 - 33 * r, 16, mix(GOLD, BLACK, .4), 1, 4)
    c.restore(); rr(c, -150, -360, 300, 360, 46, None, WHITE, 9); rr(c, -125, -404, 250, 44, 12, (.1, .1, .13), WHITE, 8); line(c, [(-108, -300), (-108, -120)], WHITE, 9, .35); c.restore()
def s1(c, t):
    floor(c, G); halo(c, 690, 1200, 480, GOLD, .25); y = 1215 + 10 * math.sin(t * 2.5); xic(c, 690, y, 1.75, t); sh = ease(seg(t, 3.0, 3.3)); p = blend(dict(STAND, a1=88, e1=14, lean=3), dict(STAND, a1=52, e1=62, a2=-52, e2=-62, head=-8 + 6 * math.sin(t * 7)), sh); fig(c, 230, G, 480, p); tag(c, 'R$ 5', 690, 900 + 6 * math.sin(t * 2.5), RED, 1 if t < 1 else 1, 120)
def s2(c, t):
    floor(c, G); red = seg(t, 13.9, 14.3); halo(c, 540, 950, 640, mix(GOLD, RED, red), .14 + .14 * red)
    if t < 11.4:
        for i in range(7): xc = 126 + i * 138; k = seg(t, 8.0 + i * .14, 8.25 + i * .14); mini(c, xc - 8, 950, 3.3, k); text(c, 'STQQSSD'[i], xc, 1060, 50, GREY, k)
        if t < 8: xic(c, 540, 960, 1.3 * (1 - seg(t, 7.7, 8.0)) + .01, t)
    elif t < 13.7: [mini(c, 165 + 150 * (i % 6), 750 + 100 * (i // 6), 2.9, seg(t, 11.4 + i * .022, 11.55 + i * .022)) for i in range(30)]
    else: [mini(c, 72 + 39 * (i % 25), 640 + 34 * (i // 25), 1.08, seg(t, 13.75 + i * .0026, 13.9 + i * .0026)) for i in range(365)]
    n = 35 if t < 11.6 else 150 if t < 13.9 else int(lerp(150, 1825, ease(seg(t, 13.9, 15.0)))); s = f'{n // 1000}.{n % 1000:03d}' if n > 999 else n; tag(c, f'R$ {s}', 690, 1395, RED, seg(t, 9.08, 9.3) if t < 11.6 else .55 + .45 * seg(t, 11.6, 11.8) if t < 13.9 else 1, 84 if t < 13.9 else 104)
    f = seg(t, 11.6, 14.3); fig(c, 190, G, 270, blend(dict(STAND, a1=62, e1=88, head=-4), dict(STAND, a1=150, e1=30, a2=165, e2=-30, lean=-8), f), eyes='ok' if t < 11.6 else 'sad')
def s3(c, t):
    floor(c, G); h = seg(t, 18.6, 19.0); c.push_group(); c.new_path(); c.move_to(60, G); c.line_to(60, 1000); c.line_to(300, 800); c.line_to(540, 1000); c.line_to(540, G); c.close_path(); col(c, (.09, .07, .05)); c.fill_preserve(); col(c, GOLD); c.set_line_width(10); c.set_line_join(1); c.stroke(); c.pop_group_to_source(); c.paint_with_alpha(h)
    p = dict(STAND, a1=78, e1=40); r = fig(c, 220, G, 420, p); xic(c, r['h1'][0] + 50, r['h1'][1] - 30, .72, t)
    for v, rgb, q in (('R$ 5', RED, 17.0), ('R$ 2', GOLD, 20.56)): tag(c, v, 330 if q > 18 else 300, 1000 if q > 18 else 860, rgb, seg(t, q, q + .22) * (1 - seg(t, 18.5, 18.7) if q < 18 else 1), 74)
    k = seg(t, 21.5, 21.8); pote(c, 800, G, .95 * max(.01, back(k)), .1 * seg(t, 23.3, 23.5) + .22 * seg(t, 24.0, 24.9), t) if k > 0 else None; tag(c, '5 – 2 = SOBRAM R$ 3', 540, 1625, WHITE, seg(t, 21.76, 22.0), 60)
    for i in range(9):
        a = (22.72 + i * .13) if i < 3 else 23.95 + (i - 3) * .15; q = seg(t, a, a + .6)
        if t > 21.76 and q < 1 and (i < 3 or q > 0): z = ease(q); coin(c, lerp(600 + 100 * (i % 3), 800, z), lerp(850, G - 330, z) - 120 * math.sin(z * 3.14), 42, t * 6 * (q > 0), seg(t, 21.8 + .1 * i, 22 + .1 * i) if i < 3 else 1)
def s4(c, t):
    floor(c, G); k = ease(seg(t, 25.0, 26.9)); w = t > 26.88; halo(c, 640, 1150, 640, GOLD, .15 + .25 * w); pote(c, 680, G, 1.5, .32 + .68 * k, t); v = int(lerp(300, 1095, k)); tag(c, f'R$ {v // 1000}.{v % 1000:03d}' if v > 999 else f'R$ {v}', 680, 1230, GOLD, .7 + .3 * seg(t, 26.88, 27.1), 92)
    if not w: [coin(c, 600 + 160 * rnd(i, 1), lerp(560, 900, q), 36, t * 7 + i, seg(q, 0, .2) * (1 - seg(q, .8, 1))) for i in range(5) for q in [(t * 1.9 + i / 5) % 1]]
    burst(c, 680, 1150, seg(t, 26.88, 27.7), GOLD, 44, 520, 12); fig(c, 200, G, 450, dict(STAND, a1=128, e1=14, a2=-128, e2=-14) if w else dict(STAND, a1=100, e1=10), mix(WHITE, GOLD, .35 * w), lift=30 * abs(math.sin(t * 7)) * w)
def s5(c, t):
    floor(c, G); k = seg(t, 32.0, 32.25); halo(c, 640, 1150, 520, mix(GOLD, RED, k), .3); xic(c, 650, 1230, 1.75, t); fig(c, 210, G, 470, blend(dict(STAND, a1=112, e1=70, head=-6), dict(STAND, a1=150, e1=30, a2=165, e2=-30, lean=-8), ease(k)), eyes='ok' if k < .5 else 'sad')
    tag(c, 'R$ ???' if k <= 0 else 'R$ 1.825 POR ANO', 650 if k <= 0 else 600, 850, GREY if k <= 0 else RED, seg(t, 30.5, 30.75) if k <= 0 else .4 + .6 * k, 96 if k <= 0 else 84)
def s6(c, t):
    floor(c, G); halo(c, 540, 1250, 520, GOLD, .22); fig(c, 540, G, 470, dict(STAND, a1=62, e1=88, head=-4))
    for i, (s, x, y, q, d) in enumerate((('LANCHE', 220, 900, 33.0, 1), ('DOCE', 560, 800, 33.4, -1), ('CORRIDA', 850, 940, 33.9, -1))): balloon(c, s, x, y + 7 * math.sin(t * 3 + i * 2), (GOLD, WHITE, BLUE)[i], seg(t, q, q + .25), 58, d)
    text(c, 'CONTA NOS COMENTÁRIOS', W/2, 1645, 46, WHITE, seg(t, 34.6, 34.9), 'ExtraBold')
def draw(c, T):
    t = old(T); bgfill(c, mid=mix((.07, .055, .045), (.115, .03, .045), max(seg(t, 13.9, 14.3) * (t < C), seg(t, 32, 32.3) * (t < I)))); (s1 if t < B else s2 if t < C else s3 if t < E else s4 if t < F else s5 if t < I else s6)(c, t); dust(c, T, 36); draw_blocks(c, BL, T, 290, 86)
def audio(path):
    m = tempo.M(DUR, inv); m.bell(1.95, 784, .1); m.kick(1.92, .5); [m.tick(8.05 + i * .14, .18) for i in range(7)]; m.kick(9.1, .5); [m.tick(11.42 + i * .03, .1) for i in range(26)]; m.kick(11.6, .6); m.riser(13.9, .7, .12); m.boom(13.92, .9); [m.tick(13.95 + i * .035, .08) for i in range(28)]
    m.whoosh(18.8, .5, .12); m.bell(20.6, 988, .11); [m.bell(23.2 + i * .13, 1175 + 60 * i, .07) for i in range(3)]; [m.bell(24.5 + i * .15, 1318, .05) for i in range(6)]; [m.tick(25.2 + i * .1, .14) for i in range(16)]; m.boom(26.88, .8); m.bell(26.95, 784, .15); m.boom(32.05, .8); [m.kick(q, .4) for q in (33, 33.4, 33.9)]; m.save(path, D + '/audio/cafe.mp3', 1.)
