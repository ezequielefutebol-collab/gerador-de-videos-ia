"""OS DOIS MECÂNICOS — narrado. Um ganhou uma venda; o outro, um cliente. Tempos das cenas em segundos da narração original."""
from naos import *
from aumento import HIM
import tempo, cairo
R = .88; DUR = 41.3; WORDS = tempo.palavras('mecanico', R); old, inv = tempo.mapa([(0, 0), (60, 60)], R)
B, C, E, F, I = 2.6, 13.1, 22.96, 29.84, 32.88; HE = (.6, .86, 1); CARRO = (.35, .72, .5)
SHAKES = [(.4, 14), (4.76, 14), (7.44, 12), (7.64, 12), (7.84, 12), (8.88, 26), (12.44, 20), (18.32, 20), (20, 16), (23.76, 16), (25.08, 12), (25.76, 12), (26.72, 12), (28.72, 32), (32.28, 26)]; FLASHES = [(B, .2), (8.88, .4), (C, .3), (18.32, .3), (E, .2), (28.72, .6), (F, .2), (32.28, .5)]
SHAKES = [(inv(q), a) for q, a in SHAKES]; FLASHES = [(inv(q), a) for q, a in FLASHES]
BL = blocks([(None, x) for x in ('Dois +mecânicos, | na mesma rua.', 'No primeiro, chegou | um carro | fazendo *barulho.', 'Ele nem | olhou direito.', 'Trocou | *três *peças.', 'Cobrou | *seiscentos *reais.', 'O cliente | pagou.', 'E *nunca | *mais *voltou.', 'No segundo, chegou | um carro com o | mesmo *barulho.', 'Ele olhou | +com +calma.', 'Era só um | +parafuso solto.', 'Cobrou | +vinte +reais.', 'Parecia ter | *perdido *dinheiro.', 'Só que o cliente | +voltou.', 'E trouxe | +o +irmão.', 'A | +vizinha.', 'O | +chefe.', 'Em um ano, foram | +trinta +carros.',
    'Um ganhou | uma *venda.', 'O outro ganhou | um +cliente.', 'Qual lugar | você +sempre +volta,', 'e por | +quê?')], WORDS)
BL[0][0] = -1.; BL[0][2] = [[(w, ts - 3, q) for w, ts, q in r] for r in BL[0][2]]
def oficina(c, x, s, rgb, nome):
    c.save(); c.translate(x, G); c.scale(s, s); halo(c, 0, -300, 460, rgb, .2); rr(c, -230, -600, 460, 600, 10, (.065, .065, .085), rgb, 8); rr(c, -200, -575, 400, 100, 14, (.04, .04, .06), rgb, 6); text(c, nome, 0, -502, 70, rgb, 1, 'Black', .5, 360)
    for i in range(4): line(c, [(-190, -440 + i * 30), (190, -440 + i * 30)], mix(rgb, BLACK, .55), 7)
    c.restore()
def mec(c, x, h, pose, rgb, dir=-1, eyes='ok', lift=0):
    r = fig(c, x, G, h, pose, rgb, dir, eyes, lift=lift); X, Y = r['head']; q = h * .112; c.save(); c.translate(X, Y); c.scale(dir, 1); c.new_path(); c.arc(0, -q * .18, q * 1.02, math.pi, 2 * math.pi); c.close_path(); col(c, mix(rgb, BLACK, .5)); c.fill_preserve(); col(c, WHITE); c.set_line_width(4); c.stroke(); line(c, [(q * .5, -q * .2), (q * 1.65, -q * .2)], WHITE, 9); c.restore(); return r
def carro(c, x, y, s, t, rgb, dir=1, roll=0., bar=0.):
    c.save(); c.translate(x + 5 * math.sin(t * 50) * bar, y - 4 * abs(math.sin(t * 38)) * bar); c.scale(dir, 1); car(c, 0, 0, s, .8, t, rgb, roll=roll); c.restore()
    if bar > 0:
        for i in range(3): a = -2.3 + i * .55; k = .5 + .5 * math.sin(t * 22 + i); line(c, [(x + s * 190 * math.cos(a) + 60, y - 150 * s + 150 * s * math.sin(a)), (x + s * (235 + 30 * k) * math.cos(a) + 60, y - 150 * s + s * (195 + 30 * k) * math.sin(a))], RED, 10, bar)
def engr(c, x, y, r, a, rgb, k=1.):
    if k <= 0: return
    c.save(); c.translate(x, y); z = max(.01, back(k)); c.scale(z, z); c.rotate(a); [line(c, [(0, 0), (r * 1.25 * math.cos(i * math.pi / 4), r * 1.25 * math.sin(i * math.pi / 4))], rgb, r * .36) for i in range(8)]; circle(c, 0, 0, r, rgb); circle(c, 0, 0, r * .42, BLACK); c.restore()
def parafuso(c, x, y, s, a):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); rr(c, -58, -120, 116, 56, 12, (.75, .78, .85), WHITE, 6); line(c, [(-30, -92), (30, -92)], BLACK, 9); c.new_path(); c.move_to(-26, -64); c.line_to(26, -64); c.line_to(26, 85); c.line_to(0, 122); c.line_to(-26, 85); c.close_path(); col(c, (.6, .63, .7)); c.fill_preserve(); col(c, WHITE); c.set_line_width(6); c.stroke(); [line(c, [(-32, -40 + i * 26), (32, -52 + i * 26)], BLACK, 7) for i in range(6)]; c.restore()
CRUZA = dict(STAND, a1=30, e1=100, a2=20, e2=94, lean=-5)
def s1(c, t):
    floor(c, G); j = lambda q: 14 * abs(math.sin(t * 5 + q))
    for x, rgb, n, d in ((280, HIM, 'MECÂNICO 1', 1), (800, HE, 'MECÂNICO 2', -1)): oficina(c, x, 1.02, rgb, n); mec(c, x, 380, dict(STAND, a1=135 + 20 * math.sin(t * 9), e1=20), rgb, d, lift=j(d))
def s2(c, t):
    floor(c, G); oficina(c, 850, .95, HIM, 'MECÂNICO 1'); v = eout(seg(t, 3.3, 4.2)); sai = seg(t, 11.5, 12.7); x = lerp(-330, 300, v) - 800 * sai * sai; bar = seg(t, 3.6, 4) * (1 - seg(t, 8.2, 8.5)); carro(c, x, G + 8, .95, t, CARRO, 1 if t < 11.45 else -1, 8 * v - 20 * sai, bar)
    balloon(c, 'TEC! TEC!', 330, 1010, RED, seg(t, 4.7, 4.95) * (1 - seg(t, 7.0, 7.2)), 62)
    for i in range(3): q = seg(t, 7.44 + i * .2, 7.7 + i * .2); engr(c, 150 + i * 170, 960 + 14 * math.sin(t * 4 + i), 54, t * 2 * (-1) ** i, GOLD, q * (1 - seg(t, 11.2, 11.5)))
    pg = ease(seg(t, 10.5, 10.8)) * (1 - seg(t, 11.3, 11.5)); a = seg(t, 8.5, 8.8) * (1 - seg(t, 11.3, 11.5))
    if a > 0: r = fig(c, 610, G, 400, blend(SAD, dict(STAND, a1=88, e1=8), pg), WHITE, eyes='sad', a=a); [rr(c, r['h1'][0] - 10 + i * 9, r['h1'][1] - 38 - i * 9, 84, 48, 7, (.12, .4, .25), (.4, .9, .6), 4, pg) for i in range(3)]
    mec(c, 870, 430, blend(CRUZA, dict(STAND, a1=88, e1=8, lean=2), ease(seg(t, 8.5, 8.9)) * (1 - ease(seg(t, 11.3, 11.7)))), HIM, -1, 'closed' if 5.4 < t < 6.9 else 'ok'); balloon(c, 'É GRAVE...', 760, 870, HIM, seg(t, 6.0, 6.25) * (1 - seg(t, 8.3, 8.5)), 58, 1)
    tag(c, 'R$ 600', 540, 1625, RED, seg(t, 8.88, 9.1) * (1 - seg(t, 12.2, 12.4)), 96); tag(c, 'NUNCA MAIS', 330, 1300, RED, seg(t, 12.44, 12.65), 78)
def s3(c, t):
    floor(c, G); oficina(c, 850, .95, HE, 'MECÂNICO 2'); v = eout(seg(t, 13.9, 14.8)); bar = seg(t, 14.2, 14.6) * (1 - seg(t, 19.3, 19.5)); carro(c, lerp(-330, 300, v), G + 8, .95, t, CARRO, 1, 8 * v, bar); balloon(c, 'TEC! TEC!', 330, 1010, RED, seg(t, 15.5, 15.75) * (1 - seg(t, 17.5, 17.7)), 62)
    ol = ease(seg(t, 16.3, 16.7)) * (1 - ease(seg(t, 19.4, 19.8))); r = mec(c, lerp(870, 660, ol), 430, blend(STAND, dict(STAND, a1=66, e1=14, lean=22, head=8), ol) if t < 21 else blend(STAND, dict(STAND, a1=112, e1=70, head=-6), ease(seg(t, 21, 21.4))), HE, -1)
    if ol > .3: X, Y = r['h1']; X -= 20; Y -= 30; line(c, [(X + 34, Y + 34), (X + 72, Y + 74)], GOLD, 17); circle(c, X, Y, 50, HE, .22); circle(c, X, Y, 50, WHITE, 1, 10)
    k = seg(t, 18.2, 18.5) * (1 - seg(t, 20.9, 21.1))
    if k > 0: halo(c, 300, 950, 300, GOLD, .45 * k); parafuso(c, 300, 950, 1.15 * max(.01, back(k)), .3 * math.sin(t * 12) * (1 - seg(t, 19.2, 19.6))); check(c, 420, 1010, 44, seg(t, 19.4, 19.7) * (k > .9), GOLD, 18)
    tag(c, 'R$ 20', 540, 1625, GOLD, seg(t, 20, 20.22), 96); balloon(c, 'SÓ ISSO?', 600, 890, GREY, seg(t, 21.6, 21.85), 60, 1)
CS = [('CLIENTE', CARRO, 23.4), ('IRMÃO', (.9, .55, .25), 24.7), ('VIZINHA', (.75, .5, .95), 25.6), ('CHEFE', (.95, .8, .3), 26.5)]
def s4(c, t):
    floor(c, G); line(c, [(300, 1130), (W + 60, 1130)], WHITE, 4, .4); go = t > 28.3; halo(c, 680, 1200, 560, HE, .12 + .15 * go)
    for i, (n, rgb, q) in enumerate(CS):
        x = 490 + 370 * (i % 2); y = 1130 if i < 2 else G; k = eout(seg(t, q, q + .5))
        if not go: carro(c, lerp(1500, x, k), y + 6, .7, t, rgb, -1, 8 * k); tag(c, n, x, y - 215, rgb, seg(t, q + .35, q + .55), 50)
    if go:
        c.push_group()
        for lin, y in enumerate((1130, G)):
            u = (t - 28.3) * 1700 * (1 - .5 * seg(t, 28.9, 29.8)) + 370 * 0
            for j in range(4): xx = 490 - 370 + 370 * j + (-(u % 370)); carro(c, xx + 370, y + 6, .7, t, CS[(j + int(u // 370) + lin * 2) % 4][1], -1, -u * .03)
        c.pop_group_to_source(); gr = cairo.LinearGradient(270, 0, 400, 0); gr.add_color_stop_rgba(0, 0, 0, 0, 0); gr.add_color_stop_rgba(1, 0, 0, 0, 1); c.mask(gr); n = int(lerp(4, 30, seg(t, 28.32, 28.9))); tag(c, f'{n} CARROS', 540, 1625, GOLD, 1 if t < 28.72 else .6 + .4 * seg(t, 28.72, 28.95), 100)
    mec(c, 150, 430, dict(STAND, a1=128, e1=14, a2=-128, e2=-14) if t > 28.7 else blend(STAND, dict(STAND, a1=135, e1=20 + 14 * math.sin(t * 10)), ease(seg(t, 23.6, 23.9))), HE, 1, lift=24 * abs(math.sin(t * 7)) * (t > 28.7))
def s5(c, t):
    floor(c, G); line(c, [(540, 700), (540, G)], DIM, 6); k = seg(t, 31.2, 31.5); a = .35 + .65 * k; tag(c, '1 VENDA', 270, 790, RED, seg(t, 30.4, 30.65), 72); carro(c, 270, 1010, .62, t, CARRO); text(c, '1 CARRO', 270, 1095, 56, WHITE); mec(c, 270, 330, blend(CRUZA, SAD, k), HIM, 1, 'ok' if k < .5 else 'sad')
    c.push_group(); tag(c, '1 CLIENTE', 810, 790, GOLD, seg(t, 32.2, 32.45), 72); [carro(c, 625 + 74 * (i % 6), 895 + 29 * (i // 6), .125, t, CS[i % 4][1]) for i in range(30) if t > 31.3 + i * .025]; text(c, '30 CARROS', 810, 1095, 56, GOLD, seg(t, 31.9, 32.1)); mec(c, 810, 330, dict(STAND, a1=48, e1=-96, a2=-48, e2=96, lean=-5), HE, -1); c.pop_group_to_source(); c.paint_with_alpha(a)
def s6(c, t):
    floor(c, G); halo(c, 540, 1250, 560, GOLD, .22); fig(c, 540, G, 470, dict(STAND, a1=62, e1=88, head=-4))
    for i, (s, x, y, q, d) in enumerate((('PREÇO?', 215, 985, 33.6, 1), ('CONFIANÇA?', 570, 790, 34.0, -1), ('CARINHO?', 850, 940, 34.4, -1))): balloon(c, s, x, y + 7 * math.sin(t * 3 + i * 2), (WHITE, GOLD, HE)[i], seg(t, q, q + .25), 56, d)
    text(c, 'CONTA NOS COMENTÁRIOS', W/2, 1645, 46, WHITE, seg(t, 35.0, 35.3), 'ExtraBold')
def draw(c, T):
    t = old(T); bgfill(c, mid=mix((.05, .055, .07), (.11, .03, .045), seg(t, 8.8, 9.2) * (t < C))); (s1 if t < B else s2 if t < C else s3 if t < E else s4 if t < F else s5 if t < I else s6)(c, t); dust(c, T, 36); draw_blocks(c, BL, T, 290, 84)
def audio(path):
    m = tempo.M(DUR, inv); m.kick(.4, .5); m.whoosh(3.8, .7, .14); [m.tick(4.3 + i * .14, .2) for i in range(18)]; [m.kick(7.44 + i * .2, .6) for i in range(3)]; m.boom(8.88, .8); m.tick(10.75, .3); m.whoosh(12.0, .9, .14); m.boom(12.44, .6); m.whoosh(14.3, .7, .14); [m.tick(14.9 + i * .14, .2) for i in range(17)]; m.kick(18.32, .6); m.bell(18.4, 988, .12); m.bell(19.5, 1175, .1); m.kick(20, .5)
    [(m.whoosh(q + .3, .5, .12), m.kick(q + .4, .5), m.bell(q + .45, 784 + 98 * i, .09)) for i, (_, _, q) in enumerate(CS)]; m.riser(28.72, .6, .12); m.boom(28.72, .9); m.bell(28.8, 988, .14); m.kick(30.4, .5); [m.tick(31.3 + i * .025, .08) for i in range(30)]; m.boom(32.25, .8); m.bell(32.3, 784, .13); [m.kick(q, .4) for q in (33.6, 34, 34.4)]; m.save(path, D + '/audio/mecanico.mp3', 1.)
