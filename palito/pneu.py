"""A RESERVA — narrado. Conserto 400; sem reserva: +5 dias x 100 = 900; com 50 x 10 semanas = 500, sobram 100. Tempos da narração original."""
from naos import *
from aumento import HIM
from escada import HE
from cafe import pote
from ordem import nota, GREEN
import tempo
from tempo import D
R = .88; DUR = 42.0; WORDS = tempo.palavras('pneu', R); old, inv = tempo.mapa([(0, 0), (60, 60)], R)
B, C, E, F, I, J = 7.2, 15.2, 20.16, 27.13, 29.82, 33.52
SHAKES = [(3.3, 34), (5.73, 24), (8.48, 16)] + [(11.36 + i * .3, 12) for i in range(5)] + [(14.16, 34), (20.96, 20), (24.48, 24), (26.56, 18), (29.28, 24), (31.28, 18), (32.72, 24), (34.32, 20)]; FLASHES = [(3.3, .6), (5.73, .3), (14.16, .6), (C, .3), (20.96, .4), (F, .2), (32.72, .5)]
SHAKES = [(inv(q), a) for q, a in SHAKES]; FLASHES = [(inv(q), a) for q, a in FLASHES]
BL = blocks([(None, x) for x in ('Dois +entregadores, | o mesmo *buraco.', 'Os dois pneus | *estouraram.', 'Conserto: | *quatrocentos *reais.', 'O primeiro não tinha | *nada guardado.', 'Ficou *cinco *dias | parado.', 'Perdeu *cem *reais | por dia.', 'O buraco custou | *novecentos.', 'O segundo guardava | +cinquenta por semana.', 'Em dez semanas, | juntou +quinhentos.', 'Pagou | +na +hora.', 'E voltou a trabalhar | +no +mesmo +dia.', 'O buraco custou | +quatrocentos.', 'E ainda sobraram | +cem.', 'O buraco | foi igual.', 'A reserva, | *não.', 'Reserva não é | dinheiro *parado.', 'É dinheiro | +de +plantão.', 'Se o seu pneu | furar *hoje,', 'você tem | +reserva?')], WORDS)
BL[0][0] = -1.; BL[0][2] = [[(w, ts - 3, q) for w, ts, q in r] for r in BL[0][2]]
def roda(c, x, y, r, a, fl):
    c.save(); c.translate(x, y + (r * .16 if fl else 0)); c.scale(1.08 if fl else 1, .84 if fl else 1); circle(c, 0, 0, r, (.05, .05, .07)); circle(c, 0, 0, r, RED if fl else WHITE, 1, 13); [line(c, [(0, 0), (r * .72 * math.cos(a + i * 1.257), r * .72 * math.sin(a + i * 1.257))], GREY, 7) for i in range(5)]; circle(c, 0, 0, 13, WHITE); c.restore()
def moto(c, x, y, s, rgb, t, roll=0., fl=False, quem=True, eyes='ok', incl=0., pose=None):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(incl); halo(c, 0, -160, 360, rgb, .22); roda(c, -150, -62, 62, roll, False); 
    line(c, [(-150, -62), (-40, -72), (60, -80)], GREY, 18); line(c, [(150, -62), (112, -250)], WHITE, 15); roda(c, 150, -62, 62, roll, fl)
    c.new_path(); [c.line_to(*q) for q in ((-175, -190), (-20, -190), (40, -235), (112, -225), (70, -95), (-70, -95))]; c.close_path(); col(c, mix(rgb, BLACK, .45)); c.fill_preserve(); col(c, rgb); c.set_line_width(9); c.set_line_join(1); c.stroke(); line(c, [(112, -250), (70, -282)], WHITE, 14); circle(c, 128, -226, 17, (1, .95, .6))
    if quem: fig(c, -50, -88, 330, pose or dict(STAND, lean=12, head=-6, a1=74, e1=22, a2=70, e2=22, t1=84, k1=66, t2=74, k2=60), rgb, 1, eyes)
    rr(c, -262, -330, 140, 140, 14, mix(rgb, BLACK, .6), WHITE, 7); text(c, 'JÁ VOU', -192, -246, 34, WHITE, maxw=118); c.restore()
def buraco(c, x, y, k=1.):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k); c.new_path(); [c.line_to(*q) for q in ((-105, -4), (-60, 24), (-10, 16), (30, 34), (80, 18), (108, -4))]; c.close_path(); col(c, (.0, .0, .0)); c.fill_preserve(); col(c, RED); c.set_line_width(8); c.set_line_join(1); c.stroke(); c.restore()
def s1(c, t):
    floor(c, G); line(c, [(0, 1060), (W, 1060)], WHITE, 6, .5); p = seg(t, 3.0, 3.28); f = t > 3.3; adv = t * 620 if not f else 3.3 * 620
    for y in (1060, G): [line(c, [(x, y + 30), (x + 70, y + 30)], GREY, 7, .6) for i in range(7) for x in [(i * 210 - adv) % 1470 - 150]]; buraco(c, lerp(1250, 640, p) if t > 2.0 else -900, y, 1)
    for y, rgb, d in ((1060, HIM, 0), (G, HE, 1)): moto(c, 470 + (30 * (1 - seg(t, 3.3, 3.6)) if f else 0), y - (4 * abs(math.sin(t * 30 + d)) if not f else 0) + 6 * f, .98, rgb, t, adv / 62, f, True, 'sad' if f else 'ok', .055 * eout(seg(t, 3.3, 3.5)) if f else 0); burst(c, 630, y - 40, seg(t, 3.3, 3.9), RED, 30, 330, 12)
    tag(c, 'CONSERTO: R$ 400', 540, 1630, RED, seg(t, 5.73, 5.97), 80); balloon(c, 'POU!', 860, 780, RED, seg(t, 3.3, 3.5) * (1 - seg(t, 5.2, 5.4)), 90, -1); balloon(c, 'POU!', 860, 1220, RED, seg(t, 3.4, 3.6) * (1 - seg(t, 5.2, 5.4)), 90, -1)
def s2(c, t):
    floor(c, G); q = t > 9.55
    if not q: pote(c, 740, G, 1.25, 0, t); text(c, 'R$ 0', 740, 1290, 104, RED, seg(t, 8.48, 8.7)); fig(c, 270, G, 480, blend(dict(STAND, a1=80, e1=20, lean=6), SAD, ease(seg(t, 8.48, 8.8))), HIM, eyes='ok' if t < 8.48 else 'sad'); return
    n = 0; halo(c, 540, 850, 520, RED, .18)
    for i in range(5): x = 156 + 192 * i; k = seg(t, 9.95 + i * .14, 10.15 + i * .14); g = 11.36 + i * .3; folha(c, x, 800, .56, 'DIA', str(i + 1), GREY if t < g else RED, k); tag(c, '– 100', x, 960, RED, seg(t, g, g + .2), 50); n += t > g
    v = seg(t, 13.85, 14.1); moto(c, 690, G, .82, HIM, t, 0, True, False, incl=.05); fig(c, 260, G, 380, SAD, HIM, eyes='sad'); tag(c, f'PERDEU R$ {n * 100}', 540, 1625, RED, seg(t, 11.36, 11.6) * (1 - v), 78); tag(c, '400 + 500 = R$ 900', 540, 1625, RED, seg(t, 14.16, 14.4), 88)
def s3(c, t):
    floor(c, G); u = seg(t, 16.5, 19.4); n = min(10, int(u * 10.01)); fr = u * 10 % 1; pote(c, 730, G, 1.35, n / 10 * .92, t); tag(c, f'SEMANA {max(1, n)}', 290, 830, WHITE, seg(t, 15.9, 16.1), 66)
    if 0 < u < 1: nota(c, lerp(340, 730, fr), 1180 - 330 * math.sin(fr * 1.9) + 60 * fr, 1.25, GREEN, 1, fr * .5, '50')
    fig(c, 250, G, 470, dict(STAND, a1=96 + 26 * math.sin(fr * 3.14) * (0 < u < 1), e1=16, lean=4) if t < 19.4 else UP, HE, lift=24 * abs(math.sin(t * 7)) * (t > 19.4)); tag(c, f'R$ {n * 50}', 540, 1625, GOLD, seg(t, 16.5, 16.7) if t < 19.36 else .6 + .4 * seg(t, 19.36, 19.6), 104)
def s4(c, t):
    floor(c, G); a = t < 21.3
    if a:
        pg = ease(seg(t, 20.5, 20.9)); moto(c, 760, G, .85, HE, t, 0, t < 20.96, False, incl=.05 * (t < 20.96)); r = fig(c, 270, G, 450, blend(STAND, dict(STAND, a1=94, e1=8, lean=5), pg), HE); [nota(c, r['h1'][0] + 50 + 10 * i, r['h1'][1] - 20 - 12 * i, 1.25, GREEN, pg, .06 * i, '100') for i in range(4)]; tag(c, 'PAGO', 760, 930, GREEN, seg(t, 20.96, 21.1), 110); return
    sp = seg(t, 21.3, 21.6); m = t < 23.46; adv = (t - 21.3) * 800
    if m:
        [line(c, [(x, G + 30), (x + 70, G + 30)], GREY, 7, .6) for i in range(7) for x in [(i * 210 - adv) % 1470 - 150]]; [line(c, [(x, y), (x + 120, y)], HE, 6, .5) for i in range(7) for y in [900 + 75 * i] for x in [(rnd(i, 5) * 1400 - adv * 1.6) % 1500 - 200]]; moto(c, lerp(300, 560, eout(sp)), G - 5 * abs(math.sin(t * 28)), 1.3, HE, t, adv / 80); tag(c, 'NO MESMO DIA', 540, 1625, GREEN, seg(t, 22.5, 22.75), 84); return
    k = seg(t, 24.48, 24.7); w = seg(t, 24.5, 24.9); pote(c, 740, G, 1.25, lerp(.92, .184, ease(seg(t, 23.7, 24.5))), t); fig(c, 270, G, 470, UP if t > 26.5 else dict(STAND, a1=94, e1=10), HE, lift=24 * abs(math.sin(t * 7)) * (t > 26.5)); tag(c, 'CUSTOU R$ 400', 345, 800, WHITE, k, 62); tag(c, 'SOBROU R$ 100', 540, 1625, GOLD, seg(t, 26.56, 26.8), 92)
def s5(c, t):
    floor(c, G); line(c, [(540, 700), (540, G)], DIM, 6)
    for x, rgb, v, n in ((270, HIM, 900, 'SEM RESERVA'), (780, HE, 400, 'COM RESERVA')):
        k = ease(seg(t, 27.2, 27.7)); h = .5 * v * k; r = seg(t, 28.56, 28.8); buraco(c, x, G + 4, 1.1); rr(c, x - 75, G - 10 - h, 150, max(12, h), 12, mix(rgb, BLACK, .45), rgb, 8); text(c, f'R$ {int(v * k)}', x, G - h - 46, 84, RED if v > 500 else GREEN); text(c, n, x, 860, 56, rgb, r, maxw=440)
    fig(c, 455, G, 250, SAD, HIM, -1, 'sad'); fig(c, 1000, G, 250, UP, HE, -1, lift=16 * abs(math.sin(t * 7)))
def s6(c, t):
    floor(c, G); p = t > 31.95; k = seg(t, 31.95, 32.7); x = 540; halo(c, x, 1150, 560, RED if p and int(t * 6) % 2 else BLUE, .3 if p else .08); pote(c, x, G - (10 * abs(math.sin(t * 12)) if p else 0), 1.45, .92, t)
    for d in (-1, 1): c.save(); c.translate(x + d * 62, G - 290); (line(c, [(-26, 0), (26, 0)], BLACK, 13) if not p else (circle(c, 0, 0, 34, WHITE), circle(c, 6, 2, 16, BLACK))); c.restore()
    if not p: [text(c, 'Z', 800 + 60 * i, 1000 - 95 * i + 10 * math.sin(t * 3 + i), 70 + 26 * i, GREY, seg(t, 30.0 + .2 * i, 30.2 + .2 * i)) for i in range(3)]; cross(c, x, 1200, 190, seg(t, 31.28, 31.55), RED, 34)
    else:
        b = back(seg(t, 32.0, 32.3)); y = G - 592; rr(c, x - 70 * b, y - 92 * b, 140 * b, 96 * b, 40 * b, RED if int(t * 6) % 2 else BLUE, WHITE, 8); [line(c, [(x + 110 * math.cos(a), y - 50 + 110 * math.sin(a)), (x + (165 + 20 * math.sin(t * 20)) * math.cos(a), y - 50 + (165 + 20 * math.sin(t * 20)) * math.sin(a))], GOLD, 12) for a in (-2.7, -2.1, -1.57, -1.0, -.44)]; tag(c, 'PRONTA PRA EMERGÊNCIA', 540, 1625, GOLD, seg(t, 32.72, 32.95), 62)
def s7(c, t):
    floor(c, G); f = t > 34.32; halo(c, 540, 1250, 520, GOLD, .15); moto(c, 690, G + 4 * f, .95, WHITE, t, 0, f, False, incl=.05 * eout(seg(t, 34.32, 34.5))); burst(c, 850, G - 40, seg(t, 34.32, 34.9), RED, 26, 300, 11); fig(c, 230, G, 440, blend(STAND, dict(STAND, a1=62, e1=88, head=4), ease(seg(t, 34.4, 34.7))), eyes='sad' if f else 'ok'); balloon(c, 'TEM RESERVA?', 420, 870 + 6 * math.sin(t * 3), GOLD, seg(t, 35.24, 35.46), 68, -1); text(c, 'CONTA NOS COMENTÁRIOS', W/2, 1645, 46, WHITE, seg(t, 35.7, 36.0), 'ExtraBold')
def draw(c, T):
    t = old(T); bgfill(c, mid=mix((.05, .055, .07), (.115, .03, .045), max(seg(t, 3.3, 3.5) * (t < B), seg(t, 11.2, 11.6) * (t < C)))); (s1 if t < B else s2 if t < C else s3 if t < E else s4 if t < F else s5 if t < I else s6 if t < J else s7)(c, t); dust(c, T, 36); draw_blocks(c, BL, T, 290, 84)
def audio(path):
    m = tempo.M(DUR, inv); m.riser(1.6, 1.6, .13); m.boom(3.3, 1.); m.boom(5.73, .7); m.boom(8.48, .7); [m.tick(9.95 + i * .14, .25) for i in range(5)]; [m.kick(11.36 + .3 * i, .55) for i in range(5)]; m.boom(14.16, .95); [m.bell(16.5 + .29 * (i + 1), 660 + 50 * i, .09) for i in range(10)]; m.whoosh(20.4, .4, .13); m.boom(20.96, .7); m.bell(20.98, 1175, .13); m.whoosh(21.25, .6, .18); m.bell(22.5, 988, .1); m.kick(24.48, .6); m.bell(26.56, 1175, .14)
    m.whoosh(27.15, .4, .13); m.kick(27.7, .5); m.boom(29.28, .7); m.boom(31.28, .7); [m.bell(32.0 + .25 * i, (988, 740)[i % 2], .1) for i in range(6)]; m.kick(32.72, .6); m.boom(34.32, .9); m.bell(35.3, 988, .12); m.save(path, D + '/audio/pneu.mp3', 1.)
from gratis import folha
