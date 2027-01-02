"""O CURSO NÚMERO DEZ — narrado. Ele sabia tudo; ela sabia fazer. Tempos em segundos da narração original."""
from naos import *
from aumento import HIM
from ordem import GREEN
import tempo
from tempo import D
R = .82; DUR = 38.9; WORDS = tempo.palavras('curso', R); old, inv = tempo.mapa([(0, 0), (60, 60)], R)
B, C, C2, E, F, I, J = 5.55, 10.18, 13.06, 15.16, 21.98, 24.66, 28.18; ELA = (.98, .7, .85); MANO = (.6, .86, 1)
SHAKES = [(.72, 14), (2.4, 18), (4.32, 26), (6.9, 14), (9.52, 28), (11.28, 18), (12.1, 16), (14.3, 16), (15.68, 26), (17.92, 18), (20.8, 24), (22.72, 18), (24.04, 24), (26.9, 14), (27.5, 22), (30.1, 16)]; FLASHES = [(2.4, .3), (4.32, .4), (9.52, .5), (C, .2), (15.68, .4), (18.0, .3), (20.8, .5), (24.04, .5)]
SHAKES = [(inv(q), a) for q, a in SHAKES]; FLASHES = [(inv(q), a) for q, a in FLASHES]
BL = blocks([(None, x) for x in ('Ele fez | +nove +cursos.', '+Nove certificados | na parede.', 'E *nenhum | *cliente.', 'Sempre faltava | só *mais *um.', 'Aí, ele comprou | o curso | *número *dez.', 'A amiga dele | fez +só +um.', 'De +cortar | cabelo.', 'No +mesmo +dia, | cortou o do irmão.', 'Ficou | *torto.', 'No corte | número +dez, | já ficou +bom.', 'No corte | número +cem, | tinha +fila na porta.', 'Ele *sabia | tudo.', 'Ela sabia | +fazer.', 'O curso mostra | o +caminho.', 'Mas quem +anda | é +você.', 'O que você já | +aprendeu,', 'e ainda | *não *usou?')], WORDS)
BL[0][0] = -1.; BL[0][2] = [[(w, ts - 3, q) for w, ts, q in r] for r in BL[0][2]]
def cert(c, x, y, s, k, n='', rgb=GOLD, rot=0.):
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); z = s * max(.01, back(k)); c.scale(z, z); rr(c, -100, -72, 200, 144, 8, (.17, .15, .1), rgb, 8); text(c, 'CURSO', 0, -26, 34, WHITE); text(c, str(n), 0, 38, 66, rgb); circle(c, 72, 46, 21, RED); line(c, [(62, 60), (56, 88)], RED, 9); line(c, [(82, 60), (88, 88)], RED, 9); c.restore()
def tesoura(c, x, y, s, a, t=0., rgb=WHITE):
    o = .28 + .2 * math.sin(t); c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s)
    for d in (-1, 1): c.save(); c.rotate(d * o); line(c, [(0, 30), (0, -130)], rgb, 15); circle(c, 0, 62, 30, ELA, 1, 13); c.restore()
    circle(c, 0, 0, 9, BLACK); c.restore()
def cabeca(c, x, y, r, modo, t, rgb=MANO):
    """modo: 0 cabeludo, 1 torto, 2 bom"""
    halo(c, x, y, r * 2.2, rgb, .25); hc = (.42, .25, .12); c.new_path()
    if modo == 0: P = [(-1.18, .5), (-1.3, -.2), (-1.1, -.95), (-.6, -1.4), (-.1, -1.28), (.3, -1.5), (.8, -1.22), (1.2, -.75), (1.3, .1), (1.12, .55), (.9, -.25), (0, -.5), (-.9, -.2)]
    elif modo == 1: P = [(-1.12, .2), (-1.16, -.5), (-.85, -1.05), (-.5, -.95), (-.38, -1.55), (-.05, -1.02), (.22, -1.1), (.42, -1.75), (.66, -1.0), (1.08, -.62), (1.0, -.25), (.5, -.72), (-.2, -.35), (-.85, -.55)]
    else: P = [(-1.04, .05), (-1.06, -.45), (-.86, -1.05), (-.3, -1.38), (.45, -1.42), (.98, -1.1), (1.06, -.45), (1.02, .02), (.9, -.42), (.3, -.66), (-.4, -.62), (-.9, -.38)]
    line(c, [(x, y + r * .8), (x, y + r * 1.6)], rgb, r * .55); line(c, [(x - r * 1.3, y + r * 2.05), (x, y + r * 1.5), (x + r * 1.3, y + r * 2.05)], rgb, r * .55); circle(c, x, y, r, rgb); [(c.save(), c.translate(x + d * r * .36, y + r * .1), c.scale(.72, 1.15), circle(c, 0, 0, r * .15, BLACK), c.restore()) for d in (-1, 1)]
    line(c, [(x - r * .3, y + r * .62), (x, y + r * (.5 if modo == 1 else .74)), (x + r * .3, y + r * .62)], BLACK, r * .09); c.new_path(); [c.line_to(x + p * r, y + q * r) for p, q in P]; c.close_path(); col(c, hc); c.fill_preserve(); col(c, WHITE); c.set_line_width(7); c.set_line_join(1); c.stroke()
def coque(c, r, h): X, Y = r['head']; circle(c, X, Y - h * .135, h * .055, (.6, .3, .15)); circle(c, X, Y - h * .135, h * .055, WHITE, 1, 5)
def ela(c, x, h, p, d=1, **k): r = fig(c, x, G, h, p, ELA, d, **k); coque(c, r, h); return r
def parede(c, t, n0=.0, n=9, x0=520, y0=700, s=.92):
    for i in range(n): cert(c, x0 + 200 * (i % 3), y0 + 165 * (i // 3), s, seg(t, n0 + i * .13, n0 + .2 + i * .13), i + 1, rot=.03 * (-1) ** i)
def s1(c, t):
    floor(c, G); g = seg(t, 2.4, 2.7); halo(c, 720, 870, 520, GOLD, .12 + .2 * g); parede(c, t, -.35, 9); v = ease(seg(t, 4.3, 4.6)); fig(c, 240, G, 470, blend(dict(STAND, a1=52, e1=62, a2=-52, e2=-62, head=-8), SAD, v), HIM, eyes='ok' if v < .5 else 'sad', lift=16 * abs(math.sin(t * 6)) * (t < 2)); tag(c, '0 CLIENTES', 690, 1320, RED, seg(t, 4.32, 4.54), 96)
def s2(c, t):
    floor(c, G); parede(c, 9, 0, 9, 560, 690, .78); k = seg(t, 9.1, 9.5); halo(c, 740, 1290, 320, RED, .3 * k); balloon(c, 'SÓ MAIS UM...', 245, 960, HIM, seg(t, 6.6, 6.85) * (1 - seg(t, 9.0, 9.15)), 50, -0); pg = ease(seg(t, 8.2, 8.5))
    r = fig(c, 250, G, 430, blend(dict(STAND, a1=62, e1=88, head=-4), dict(STAND, a1=92, e1=10, lean=4), pg), HIM)
    if k <= 0 and pg > 0: [coin(c, lerp(r['h1'][0], 740, q), lerp(r['h1'][1], 1290, q) - 120 * math.sin(3.14 * q), 34, t * 9 + i) for i in range(5) for q in [seg(t, 8.35 + i * .1, 8.9 + i * .1)] if 0 < q < 1]
    cert(c, 740, 1290, 1.75, k, 10, RED); tag(c, 'CONTINUA: 0 CLIENTES', 540, 1625, RED, seg(t, 9.6, 9.8), 70)
def s3(c, t):
    floor(c, G); halo(c, 680, 980, 480, ELA, .2); cert(c, 700, 930, 2.0, seg(t, 11.15, 11.4), 1, ELA, .03); w = ease(seg(t, 10.3, 10.7)); q = seg(t, 11.95, 12.2); ela(c, 270, 470, blend(dict(STAND, a1=128 + 20 * math.sin(t * 9), e1=16), dict(STAND, a1=92, e1=14, lean=3), q)); tesoura(c, 700, 1290, 1.25 * max(.01, back(q)), 1.0, t * 16) if q > 0 else None; tag(c, 'SÓ 1 CURSO', 540, 1625, ELA, seg(t, 11.5, 11.72), 84)
def s3b(c, t):
    floor(c, G); halo(c, 640, 1150, 460, MANO, .2); rr(c, 600, G - 200, 190, 200, 20, (.1, .1, .13), WHITE, 8); r = fig(c, 690, G - 110, 400, dict(SIT, lean=0, head=0, a1=30, e1=40, a2=26, e2=40), MANO); X, Y = r['head']; [circle(c, X + 30 * i - 45, Y - 42 - 12 * (i % 2), 30, (.42, .25, .12)) for i in range(4)]; circle(c, X - 52, Y - 8, 28, (.42, .25, .12))
    a = math.sin(t * 20); r = ela(c, 400, 470, dict(STAND, a1=112 + 6 * a, e1=10, lean=6)); tesoura(c, r['h1'][0] + 30, r['h1'][1] - 10, .62, 1.2, t * 30); [line(c, [(X + (rnd(i, 1) - .5) * 200, Y + ((t * 500 + rnd(i, 2) * 500) % 420)), (X + (rnd(i, 1) - .5) * 200 + 14, Y + 18 + ((t * 500 + rnd(i, 2) * 500) % 420))], (.5, .3, .15), 7) for i in range(12)] if t > 14.1 else None; tag(c, 'NO MESMO DIA', 540, 1625, GOLD, seg(t, 13.68, 13.9), 84)
def s4(c, t):
    floor(c, G)
    if t < 18.82:
        m = 1 if t < 17.5 else 2; cabeca(c, 560, 1010, 190, 0 if t < 15.5 else m, t); k = 1 + .5 * max(0, 1 - abs(t - 17.5) * 5); n = 1 if t < 16.5 else int(lerp(1, 10, seg(t, 16.5, 17.3))); tag(c, f'CORTE Nº {n}', 540, 1625, RED if n < 10 else GREEN, 1, 84 * 1)
        if 16.4 < t < 17.5 or t < 15.5: tesoura(c, 850 + 20 * math.sin(t * 12), 860, 1.05, -.9, t * 28)
        cross(c, 880, 1000, 70, seg(t, 15.68, 15.9) * (t < 16.35), RED, 24); check(c, 880, 1000, 80, seg(t, 17.92, 18.2), GREEN, 26); return
    n = int(lerp(10, 100, seg(t, 18.9, 19.95))); halo(c, 240, 1150, 420, ELA, .22); rr(c, 40, 850, 380, 650, 10, (.07, .065, .08), ELA, 8); rr(c, 60, 870, 340, 96, 14, (.04, .04, .06), ELA, 6); text(c, 'SALÃO', 230, 945, 76, ELA); ela(c, 190, 370, UP if t > 20.8 else dict(STAND, a1=100, e1=20), lift=20 * abs(math.sin(t * 7)) * (t > 20.8)); cs = (MANO, (.95, .7, .4), (.75, .6, .95), GREEN, WHITE)
    for i in range(5): q = eout(seg(t, 20.2 + i * .13, 20.75 + i * .13)); fig(c, lerp(1250, 480 + 130 * i, q), G, 320, walk(t, 2) if q < .98 else STAND, cs[i], -1, lift=8 * abs(math.sin(t * 5 + i)) * (q >= .98)) if q > 0 else None
    tag(c, f'CORTE Nº {n}', 540, 1625, GOLD, 1 if t < 19.95 else .6 + .4 * seg(t, 19.95, 20.15), 96); tag(c, 'FILA NA PORTA', 740, 1020, GOLD, seg(t, 20.95, 21.15), 62)
def s5(c, t):
    floor(c, G); line(c, [(540, 700), (540, G)], DIM, 6); [cert(c, 130 + 140 * (i % 3), 800 + 112 * (i // 3), .6, 1, i + 1) for i in range(9)]; fig(c, 270, G, 360, dict(STAND, a1=62, e1=88), HIM); tag(c, 'SABE', 270, 1625, HIM, seg(t, 22.3, 22.5), 84); k = seg(t, 23.4, 23.65)
    if k > 0: halo(c, 810, 1150, 400, GOLD, .3); tesoura(c, 810, 930, 1.3 * max(.01, back(k)), .5, t * 14); ela(c, 810, 360, UP, -1, lift=22 * abs(math.sin(t * 7))); [coin(c, 640 + 85 * i, 760 + (t * 420 + 300 * rnd(i, 6)) % 700, 26, t * 6 + i, .7) for i in range(5)]; tag(c, 'FAZ', 810, 1625, GOLD, seg(t, 24.04, 24.26), 84)
def s6(c, t):
    floor(c, G); cm = seg(t, 25.5, 26.3); P = [(lerp(150, 930, u), G - 30 - 470 * u * u * (3 - 2 * u)) for u in [i / 40 for i in range(41)]]; n = max(2, int(41 * cm)); halo(c, 930, 950, 380, GOLD, .35 * cm); line(c, P, DIM, 74, .55); line(c, P[:n], GOLD, 12) if cm > 0 else None
    if cm >= 1: line(c, [(930, 1000), (930, 790)], WHITE, 12); c.new_path(); [c.line_to(*q) for q in ((930, 790), (1030, 830), (930, 870))]; c.close_path(); col(c, GOLD); c.fill()
    cert(c, 270, 930, 1.35, seg(t, 24.7, 24.95), 1); u = ease(seg(t, 26.8, 28.05)) * .9; x = lerp(150, 930, u); y = G - 30 - 470 * u * u * (3 - 2 * u); fig(c, x, y - 24, 330, walk(t, 2.2) if 0 < u < .9 else STAND, WHITE)
def s7(c, t):
    floor(c, G); halo(c, 540, 1250, 520, GOLD, .22); fig(c, 540, G, 470, dict(STAND, a1=62, e1=88, head=4)); cert(c, 250, 940 + 7 * math.sin(t * 3), 1.25, seg(t, 28.96, 29.2), '?', GOLD, -.06); cert(c, 830, 940 + 7 * math.sin(t * 3 + 2), 1.25, seg(t, 29.2, 29.45), '?', GOLD, .06); tag(c, 'PARADO', 250, 1100, RED, seg(t, 30.05, 30.25), 52); tag(c, 'PARADO', 830, 1100, RED, seg(t, 30.15, 30.35), 52); text(c, 'CONTA NOS COMENTÁRIOS', W/2, 1645, 46, WHITE, seg(t, 30.1, 30.4), 'ExtraBold')
def draw(c, T):
    t = old(T); bgfill(c, mid=mix((.05, .055, .07), (.11, .035, .045), max(seg(t, 4.3, 4.6) * (t < B), seg(t, 9.4, 9.8) * (t < C)))); (s1 if t < B else s2 if t < C else s3 if t < C2 else s3b if t < E else s4 if t < F else s5 if t < I else s6 if t < J else s7)(c, t); dust(c, T, 36); draw_blocks(c, BL, T, 290, 84)
def audio(path):
    m = tempo.M(DUR, inv); [m.tick(.1 + .13 * i, .28) for i in range(9)]; m.kick(2.4, .6); m.boom(4.32, .9); m.kick(6.7, .5); m.whoosh(8.4, .6, .14); m.boom(9.52, .95); m.bell(11.28, 988, .13); m.kick(12.1, .5); [m.tick(14.1 + i * .12, .3) for i in range(9)]; m.boom(15.68, .8); [m.tick(16.5 + i * .09, .25) for i in range(9)]; m.bell(17.92, 1175, .14); m.riser(18.9, 1.0, .13); m.kick(19.95, .6); m.boom(20.8, .8); m.bell(20.95, 988, .12)
    m.kick(22.3, .6); m.boom(24.04, .8); m.bell(24.06, 1175, .13); m.whoosh(25.5, .7, .15); [m.kick(26.85 + i * .23, .35) for i in range(5)]; m.bell(28.0, 1175, .12); m.kick(28.96, .5); m.boom(30.1, .7); m.save(path, D + '/audio/curso.mp3', 1.)
