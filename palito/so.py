"""O “SÓ” — narrado. Cada parcela parecia leve; juntas, viram o mês inteiro."""
from moeda import *
import tempo
R = 0.88; DUR = 40.8; WORDS = tempo.palavras('so', R)
MAP = [(0, .1), (.2, .28), (3.2, 2.05), (3.7, 2.26), (5, 3.1), (5.3, 3.3), (6.9, 4), (9.7, 4.2), (10.48, 4.3), (11.2, 4.5), (12, 5.4), (12.3, 5.6), (12.8, 6.9), (12.9, 7.06), (14.2, 7.7), (15, 8.9), (15.6, 9.1), (16.3, 9.4), (16.9, 10.1), (17, 10.3), (17.6, 10.8), (18.8, 11.05), (20.58, 11.14), (20.66, 11.18), (22.4, 13), (23.7, 13.4), (25.1, 14.85), (25.17, 14.92), (26.4, 16), (27.65, 17.05), (27.73, 17.12), (28.4, 17.36), (30.5, 19.1), (31.05, 19.32), (31.1, 19.36), (34.9, 21.4), (35.9, 22.5)]
old, inv = tempo.mapa(MAP, R)
B, C, E, F = 7.04, 11.16, 14.9, 19.34
DROP = [(-1, 'CELULAR 200'), (2.24, 'TÊNIS 150'), (3.28, 'TV 300'), (4.48, 'SOFÁ 250'), (5.4, 'CURSO 150'), (5.8, 'ROUPA 100'), (6.2, 'VIAGEM 350'), (6.55, 'APPS 100')]
SHAKES = [(q, 12 + 2 * i) for i, (q, _) in enumerate(DROP)] + [(9.36, 16), (10.32, 30), (17.36, 26)]; FLASHES = [(9.36, .4), (10.32, .5), (17.36, .5), (F, .2)]
BL = blocks([
    (None, '*Só duzentos reais por mês | no celular novo.'),
    (None, '*Só cento e cinquenta | no tênis.'),
    (None, '*Só trezentos | na televisão.'),
    (None, 'Cada parcela, sozinha, | parecia +leve.'),
    (None, 'Então ele foi pegando | *mais *uma.'),
    (None, 'E | *mais *uma.'),
    (None, 'Até que chegou | o dia do +salário.'),
    (None, 'O dinheiro | +caiu +na +conta.'),
    (None, 'E *sumiu | no mesmo dia.'),
    (None, 'Foi tudo | *pras *parcelas.'),
    (None, 'Agora ele trabalha | o *mês *inteiro'),
    (None, 'pra pagar coisas que | já *esqueceu que comprou.'),
    (None, 'Quando é +caro, | você pensa duas vezes.'),
    (None, 'Quando é só | mais uma *parcela,'),
    (None, 'você | *nem *pensa.'),
    (None, '+Soma as suas | parcelas hoje.'),
    (None, 'Quanto do seu salário | já tem *dono?')], WORDS)
BL[0][0] = -1.; BL[0][2] = [[(w, ts - 3, q) for w, ts, q in r] for r in BL[0][2]]
SHAKES = [(inv(q), a) for q, a in SHAKES]; FLASHES = [(inv(q), a) for q, a in FLASHES]
def box(c, x, y, s, lab, rgb=RED, w=270, h=56, rot=0, a=1.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rr(c, -w/2, -h, w, h - 4, 9, mix(rgb, BLACK, .55), rgb, 5, a); text(c, lab, 0, -h/2 + 14, 38, WHITE, a); c.restore()
def load(c, r, t, labs, times=None, h=56):  # pilha nas costas/mãos
    x = (r['h1'][0] + r['h2'][0]) / 2 - 6; y = min(r['h1'][1], r['h2'][1]) - 6; hits = [t - q for q in times] if times else []
    for i, lb in enumerate(labs):
        yy = y - i * h; dy = 0
        if times:
            if t < times[i] - .22: continue
            q = seg(t, times[i] - .22, times[i]); dy = -(1 - q * q) * 640
        a = 1 if yy + dy > 600 else seg(yy + dy, 420, 600); box(c, x + (i + 1) * 3.2 * math.sin(t * 5 + i * .25) + 5 * math.sin(i * 2.4), yy + dy, 1, lb, mix(RED, GOLD, .35 * (i % 2)), rot=.025 * math.sin(t * 5 + i), a=a)
def carry(t, k, w=True):
    q = walk(t, lerp(1.8, 1.0, k), lerp(1, .55, k)); p = dict(q, a1=200, e1=-30, a2=188, e2=-14, lean=lerp(0, 9, k), head=lerp(0, 14, k)); 
    if not w: p.update(t1=16, k1=26 + 14 * k, t2=-8, k2=16 + 14 * k)
    return p
LABS = [b for _, b in DROP]; TM = [a for a, _ in DROP]
def s1(c, t):
    k = sum(seg(t, q, q + .3) for q in TM) / 8; floor(c, G); halo(c, 540, 1200, 600, RED, .06 + .16 * k)
    for i in range(9): x = (i * 190 - t * lerp(300, 120, k)) % 1500 - 200; line(c, [(x, G + 60), (x + 90, G + 60)], GREY, 6, .5)
    sq = sum(math.sin(math.pi * seg(t, q, q + .25)) for q in TM); r = fig(c, 520, G, 430 - 16 * sq, carry(t, k), eyes='ok' if t < 4.6 else 'sad'); load(c, r, t, LABS, TM); tot = sum(int(b.split()[-1]) for a, b in DROP if t >= a)
    tag(c, f'R$ {tot} POR MÊS', 540, 1640, mix(GOLD, RED, k * 1.3), seg(t, .3, .5), 54)
def s2(c, t):
    floor(c, G); out = seg(t, 10.2, 10.75); inn = seg(t, 9.0, 9.4); halo(c, 760, 1350, 460, GOLD, .4 * inn * (1 - out))
    r = fig(c, 340, G, 430, carry(t, .8, False), eyes='ok' if 9.1 < t < 10.3 else 'sad'); load(c, r, t, LABS)
    if t > 8.9:
        for i in range(3):
            for j in range(11 - 2 * abs(i - 1)):
                q = seg(t, 10.2 + .02 * j + .06 * i, 10.65 + .02 * j + .06 * i); y0 = G - 24 * (j + 1) - (1 - inn * inn) * 1300; x0 = 680 + i * 110
                if q < 1 and y0 > 560: rr(c, lerp(x0, r['h1'][0], q * q) - 46, lerp(y0, 950, q * q) - 160 * math.sin(q * 3.14), 92 * (1 - .6 * q), 21, 9, mix(GOLD, RED, q), mix(GOLD, BLACK, .5), 3)
    if t > 7.6: s = 'DIA DO SALÁRIO' if t < 9.3 else 'SALDO: R$ 1.600' if t < 10.32 else 'SALDO: R$ 0'; tag(c, s, 700, 1640, GOLD if t < 10.32 else RED, seg(t, 7.7, 7.95), 54)
def s3(c, t):
    floor(c, G, rgb=RED); halo(c, 540, 1250, 620, RED, .16); k = seg(t, 11.3, 14.5); d = min(30, 1 + int(29.9 * k)); f = seg(t, 13.4, 13.7)
    for i in range(9): x = (i * 190 - t * 240) % 1500 - 200; line(c, [(x, G + 60), (x + 90, G + 60)], RED, 6, .5)
    r = fig(c, 420, G, 430, dict(carry(t * 1.5, 1)), eyes='sad'); load(c, r, t, ['? ? ?' if f > .1 + i * .1 else LABS[i] for i in range(8)])
    c.save(); c.translate(830, 1130); rr(c, -120, -120, 240, 250, 24, (.06, .06, .08), WHITE, 7); rr(c, -120, -120, 240, 70, 24, RED, WHITE, 7); text(c, 'DIA', 0, -68, 46, WHITE); text(c, str(d), 0, 92, 128, WHITE); c.restore()
def s4(c, t):
    floor(c, G); sw = t >= 17.1; line(c, [(540, 860), (540, G)], DIM, 5, .8); lt = 1 - .65 * seg(t, 17.1, 17.3)
    c.push_group(); halo(c, 270, 1300, 380, GOLD, .25); box(c, 400, G, 1, 'R$ 3.000', GOLD, 210, 210); fig(c, 165, G, 420, dict(STAND, a1=62, e1=88, head=-3), WHITE, eyes='ok')
    for i in range(2): text(c, '?', 150 + 110 * i, 985 - 30 * i, 100, GOLD, seg(t, 16.0 + i * .25, 16.2 + i * .25))
    c.pop_group_to_source(); c.paint_with_alpha(lt)
    if sw:
        halo(c, 810, 1300, 400, RED, .28); n = int(1 + 10 * seg(t, 17.36, 19.0)); r = fig(c, 810, G, 400, dict(carry(t, min(1, n / 9), False)), WHITE, eyes='closed'); load(c, r, t, ['SÓ R$ ' + b for b in ('49', '19', '99', '35', '60', '15', '80', '25', '40')], [17.36 + .19 * i for i in range(9)], 56)
def s5(c, t):
    floor(c, G); halo(c, 540, 1250, 640, RED, .22); r = fig(c, 540, G, 460, carry(t, 1, False), eyes='sad'); load(c, r, t, ['PARCELA'] * 6)
    text(c, 'CONTA NOS COMENTÁRIOS', W/2, 1625, 46, WHITE, seg(t, 21.0, 21.3), 'ExtraBold')
def cena(c, t):
    bgfill(c, mid=mix((.05, .052, .068), (.1, .03, .045), seg(t, 2, 7) if t < B else 0 if t < 10.3 else 1)); (s1 if t < B else s2 if t < C else s3 if t < E else s4 if t < F else s5)(c, t); dust(c, t, 36)
def extra(c, q, T): pass
def draw(c, T):
    cena(c, old(T)); extra(c, T * R, T); draw_blocks(c, BL, T, 300, 84)
def audio(path):
    m = tempo.M(DUR, inv)
    for i, q in enumerate(TM): m.kick(q, .5 + .05 * i); m.whoosh(q, .3, .07)
    m.bell(9.4, 988, .14); m.whoosh(10.5, .6, .16); m.boom(10.32, .8); [m.tick(11.3 + i * .107, .08) for i in range(30)]; m.boom(17.36, .6); [m.kick(17.36 + .19 * i, .45) for i in range(9)]; m.boom(F, .5); m.save(path, D + '/audio/so.mp3', 1.)
