"""O PREÇO BAIXO — narrado. Fila cheia não é bolso cheio. Tempos das cenas em segundos da narração original."""
from naos import *
from aumento import HIM
import tempo
R = .92; DUR = 41.6; WORDS = tempo.palavras('preco', R); old, inv = tempo.mapa([(0, 0), (60, 60)], R)
B, C, E, F, I = 5.36, 16.06, 24.72, 30.16, 33.86; HE = (.62, .86, 1)
SHAKES = [(3.92, 18), (6.64, 18), (9.76, 12), (14.72, 28), (17.52, 20), (22.4, 12), (25.6, 34), (29.12, 22), (33.32, 26)]; FLASHES = [(3.92, .3), (B, .2), (14.72, .4), (C, .3), (25.6, .7), (29.12, .4), (33.32, .5), (I, .3)]
SHAKES = [(inv(q), a) for q, a in SHAKES]; FLASHES = [(inv(q), a) for q, a in FLASHES]
BL = blocks([(None, x) for x in ('Dois vizinhos vendiam | a mesma +marmita.', 'Cada uma custava | *dez *reais pra fazer.', 'O primeiro vendia | por *doze.', 'Era o mais | +barato da rua.', 'Vendia | +cem por dia.', 'A fila | não acabava.', 'Trabalhava | *até *de *noite.', 'E lucrava | *duzentos *reais.', 'O segundo vendia | por +vinte.', 'Caprichava | na +embalagem.', 'Entregava | na +hora +certa.', 'Vendia | *só *quarenta por dia.', 'Parecia | pouco.', 'Mas lucrava | +quatrocentos.',
    'Menos da metade | do trabalho.', 'O +dobro | do lucro.', 'Preço baixo | enche a fila.', 'Nem sempre | enche *o *bolso.', 'Você cobra | +o +que +vale,', 'ou cobra com medo | de *perder *o *cliente?')], WORDS)
BL[0][0] = -1.; BL[0][2] = [[(w, ts - 3, q) for w, ts, q in r] for r in BL[0][2]]
POVO = [(.55, .58, .66), (.45, .6, .8), (.6, .5, .66), (.5, .64, .55)]; FOIL = (.74, .76, .82)
def marmita(c, x, y, s, fita=0., vapor=None):
    if s <= .01: return
    c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); c.move_to(-100, -60); c.line_to(100, -60); c.line_to(82, 40); c.line_to(-82, 40); c.close_path(); col(c, mix(FOIL, BLACK, .35)); c.fill_preserve(); col(c, WHITE); c.set_line_width(6); c.stroke()
    rr(c, -112, -84, 224, 30, 10, FOIL, WHITE, 6); [line(c, [(q, -40), (q * .86, 24)], mix(FOIL, BLACK, .6), 5) for q in (-60, -20, 20, 60)]
    if fita > 0: rr(c, -15, -84, 30, 124, 2, GOLD, a=fita); [circle(c, d * 27, -104, 21, GOLD, fita, 10) for d in (-1, 1)]
    if vapor is not None: [line(c, [(q + 9 * math.sin(j * .9 + vapor * 5 + q), -112 - j * 11) for j in range(8)], WHITE, 6, .4) for q in (-45, 0, 45)]
    c.restore()
def banca(c, x, g, s, rgb, preco, quem, pose, eyes='ok', k=1.):
    c.save(); c.translate(x, g); c.scale(s, s); halo(c, 0, -260, 430, rgb, .22)
    for px in (-190, 190): line(c, [(px, 0), (px, -600)], WHITE, 12)
    fig(c, -10, 0, 430, pose, quem, -1, eyes, glow=0); rr(c, -225, -200, 450, 200, 14, (.07, .07, .09), rgb, 8); rr(c, -245, -226, 490, 34, 10, rgb)
    for i in range(6): a = -240 + i * 80; c.new_path(); c.move_to(a, -610); c.line_to(a + 80, -610); c.line_to(a + 80, -530); c.arc(a + 40, -530, 40, 0, math.pi); c.close_path(); col(c, rgb if i % 2 == 0 else WHITE); c.fill()
    if k > 0: c.save(); c.translate(0, -88); z = max(.01, back(k)); c.scale(z, z); text(c, preco, 0, 38, 112, rgb); c.restore()
    c.restore()
def fila(c, t, v, gap, n, h=330, x0=470):
    u = t * v; f = u % 1
    for i in range(n + 1, -1, -1): j = int(u) - i; fig(c, x0 + 90 - gap * (i + 1 - f), G, h * (.94 + .1 * rnd(j, 5)), walk(t + j * .37, 1.5, .55), POVO[j % 4])
SERVE = lambda t, v=7: dict(STAND, a1=62 + 20 * math.sin(t * v), e1=26, a2=40 + 20 * math.sin(t * v + 2), e2=26)
def s1(c, t):
    floor(c, G); halo(c, 540, 1180, 520, GOLD, .25); j = lambda q: 14 * abs(math.sin(t * 4 + q)); p = dict(STAND, a1=84, e1=22, lean=2)
    fig(c, 190, G, 470, p, HIM, 1, lift=j(0)); fig(c, 890, G, 470, p, HE, -1, lift=j(1)); marmita(c, 540, 1130 + 8 * math.sin(t * 2.4), 1.55, 0, t); tag(c, 'CUSTO: R$ 10', 540, 1360, RED, seg(t, 3.92, 4.15), 70)
def s2(c, t):
    n = seg(t, 12.48, 13.4); floor(c, G); circle(c, 190, 760, 66, (.95, .93, .8), n); circle(c, 218, 744, 58, (.045, .05, .085), n); [circle(c, 90 + 900 * rnd(i, 2), 640 + 220 * rnd(i, 6), 4, WHITE, n * .8) for i in range(12)]
    fila(c, t, 1.5, 118, 4); banca(c, 760, G, .95, HIM, 'R$ 12', HIM, SERVE(t, 13 if t > 9 else 7) if t < 14.6 else SAD, 'ok' if t < 9.7 else 'mad' if t < 12.5 else 'sad', seg(t, 6.64, 6.9))
    if 9.7 < t < 14.6: [circle(c, 700 + 90 * q * (1 if i % 2 else -1), 1075 - 60 * math.sin(q * 3), 8, BLUE, 1 - q) for i in range(4) for q in [(t * 1.6 + i / 4) % 1]]
    if t < 9.7: tag(c, '12 – 10 = LUCRO DE R$ 2', 540, 1625, WHITE, seg(t, 7.3, 7.55), 58)
    elif t < 14.72: tag(c, '100 MARMITAS × R$ 2', 540, 1625, WHITE, .4 + .6 * seg(t, 9.76, 9.98), 62)
    else: tag(c, 'LUCRO: R$ 200', 540, 1625, RED, .4 + .6 * seg(t, 14.72, 14.95), 80)
def s3(c, t):
    floor(c, G); fila(c, t, .55, 250, 1); banca(c, 760, G, .95, GOLD, 'R$ 20', HE, SERVE(t, 4), 'ok', seg(t, 17.52, 17.8))
    k = seg(t, 18.16, 18.45) * (1 - seg(t, 19.75, 19.95)); marmita(c, 270, 900, 1.25 * back(k) if k > 0 else 0, seg(t, 18.6, 18.9), t); burst(c, 270, 880, seg(t, 18.7, 19.4), GOLD, 22, 230, 9)
    k = seg(t, 19.95, 20.2) * (1 - seg(t, 21.5, 21.7))
    if k > 0: c.save(); c.translate(270, 860); z = max(.01, back(k)); c.scale(z, z); circle(c, 0, 0, 112, (.06, .06, .08)); circle(c, 0, 0, 112, WHITE, 1, 10); a = lerp(-3.4, 0, ease(seg(t, 20, 20.8))); line(c, [(0, 0), (80 * math.sin(a), -80 * math.cos(a))], GOLD, 11); line(c, [(0, 0), (-48, -28)], WHITE, 13); check(c, 96, 84, 42, seg(t, 20.88, 21.15), GOLD, 18); c.restore()
    if t < 22.3: tag(c, '20 – 10 = LUCRO DE R$ 10', 540, 1625, WHITE, seg(t, 17.9, 18.15), 58)
    else: tag(c, '40 MARMITAS × R$ 10', 540, 1625, WHITE, .4 + .6 * seg(t, 22.4, 22.6), 62)
def s4(c, t):
    floor(c, G); line(c, [(540, 700), (540, G)], DIM, 6); tr = .35 + .65 * (1 - seg(t, 28.8, 29.0)); lu = 1 - .65 * seg(t, 26.95, 27.15) * (1 - seg(t, 28.8, 29.0))
    for x, nome, rgb, a, b, q in ((270, 'R$ 12', HIM, 100, 200, 24.95), (810, 'R$ 20', HE, 40, 400, 25.6)):
        text(c, nome, x, 790, 78, rgb)
        for dx, v, mx, w, lab, un, al in ((-110, a, 100, GREY, 'MARMITAS', '', tr), (110, b, 400, GOLD, 'LUCRO', 'R$ ', lu)):
            k = seg(t, 24.8, 25.1) if not un else seg(t, q, q + .4); h = 500 * v / mx * max(0, back(k)); rr(c, x + dx - 78, G - 520, 156, 520, 20, (.05, .05, .065), DIM, 3, al)
            if h > 6: rr(c, x + dx - 78, G - h, 156, h, 20, w, a=al); text(c, un + str(int(v * k + .5)), x + dx, G - h + 58, 54 if not un else 42, BLACK, al)
            text(c, lab, x + dx, G - 545, 34, w if un else WHITE, al, 'ExtraBold')
    burst(c, 920, G - 480, seg(t, 25.9, 26.6), GOLD, 34, 360, 11); tag(c, '60 A MENOS', 700, 1625, WHITE, seg(t, 27.56, 27.8) * (1 - seg(t, 28.75, 28.95)), 58); tag(c, 'O DOBRO', 810, 1625, GOLD, seg(t, 29.12, 29.35), 76)
def s5(c, t):
    floor(c, G); v = seg(t, 32.96, 33.3); fila(c, t, 1.5, 118, 4); banca(c, 760, G, .95, HIM, 'R$ 12', HIM, blend(SERVE(t, 12), SAD, ease(v)), 'mad' if v < .5 else 'sad', 1); tag(c, 'FILA: CHEIA', 270, 1625, WHITE, seg(t, 31.52, 31.75), 56); tag(c, 'BOLSO: SÓ R$ 200', 775, 1625, RED, seg(t, 33.32, 33.55), 56)
def s6(c, t):
    floor(c, G); k = ease(seg(t, 35.4, 35.8)); halo(c, 540, 1250, 560, mix(GOLD, RED, k), .22); fig(c, 540, G, 480, blend(dict(STAND, a1=112, e1=30, a2=-60, e2=-20), dict(STAND, a1=30, e1=100, a2=20, e2=90, lean=8, head=14), k), mix(WHITE, GOLD, .3 * (1 - k)), eyes='ok' if k < .5 else 'sad')
    balloon(c, 'VALE R$ 20', 800, 850, GOLD, seg(t, 34.4, 34.65), 62); balloon(c, 'FAÇO POR 12...', 300, 850, RED, seg(t, 35.9, 36.15), 56, 1); text(c, 'CONTA NOS COMENTÁRIOS', W/2, 1645, 46, WHITE, seg(t, 36.9, 37.2), 'ExtraBold')
def draw(c, T):
    t = old(T); n = seg(t, 12.48, 13.4) * (t < C); bgfill(c, mid=mix(mix((.05, .052, .068), (.045, .05, .085), n), (.11, .03, .045), seg(t, 33.2, 33.5) * (t < I))); (s1 if t < B else s2 if t < C else s3 if t < E else s4 if t < F else s5 if t < I else s6)(c, t); dust(c, T, 36); draw_blocks(c, BL, T, 290, 84)
def audio(path):
    m = tempo.M(DUR, inv); m.kick(3.92, .6); m.kick(6.64, .6); m.bell(6.7, 659, .1); [m.tick(9.76 + i * .12, .12) for i in range(22)]; m.whoosh(12.6, .7, .12); m.boom(14.72, .8); m.kick(17.52, .6); m.bell(17.6, 988, .12); m.bell(18.7, 1175, .1); [m.tick(20 + i * .2, .14) for i in range(4)]; m.bell(20.9, 1318, .1); m.kick(22.4, .5)
    m.riser(25.6, .8, .12); m.boom(25.6, .9); m.bell(25.7, 784, .14); m.kick(27.56, .5); m.kick(29.12, .7); m.bell(29.2, 988, .12); m.boom(33.32, .8); m.bell(34.4, 988, .08); m.kick(35.9, .5); m.save(path, D + '/audio/preco.mp3', 1.)
