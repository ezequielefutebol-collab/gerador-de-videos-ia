"""A IDEIA NA GAVETA — narrado. Um esperou ficar perfeito; o outro fez torto e melhorou. Tempos em segundos da narração original."""
from naos import *
from aumento import HIM
from escada import HE
import tempo
R = .85; DUR = 41.0; WORDS = tempo.palavras('gaveta', R); old, inv = tempo.mapa([(0, 0), (60, 60)], R)
B, C, E, E2, F, I, J = 3.56, 11.8, 17.7, 20.04, 25.06, 28.25, 32.42
SHAKES = [(2.72, 18), (5.88, 14), (6.8, 14), (8.88, 14), (11.1, 28), (13.0, 16), (14.56, 22), (15.84, 20), (18.24, 18), (19.36, 18), (21.68, 20), (24.08, 32), (27.76, 16), (29.76, 20), (31.92, 28)]; FLASHES = [(2.72, .3), (11.1, .5), (C, .3), (21.68, .3), (24.08, .6), (F, .2), (31.92, .5)]
SHAKES = [(inv(q), a) for q, a in SHAKES]; FLASHES = [(inv(q), a) for q, a in FLASHES]
BL = blocks([(None, x) for x in ('Dois amigos, | a mesma +ideia:', 'vender | +camiseta.', 'O primeiro queria | tudo *perfeito.', 'Fez o +logo.', '*Refez o logo.', 'Mudou o nome | *três *vezes.', 'E guardou a ideia | *na *gaveta.', 'O segundo fez | +dez +camisetas.', 'Ficaram | *tortas.', 'Vendeu | +quatro.', 'E +ouviu | os clientes.', 'Arrumou | +a +gola.', 'Arrumou | +o +tamanho.', 'Na outra semana, | vendeu | +as +dez.', 'Em seis meses, | já eram | +trezentas.', 'E o *primeiro?', 'Ainda estava | escolhendo | *a *cor *do *logo.', '+Feito e torto, | dá pra +melhorar.', '*Perfeito na | gaveta, *não.', 'Qual +ideia está | na sua +gaveta?')], WORDS)
BL[0][0] = -1.; BL[0][2] = [[(w, ts - 3, q) for w, ts, q in r] for r in BL[0][2]]
def logo(c, x, y, s, v, rgb=GOLD):
    c.save(); c.translate(x, y); c.scale(s, s)
    if v == 0: circle(c, 0, 0, 44, rgb, 1, 11); circle(c, 0, 0, 16, rgb)
    elif v == 1: line(c, [(-46, 38), (0, -44), (46, 38)], rgb, 14, 1, True)
    else: c.rotate(math.pi / 4); rr(c, -36, -36, 72, 72, 8, None, rgb, 13); rr(c, -12, -12, 24, 24, 3, rgb)
    c.restore()
def camisa(c, x, y, s, rgb, k=1., rot=0., torto=0., gola=0., v=0, lrgb=WHITE, a=1.):
    """torto: 1 = costura torta; gola: 1 = gola torta."""
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); z = s * max(.01, back(k)); c.scale(z, z); q = torto
    P = [(-52, -112), (52, -112 + 10 * q), (124, -62 + 26 * q), (96, 6 + 34 * q), (70, -14), (74 + 16 * q, 118 - 26 * q), (-72 - 4 * q, 116 + 22 * q), (-70, -14), (-98, 4 - 24 * q), (-124, -62 - 14 * q)]
    c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); col(c, mix(rgb, BLACK, .45), a); c.fill_preserve(); col(c, rgb, a); c.set_line_width(9); c.set_line_join(1); c.stroke()
    line(c, [(-46, -110), (-20 + 34 * gola, -72 + 26 * gola), (20 + 30 * gola, -72 - 10 * gola), (46, -110 + 8 * gola)], WHITE, 9, a); logo(c, 0, 24, .62, v, lrgb); c.restore()
def movel(c, x, s, op):
    """cômoda de três gavetas; op abre a do meio."""
    c.save(); c.translate(x, G); c.scale(s, s); halo(c, 0, -230, 380, HIM, .18); rr(c, -200, -460, 400, 460, 14, (.07, .065, .08), WHITE, 9)
    for i in range(3):
        if i != 1: rr(c, -178, -438 + 142 * i, 356, 126, 10, (.11, .1, .12), GREY, 6); circle(c, 0, -375 + 142 * i, 13, WHITE)
    c.restore()
def frente(c, x, s, op):
    c.save(); c.translate(x, G); c.scale(s, s); z = 1 + .1 * op; d = 74 * op
    if op > 0: rr(c, -178, -296, 356, 126, 10, (.015, .015, .02), GREY, 5)
    return d, z
def painel(c, d, z): rr(c, -178 * z, -296 + d, 356 * z, 126 * z, 10, (.13, .115, .14), HIM, 7); circle(c, 0, -233 + d + 6 * (z - 1) * 10, 15, HIM); c.restore()
def gaveta(c, x, s, op, cam=None, rgb=GOLD):
    """cam: altura da camiseta acima da gaveta (0 = dentro)."""
    movel(c, x, s, op); d, z = frente(c, x, s, op)
    if cam is not None and op > .03: c.save(); c.rectangle(-400, -1400, 800, 1400 - 250 + d); c.clip(); camisa(c, 0, -250 + d - cam, .95, rgb, 1, .04); c.restore()
    painel(c, d, z)
def s1(c, t):
    floor(c, G); k = seg(t, 2.72, 2.98)
    for x, rgb, d in ((250, HIM, 1), (830, HE, -1)): fig(c, x, G, 430, blend(dict(STAND, a1=62, e1=88, head=-6), dict(STAND, a1=128, e1=14), ease(seg(t, 2.6, 2.9))), rgb, d, lift=16 * abs(math.sin(t * 6 + x)) * (t > 2.7))
    y = 960 + 8 * math.sin(t * 3); halo(c, 540, y, 420, GOLD, .25 + .15 * k); bulb(c, 540, y, 95, 1, t) if k <= 0 else None; camisa(c, 540, y, 1.55, GOLD, k); [circle(c, 540 + d * (150 + 50 * i), 1120 + 42 * i, 17 - 4 * i, GOLD) for d in (-1, 1) for i in range(2)]
def s2(c, t):
    floor(c, G); g = t > 9.86; halo(c, 680, 1150, 520, HIM, .18)
    if not g:
        v = 0 if t < 6.8 else 1 if t < 8.0 else 2; q = max(0, 1 - abs(t - [5.88, 6.8, 8.0][v]) * 5) if t > 5.7 else 0; k = seg(t, 3.7, 3.95); rr(c, 440, 790, 500, 560, 22, (.05, .05, .07), WHITE, 9); line(c, [(520, 1355), (470, G)], WHITE, 12); line(c, [(860, 1355), (910, G)], WHITE, 12)
        if t > 5.88: logo(c, 690, 985, 2.3 + .7 * q, v, (GOLD, BLUE, HIM)[v])
        else: [line(c, [(560 + 30 * i, 880), (560 + 30 * i, 1090)], DIM, 3) for i in range(10)]
        n = 0 if t < 8.72 else 1 if t < 9.0 else 2 if t < 9.3 else 3; text(c, ('NOME?', 'NOME 1', 'NOME 2', 'NOME 3')[n], 690, 1265, 88, WHITE if n < 1 else RED); cross(c, 850, 870, 40, seg(t, 6.5, 6.75) * (t < 6.8) + seg(t, 7.75, 7.95) * (6.8 < t < 8.0), RED, 16)
        fig(c, 240, G, 470, dict(STAND, a1=100 + 16 * math.sin(t * 15) * (t > 5.8), e1=14, lean=3), HIM); tag(c, 'AINDA NÃO ESTÁ PERFEITO', 540, 1625, RED, seg(t, 6.9, 7.15), 56)
    else:
        op = eout(seg(t, 9.9, 10.2)) * (1 - ease(seg(t, 10.95, 11.12))); cam = lerp(330, 0, ease(seg(t, 10.3, 10.9))); gaveta(c, 690, 1.15, op, cam); h = ease(seg(t, 10.9, 11.1)) * (1 - seg(t, 11.3, 11.5)); fig(c, 260, G, 470, blend(blend(dict(STAND, a1=112, e1=12, lean=4), dict(STAND, a1=78, e1=10, lean=12), h), STAND, seg(t, 11.3, 11.6)), HIM); tag(c, 'GUARDADA', 690, 1625, RED, seg(t, 11.12, 11.35), 80)
def grade(c, t, ini, torto, vend, tv, rgb):
    for i in range(10):
        x = 150 + 195 * (i % 5); y = 770 + 250 * (i // 5); k = seg(t, ini + i * .07, ini + .2 + i * .07); s = i < vend and t > tv + i * .05; camisa(c, x, y, .74, GREEN if s else rgb, k, (rnd(i, 3) - .5) * .5 * torto, torto, torto, 0)
        if s: check(c, x + 52, y + 62, 30, seg(t, tv + i * .05, tv + .2 + i * .05), GREEN, 14)
def s3(c, t):
    floor(c, G); tr = ease(seg(t, 14.5, 14.75)); halo(c, 540, 900, 600, HE, .16); grade(c, t, 12.75, tr, 4, 15.84, HE); o = seg(t, 16.3, 16.6); fig(c, 230, G, 330, blend(blend(dict(STAND, a1=140, e1=12), SAD, tr * (1 - seg(t, 15.7, 15.9))), dict(STAND, a1=60, e1=100, lean=8), o), HE, lift=14 * abs(math.sin(t * 7)) * (15.84 < t < 16.5))
    tag(c, 'VENDEU 4 DE 10', 540, 1625, GREEN, seg(t, 15.9, 16.12) * (1 - 0), 78)
    for x, rgb, s, q in ((590, (.75, .6, .95), 'GOLA TORTA', 16.64), (925, (.95, .7, .4), 'GRANDE!', 17.05)): a = seg(t, q - .2, q); fig(c, x, G, 250, dict(STAND, a1=70, e1=40), rgb, -1, a=a) if a > 0 else None; balloon(c, s, x - 50, 1165, rgb, seg(t, q, q + .22), 42, 0)
def s4(c, t):
    floor(c, G); g = 1 - ease(seg(t, 18.2, 18.45)); z = 1 - ease(seg(t, 19.3, 19.6)); halo(c, 640, 1050, 560, GOLD, .15 + .25 * (1 - z)); camisa(c, 650, 1040, lerp(1.9, 2.35, z), HE if z > .5 else GOLD, 1, .1 * z, z, g, 0)
    fig(c, 190, G, 430, dict(STAND, a1=104 + 14 * math.sin(t * 18), e1=12, lean=6), HE); tag(c, 'GOLA', 310, 1625, GREEN, seg(t, 18.24, 18.46), 76); tag(c, 'TAMANHO', 730, 1625, GREEN, seg(t, 19.36, 19.58), 76)
def s4b(c, t):
    floor(c, G); q = t > 22.3
    if not q: halo(c, 540, 900, 600, GREEN, .18); grade(c, t, 19.95, 0, 10, 21.5, HE); fig(c, 540, G, 330, UP if t > 21.6 else STAND, HE, lift=30 * abs(math.sin(t * 7)) * (t > 21.6)); tag(c, 'VENDEU 10 DE 10', 540, 1625, GREEN, seg(t, 21.68, 21.9), 78); return
    u = ease(seg(t, 22.6, 24.05)); n = int(lerp(10, 300, u)); m = min(6, 1 + int(u * 5.99)); halo(c, 660, 1150, 620, GOLD, .15 + .3 * u); tag(c, f'MÊS {m}', 250, 800, WHITE, seg(t, 22.5, 22.7), 72)
    for i in range(18):
        a = seg(u * 18, i, i + 1)
        if a > 0: x = 430 + 112 * (i % 5) + 56 * ((i // 5) % 2); y = G - 104 * (i // 5) - 300 * (1 - a) ** 2; rr(c, x, y - 100, 108, 100, 8, (.3, .2, .1), GOLD, 6, a); camisa(c, x + 54, y - 48, .28, WHITE, a)
    fig(c, 240, G, 430, UP if t > 24.05 else dict(STAND, a1=100, e1=20, lean=4), HE, lift=30 * abs(math.sin(t * 7)) * (t > 24.05)); tag(c, f'{n} VENDIDAS', 540, 1625, GOLD, 1 + 0 * u if t < 24.08 else .6 + .4 * seg(t, 24.08, 24.3), 96)
def s5(c, t):
    floor(c, G); halo(c, 680, 1000, 500, HIM, .2); cs = (GOLD, BLUE, HIM, GREEN, (.75, .5, .95), WHITE); i = int(max(0, t - 25.9) * 4.2) % 6; rr(c, 440, 760, 500, 480, 22, (.05, .05, .07), WHITE, 9); logo(c, 690, 1000, 2.9, 2, cs[i]); line(c, [(520, 1245), (470, G)], WHITE, 12); line(c, [(860, 1245), (910, G)], WHITE, 12)
    for j, q in enumerate(cs): circle(c, 480 + 84 * j, 1330, 32 + 10 * (j == i), q); circle(c, 480 + 84 * j, 1330, 46, WHITE, 1, 6) if j == i else None
    fig(c, 230, G, 470, dict(STAND, a1=62, e1=100, head=-6 + 4 * math.sin(t * 4)), HIM); tag(c, '0 VENDIDAS', 540, 1625, RED, seg(t, 26.7, 26.95), 96)
def s6(c, t):
    floor(c, G); line(c, [(540, 700), (540, G)], DIM, 6); z = 1 - ease(seg(t, 29.7, 30.0)); halo(c, 270, 1080, 360, GREEN, .15 + .2 * (1 - z)); camisa(c, 270, 1060, 1.35, HE if z > .5 else GREEN, 1, .16 * z, z, z); text(c, 'FEITO', 270, 1340, 76, HE); text(c, 'DÁ PRA MELHORAR', 270, 1420, 50, GREEN, seg(t, 29.76, 30.0), maxw=470); k = seg(t, 30.3, 30.55)
    if k > 0: c.save(); c.translate(0, 300 * (1 - eout(k)) * 0); gaveta(c, 810, .98, 0); c.restore(); text(c, 'PERFEITO', 810, 975, 76, HIM, k); cross(c, 810, 1270, 120, seg(t, 31.92, 32.15), RED, 30)
def s7(c, t):
    floor(c, G); op = eout(seg(t, 33.5, 33.9)); gaveta(c, 720, 1.15, op); fig(c, 270, G, 470, dict(STAND, a1=62, e1=88, head=4, lean=4)); k = back(seg(t, 33.7, 34.0)) if t > 33.7 else 0
    if k > 0: halo(c, 720, 860, 300, GOLD, .4); text(c, '?', 720, 965 + 8 * math.sin(t * 4), 300 * k, GOLD)
    text(c, 'CONTA NOS COMENTÁRIOS', W/2, 1645, 46, WHITE, seg(t, 33.9, 34.2), 'ExtraBold')
def draw(c, T):
    t = old(T); bgfill(c, mid=mix((.05, .055, .07), (.11, .035, .045), max(seg(t, 11, 11.3) * (t < C), seg(t, 26.6, 27) * (t < I)))); (s1 if t < B else s2 if t < C else s3 if t < E else s4 if t < E2 else s4b if t < F else s5 if t < I else s6 if t < J else s7)(c, t); dust(c, T, 36); draw_blocks(c, BL, T, 290, 84)
def audio(path):
    m = tempo.M(DUR, inv); m.bell(.1, 988, .1); m.boom(2.72, .6); [m.kick(q, .5) for q in (5.88, 6.8, 8.08)]; [m.tick(q, .3) for q in (8.72, 9.0, 9.3)]; m.whoosh(10.3, .5, .14); m.boom(11.1, .95); [m.tick(12.75 + .07 * i, .22) for i in range(10)]; m.boom(14.56, .6); [m.bell(15.84 + .07 * i, 880 + 90 * i, .09) for i in range(4)]; m.kick(16.64, .5); m.kick(17.04, .5); m.bell(18.24, 988, .13); m.bell(19.36, 1175, .13)
    [m.bell(21.5 + .05 * i, 784 + 60 * i, .06) for i in range(10)]; m.kick(21.68, .6); m.riser(22.6, 1.4, .14); m.boom(24.08, .9); m.bell(24.1, 1175, .13); [m.tick(25.9 + i * .238, .22) for i in range(10)]; m.boom(26.75, .6); m.bell(29.76, 1175, .13); m.whoosh(30.25, .4, .14); m.boom(31.92, .9); m.kick(33.6, .5); m.bell(33.75, 988, .13); m.save(path, D + '/audio/gaveta.mp3', 1.)
from ordem import GREEN
from tempo import D
