"""A ORDEM — narrado. Mesmo salário, outra ordem: guardar primeiro. Cada nota vale R$ 300. Tempos em segundos da narração original."""
from naos import *
from gratis import folha
import tempo
R = .9; DUR = 41.9; WORDS = tempo.palavras('ordem', R); old, inv = tempo.mapa([(0, 0), (60, 60)], R)
B, C, E, F = 10.46, 20.6, 28.08, 34.78; GREEN = (.35, .85, .55)
SHAKES = [(1.92, 20), (4.88, 14), (6.32, 14), (9.68, 28), (12.16, 24), (15.2, 26), (26.08, 34), (30.8, 26), (33.68, 18), (35.6, 16), (36.56, 24)]; FLASHES = [(1.92, .3), (9.68, .4), (B, .2), (12.16, .4), (15.2, .5), (C, .2), (26.08, .8), (E, .2), (30.8, .4), (F, .3)]
SHAKES = [(inv(q), a) for q, a in SHAKES]; FLASHES = [(inv(q), a) for q, a in FLASHES]
BL = blocks([(None, x) for x in ('Todo dia cinco, | o salário dele +caía.', '+Três +mil | +reais.', 'Ele pagava | as contas.', 'Depois, | *gastava.', 'E guardava | o que sobrasse.', 'Só que | *nunca *sobrava.', 'Um dia, ele mudou | só +a +ordem.', 'O salário | caiu.', 'Primeiro, ele | separou +trezentos.', 'Como se fosse | uma conta.', 'A conta | +dele +mesmo.', 'Depois, viveu | com o resto.', 'No primeiro mês, | *apertou.', 'No terceiro, ele | +nem +sentia mais.', 'Em um ano: | +três +mil +e | +seiscentos +reais.',
    'O salário | era o mesmo.', 'O que mudou | foi +a +ordem.', 'Quem guarda só | o que *sobra,', 'quase nunca | *guarda.', 'Você se paga | +primeiro,', 'ou por | *último?')], WORDS)
BL[0][0] = -1.; BL[0][2] = [[(w, ts - 3, q) for w, ts, q in r] for r in BL[0][2]]
def nota(c, x, y, s=1., rgb=GREEN, a=1., rot=0., v='300'):
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rr(c, -56, -30, 112, 60, 9, mix(rgb, BLACK, .5), rgb, 5, a); text(c, v, 0, 14, 40, WHITE, a); c.restore()
def caixa(c, x, nome, rgb, on, valor, ka=1.):
    halo(c, x, G - 170, 260, rgb, .28 * on); rr(c, x - 125, G - 420, 250, 420, 18, (.055, .055, .075), mix(DIM, rgb, .35 + .65 * on), 7); text(c, nome, x, G - 446, 44, rgb, .55 + .45 * on)
    if ka > 0: tag(c, valor, x, 1605, rgb, ka, 43)
def cofres(c, t, novo):
    """novo=False: contas, gastos, guardar. novo=True: guardar vai para a frente da fila."""
    floor(c, G); q = ease(seg(t, 11.5, 12.2)) if novo else 0; xs = [lerp(410, 660, q), lerp(660, 910, q), lerp(910, 410, q)]; cai = 13.28 if novo else 1.92
    plano = [(2, 1, 15.2)] + [(0, 7, 19.0)] + [(1, 2, 19.8)] if novo else [(0, 7, 4.6), (1, 3, 6.32)]
    val = [('R$ 2.100', 19.6 if novo else 5.2), ('R$ 600' if novo else 'R$ 900', 20.0 if novo else 6.8), ('R$ 300', 15.7) if novo else ('R$ 0', 9.68)]
    at = [t > plano[1 if novo else 0][2], t > plano[2 if novo else 1][2], (t > 11.4 if novo else t > 7.2)]; cores = [BLUE, HIMC, GOLD if novo or t < 9.68 else RED]
    lift = -150 * math.sin(math.pi * q)
    for i in (0, 1, 2):
        c.save(); c.translate(0, lift if i == 2 else 0); caixa(c, xs[i], ('CONTAS', 'GASTOS', 'GUARDAR')[i], cores[i], float(at[i]), val[i][0], seg(t, val[i][1], val[i][1] + .22)); c.restore()
    if novo: tag(c, '1º', xs[2], G - 545 + lift * .2, GOLD, seg(t, 12.16, 12.4), 60) if t < 13.2 else None
    if not novo and t > 9.4: cross(c, xs[2], G - 200, 70, seg(t, 9.68, 9.95))
    n = 0
    for b, qt, t0 in plano:
        for j in range(qt):
            i = n; n += 1; hx, hy = 420 + (i % 5) * 122, 745 + 72 * (i // 5); ini = cai + i * .05; y0 = hy - 900 * (1 - eout(seg(t, ini - .35, ini)))
            k = ease(seg(t, t0 + j * .07, t0 + j * .07 + .4)); tx, ty = xs[b], G - 40 - 52 * j
            if t > ini - .35: nota(c, lerp(hx, tx, k), lerp(y0, ty, k) - 90 * math.sin(k * 3.14), 1 + (.3 * math.sin(k * 3.14)), GOLD if novo and b == 2 else GREEN, 1, .25 * math.sin(k * 6.28))
    if novo and t > 16.8: check(c, xs[2], G - 200, 60, seg(t, 16.8, 17.1), GOLD, 20)
    if novo: burst(c, xs[2], G - 100, seg(t, 15.55, 16.2), GOLD, 30, 320, 10)
    p = STAND
    if not novo: p = blend(blend(p, dict(STAND, a1=100, e1=14, lean=3), ease(seg(t, 4.3, 4.6)) * (1 - ease(seg(t, 7.2, 7.6)))), SAD, ease(seg(t, 9.4, 9.8)))
    else: p = blend(p, dict(STAND, a1=104, e1=14, lean=3), ease(seg(t, 11.3, 11.6)) * (1 - ease(seg(t, 17.6, 18))))
    fig(c, 130, G, 390, p, eyes='sad' if not novo and t > 9.5 else 'ok')
    if not novo: folha(c, 165, 890, .72, 'DIA', '5', RED, 1)
HIMC = (1, .45, .5)
def s3(c, t):  # escada de 12 meses
    k = float(np.interp(t, [20.6, 21.2, 22.6, 23.0, 25.1, 26.6], [.6, 1, 1, 3, 3, 12])); n = int(k + .02); floor(c, G); halo(c, 760, 1150, 620, GOLD, .08 + .25 * seg(t, 25.2, 26.6))
    for i in range(12):
        z = seg(k, i + .2, i + 1.); h = 41 * (i + 1); x = 110 + i * 74; rr(c, x, G - h * max(.02, back(z)), 70, h * max(.02, back(z)), 6, mix((.07, .07, .09), GOLD, .85 * z), mix(DIM, GOLD, z), 4)
        if z > .5: text(c, str(i + 1), x + 35, G - 14, 34, BLACK)
    f = k - 1; x = 145 + 74 * max(0, f); y = G - 41 * k; mv = 23.0 > t > 22.6 or 25.1 < t < 26.6
    p = walk(t, 3, .8) if mv else dict(SAD, a1=20) if t < 22.6 else dict(STAND, a1=128, e1=14, a2=-128, e2=-14) if t > 26.6 else STAND
    fig(c, max(145, x), y, 300, p, mix(WHITE, GOLD, .4 * (t > 26.6)), eyes='sad' if t < 22.6 else 'ok', lift=26 * abs(math.sin(t * 7)) * (t > 26.6)); burst(c, 950, 900, seg(t, 26.6, 27.4), GOLD, 40, 420, 12)
    v = 300 * max(1, n); s = f'{v // 1000}.{v % 1000:03d}' if v > 999 else str(v); tag(c, f'MÊS {max(1, n)}: R$ {s}', 540, 1625, GOLD if t > 22.6 else RED, seg(t, 21.0, 21.25), 74)
def s4(c, t):
    floor(c, G); line(c, [(540, 700), (540, G)], DIM, 6); ord_ = seg(t, 30.4, 30.8); neg = seg(t, 32.56, 32.9)
    for x, tit, rgb, L, res in ((270, 'ANTES', RED, ('CONTAS', 'GASTOS', 'GUARDAR'), 'R$ 0'), (810, 'DEPOIS', GOLD, ('GUARDAR', 'CONTAS', 'GASTOS'), 'R$ 3.600')):
        text(c, tit, x, 760, 68, rgb); k = seg(t, 28.32, 28.6); rr(c, x - 215, 795, 430, 96, 18, mix(GREEN, BLACK, .6), GREEN, 6, k); text(c, 'R$ 3.000 / MÊS', x, 860, 48, WHITE, k)
        for i, nm in enumerate(L):
            y = 1000 + i * 135; q = seg(t, 29.6 + i * .25, 29.85 + i * .25); hi = nm == 'GUARDAR'; w = rgb if hi else GREY; e = 1 + .06 * hi * math.sin(math.pi * ord_)
            if q > 0: c.save(); c.translate(x + (1 - eout(q)) * (-1 if x < 540 else 1) * 500, y); c.scale(e, e); rr(c, -215, -54, 430, 108, 18, mix((.06, .06, .08), rgb, .28 * hi * max(ord_, .3)), w, 7 if hi else 4); text(c, f'{i+1}º', -150, 20, 54, w); text(c, nm, 45, 18, 50, WHITE if hi else GREY); c.restore()
        if x < 540: cross(c, 270, 1270, 58, neg, RED, 18)
        tag(c, res, x, 1440, rgb, seg(t, 33.2 if x < 540 else 31.2, 33.45 if x < 540 else 31.45), 64)
def s5(c, t):  # a fila de quem recebe
    floor(c, G); a, b = seg(t, 35.6, 35.85), seg(t, 36.5, 36.75); halo(c, 850, 1250, 420, GOLD, .35 * a * (1 - .7 * b)); halo(c, 190, 1250, 420, RED, .35 * b)
    for x, nm, w in ((400, 'GASTOS', (.45, .47, .54)), (620, 'CONTAS', (.45, .47, .54))): fig(c, x, G, 380, STAND, w); text(c, nm, x, G - 425, 42, GREY, 1, 'ExtraBold')
    rr(c, 745, G - 90, 210, 90, 10, (.08, .08, .1), GOLD, 7); text(c, '1º', 850, G - 24, 60, GOLD)
    if a > 0: fig(c, 850, G - 90, 430, dict(STAND, a1=48, e1=-96, a2=-48, e2=96, lean=-4), GOLD, a=a * (1 - .65 * b)); text(c, 'VOCÊ?', 850, G - 570, 66, GOLD, a * (1 - .65 * b))
    if b > 0: fig(c, 180, G, 430, SAD, RED, eyes='sad', a=b); text(c, 'VOCÊ?', 180, G - 475, 66, RED, b)
    text(c, 'CONTA NOS COMENTÁRIOS', W/2, 1645, 46, WHITE, seg(t, 36.8, 37.1), 'ExtraBold')
def draw(c, T):
    t = old(T); bgfill(c, mid=mix(mix((.05, .052, .068), (.11, .03, .045), seg(t, 9.5, 9.8) * (t < B)), (.09, .07, .03), seg(t, 25.4, 26.4) * (t < E))); (cofres(c, t, t >= B) if t < C else (s3 if t < E else s4 if t < F else s5)(c, t)); dust(c, T, 36); draw_blocks(c, BL, T, 290, 86)
def audio(path):
    m = tempo.M(DUR, inv); m.kick(1.92, .6); [m.bell(1.95 + i * .05, 1100 + 40 * i, .04) for i in range(10)]; [m.tick(4.6 + i * .07, .16) for i in range(7)]; [m.tick(6.32 + i * .07, .16) for i in range(3)]; m.boom(9.68, .8); m.whoosh(11.85, .7, .14); m.kick(12.16, .7); [m.bell(13.3 + i * .05, 1100 + 40 * i, .04) for i in range(10)]
    m.whoosh(15.4, .4, .12); m.kick(15.55, .8); m.bell(15.6, 988, .14); m.bell(16.85, 1175, .08); [m.tick(19 + i * .09, .15) for i in range(9)]; m.kick(21.2, .4); m.kick(22.9, .5); [m.kick(25.2 + i * .15, .4) for i in range(9)]; m.riser(26.6, 1.2, .12); m.boom(26.6, .9); m.bell(26.65, 784, .15)
    [m.kick(29.6 + i * .25, .4) for i in range(3)]; m.boom(30.8, .6); m.boom(33.2, .5); m.bell(35.6, 988, .12); m.boom(36.5, .7); m.save(path, D + '/audio/ordem.mp3', 1.)
