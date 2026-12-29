"""A BARRACA DE LIMONADA — narrado. Um tinha um trabalho; o outro, um negócio. Tempos das cenas em segundos da narração original."""
from naos import *
import tempo
R = .95; DUR = 41.9; WORDS = tempo.palavras('limonada', R); old, inv = tempo.mapa([(0, 0), (60, 60)], R)
B, C, E, F, I, J = 3.08, 7.56, 10.76, 19.48, 26.36, 31.88
SHAKES = [(1.6, 16), (5.84, 10), (8.72, 20), (10.08, 28), (14.96, 14), (20.64, 18), (22.6, 18), (24.48, 24), (30, 28), (34.24, 26)]; FLASHES = [(1.6, .3), (10.08, .4), (E, .3), (20.64, .3), (22.6, .3), (24.48, .4), (30, .6), (34.24, .5)]
SHAKES = [(inv(q), a) for q, a in SHAKES]; FLASHES = [(inv(q), a) for q, a in FLASHES]
BL = blocks([(None, x) for x in ('Dois irmãos abriram | uma barraca de +limonada.', 'O primeiro fazia | tudo *sozinho.', 'Vendia +trinta +copos | por dia.', 'Um dia, ele | ficou *doente.', 'Vendeu | *zero.', 'O segundo também | começou sozinho.', 'Mas +anotou cada passo | num +papel.', 'Dois limões.', 'Uma colher | de açúcar.', 'Muito gelo.', 'Aí ele +ensinou | um amigo.', 'Depois, | +ensinou outro.', '+Três | +barracas.', '+Noventa +copos | por dia.',
    'Um dia, ele também | ficou *doente.', 'E as três barracas | +abriram | do mesmo jeito.', 'Um tinha | um *trabalho.', 'O outro tinha | um +negócio.', 'Se você | *parar *amanhã,', 'o seu dinheiro | para +junto?')], WORDS)
BL[0][0] = -1.; BL[0][2] = [[(w, ts - 3, q) for w, ts, q in r] for r in BL[0][2]]
LIM = (.98, .86, .2); A1, A2 = (1, .62, .55), (.6, .86, 1); AM = [(.62, .95, .7), (.85, .72, 1), (1, .8, .55)]
def tenda(c, x, g, s, on=1., k=1., quem=None, pose=None, eyes='ok'):  # barraca com o dono atrás do balcão
    if k <= 0: return
    c.save(); c.translate(x, g); z = s * max(.01, back(k)); c.scale(z, z); y = mix(GREY, LIM, on); halo(c, 0, -230, 420, y, .25 * on)
    for px in (-190, 190): line(c, [(px, 0), (px, -600)], mix(GREY, WHITE, on), 12)
    if quem: fig(c, -20, 0, 430, pose or STAND, quem, eyes=eyes, glow=0)
    rr(c, -225, -200, 450, 200, 14, (.07, .07, .09), y, 8); rr(c, -245, -226, 490, 34, 10, y); text(c, 'LIMONADA' if on > .5 else 'FECHADO', 0, -78, 66, y if on > .5 else RED)
    for i in range(6): c.new_path(); a = -240 + i * 80; c.move_to(a, -610); c.line_to(a + 80, -610); c.line_to(a + 80, -530); c.arc(a + 40, -530, 40, 0, math.pi); c.close_path(); col(c, y if i % 2 == 0 else mix(GREY, WHITE, on)); c.fill()
    if on > .5:
        rr(c, 105, -322, 76, 96, 12, mix(LIM, BLACK, .25), WHITE, 5); [circle(c, -190 + 36 * j, -244, 17, LIM) for j in range(3)]
    c.restore()
def copo(c, x, y, s=1., a=1.):
    c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); c.move_to(-22, -30); c.line_to(22, -30); c.line_to(15, 30); c.line_to(-15, 30); c.close_path(); col(c, LIM, a); c.fill_preserve(); col(c, WHITE, a); c.set_line_width(4); c.stroke(); line(c, [(6, -30), (18, -56)], RED, 5, a); c.restore()
def doente(c, x, g, h, rgb, t):
    rr(c, x - .18 * h, g - .25 * h, .35 * h, .25 * h, 12, (.08, .08, .1), GREY, 6); r = fig(c, x, g, h, SIT, rgb, eyes='sad'); X, Y = r['head']; s = h / 480; line(c, [(X + 36 * s, Y + 24 * s), (X + 92 * s, Y + 4 * s)], WHITE, 9 * s); circle(c, X + 36 * s, Y + 24 * s, 8 * s, RED)
    for i in range(3): k = (t * .7 + i / 3) % 1; circle(c, X + (-30 + 34 * i) * s, Y - (60 + 70 * k) * s, (6 + 6 * k) * s, RED, .8 * (1 - k), 4)
SERVE = lambda t, i=0: dict(STAND, a1=62 + 20 * math.sin(t * 7 + i), e1=26, a2=40 + 20 * math.sin(t * 7 + i + 2), e2=26)
def s1(c, t):
    floor(c, G); k = max(.0, 1 - .0)
    for x, rgb, d in ((280, A1, 0), (800, A2, .12)): p = 1 if t < 0 else back(seg(t, -.4, .1)); tenda(c, x, G, .92 + .05 * math.sin(math.pi * seg(t, 1.6 + d, 1.9 + d)), 1, 1, rgb, blend(STAND, dict(STAND, a1=128, e1=14, a2=-128, e2=-14), seg(t, .3, .6) * (1 - seg(t, 2.6, 2.9))))
    burst(c, 280, 1050, seg(t, 1.6, 2.3), LIM, 26, 320, 9); burst(c, 800, 1050, seg(t, 1.72, 2.4), LIM, 26, 320, 9)
def s2(c, t):
    floor(c, G); tenda(c, 540, G, 1.0, 1, 1, A1, SERVE(t * 1.6), 'mad'); n = int(30 * ease(seg(t, 5.3, 6.6)))
    for i, s in enumerate(('ESPREMER', 'SERVIR', 'COBRAR')): tag(c, s, (190, 540, 890)[i], 790, WHITE, seg(t, 3.7 + i * .35, 3.9 + i * .35) * (1 - seg(t, 5.3, 5.5)), 44)
    for i in range(6): q = (t * 1.5 + i / 6) % 1; copo(c, 720 + 480 * q, 1190 - 190 * math.sin(q * 3.1), 1.1, seg(t, 5.3, 5.6))
    tag(c, f'{n} COPOS POR DIA', 540, 1625, LIM, seg(t, 5.3, 5.5), 62)
def s3(c, t):
    floor(c, G, rgb=RED); off = seg(t, 8.5, 8.8); halo(c, 540, 1250, 600, RED, .16 * off); tenda(c, 720, G, .95, 1 - off); doente(c, 240, G, 430, A1, t); z = seg(t, 10.08, 10.3); tag(c, '30 COPOS' if t < 9.9 else '0 COPOS', 540, 1625, LIM if t < 9.9 else RED, 1 if t < 9.9 else .4 + .6 * z, 62 if t < 9.9 else 84)
def papel(c, x, y, s, t, full=False, rot=0.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rr(c, -230, -270, 460, 540, 14, (.95, .94, .88), WHITE, 5); text(c, 'RECEITA', 0, -185, 62, BLACK); line(c, [(-180, -155), (180, -155)], BLACK, 5)
    for i, (l1, l2, q) in enumerate((('2 LIMÕES', '', 15.76), ('1 COLHER', 'DE AÇÚCAR', 16.88), ('MUITO GELO', '', 18.4))): k = 1 if full else seg(t, q, q + .25); yy = -80 + i * 125; text(c, l1, -110, yy + (12 if not l2 else -8), 46, BLACK, k, 'ExtraBold', 0); text(c, l2, -110, yy + 38, 40, BLACK, k, 'ExtraBold', 0); check(c, -168, yy, 26, k, (.1, .6, .3), 13)
    c.restore()
def s4(c, t):
    floor(c, G); u = ease(seg(t, 13.1, 13.6)); tenda(c, lerp(540, 250, u), G, lerp(1.1, .72, u), 1, 1, A2 if t < 13.2 else None, SERVE(t))
    if u > 0: k = seg(t, 13.3, 13.7); halo(c, 760, 1050, 480, GOLD, .3 * k); w = 1 - seg(t, 18.9, 19.3); papel(c, 770, 1010, 1.05 * max(.01, back(k)), t); fig(c, 400, G, 440, dict(STAND, a1=108 + 8 * math.sin(t * 16) * w, e1=16, lean=3), A2)
def s5(c, t):
    floor(c, G); k2, k3 = seg(t, 20.64, 20.95), seg(t, 22.6, 22.9); tenda(c, 200, G, .72, 1, 1, A2, SERVE(t)); tenda(c, 545, G, .72, 1, k2, AM[0], SERVE(t, 2)); tenda(c, 890, G, .72, 1, k3, AM[1], SERVE(t, 4))
    for a, x0, x1 in ((20.0, 220, 545), (21.95, 560, 890)):
        q = seg(t, a, a + .62)
        if 0 < q < 1: papel(c, lerp(x0, x1, ease(q)), 1080 - 230 * math.sin(q * 3.14), .34, t, True, .5 * math.sin(q * 6))
    burst(c, 545, 1250, seg(t, 20.64, 21.3), LIM, 26, 300, 9); burst(c, 890, 1250, seg(t, 22.6, 23.3), LIM, 26, 300, 9); n = 30 + 30 * (t > 20.64) + 30 * (t > 22.6)
    if t > 24.3: [copo(c, 90 + 100 * (i % 10), 850 + 90 * (i // 10) - 30 * abs(math.sin(t * 5 + i)), .9, seg(t, 24.4 + i * .03, 24.6 + i * .03)) for i in range(20)]
    tag(c, f'{n} COPOS POR DIA', 540, 1625, LIM, 1 if t < 24.48 else .5 + .5 * seg(t, 24.48, 24.7), 62 if t < 24.48 else 74)
def s6(c, t):
    g = 1230; line(c, [(-60, g), (W + 60, g)], WHITE, 4, .4); floor(c, G + 60, a=.3); on = [seg(t, 29.9 + i * .18, 30.1 + i * .18) for i in range(3)]
    for i, x in enumerate((200, 545, 890)): tenda(c, x, g, .7, on[i], 1, AM[(2, 0, 1)[i]] if on[i] > .5 else None, SERVE(t, i * 2)); burst(c, x, 1000, seg(t, 30 + i * .18, 30.6 + i * .18), LIM, 20, 240, 8)
    doente(c, 330, G + 60, 330, A2, t); tag(c, '90 COPOS', 740, 1450, LIM, seg(t, 30.7, 30.95), 62)
def s7(c, t):
    floor(c, G); line(c, [(430, 800), (430, G)], DIM, 6); r_ = seg(t, 33.3, 33.6); p = ease(seg(t, 35.68, 36.1)); tenda(c, 215, G, .72, 1 - p, 1, A1, SERVE(t * 1.4) if p < .3 else SAD, 'mad' if p < .3 else 'sad'); tag(c, 'TRABALHO', 215, 1625, RED, seg(t, 32.6, 32.85), 54)
    c.push_group(); halo(c, 760, 1250, 520, LIM, .22)
    for i, x in enumerate((565, 755, 945)): tenda(c, x, 1290, .38, 1, 1, AM[i], SERVE(t, i))
    fig(c, 640, G + 10, 200 * 1.0, STAND if t < 34.2 else dict(STAND, a1=48, e1=-96, a2=-48, e2=96, lean=-4), A2, glow=.1); [stack(c, 760 + i * 92, G + 10, 2 + (4 + i) * ease(seg(t, 34.2, 37.5)), 78) for i in range(3)]; tag(c, 'NEGÓCIO', 760, 1625, GOLD, seg(t, 34.24, 34.5), 54); c.pop_group_to_source(); c.paint_with_alpha(.25 + .75 * r_)
    text(c, 'CONTA NOS COMENTÁRIOS', W/2, 1745, 46, WHITE, seg(t, 38.0, 38.3), 'ExtraBold')
def draw(c, T):
    t = old(T); bgfill(c, mid=(.1, .03, .045) if C + 1 < t < E else (.075, .068, .04) if t > 20 else (.05, .052, .068)); (s1 if t < B else s2 if t < C else s3 if t < E else s4 if t < F else s5 if t < I else s6 if t < J else s7)(c, t); dust(c, T, 36); draw_blocks(c, BL, T, 290, 86)
def audio(path):
    m = tempo.M(DUR, inv); m.kick(1.6, .6); m.bell(1.65, 988, .1); [m.tick(3.7 + .35 * i, .15) for i in range(3)]; [m.tick(5.3 + i * .09, .09) for i in range(15)]; m.boom(8.72, .6); m.boom(10.08, .8); m.whoosh(13.5, .5, .1); [m.bell(q, 880 + 110 * i, .09) for i, q in enumerate((15.9, 17.0, 18.5))]
    for q in (20.64, 22.6): m.whoosh(q - .2, .6, .12); m.kick(q, .6); m.bell(q, 988, .1)
    m.boom(24.48, .6); m.boom(28.08, .5); m.riser(29.95, .8, .1); [m.kick(30 + .18 * i, .7) for i in range(3)]; m.bell(30.4, 784, .14); m.boom(34.24, .7); m.bell(34.3, 988, .1); m.kick(35.9, .6); m.save(path, D + '/audio/limonada.mp3', 1.)
