"""A ESCADA — narrado. Pular degrau derruba; degrau por degrau segura. Tempos das cenas em segundos da narração original."""
from naos import *
from aumento import HIM
import tempo
R = .86; DUR = 40.9; WORDS = tempo.palavras('escada', R); old, inv = tempo.mapa([(0, 0), (60, 60)], R)
B, C, E, F, I, J = 4.72, 11.12, 16.5, 26.84, 30.5, 32.56; HE = (.6, .86, 1); P = 104; X = 400
SHAKES = [(3.56, 16), (6.6, 14), (7.12, 18), (8.64, 18), (9.92, 18), (12.56, 20), (14.44, 24), (15.84, 42), (19.92, 14), (21.92, 14), (24.32, 14), (26.08, 16), (28.2, 28), (31.92, 16)]; FLASHES = [(B, .2), (12.56, .4), (15.84, .7), (E, .3), (28.2, .6), (I, .2)]
SHAKES = [(inv(q), a) for q, a in SHAKES]; FLASHES = [(inv(q), a) for q, a in FLASHES]
BL = blocks([(None, x) for x in ('Dois caras, | a mesma +escada.', 'Lá em cima, | o +negócio +próprio.', 'O primeiro | tinha *pressa.', 'Pulou o degrau | de *aprender.', 'Pulou o de | *testar.', 'Pulou o de | *guardar *dinheiro.', 'Em um mês, | abriu a +loja.', 'Em três meses, | *caiu.', 'E caiu | *do *alto.', 'O segundo subiu | +um +degrau | +por +vez.', 'Primeiro, aprendeu | +a +vender.', 'Depois, testou com | +dez +clientes.', 'Depois, guardou | +dinheiro.', 'Demorou | +um +ano.', 'Mas quando chegou | lá em cima,', 'a escada estava | +firme.', '+Devagar | não é *parado.', 'Em qual +degrau | você está hoje?')], WORDS)
BL[0][0] = -1.; BL[0][2] = [[(w, ts - 3, q) for w, ts, q in r] for r in BL[0][2]]
LAB = {1: 'APRENDER', 3: 'TESTAR', 5: 'GUARDAR'}
def loja(c, x, y, s, k=1., rgb=GOLD, rot=0.):
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); z = s * max(.01, back(k)); c.scale(z, z); halo(c, 0, -120, 260, rgb, .3); rr(c, -150, -230, 300, 230, 8, (.1, .08, .05), rgb, 7); rr(c, -120, -290, 240, 72, 12, (.04, .04, .06), rgb, 6); text(c, 'LOJA', 0, -234, 62, rgb)
    for i in range(6): rr(c, -162 + i * 54, -212, 54, 46, 10, RED if i % 2 else WHITE)
    rr(c, -120, -140, 90, 80, 6, rgb, WHITE, 4); rr(c, 20, -140, 76, 140, 6, (.05, .05, .07), WHITE, 5); c.restore()
def escada(c, x, n=6, st=None, t=0., rgb=WHITE, w=150, sep=0., a=1.):
    """st: {degrau: -1 quebrado .. 0 normal .. 1 firme}; sep: a escada se desmonta."""
    st = st or {}; top = G - P * n - 40
    for d in (-1, 1): c.save(); c.translate(x + d * w / 2, G); c.rotate(d * sep * 1.25); line(c, [(0, 0), (0, top - G)], rgb, 17, a); c.restore()
    for i in range(1, n + 1):
        y = G - P * i; q = st.get(i, 0); cor = mix(rgb, RED, -q) if q < 0 else mix(rgb, GOLD, q)
        if sep > 0: c.save(); c.translate(x + (rnd(i, 2) - .5) * 700 * sep, lerp(y, G - 12, min(1, sep * 1.15) ** 2)); c.rotate((rnd(i, 3) - .5) * 9 * sep); line(c, [(-w/2, 0), (w/2, 0)], cor, 15, a); c.restore()
        elif q < 0: k = -q; [(c.save(), c.translate(x + d * w / 2, y), c.rotate(d * k * .75), line(c, [(0, 0), (-d * w * .4, 0)], RED, 15, a), c.restore()) for d in (-1, 1)]
        else: line(c, [(x - w/2, y), (x + w/2, y)], cor, 15 + 5 * q, a)
def mini(c, i, nome, rgb, k, ok=None):
    y = G - P * i; x = X + 300; tag(c, nome, x, y, rgb, k, 54)
    if ok is not None and ok > 0: (check if rgb == GOLD else cross)(c, x + 235, y, 34, ok, rgb, 16)
CL = lambda t, v=1: dict(STAND, a1=150 + 22 * math.sin(t * 9) * v, e1=12, a2=150 - 22 * math.sin(t * 9) * v, e2=12, t1=18 + 16 * math.sin(t * 9) * v, k1=34, t2=8 - 12 * math.sin(t * 9) * v, k2=20)
def s1(c, t):
    floor(c, G); k = seg(t, 3.4, 3.7)
    for x, rgb, d in ((270, HIM, 1), (810, HE, -1)): escada(c, x, 6, rgb=mix(rgb, WHITE, .5), w=140); loja(c, x, G - P * 6 - 40, .72, k if t > 3.4 else 0); fig(c, x - 150 * d, G, 400, blend(dict(STAND, a1=70, e1=30), dict(STAND, a1=142, e1=10, head=-16, lean=-5), ease(seg(t, 2.6, 3.0))), rgb, d, lift=14 * abs(math.sin(t * 6)) * (t < 2.2))
PU = [(6.5, 0, 2), (8.2, 2, 4), (9.66, 4, 6)]
def s2(c, t):
    floor(c, G); st = {i: -eout(seg(t, q, q + .2)) for i, q in ((1, 7.12), (3, 8.64), (5, 9.92))}; halo(c, X, 1150, 480, HIM, .16); escada(c, X, 6, st, t); y = 0; lf = 0; j = False
    for q, a, b in PU:
        z = seg(t, q, q + .5)
        if z > 0: y = lerp(a, b, ease(z)); lf = 70 * math.sin(z * 3.14); j = 0 < z < 1
    for i, q in ((1, 7.12), (3, 8.64), (5, 9.92)): mini(c, i, LAB[i], GREY if t < q else RED, 1, seg(t, q, q + .25))
    if t < 6.5: p = run(t, 3.4)
    else: p = UP if j else CL(t, 0)
    fig(c, X if t > 6.5 else lerp(60, X - 120, seg(t, 4.72, 6.2)), G - P * y, 270, p, HIM, lift=lf); balloon(c, 'RÁPIDO!', 250, 1010, HIM, seg(t, 5.5, 5.72) * (1 - seg(t, 6.3, 6.5)), 54, -0)
def s3(c, t):
    f = seg(t, 14.44, 15.84); ff = f * f; floor(c, G, rgb=mix(WHITE, RED, seg(t, 14.4, 15))); w = math.sin(t * 22) * 9 * seg(t, 13.5, 14.4) * (f <= 0); top = G - P * 6 - 40; st = {1: -1, 3: -1, 5: -1}
    c.save(); c.translate(X, G); c.rotate(w * .004); c.translate(-X, -G); escada(c, X, 6, st, t, sep=eout(f) * .999 if f > 0 else 0); line(c, [(X + 60, top + 40), (X + 490, top + 40)], GOLD, 14, 1 - seg(f, 0, .3)); k = seg(t, 12.1, 12.5)
    if f <= 0: loja(c, X + 320, top + 34, 1.0, k); fig(c, X, top + 40, 270, UP if t < 13.4 else dict(STAND, a1=100 + 40 * math.sin(t * 14), e1=10, a2=-100 - 40 * math.sin(t * 14), e2=-10), HIM, eyes='ok' if t < 13.4 else 'sad', lift=16 * abs(math.sin(t * 7)) * (t < 13.4))
    c.restore()
    if f > 0:
        loja(c, X + 320 + 20 * ff, lerp(top + 34, G - 30, ff), 1., 1, mix(GOLD, RED, f), .5 * ff); c.save(); c.translate(X - 60 - 110 * f, lerp(top - 60, G - 70, ff)); c.rotate(-1.55 * f); fig(c, 0, 130, 270, dict(STAND, a1=150, e1=20, a2=-130, e2=-20, t1=24, t2=-20), HIM, eyes='sad'); c.restore(); burst(c, X, G - 30, seg(t, 15.84, 16.5), RED, 40, 560, 13)
    tag(c, '1 MÊS', 540, 1625, GOLD, seg(t, 11.4, 11.65) * (1 - seg(t, 13.1, 13.25)), 90); tag(c, '3 MESES', 540, 1625, RED, seg(t, 13.4, 13.65), 90)
DG = [(17.4, 1), (20.9, 2), (21.4, 3), (23.3, 4), (23.9, 5), (25.5, 6)]
def s4(c, t):
    floor(c, G); ok = {1: 19.92, 3: 21.92, 5: 24.32}; st = {i: seg(t, q, q + .3) for i, q in ok.items()}; st.update({i: seg(t, q + .3, q + .6) for q, i in DG if i % 2 == 0}); halo(c, X, 1150, 480, HE, .16 + .1 * seg(t, 24, 26)); escada(c, X, 6, st, t); y = 0; mv = 0
    for q, i in DG:
        z = seg(t, q, q + .5)
        if z > 0: y = i - 1 + ease(z); mv = 0 < z < 1
    for i, q in ok.items(): mini(c, i, LAB[i], GREY if t < q else GOLD, 1, seg(t, q, q + .25))
    fig(c, X if t > 17.4 else lerp(150, X, ease(seg(t, 16.5, 17.3))), G - P * y, 270, CL(t, 1) if mv else walk(t, 1.6, .8) if t < 17.3 else CL(t, 0), HE)
    tag(c, 'VENDER', 540, 1625, HE, seg(t, 20.3, 20.5) * (1 - seg(t, 21.2, 21.4)), 76); tag(c, '10 CLIENTES', 540, 1625, HE, seg(t, 22.48, 22.7) * (1 - seg(t, 23.6, 23.8)), 76)
    if 24.3 < t < 25.6: [coin(c, lerp(900, X + 60, ease(q)), lerp(1250, G - P * 5 - 130, ease(q)), 34, t * 8, (q > 0) * (1 - seg(q, .85, 1))) for i in range(5) for q in [seg(t, 24.35 + i * .13, 24.9 + i * .13)]]
    tag(c, '1 ANO', 540, 1625, GOLD, seg(t, 26.08, 26.3), 96)
def s5(c, t):
    floor(c, G); top = G - P * 6; k = seg(t, 27.9, 28.25); halo(c, 540, 950, 640, GOLD, .15 + .25 * k); escada(c, X, 6, {i: 1 for i in range(1, 7)}, t, mix(WHITE, GOLD, .7 * k)); line(c, [(X + 60, top), (X + 490, top)], GOLD, 16); loja(c, X + 320, top - 6, 1., k)
    fig(c, X, top, 270, UP if t > 28.1 else CL(t, 1), HE, lift=22 * abs(math.sin(t * 7)) * (t > 28.1)); burst(c, X + 200, top - 110, seg(t, 28.2, 28.9), GOLD, 42, 460, 12); fig(c, 890, G, 330, dict(STAND, head=-20, a1=62, e1=88), HIM, -1, 'sad'); tag(c, 'FIRME', X, 1625, GOLD, seg(t, 29.84, 30.05), 92)
def s6(c, t):
    floor(c, G); u = seg(t, 30.5, 32.6); x = lerp(330, 700, u); halo(c, x, 1280, 480, GOLD, .28); line(c, [(-20, G - 14), (x - 120, G - 14)], GOLD, 16); s = 1.25 + .05 * math.sin(t * 8); c.save(); c.translate(x, G); c.scale(s, 2.5 - s)
    line(c, [(-170, -26), (150, -26)], HE, 52); line(c, [(140, -30), (190, -150)], HE, 44); [(line(c, [(190, -150), (190 + d, -225)], HE, 11), circle(c, 190 + d, -232, 15, WHITE), circle(c, 194 + d, -232, 7, BLACK)) for d in (-24, 34)]
    circle(c, -20, -150, 128, (.16, .1, .04), 1); circle(c, -20, -150, 128, GOLD, 1, 15); line(c, [(-20 + r * math.cos(a), -150 + r * math.sin(a)) for j in range(60) for a in [j * .25] for r in [8 + j * 1.75]], GOLD, 13); c.restore(); tag(c, 'DEVAGAR E SEMPRE', 540, 1625, GOLD, seg(t, 31.5, 31.75), 72)
def s7(c, t):
    floor(c, G); halo(c, 540, 1250, 520, GOLD, .22); fig(c, 540, G, 470, dict(STAND, a1=62, e1=88, head=-4))
    for i, (s, x, y, q, d) in enumerate((('APRENDENDO?', 260, 930, 32.8, 1), ('TESTANDO?', 560, 780, 33.2, -1), ('GUARDANDO?', 820, 930, 33.6, -1))): balloon(c, s, x, y + 7 * math.sin(t * 3 + i * 2), (HE, WHITE, GOLD)[i], seg(t, q, q + .25), 52, d)
    text(c, 'CONTA NOS COMENTÁRIOS', W/2, 1645, 46, WHITE, seg(t, 34.0, 34.3), 'ExtraBold')
def draw(c, T):
    t = old(T); bgfill(c, mid=mix((.055, .055, .07), (.12, .03, .045), seg(t, 14.4, 15) * (t < E))); (s1 if t < B else s2 if t < C else s3 if t < E else s4 if t < F else s5 if t < I else s6 if t < J else s7)(c, t); dust(c, T, 36); draw_blocks(c, BL, T, 290, 84)
def audio(path):
    m = tempo.M(DUR, inv); m.kick(1.7, .5); m.bell(3.56, 784, .1); m.kick(3.56, .5); [(m.whoosh(q + .25, .5, .14), m.boom(z, .5)) for (q, _, _), z in zip(PU, (7.12, 8.64, 9.92))]; m.bell(12.6, 988, .13); m.kick(12.56, .6); [m.tick(13.6 + i * .09, .2) for i in range(9)]; m.whoosh(15.1, 1.2, .2); m.boom(15.84, 1.)
    [m.kick(q + .4, .4) for q, _ in DG]; [m.bell(q, 784 + 110 * i, .12) for i, q in enumerate((19.95, 21.95, 24.35))]; m.bell(26.1, 1175, .1); m.riser(28.2, .8, .12); m.boom(28.2, .9); m.bell(28.25, 784, .15); m.bell(29.85, 988, .1); m.kick(31.92, .5); [m.kick(q, .4) for q in (32.8, 33.2, 33.6)]; m.save(path, D + '/audio/escada.mp3', 1.)
