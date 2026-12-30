"""O CANO — narrado. Um salário é um cano só; o segundo começa pingando. Tempos das cenas em segundos da narração original."""
from naos import *
from balde import bucket, WATER
import tempo
R = .95; DUR = 42.3; WORDS = tempo.palavras('cano', R); old, inv = tempo.mapa([(0, 0), (60, 60)], R)
C, E = 15.8, 34.84; DRY, DRY2 = 11.2, 29.32; HE = (.62, .86, 1)
SHAKES = [(4.16, 16), (DRY, 34), (15.04, 20), (19.84, 16), (26.96, 16), (DRY2, 30), (36.24, 24)]; FLASHES = [(4.16, .3), (DRY, .7), (C, .3), (19.84, .3), (DRY2, .6), (E, .3), (36.24, .5)]
SHAKES = [(inv(q), a) for q, a in SHAKES]; FLASHES = [(inv(q), a) for q, a in FLASHES]
BL = blocks([(None, x) for x in ('Todo mês, a água | chegava por | +um +cano +só.', 'O nome do cano? | +Salário.', 'Enchia | o balde.', 'Pagava | +tudo.', 'Ele pensava: | tá +seguro.', 'Até que um dia, | o cano *secou.', 'Sem | *aviso.', 'Em trinta dias, | o balde ficou *vazio.', 'O vizinho também | tinha um salário.', 'Mas, no sábado, | ele abriu um | +segundo +cano.', 'Fazia +bolo | pra vender.', 'No começo, | só *pingava.', '+Cinquenta +reais | por semana.', 'Depois, | +duzentos.',
    'Quando o cano | grande dele *secou,', 'o pequeno | +continuou +caindo.', 'Não encheu | o balde.', 'Mas não | deixou +secar.', 'Não larga | o seu cano.', '+Abre | +mais +um.', 'Qual seria o seu | +segundo +cano?')], WORDS)
BL[0][0] = -1.; BL[0][2] = [[(w, ts - 3, q) for w, ts, q in r] for r in BL[0][2]]
def cano(c, x, y, w, lado, rgb, nome, size, k=1.):  # sai da borda (lado -1 esquerda, 1 direita) e desce em x
    if k <= 0: return
    x0 = W/2 + lado * 640; dx = lado * 700 * (1 - eout(k)); c.save(); c.translate(dx, 0)
    for ww, q in ((w + 16, rgb), (w, (.09, .1, .13))):
        c.new_path(); c.move_to(x0, y); c.line_to(x, y); c.line_to(x, y + w * .5 + 50); c.set_line_cap(0); c.set_line_join(1); c.set_line_width(ww); col(c, q); c.stroke()
    rr(c, x - w * .68, y + w * .5 + 36, w * 1.36, 34, 8, rgb); rr(c, x + lado * 62 - 13 + lado * w * .3, y - w * .66, 26, w * 1.32, 8, rgb)
    text(c, nome, (x + lado * (62 + w * .3) + W/2 + lado * 540) / 2, y + size * .36, size, rgb); c.restore()
def jato(c, x, y0, y1, w, t):  # w: largura do jato; menos de 6 = só pinga
    if w >= 6:
        c.new_path(); n = 14
        for s in (-1, 1):
            for i in range(n + 1): j = i if s < 0 else n - i; c.line_to(x + s * (w / 2 + 3.5 * math.sin(j * 1.1 - t * 16)), lerp(y0, y1, j / n))
        c.close_path(); col(c, WATER, .9); c.fill(); line(c, [(x - w * .2, y0 + 10), (x - w * .2, y1 - 10)], WHITE, max(3, w * .1), .45)
        for i in range(7): q = (t * 2 + i / 7) % 1; circle(c, x + (rnd(i, 3) - .5) * w * 2.6 * (.4 + q), y1 - 60 * math.sin(q * 3.14), 8, WATER, 1 - q)
    elif w > 0:
        for i in range(2): q = (t * 1.1 + i / 2) % 1; y = lerp(y0, y1, q * q); circle(c, x, y, 13, WATER); c.new_path(); c.move_to(x - 11, y - 5); c.line_to(x, y - 32); c.line_to(x + 11, y - 5); col(c, WATER); c.fill()
def bolo(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); rr(c, -60, -44, 120, 48, 8, (.55, .3, .16), WHITE, 4); rr(c, -42, -84, 84, 42, 8, (1, .62, .74), WHITE, 4); circle(c, 0, -96, 12, RED); line(c, [(-74, 8), (74, 8)], WHITE, 9); c.restore()
K = lambda t, *p: float(np.interp(t, *zip(*p)))
def cena(c, t):
    um = t < C; fim = t >= E; seco = DRY < t < C or DRY2 < t < E; floor(c, G, rgb=mix(WHITE, RED, .6 * seco))
    f1 = K(t, (DRY - .1, 74), (DRY + .35, 0)) if um else 74 if fim else K(t, (DRY2 - .1, 74), (DRY2 + .35, 0))
    f2 = 0 if um or t < 20.1 else K(t, (22.4, 34), (22.7, 3), (26.8, 3), (27.1, 34)) if not fim else 34 * (t > 36.6)
    if 20 < t < 22.5: f2 = 3 * (t > 20.3)
    lv = K(t, (0, .3), (6, .86), (DRY, .86), (15.0, .0)) if um else K(t, (C, .72), (22, .74), (27.5, .88), (DRY2, .88), (31.4, .3), (E, .34)) if not fim else K(t, (E, .55), (36.6, .62), (39.5, .92))
    lv += .012 * math.sin(t * 5) * (lv > .1); halo(c, 540, 1300, 560, WATER, .2 * min(1, lv * 2)); y1 = G - 400 * lv
    bucket(c, 540, G, 420, 400, max(.0, lv), t, mix(WHITE, RED, .7 * (um and t > 14.6)))
    jato(c, 440, 846, y1, f1, t); jato(c, 640, 878, y1, f2, t)
    cano(c, 440, 730, 104, -1, RED if f1 < 5 and (um and t > DRY or DRY2 < t < E) else mix(WHITE, GOLD, seg(t, 4.16, 4.4)), 'SALÁRIO', 62, 1 if t < 4 else 1); 
    if t < 4.16: rr(c, -40, 688, 374, 84, 1, (.09, .1, .13)); text(c, '?', 185, 756, 76, WHITE)
    if not um: cano(c, 640, 800, 62, 1, GOLD, 'BOLO' if not fim else '?', 46, seg(t, 19.5, 19.9) if not fim else seg(t, 36.24, 36.55)); burst(c, 640, 860, seg(t, 19.84, 20.5) if not fim else seg(t, 36.5, 37.2), GOLD, 26, 260, 9)
    s = ease(seg(t, DRY + .1, DRY + .6)) if um else ease(seg(t, DRY2, DRY2 + .4)) * (1 - ease(seg(t, 30.5, 31))) if not fim else 0; hap = dict(STAND, a1=48, e1=-96, a2=-48, e2=96, lean=-5)
    p = blend(blend(STAND, hap, ease(seg(t, 7.5, 7.9))), SAD, s) if um else blend(blend(STAND, dict(STAND, a1=78, e1=22), ease(seg(t, 20.9, 21.2)) * (1 - ease(seg(t, 28, 28.4)))), SAD, .7 * s)
    if not um and not fim: p = blend(p, hap, ease(seg(t, 31, 31.4)))
    if fim: p = blend(STAND, dict(STAND, a1=128, e1=14, a2=-128, e2=-14), ease(seg(t, 36.3, 36.6)) * (1 - ease(seg(t, 37.5, 37.9))))
    r = fig(c, 925, G, 430, p, WHITE if um or fim else HE, -1, 'sad' if s > .5 else 'ok')
    if 20.9 < t < 28.2 and not um: bolo(c, r['h1'][0] - 20, r['h1'][1] - 10, 1.05 * max(.01, back(seg(t, 21.3, 21.6))) * (1 - .99 * seg(t, 27.95, 28.2)))
    if um:
        for i, (n, x) in enumerate((('ALUGUEL', 205), ('LUZ', 540), ('COMIDA', 865))): k = seg(t, 6.32 + i * .22, 6.55 + i * .22) * (1 - seg(t, 9.4, 9.6)); tag(c, n, x, 1625, GOLD, k, 54)
        tag(c, f'DIA {int(K(t, (13.2, 1), (15.0, 30)))}', 540, 1625, RED, seg(t, 13.12, 13.35), 76)
    elif not fim:
        k = seg(t, 24.4, 24.65); z = t >= 26.96; tag(c, 'R$ 200 POR SEMANA' if z else 'R$ 50 POR SEMANA', 540, 1625, GOLD, (k if not z else .5 + .5 * seg(t, 26.96, 27.2)) * (1 - seg(t, 28.9, 29.1)), 70 if z else 60)
        tag(c, 'SALÁRIO: R$ 0', 275, 1625, RED, seg(t, 29.4, 29.65), 52); tag(c, 'BOLO: R$ 200', 805, 1625, GOLD, seg(t, 30.5, 30.75), 52)
    else: text(c, 'CONTA NOS COMENTÁRIOS', W/2, 1645, 46, WHITE, seg(t, 38.6, 38.9), 'ExtraBold')
def draw(c, T):
    t = old(T); red = max(seg(t, DRY, DRY + .4) * (t < C), seg(t, DRY2, DRY2 + .4) * (1 - seg(t, 30.2, 31))); bgfill(c, mid=mix((.045, .058, .08), (.11, .03, .045), red)); cena(c, t); dust(c, T, 36); draw_blocks(c, BL, T, 290, 86)
def audio(path):
    m = tempo.M(DUR, inv); m.boom(4.16, .5); m.bell(4.2, 784, .12); [m.bell(6.32 + i * .22, 880 + 110 * i, .09) for i in range(3)]; m.boom(DRY, .9); m.whoosh(DRY + .1, .5, .14); [m.tick(13.2 + i * .15, .16) for i in range(13)]; m.boom(15.04, .5)
    m.whoosh(19.7, .5, .14); m.kick(19.84, .7); m.bell(21.4, 988, .1); [m.tick(22.8 + i * .45, .14) for i in range(9)]; m.kick(26.96, .6); m.bell(27, 1175, .11); m.boom(DRY2, .9); m.bell(30.5, 784, .12); m.riser(36.24, .8, .1); m.kick(36.24, .8); m.bell(36.3, 988, .13); m.save(path, D + '/audio/cano.mp3', 1.)
