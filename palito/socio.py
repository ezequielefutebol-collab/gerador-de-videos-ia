"""O SÓCIO — narrado. Combinar antes não é desconfiança, é proteção. Tempos das cenas em segundos da narração original."""
from naos import *
import tempo
R = .92; DUR = 41.9; WORDS = tempo.palavras('socio', R); old, inv = tempo.mapa([(0, 0), (60, 60)], R)
B, C, E, F, I = 4.2, 14.34, 17.38, 26.58, 31.78; S1, S2, S3, S4 = (1, .62, .55), (.72, .62, 1), (.55, .92, .68), (.6, .86, 1)
SHAKES = [(1.6, 16), (3.3, 18), (5.6, 18), (8.7, 14), (10.95, 16), (13.68, 20), (14.9, 34), (22.08, 16), (28.12, 26), (29.48, 18), (34.44, 28)]; FLASHES = [(1.6, .3), (B, .2), (5.6, .4), (14.9, .7), (E, .3), (28.12, .4), (30.3, .4), (34.44, .5)]
SHAKES = [(inv(q), a) for q, a in SHAKES]; FLASHES = [(inv(q), a) for q, a in FLASHES]
BL = blocks([(None, x) for x in ('Dois amigos | abriram uma +pizzaria.', 'Só no | +aperto +de +mão.', 'No terceiro mês, | deu +lucro.', '+Seis +mil | +reais.', 'Um disse: | eu +trabalho mais.', 'O outro disse: | eu +paguei o forno.', 'Ninguém tinha | combinado *nada.', 'Acabou | *a *pizzaria.', 'E acabou | *a *amizade.', 'Na rua de baixo, | outros dois | fizeram +diferente.', 'Antes de abrir, | pegaram | +um +papel.', 'Quem faz | +o +quê.', 'Quem pôs | +quanto.', 'Como divide | +o +lucro.',
    'Um dia, eles | também *brigaram.', 'Mas leram | +o +papel.', 'E voltaram | a +trabalhar.', 'Combinar antes | não é *desconfiança.', 'É | +proteção.', 'Você abriria | um negócio | só *na *palavra?')], WORDS)
BL[0][0] = -1.; BL[0][2] = [[(w, ts - 3, q) for w, ts, q in r] for r in BL[0][2]]
def fachada(c, x, s, on=1., k=1., placa=None):
    if k <= 0: return
    c.save(); c.translate(x, G); z = s * max(.01, back(k)); c.scale(z, z); y = mix(GREY, GOLD, on); halo(c, 0, -300, 560, GOLD, .28 * on); rr(c, -330, -560, 660, 560, 10, mix((.06, .06, .08), (.13, .09, .05), on), y, 8)
    rr(c, -250, -540, 500, 104, 16, (.04, .04, .06), y if on > .5 else RED, 7); text(c, placa or ('PIZZARIA' if on > .5 else 'FECHADA'), 0, -462, 82, y if on > .5 or placa else RED)
    for i in range(8): a = -344 + i * 86; c.new_path(); c.move_to(a, -410); c.line_to(a + 86, -410); c.line_to(a + 86, -350); c.arc(a + 43, -350, 43, 0, math.pi); c.close_path(); col(c, mix(GREY, RED, on) if i % 2 else mix(DIM, WHITE, .3 + .7 * on)); c.fill()
    for a in (-280, 130): rr(c, a, -270, 150, 170, 8, mix((.08, .08, .1), GOLD, .75 * on), WHITE, 5)
    rr(c, -75, -270, 150, 270, 8, (.05, .05, .07), WHITE, 6); circle(c, 50, -130, 9, y); c.restore()
def pizza(c, x, y, r, sep=0., k=1., cor=1.):
    if k <= .01: return
    for d in (-1, 1):
        c.save(); c.translate(x + d * sep, y); c.rotate(d * sep * .0012); z = max(.01, k); c.scale(z, z); c.new_path(); c.rectangle(0 if d > 0 else -r - 30, -r - 30, r + 30, 2 * r + 60); c.clip()
        g = lambda q: mix(GREY, q, cor); circle(c, 0, 0, r, g((.78, .47, .2))); circle(c, 0, 0, r * .87, g((1, .78, .3)))
        for i in range(11): a = i * 2.4 + .5; q = r * (.25 + .5 * ((i * .37) % 1)); circle(c, q * math.cos(a), q * math.sin(a), r * .095, g((.85, .18, .15)))
        for i in range(4): a = math.pi / 2 + i * math.pi / 4; line(c, [(-r * .87 * math.cos(a), -r * .87 * math.sin(a)), (r * .87 * math.cos(a), r * .87 * math.sin(a))], g((.55, .33, .13)), 6)
        c.restore()
def contrato(c, x, y, s, t, full=False, rot=0.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rr(c, -270, -300, 540, 600, 14, (.74, .72, .64), WHITE, 5); text(c, 'COMBINADO', 0, -205, 72, BLACK); line(c, [(-210, -172), (210, -172)], BLACK, 5)
    for i, (a, b, q) in enumerate((('QUEM FAZ O QUÊ', 'UM COZINHA, UM VENDE', 22.96), ('QUEM PÔS QUANTO', 'R$ 5 MIL CADA UM', 24.16), ('COMO DIVIDE', 'METADE PRA CADA', 25.64))): k = 1 if full else seg(t, q, q + .25); yy = -90 + i * 135; check(c, -205, yy, 24, k, (.1, .6, .3), 12); text(c, a, -168, yy + 2, 41, BLACK, k, 'Black', 0); text(c, b, -168, yy + 44, 33, (.2, .16, .1), k, 'ExtraBold', 0)
    c.restore()
APERTO = dict(STAND, a1=76, e1=14, lean=4)
def s1(c, t):
    floor(c, G); fachada(c, 540, 1.08, 1, 1); q = ease(seg(t, 2.7, 3.2)); a = lerp(150, 372, q); w = 0 < q < 1; bal = 5 * math.sin(t * 16) * (3.3 < t); p = dict(APERTO, a1=76 + bal)
    p = blend(dict(STAND, a1=150, e1=10) if t < 2.4 else walk(t, 2.6, .7), p, seg(t, 3.0, 3.25)); fig(c, a, G + 40, 470, p, S1, 1); fig(c, 1080 - a, G + 40, 470, p, S2, -1); burst(c, 540, 1240, seg(t, 3.3, 3.9), GOLD, 26, 260, 9)
def s2(c, t):
    floor(c, G); br = ease(seg(t, 8.6, 9)); sh = 7 * math.sin(t * 34) * br * (1 - seg(t, 12.2, 12.5)); halo(c, 540, 1180, 480, GOLD, .3); pizza(c, 540 + sh, 1180, 190, 0, back(seg(t, 4.5, 4.8)) if t < 5 else 1)
    tag(c, 'LUCRO: R$ 6.000', 540, 1625, GOLD, seg(t, 5.6, 5.85), 76); p = blend(dict(STAND, a1=128, e1=14, a2=-128, e2=-14), dict(STAND, a1=84, e1=8, lean=-9 + sh * .3), br); p = blend(p, SAD, ease(seg(t, 12.3, 12.7)))
    e = 'ok' if t < 8.6 else 'mad' if t < 12.3 else 'sad'; fig(c, 170, G, 460, p, S1, 1, e, lift=18 * abs(math.sin(t * 7)) * (5.4 < t < 8.4)); fig(c, 910, G, 460, p, S2, -1, e, lift=18 * abs(math.sin(t * 7 + 1)) * (5.4 < t < 8.4))
    balloon(c, 'EU TRABALHO|MAIS!', 260, 830, S1, seg(t, 8.64, 8.88) * (1 - seg(t, 12.2, 12.4)), 54, 1); balloon(c, 'EU PAGUEI|O FORNO!', 815, 830, S2, seg(t, 10.88, 11.1) * (1 - seg(t, 12.2, 12.4)), 54)
    k = seg(t, 12.5, 12.8); circle(c, 540, 1180, 118 * back(k) if k > 0 else 0, (.05, .05, .07)); text(c, '?', 540, 1248, 190, RED, k); text(c, 'QUANTO É DE CADA UM?', 540, 860, 62, WHITE, seg(t, 13.0, 13.3))
def s3(c, t):
    k = seg(t, 14.9, 15.2); floor(c, G, rgb=RED); fachada(c, 540, 1.0, 1 - k); w = seg(t, 15.6, 17.4); p = walk(t, 1.5, .7) if t > 15.6 else SAD
    fig(c, 300 - 330 * w, G + 40, 460, dict(p, head=26), S1, -1, 'sad'); fig(c, 780 + 330 * w, G + 40, 460, dict(p, head=26), S2, 1, 'sad')
def s4(c, t):
    floor(c, G); q = back(seg(t, 21.6, 22.0)); halo(c, 540, 1080, 560, GOLD, .28 * seg(t, 21.6, 22)); fachada(c, 540, .95, .3, 1 - seg(t, 21.3, 21.5), 'EM BREVE') if t < 21.5 else None
    if t > 21.6: contrato(c, 540, 1040, 1.04 * max(.01, q), t)
    x = lerp(170, 120, ease(seg(t, 21.2, 21.7))); p = blend(blend(STAND, dict(STAND, a1=120, e1=14), .5 + .5 * math.sin(t * 5)) if t < 21.2 else STAND, dict(STAND, a1=92, e1=14, lean=3), ease(seg(t, 21.8, 22.2)))
    fig(c, x, G + 40, 460, p, S3, 1); fig(c, 1080 - x, G + 40, 460, p, S4, -1)
def s5(c, t):
    floor(c, G); b = ease(seg(t, 28.0, 28.2)) * (1 - ease(seg(t, 29.4, 29.7))); w = seg(t, 30.2, 30.5); fachada(c, 540, 1.05, 1, seg(t, 30.0, 30.3)); sh = 8 * math.sin(t * 38) * b
    if t < 30.1: contrato(c, 540, lerp(500, 1120, eout(seg(t, 28.85, 29.3))), .72 * (1 - seg(t, 29.95, 30.1)) + .01, t, True, .05 * math.sin(t * 3)) if t > 28.85 else None
    if w > 0: pizza(c, 540, 1240, 135, 95 * seg(t, 30.9, 31.3), back(w)); tag(c, 'R$ 3.000', 270, 1625, S3, seg(t, 31.0, 31.25), 64); tag(c, 'R$ 3.000', 810, 1625, S4, seg(t, 31.0, 31.25), 64)
    p = blend(blend(STAND, dict(STAND, a1=104, e1=10, lean=10), b), dict(STAND, a1=92, e1=14, lean=3), w); e = 'mad' if b > .4 else 'ok'
    fig(c, 175 + sh, G + 40, 470, p, S3, 1, e); fig(c, 905 - sh, G + 40, 470, p, S4, -1, e); k = seg(t, 28.0, 28.2) * (1 - seg(t, 28.9, 29.1)); balloon(c, 'NÃO!', 270, 900, RED, k, 70, 1); balloon(c, 'SIM!', 810, 900, RED, k * seg(t, 28.12, 28.3), 70)
def s6(c, t):
    floor(c, G); q = ease(seg(t, 35.3, 35.7)); k = back(seg(t, 34.3, 34.6)); y = 1130; s = 1 - .0 * q
    if t < 35.6:
        a = 1 - seg(t, 35.4, 35.6); c.push_group(); halo(c, 540, y, 520, GOLD, .4 * seg(t, 34.3, 34.6))
        if k > 0: c.save(); c.translate(540, y); c.scale(k + .001, k + .001); c.new_path(); c.move_to(0, -330); c.curve_to(110, -260, 200, -250, 285, -250); c.curve_to(285, 40, 210, 220, 0, 340); c.curve_to(-210, 220, -285, 40, -285, -250); c.curve_to(-200, -250, -110, -260, 0, -330); c.close_path(); col(c, (.13, .09, .03)); c.fill_preserve(); col(c, GOLD); c.set_line_width(16); c.stroke(); c.restore()
        contrato(c, 540, y - 10, lerp(.95, .58, seg(t, 34.2, 34.5)), t, True); c.pop_group_to_source(); c.paint_with_alpha(a); fig(c, 130, G, 430, dict(STAND, a1=48, e1=-96, a2=-48, e2=96, lean=-4), S3, 1); fig(c, 950, G, 430, dict(STAND, a1=48, e1=-96, a2=-48, e2=96, lean=-4), S4, -1)
    else:
        z = seg(t, 35.6, 35.9); fig(c, 375, G, 470, APERTO, WHITE, 1); fig(c, 705, G, 470, APERTO, WHITE, -1); balloon(c, 'CONFIA EM MIM...', 540, 860, RED, z, 62, 1); text(c, 'CONTA NOS COMENTÁRIOS', W/2, 1645, 46, WHITE, seg(t, 37.0, 37.3), 'ExtraBold')
def draw(c, T):
    t = old(T); red = max(seg(t, 14.8, 15.2) * (t < E), seg(t, 28, 28.2) * (1 - seg(t, 29.3, 29.8))); bgfill(c, mid=mix((.06, .054, .055), (.11, .03, .045), red)); (s1 if t < B else s2 if t < C else s3 if t < E else s4 if t < F else s5 if t < I else s6)(c, t); dust(c, T, 36); draw_blocks(c, BL, T, 290, 86)
def audio(path):
    m = tempo.M(DUR, inv); m.kick(1.6, .6); m.bell(1.65, 784, .1); m.kick(3.3, .7); m.bell(5.6, 988, .13); m.kick(5.6, .6); m.kick(8.64, .5); m.kick(10.88, .5); m.boom(12.6, .5); m.boom(14.9, .9); m.whoosh(17.4, .5, .12); m.whoosh(21.8, .5, .14); [m.bell(q, 880 + 110 * i, .1) for i, q in enumerate((23, 24.2, 25.7))]
    m.boom(28.12, .8); m.whoosh(29.2, .5, .14); m.bell(29.5, 784, .1); m.kick(30.3, .7); m.bell(31.05, 988, .12); m.riser(34.4, .8, .1); m.boom(34.4, .8); m.bell(34.5, 784, .14); m.kick(35.7, .4); m.save(path, D + '/audio/socio.mp3', 1.)
