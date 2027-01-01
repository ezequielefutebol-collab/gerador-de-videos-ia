"""O MEDO DE COBRAR — narrado. 6 consertos x R$ 60 = 360 do bolso; cobrar 120 = peça 60 + trabalho 60. Tempos em segundos da narração original."""
from naos import *
from ordem import nota, GREEN
import tempo
R = .84; DUR = 40.7; WORDS = tempo.palavras('cobrar', R); old, inv = tempo.mapa([(0, 0), (60, 60)], R)
B, C, E, F, I, J = 4.72, 7.26, 15.68, 21.36, 28.62, 31.58; TEC, AMI, CLI = (.6, .86, 1), (1, .62, .55), (.72, .62, 1)
SHAKES = [(1.2, 14), (2.96, 18), (4, 20), (6, 22), (9, 12), (9.84, 12), (12.4, 30), (15.04, 16), (17.92, 24), (19.6, 22), (22.8, 14), (25.6, 26), (27.6, 18), (30.08, 26)]; FLASHES = [(2.96, .4), (6, .4), (C, .2), (12.4, .5), (17.92, .4), (F, .3), (25.6, .6), (30.08, .5)]
SHAKES = [(inv(q), a) for q, a in SHAKES]; FLASHES = [(inv(q), a) for q, a in FLASHES]
BL = blocks([(None, x) for x in ('O amigo pediu: | conserta meu | *celular?', 'Ele | consertou.', '*De | *graça.', 'Só a peça custou | *sessenta *reais.', 'Depois, veio | o celular da +irmã.', 'E o do | +primo.', 'Em seis celulares, | ele gastou | *trezentos *e *sessenta *reais.', 'Do próprio | *bolso.', 'Um dia, ele falou: | esse custa | +cento +e +vinte.', 'O amigo | *sumiu.', 'Ele ficou | mal.', 'Até que uma | +desconhecida chegou.', 'Quanto | custa?', '+Cento | +e +vinte.', 'Ela pagou | +na +hora.', 'E indicou mais | +três +pessoas.', 'Amigo de verdade | +paga pelo | +seu +trabalho.', 'Você tem vergonha | de cobrar | de *amigo?')], WORDS)
BL[0][0] = -1.; BL[0][2] = [[(w, ts - 3, q) for w, ts, q in r] for r in BL[0][2]]
def cel(c, x, y, s, fix=0., k=1., rot=0., nome=None):
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); z = s * max(.01, back(k)); c.scale(z, z); rr(c, -95, -170, 190, 340, 30, mix((.1, .05, .06), (.05, .14, .1), fix), mix(RED, GREEN, fix), 9); rr(c, -26, -156, 52, 11, 5, GREY)
    if fix < .5: [line(c, p, WHITE, 6, .9) for p in ([(-95, -60), (-25, -25), (10, -95), (55, -168)], [(-25, -25), (-5, 50), (-60, 170)], [(-5, 50), (95, 90)], [(10, -95), (95, -50)])]
    else: check(c, 0, 5, 56, seg(fix, .5, 1), GREEN, 20)
    if nome: text(c, nome, 0, 222, 50, WHITE)
    c.restore()
def s1(c, t):
    floor(c, G); f = seg(t, 2.9, 3.15); halo(c, 540, 1180, 430, mix(RED, GREEN, f), .25); cel(c, 540, 1190 + 8 * math.sin(t * 3), 1.15, f, 1, .05 * math.sin(t * 20) * (1 - f)); burst(c, 540, 1190, seg(t, 2.96, 3.6), GREEN, 30, 380, 10)
    w = ease(seg(t, 2.6, 2.85)); fig(c, 160, G, 470, blend(STAND, dict(STAND, a1=92, e1=12 + 14 * math.sin(t * 30) * (t < 2.96), lean=4), w) if t < 3.8 else blend(dict(STAND, a1=92, e1=12, lean=4), dict(STAND, a1=52, e1=62, a2=-52, e2=-62), ease(seg(t, 3.8, 4.1))), TEC)
    p = dict(STAND, a1=92, e1=12, lean=4); fig(c, 920, G, 470, blend(p, UP, ease(seg(t, 3.1, 3.4))), AMI, -1, lift=22 * abs(math.sin(t * 7)) * (t > 3.2)); balloon(c, 'CONSERTA|PRA MIM?', 800, 800, AMI, 1 - seg(t, 2.6, 2.8), 56); tag(c, 'COBROU: R$ 0', 540, 1625, RED, seg(t, 4, 4.22), 84)
def chip(c, x, y, s, k):
    if k <= 0: return
    c.save(); c.translate(x, y); z = s * max(.01, back(k)); c.scale(z, z); [line(c, [(a * 120, q), (a * 158, q)], GOLD, 11) for a in (-1, 1) for q in (-66, -22, 22, 66)]; [line(c, [(q, a * 120), (q, a * 158)], GOLD, 11) for a in (-1, 1) for q in (-66, -22, 22, 66)]
    rr(c, -120, -120, 240, 240, 20, (.1, .09, .05), GOLD, 9); text(c, 'PEÇA', 0, 22, 66, GOLD); c.restore()
def s2(c, t):
    floor(c, G); halo(c, 690, 1080, 430, GOLD, .25); chip(c, 690, 1060, 1.1, seg(t, 5.15, 5.4)); k = ease(seg(t, 5.9, 6.3)); fig(c, 230, G, 480, blend(STAND, SAD, k), TEC, eyes='sad' if k > .5 else 'ok')
    tag(c, '– R$ 60', 690, 1370, RED, seg(t, 6, 6.22), 110)
CS = [('AMIGO', 7.3), ('IRMÃ', 8.4), ('PRIMO', 9.84), ('TIO', 10.8), ('VIZINHO', 11.05), ('COLEGA', 11.3)]
def s3(c, t):
    floor(c, G); n = sum(t > q for _, q in CS); red = seg(t, 12.4, 12.7); halo(c, 660, 1010, 560, mix(GOLD, RED, red), .15 + .15 * red)
    for i, (nm, q) in enumerate(CS): cel(c, 420 + 230 * (i % 3), 805 + 345 * (i // 3), .68, seg(t, q + .25, q + .5), seg(t, q, q + .25) if i else 1, 0, nm)
    tag(c, f'– R$ {60 * n}', 650, 1625, RED, 1 if t < 12.4 else .55 + .45 * seg(t, 12.4, 12.6), 84 if t < 12.4 else 116)
    b = ease(seg(t, 14.5, 14.9)); r = fig(c, 165, G, 440, blend(STAND if t < 12.4 else SAD, dict(STAND, a1=34, e1=8, a2=-34, e2=-8, head=22), b), TEC, eyes='ok' if t < 12.4 else 'sad')
    if b > 0: [(c.new_path(), c.move_to(165 + d * 14, G - 205), c.line_to(165 + d * (30 + 48 * b), G - 180), c.line_to(165 + d * (30 + 34 * b), G - 118), c.line_to(165 + d * 16, G - 165), c.close_path(), col(c, WHITE), c.fill()) for d in (-1, 1)]; balloon(c, 'VAZIO', 165, 925, RED, b, 50, 0)
def s4(c, t):
    floor(c, G); v = seg(t, 19.1, 20.2); d = ease(seg(t, 20.3, 20.8)); halo(c, 540, 1100, 460, GOLD, .22 * (1 - v)); fig(c, 250, G, 480, blend(dict(STAND, a1=88 if t > 17 else 30, e1=10, lean=2), SAD, d), TEC, eyes='sad' if d > .5 else 'ok')
    if v < 1: x = 820 + 420 * v * v; r = fig(c, x, G, 480, dict(STAND, a1=92, e1=12) if t < 18 else blend(dict(STAND, a1=92, e1=12), dict(STAND, a1=150, e1=30, a2=165, e2=-30, lean=-8), ease(seg(t, 18, 18.3))) if t < 19.1 else run(t), AMI, -1 if t < 19.1 else 1, a=1 - seg(v, .7, 1)); cel(c, r['h1'][0] - 20, r['h1'][1] - 40, .42, 0, 1) if t < 18 else None
    balloon(c, 'R$ 120', 330, 860, GOLD, seg(t, 17.92, 18.15) * (1 - seg(t, 20.2, 20.4)), 84, -1); tag(c, 'PEÇA 60 + TRABALHO 60', 540, 1625, GOLD, seg(t, 18.3, 18.55) * (1 - seg(t, 20.2, 20.4)), 60)
    balloon(c, 'DEIXA|PRA LÁ...', 800, 770, AMI, seg(t, 18.6, 18.8) * (1 - seg(t, 19.4, 19.6)), 52); tag(c, 'NÃO RESPONDE MAIS', 540, 1625, RED, seg(t, 20.56, 20.8), 62)
def s5(c, t):
    floor(c, G); v = eout(seg(t, 21.6, 22.9)); pg = seg(t, 25.5, 26.1); f = seg(t, 25.9, 26.2); halo(c, 520, 1150, 480, GOLD, .12 + .25 * f); ok = t > 25.6
    fig(c, 190, G, 480, blend(SAD, STAND, ease(seg(t, 22.7, 23.1))) if t < 24.3 else dict(STAND, a1=88, e1=10, lean=2) if t < 26.1 else UP, mix(TEC, GOLD, .3 * f), eyes='sad' if t < 22.8 else 'ok', lift=24 * abs(math.sin(t * 7)) * (t > 26.2))
    x = lerp(1250, 770, v) - 60 * ease(seg(t, 26.5, 27)); r = fig(c, x, G, 460, walk(t, 1.8) if v < .98 else dict(STAND, a1=92, e1=12, lean=3), CLI, -1); hX, hY = r['h1']
    if not ok: cel(c, hX - 20, hY - 40, .42, 0)
    if 0 < pg < 1: [nota(c, lerp(700, 250, ease(seg(pg, i * .15, .7 + i * .15))), 1180 - 120 * math.sin(3.14 * seg(pg, i * .15, .7 + i * .15)) - 24 * i, 1.0, GREEN, 1, .15 * i, 'R$') for i in range(3)]
    if t > 26: cel(c, hX - 20, hY - 40, .42, 1)
    balloon(c, 'QUANTO|CUSTA?', 770, 830, CLI, seg(t, 23.44, 23.66) * (1 - seg(t, 24.3, 24.5)), 60); balloon(c, 'R$ 120', 300, 860, GOLD, seg(t, 24.4, 24.62) * (1 - seg(t, 26.5, 26.7)), 84, -1); balloon(c, 'FECHADO!', 780, 860, CLI, seg(t, 25.5, 25.72) * (1 - seg(t, 26.6, 26.8)), 60); burst(c, 300, 1150, seg(t, 25.9, 26.6), GOLD, 30, 330, 10)
    tag(c, '+ R$ 120', 540, 1625, GREEN, seg(t, 25.7, 25.95) * (1 - seg(t, 26.9, 27.05)), 100); tag(c, '+ 3 CLIENTES', 540, 1625, GOLD, seg(t, 27.6, 27.85), 92)
    for i in range(3): q = eout(seg(t, 26.9 + i * .22, 27.6 + i * .22)); X = lerp(1250, (545, 870, 990)[i], q); (fig(c, X, G - 0, 340, walk(t + i, 1.9) if q < .98 else dict(STAND, a1=150, e1=12), ((.55, .92, .68), (1, .8, .45), (1, .62, .8))[i], -1) if q > 0 else None)
def s6(c, t):
    floor(c, G); k = ease(seg(t, 30.0, 30.35)); halo(c, 540, 1150, 500, GOLD, .2 + .2 * k); cel(c, 540, 890, .8, 1, seg(t, 28.7, 28.95)); r = fig(c, 830, G, 480, dict(STAND, a1=lerp(20, 90, k), e1=8, lean=3), AMI, -1); fig(c, 250, G, 480, dict(STAND, a1=lerp(20, 90, k), e1=8, lean=3), TEC, 1)
    [nota(c, 540 + 14 * i, 1230 - 16 * i, 1.35, GREEN, k, .06 * i, 'R$') for i in range(3)]; burst(c, 540, 1230, seg(t, 30.1, 30.8), GOLD, 32, 360, 10); tag(c, 'TRABALHO TEM PREÇO', 540, 1625, GOLD, seg(t, 30.5, 30.75), 68)
def s7(c, t):
    floor(c, G); halo(c, 540, 1250, 520, AMI, .2); fig(c, 540, G, 470, dict(STAND, a1=62, e1=88, head=-4))
    for i, (s, x, y, q, d) in enumerate((('É RAPIDINHO...', 280, 840, 31.8, 1), ('FAZ PRA MIM?', 790, 770, 32.1, -1), ('DE GRAÇA, NÉ?', 820, 960, 32.5, -1))): balloon(c, s, x, y + 7 * math.sin(t * 3 + i * 2), (AMI, WHITE, RED)[i], seg(t, q, q + .25), 50, d)
    text(c, 'CONTA NOS COMENTÁRIOS', W/2, 1645, 46, WHITE, seg(t, 33.0, 33.3), 'ExtraBold')
def draw(c, T):
    t = old(T); red = max(seg(t, 12.4, 12.8) * (t < E), seg(t, 20.3, 20.7) * (t < F)); bgfill(c, mid=mix((.05, .055, .07), (.11, .03, .045), red)); (s1 if t < B else s2 if t < C else s3 if t < E else s4 if t < F else s5 if t < I else s6 if t < J else s7)(c, t); dust(c, T, 36); draw_blocks(c, BL, T, 290, 84)
def audio(path):
    m = tempo.M(DUR, inv); m.kick(1.2, .5); [m.tick(2.6 + i * .07, .2) for i in range(5)]; m.bell(3, 988, .13); m.boom(4, .5); m.kick(5.2, .5); m.boom(6, .7); [(m.kick(q, .45), m.bell(q + .3, 784 + 60 * i, .07)) for i, (_, q) in enumerate(CS) if i]; m.riser(12.4, .6, .1); m.boom(12.4, .9); m.whoosh(14.7, .4, .12)
    m.boom(17.92, .6); m.bell(18, 784, .1); m.whoosh(19.6, .8, .16); m.boom(20.9, .6); m.whoosh(22, .6, .12); m.kick(23.44, .4); m.kick(24.4, .5); m.boom(25.65, .7); m.bell(25.95, 988, .15); [m.bell(27.1 + i * .22, 1047 + 130 * i, .08) for i in range(3)]; m.boom(30.1, .8); m.bell(30.15, 784, .14); [m.kick(q, .4) for q in (31.8, 32.1, 32.5)]; m.save(path, D + '/audio/cobrar.mp3', 1.)
